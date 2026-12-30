#!/usr/bin/env python3
"""Build clean, POSIX forward-slash .zip archives for Claude, ChatGPT, and Gemini uploads.

Outputs:
  - dist/zips/<skill-name>.zip  (each rooted at <skill-name>/SKILL.md)
  - dist/market-pilot-router.zip (root router skill rooted at market-pilot/SKILL.md)
  - dist/market-pilot-all.zip   (all 24 skills in a single archive)
"""

from __future__ import annotations

import argparse
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
DIST_DIR = ROOT / "dist"
ZIPS_DIR = DIST_DIR / "zips"


def add_dir_to_zip(zf: zipfile.ZipFile, src_dir: Path, arc_prefix: str) -> int:
    count = 0
    for file_path in sorted(src_dir.rglob("*")):
        if not file_path.is_file() or "__pycache__" in file_path.parts or file_path.suffix == ".pyc":
            continue
        rel = file_path.relative_to(src_dir).as_posix()
        zf.write(file_path, f"{arc_prefix}/{rel}")
        count += 1
    return count


def build_individual_skill_zip(skill_dir: Path) -> Path:
    ZIPS_DIR.mkdir(parents=True, exist_ok=True)
    out_path = ZIPS_DIR / f"{skill_dir.name}.zip"
    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        add_dir_to_zip(zf, skill_dir, skill_dir.name)
        license_file = ROOT / "LICENSE"
        if license_file.exists():
            zf.write(license_file, f"{skill_dir.name}/LICENSE")
    return out_path


def build_router_zip() -> Path:
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    out_path = DIST_DIR / "market-pilot-router.zip"
    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for top_file in ("SKILL.md", "LICENSE"):
            p = ROOT / top_file
            if p.exists():
                zf.write(p, f"market-pilot/{top_file}")
        for sub_dir in ("references", "assets"):
            d = ROOT / sub_dir
            if d.is_dir():
                add_dir_to_zip(zf, d, f"market-pilot/{sub_dir}")
    return out_path


def build_all_bundle_zip(skill_dirs: list[Path]) -> Path:
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    out_path = DIST_DIR / "market-pilot-all.zip"
    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for sdir in skill_dirs:
            add_dir_to_zip(zf, sdir, f"market-pilot-skills/{sdir.name}")
        for extra in ("README.md", "LICENSE", "skills-manifest.json"):
            p = ROOT / extra
            if p.exists():
                zf.write(p, f"market-pilot-skills/{extra}")
    return out_path


def main() -> int:
    parser = argparse.ArgumentParser(description="Package MarketPilot skills into POSIX-safe .zip archives.")
    parser.add_argument("--skill", help="Package only a single skill by name.")
    args = parser.parse_args()

    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir() and (p / "SKILL.md").exists())
    if args.skill:
        matches = [d for d in skill_dirs if d.name == args.skill]
        if not matches:
            raise SystemExit(f"Skill not found: {args.skill}")
        out = build_individual_skill_zip(matches[0])
        print(f"Built {out.relative_to(ROOT)}")
        return 0

    for sdir in skill_dirs:
        build_individual_skill_zip(sdir)
    router_zip = build_router_zip()
    bundle_zip = build_all_bundle_zip(skill_dirs)

    print(f"Built {len(skill_dirs)} individual skill zips in {ZIPS_DIR.relative_to(ROOT)}/")
    print(f"Built {router_zip.relative_to(ROOT)}")
    print(f"Built {bundle_zip.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
