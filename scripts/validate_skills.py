#!/usr/bin/env python3
"""Validate all MarketPilot Agent Skills against the agentskills.io specification.

Checks:
  - YAML frontmatter syntax and strictly allowed top-level keys
  - `name` format (lowercase alphanumeric + hyphens, <= 64 chars) matching folder name
  - `description` non-empty and <= 1024 chars
  - `compatibility` <= 500 chars (if present)
  - All relative Markdown links resolve to real files
  - Optional `--write-manifest` to update `skills-manifest.json` with deterministic hashes
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
MANIFEST_PATH = ROOT / "skills-manifest.json"

ALLOWED_FRONTMATTER_KEYS = {
    "name",
    "description",
    "license",
    "compatibility",
    "metadata",
    "allowed-tools",
}
NAME_RE = re.compile(r"^[a-z0-9](?:[a-z0-9-]{0,62}[a-z0-9])?$")
LINK_RE = re.compile(r"\]\((\./[^)#]+)")


def parse_frontmatter(text: str) -> tuple[dict[str, str | dict[str, str]], str]:
    """Minimal zero-dependency YAML frontmatter parser for standard SKILL.md headers."""
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n?(.*)$", text, flags=re.DOTALL)
    if not match:
        raise ValueError("Missing YAML frontmatter delimited by '---'")

    raw_yaml, body = match.group(1), match.group(2)
    data: dict[str, str | dict[str, str]] = {}
    lines = raw_yaml.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip() or line.lstrip().startswith("#"):
            i += 1
            continue
        if ":" not in line:
            raise ValueError(f"Malformed YAML line: {line!r}")
        key, rest = line.split(":", 1)
        key = key.strip()
        val = rest.strip()

        if val in (">-", ">", "|", "|-"):
            folded: list[str] = []
            i += 1
            while i < len(lines) and (lines[i].startswith("  ") or not lines[i].strip()):
                folded.append(lines[i].strip())
                i += 1
            data[key] = " ".join(part for part in folded if part).strip()
            continue

        if val == "":
            nested: dict[str, str] = {}
            i += 1
            while i < len(lines) and lines[i].startswith("  "):
                sub = lines[i].strip()
                if sub and ":" in sub:
                    sk, sv = sub.split(":", 1)
                    nested[sk.strip()] = sv.strip().strip('"').strip("'")
                i += 1
            data[key] = nested
            continue

        data[key] = val.strip('"').strip("'")
        i += 1

    return data, body


def hash_directory(skill_dir: Path) -> tuple[str, int]:
    """Compute a deterministic short SHA-256 hash and file count for a skill directory."""
    hasher = hashlib.sha256()
    files = sorted(
        p for p in skill_dir.rglob("*") if p.is_file() and "__pycache__" not in p.parts
    )
    for file_path in files:
        rel = file_path.relative_to(skill_dir).as_posix()
        hasher.update(rel.encode("utf-8"))
        hasher.update(b"\0")
        hasher.update(file_path.read_bytes().replace(b"\r\n", b"\n"))
        hasher.update(b"\0")
    return hasher.hexdigest()[:16], len(files)


def validate_skill_file(skill_md: Path, expected_name: str | None = None) -> tuple[dict, list[str]]:
    errors: list[str] = []
    text = skill_md.read_text(encoding="utf-8")
    try:
        fm, body = parse_frontmatter(text)
    except ValueError as exc:
        return {}, [f"{skill_md.relative_to(ROOT)}: {exc}"]

    unknown_keys = set(fm.keys()) - ALLOWED_FRONTMATTER_KEYS
    if unknown_keys:
        errors.append(
            f"{skill_md.relative_to(ROOT)}: non-standard frontmatter keys {sorted(unknown_keys)}"
        )

    name = fm.get("name", "")
    if not isinstance(name, str) or not NAME_RE.match(name):
        errors.append(f"{skill_md.relative_to(ROOT)}: invalid name {name!r}")
    elif expected_name and name != expected_name:
        errors.append(
            f"{skill_md.relative_to(ROOT)}: name {name!r} does not match folder {expected_name!r}"
        )

    desc = fm.get("description", "")
    if not isinstance(desc, str) or not desc.strip():
        errors.append(f"{skill_md.relative_to(ROOT)}: missing or empty description")
    elif len(desc) > 1024:
        errors.append(
            f"{skill_md.relative_to(ROOT)}: description exceeds 1024 chars ({len(desc)})"
        )

    compat = fm.get("compatibility")
    if isinstance(compat, str) and len(compat) > 500:
        errors.append(
            f"{skill_md.relative_to(ROOT)}: compatibility exceeds 500 chars ({len(compat)})"
        )

    if not body.strip():
        errors.append(f"{skill_md.relative_to(ROOT)}: empty Markdown body")

    for match in LINK_RE.finditer(text):
        rel_target = match.group(1)
        resolved = (skill_md.parent / rel_target).resolve()
        if not resolved.exists():
            errors.append(f"{skill_md.relative_to(ROOT)}: broken relative link {rel_target!r}")

    return fm, errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate MarketPilot skills and update manifest.")
    parser.add_argument(
        "--write-manifest",
        action="store_true",
        help="Write updated skills-manifest.json after validation passes.",
    )
    args = parser.parse_args()

    all_errors: list[str] = []
    manifest_skills: dict[str, dict[str, object]] = {}

    root_skill = ROOT / "SKILL.md"
    if root_skill.exists():
        _, errs = validate_skill_file(root_skill, expected_name="market-pilot")
        all_errors.extend(errs)

    if not SKILLS_DIR.is_dir():
        print("ERROR: skills/ directory not found.", file=sys.stderr)
        return 1

    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir() and not p.name.startswith("."))
    if not skill_dirs:
        print("ERROR: No skill folders found in skills/.", file=sys.stderr)
        return 1

    for sdir in skill_dirs:
        if not sdir.name.startswith("mp-"):
            all_errors.append(
                f"skills/{sdir.name}: skill folder must start with 'mp-' prefix for cross-client discovery"
            )
        skill_md = sdir / "SKILL.md"
        if not skill_md.exists():
            all_errors.append(f"skills/{sdir.name}: missing SKILL.md")
            continue
        fm, errs = validate_skill_file(skill_md, expected_name=sdir.name)
        all_errors.extend(errs)
        digest, count = hash_directory(sdir)
        meta = fm.get("metadata") if isinstance(fm.get("metadata"), dict) else {}
        manifest_skills[sdir.name] = {
            "hash": digest,
            "files": count,
            "category": meta.get("category", "marketing"),
            "vertical": meta.get("vertical", "both"),
            "has_scripts": (sdir / "scripts").is_dir() and any((sdir / "scripts").glob("*.py")),
        }

    # Check README relative links too
    readme = ROOT / "README.md"
    if readme.exists():
        for match in LINK_RE.finditer(readme.read_text(encoding="utf-8")):
            rel_target = match.group(1)
            if not (ROOT / rel_target).resolve().exists():
                all_errors.append(f"README.md: broken relative link {rel_target!r}")

    if all_errors:
        print(f"FAILED: {len(all_errors)} validation error(s):", file=sys.stderr)
        for err in all_errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"OK: Validated {len(skill_dirs)} skills + root SKILL.md with 0 errors.")

    if args.write_manifest:
        pkg_path = ROOT / "package.json"
        version = "2.1.1"
        if pkg_path.is_file():
            pkg_ver = json.loads(pkg_path.read_text(encoding="utf-8")).get("version")
            if isinstance(pkg_ver, str) and pkg_ver.strip():
                version = pkg_ver.strip()
        manifest = {
            "source": "anishpatelyaadada/market-pilot",
            "version": version,
            "total_skills": len(manifest_skills),
            "skills": manifest_skills,
        }
        MANIFEST_PATH.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        print(f"Wrote {MANIFEST_PATH.relative_to(ROOT)} ({len(manifest_skills)} skills, v{version}).")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
