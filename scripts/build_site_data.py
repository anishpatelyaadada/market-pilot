#!/usr/bin/env python3
"""Generate docs/skills-data.json from all canonical skills/mp-*/SKILL.md files for GitHub Pages."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
OUT_PATH = ROOT / "docs" / "skills-data.json"

sys.path.insert(0, str(ROOT / "scripts"))
from validate_skills import parse_frontmatter  # noqa: E402


def _load_version() -> str:
    pkg_path = ROOT / "package.json"
    if pkg_path.is_file():
        pkg_ver = json.loads(pkg_path.read_text(encoding="utf-8")).get("version")
        if isinstance(pkg_ver, str) and pkg_ver.strip():
            return pkg_ver.strip()
    return "2.1.1"


def main() -> int:
    version = _load_version()
    skills = []
    for sdir in sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir() and (p / "SKILL.md").exists()):
        sm = sdir / "SKILL.md"
        text = sm.read_text(encoding="utf-8")
        fm, body = parse_frontmatter(text)
        meta = fm.get("metadata") if isinstance(fm.get("metadata"), dict) else {}
        title = sdir.name
        for line in body.splitlines():
            if line.startswith("# "):
                title = line[2:].strip()
                break
        py_scripts = sorted(p.name for p in (sdir / "scripts").glob("*.py")) if (sdir / "scripts").is_dir() else []
        skills.append(
            {
                "name": sdir.name,
                "title": title,
                "description": fm.get("description", ""),
                "category": meta.get("category", "marketing"),
                "vertical": meta.get("vertical", "universal"),
                "version": version,
                "scripts": py_scripts,
                "githubUrl": f"https://github.com/anishpatelyaadada/market-pilot/blob/main/skills/{sdir.name}/SKILL.md",
                "zipUrl": f"https://github.com/anishpatelyaadada/market-pilot/releases/latest/download/{sdir.name}.zip",
                "cliInstall": f"npx skills add anishpatelyaadada/market-pilot --skill {sdir.name}",
                "samplePrompt": f"Use {sdir.name} to help my business with {title.lower()}.",
            }
        )

    payload = {
        "name": "MarketPilot",
        "version": version,
        "totalSkills": len(skills),
        "totalMcpTools": 13,
        "repoUrl": "https://github.com/anishpatelyaadada/market-pilot",
        "skills": skills,
    }
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_PATH.relative_to(ROOT)} ({len(skills)} skills, v{version}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
