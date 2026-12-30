#!/usr/bin/env python3
"""Zero-dependency marketplace copy linter: verifies Amazon title/bullet char limits and 249-byte backend terms."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

PLATFORM_LIMITS: dict[str, int] = {
    "amazon_title": 200,
    "amazon_bullet": 500,
    "amazon_backend_bytes": 249,
    "etsy_title": 140,
    "walmart_title": 150,
}

PROHIBITED_TERMS = [
    "free shipping",
    "best seller",
    "#1",
    "100% guaranteed",
    "cheap",
    "hot item",
    "sale",
]


def lint(text: str, platform: str) -> dict:
    clean = text.strip()
    limit = PLATFORM_LIMITS[platform]
    is_bytes = platform == "amazon_backend_bytes"
    length = len(clean.encode("utf-8")) if is_bytes else len(clean)
    unit = "bytes" if is_bytes else "chars"

    issues: list[str] = []
    if length > limit:
        issues.append(f"Exceeds {platform} limit: {length}/{limit} {unit} (+{length - limit} over)")

    lower = clean.lower()
    flagged = [term for term in PROHIBITED_TERMS if term in lower]
    if flagged:
        issues.append(f"Marketplace-restricted promo phrase(s): {', '.join(flagged)}")

    if is_bytes:
        if "," in clean:
            issues.append("Avoid commas in Amazon backend search terms; use spaces to save bytes.")
        words = clean.split()
        dupes = sorted({w for w in words if words.count(w) > 1})
        if dupes:
            issues.append(f"Duplicate words wasting backend bytes: {', '.join(dupes)}")

    return {
        "platform": platform,
        "length": length,
        "limit": limit,
        "unit": unit,
        "remaining": limit - length,
        "passed": len(issues) == 0,
        "issues": issues,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Amazon/Etsy/Walmart listing limits.")
    parser.add_argument("--platform", required=True, choices=sorted(PLATFORM_LIMITS.keys()))
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--text")
    group.add_argument("--file", type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    raw = args.text if args.text is not None else args.file.read_text(encoding="utf-8")
    res = lint(raw, args.platform)
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        status = "PASS" if res["passed"] else "FAIL"
        print(f"[{status}] {res['platform']}: {res['length']}/{res['limit']} {res['unit']}")
        for issue in res["issues"]:
            print(f"  - {issue}")
    return 0 if res["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
