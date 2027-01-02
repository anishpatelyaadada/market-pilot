#!/usr/bin/env python3
"""Synchronize MarketPilot version across manifests, MCP registry, docs, and generated data.

Zero-dependency (Python 3 standard library only).

Examples:
  # Print the next monotonic SemVer version above existing v* git tags and package.json
  python3 scripts/sync_version.py --next-from-tags

  # Stamp an explicit version across all versioned manifests + rebuild manifests/site data
  python3 scripts/sync_version.py --version 2.1.1

  # Bump patch/minor/major in place
  python3 scripts/sync_version.py --bump patch

Note:
  `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json` intentionally omit a
  static `version` field per Anthropic's Claude Code marketplace docs so Claude Code tracks
  every `main` commit SHA automatically instead of caching an old version string.
"""

from __future__ import annotations

import argparse
import datetime
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEMVER_RE = re.compile(r"^v?(\d+)\.(\d+)\.(\d+)$")

JSON_VERSION_FILES = [
    "package.json",
    "plugin.json",
    "gemini-extension.json",
    ".cursor-plugin/plugin.json",
    ".codex-plugin/plugin.json",
]


def parse_semver(raw: str) -> tuple[int, int, int]:
    m = SEMVER_RE.match(raw.strip())
    if not m:
        raise ValueError(f"Invalid semantic version: {raw!r} (expected X.Y.Z)")
    return int(m.group(1)), int(m.group(2)), int(m.group(3))


def format_semver(parts: tuple[int, int, int]) -> str:
    return f"{parts[0]}.{parts[1]}.{parts[2]}"


def read_package_version() -> tuple[int, int, int]:
    pkg = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
    return parse_semver(str(pkg["version"]))


def list_git_semver_tags() -> list[tuple[int, int, int]]:
    proc = subprocess.run(
        ["git", "tag", "--list", "v*"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=15,
        check=False,
    )
    if proc.returncode != 0:
        return []
    tags: list[tuple[int, int, int]] = []
    for line in proc.stdout.splitlines():
        m = SEMVER_RE.match(line.strip())
        if m:
            tags.append((int(m.group(1)), int(m.group(2)), int(m.group(3))))
    return tags


def compute_next_from_tags() -> str:
    """Return the next monotonic SemVer above existing v* tags and package.json.

    - If package.json's version is strictly greater than the highest v* tag, use it.
    - Otherwise bump the patch component of max(highest_tag, package_version) by 1.
    """
    pkg_ver = read_package_version()
    tags = list_git_semver_tags()
    if not tags:
        return format_semver(pkg_ver)
    highest_tag = max(tags)
    if pkg_ver > highest_tag:
        return format_semver(pkg_ver)
    major, minor, patch = highest_tag
    return format_semver((major, minor, patch + 1))


def bump_version(current: tuple[int, int, int], part: str) -> str:
    major, minor, patch = current
    if part == "major":
        return format_semver((major + 1, 0, 0))
    if part == "minor":
        return format_semver((major, minor + 1, 0))
    if part == "patch":
        return format_semver((major, minor, patch + 1))
    raise ValueError(f"Unsupported bump part: {part!r}")


def sync_all(version: str, *, skip_regen: bool = False) -> None:
    parse_semver(version)

    for rel in JSON_VERSION_FILES:
        path = ROOT / rel
        if not path.is_file():
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        data["version"] = version
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Official MCP Registry server.json (keeps version and OCI image tag in sync)
    server_path = ROOT / "server.json"
    if server_path.is_file():
        sdata = json.loads(server_path.read_text(encoding="utf-8"))
        sdata["version"] = version
        for pkg in sdata.get("packages", []):
            if pkg.get("registryType") == "oci" and isinstance(pkg.get("identifier"), str):
                base = pkg["identifier"].split(":", 1)[0]
                pkg["identifier"] = f"{base}:{version}"
        server_path.write_text(json.dumps(sdata, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Root SKILL.md metadata.version
    root_skill = ROOT / "SKILL.md"
    if root_skill.is_file():
        text = root_skill.read_text(encoding="utf-8")
        updated = re.sub(
            r'(?m)^(\s*version:\s*")[^"]+(")',
            rf"\g<1>{version}\g<2>",
            text,
            count=1,
        )
        root_skill.write_text(updated, encoding="utf-8")

    # docs/index.html JSON-LD softwareVersion + Download .zip button label
    index_html = ROOT / "docs" / "index.html"
    if index_html.is_file():
        html = index_html.read_text(encoding="utf-8")
        html = re.sub(
            r'("softwareVersion":\s*")[^"]+(")',
            rf"\g<1>{version}\g<2>",
            html,
            count=1,
        )
        html = re.sub(
            r"(Download \.zip Pack \(v)[^)]+(\))",
            rf"\g<1>{version}\g<2>",
            html,
            count=1,
        )
        index_html.write_text(html, encoding="utf-8")

    # docs/sitemap.xml lastmod date (UTC)
    sitemap = ROOT / "docs" / "sitemap.xml"
    if sitemap.is_file():
        today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
        xml = sitemap.read_text(encoding="utf-8")
        xml = re.sub(r"<lastmod>[^<]+</lastmod>", f"<lastmod>{today}</lastmod>", xml)
        sitemap.write_text(xml, encoding="utf-8")

    if not skip_regen:
        subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "validate_skills.py"), "--write-manifest"],
            cwd=ROOT,
            timeout=60,
            check=True,
        )
        subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "build_site_data.py")],
            cwd=ROOT,
            timeout=60,
            check=True,
        )


def main() -> int:
    parser = argparse.ArgumentParser(description="Synchronize MarketPilot release versions.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--version", help="Explicit SemVer version to stamp (e.g. 2.1.1).")
    group.add_argument("--bump", choices=["patch", "minor", "major"], help="Increment current package.json version.")
    group.add_argument(
        "--next-from-tags",
        action="store_true",
        help="Print (or with --apply, stamp) the next monotonic SemVer above existing v* git tags.",
    )
    parser.add_argument("--apply", action="store_true", help="Apply when used with --next-from-tags.")
    parser.add_argument("--skip-regen", action="store_true", help="Skip regenerating manifest and site data.")
    args = parser.parse_args()

    if args.next_from_tags:
        next_ver = compute_next_from_tags()
        if args.apply:
            sync_all(next_ver, skip_regen=args.skip_regen)
        print(next_ver)
        return 0

    target_ver = args.version if args.version else bump_version(read_package_version(), args.bump)
    sync_all(target_ver, skip_regen=args.skip_regen)
    print(f"Synced MarketPilot version to {target_ver}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
