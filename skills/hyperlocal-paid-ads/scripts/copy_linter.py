#!/usr/bin/env python3
"""Zero-dependency marketing copy linter: checks platform character limits, AI clichés, and readability."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

PLATFORM_LIMITS: dict[str, int] = {
    "google_rsa_headline": 30,
    "google_rsa_description": 90,
    "meta_primary_fold": 125,
    "meta_primary": 500,
    "meta_headline": 40,
    "meta_description": 30,
    "gbp_description": 750,
    "gbp_service": 300,
    "amazon_title": 200,
    "amazon_bullet": 500,
    "amazon_backend_bytes": 249,
    "x_post": 280,
    "youtube_shorts_title": 100,
    "instagram_caption": 2200,
    "sms_single": 160,
    "seo_title": 60,
    "seo_meta_description": 155,
    "email_subject": 50,
}

BANNED_CLICHES = [
    "in today's fast-paced",
    "unlock your potential",
    "unlock the power",
    "elevate your",
    "game-changer",
    "game changer",
    "seamless solution",
    "delve into",
    "cutting-edge",
    "revolutionize",
    "take your business to the next level",
    "synergy",
    "unleash",
]


def count_syllables(word: str) -> int:
    w = re.sub(r"[^a-z]", "", word.lower())
    if not w:
        return 0
    if len(w) <= 3:
        return 1
    w = re.sub(r"(?:[^laeiouy]es|ed|[^laeiouy]e)$", "", w)
    w = re.sub(r"^y", "", w)
    groups = re.findall(r"[aeiouy]{1,2}", w)
    return max(1, len(groups))


def flesch_reading_ease(text: str) -> float:
    words = re.findall(r"[A-Za-z0-9']+", text)
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    if not words:
        return 0.0
    sentence_count = max(1, len(sentences))
    syllables = sum(count_syllables(w) for w in words)
    score = 206.835 - 1.015 * (len(words) / sentence_count) - 84.6 * (syllables / len(words))
    return round(score, 1)


def lint_text(text: str, platform: str) -> dict:
    clean = text.strip()
    limit = PLATFORM_LIMITS[platform]
    length = len(clean.encode("utf-8")) if platform == "amazon_backend_bytes" else len(clean)
    unit = "bytes" if platform == "amazon_backend_bytes" else "chars"

    lower = clean.lower()
    cliches = [c for c in BANNED_CLICHES if c in lower]
    all_caps_words = [w for w in re.findall(r"\b[A-Z]{4,}\b", clean) if w not in {"HVAC", "FREE", "HTML", "JSON", "FAQS", "AC"}]

    issues: list[str] = []
    if length > limit:
        issues.append(f"Exceeds {platform} limit: {length}/{limit} {unit} (+{length - limit} over)")
    if cliches:
        issues.append(f"Contains generic AI cliché(s): {', '.join(cliches)}")
    if len(all_caps_words) >= 2:
        issues.append(f"Excessive ALL-CAPS words (may hurt deliverability/ad approval): {', '.join(all_caps_words)}")

    return {
        "platform": platform,
        "length": length,
        "limit": limit,
        "unit": unit,
        "remaining": limit - length,
        "passed": len(issues) == 0,
        "flesch_reading_ease": flesch_reading_ease(clean),
        "cliches_found": cliches,
        "issues": issues,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Lint marketing copy for platform limits and AI clichés.")
    parser.add_argument("--platform", required=True, choices=sorted(PLATFORM_LIMITS.keys()))
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--text", help="Inline copy string to lint.")
    group.add_argument("--file", type=Path, help="Path to text file to lint.")
    parser.add_argument("--json", action="store_true", help="Output raw JSON.")
    args = parser.parse_args()

    raw = args.text if args.text is not None else args.file.read_text(encoding="utf-8")
    result = lint_text(raw, args.platform)

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        status = "PASS" if result["passed"] else "FAIL"
        print(f"[{status}] {result['platform']}: {result['length']}/{result['limit']} {result['unit']} (Flesch: {result['flesch_reading_ease']})")
        for issue in result["issues"]:
            print(f"  - {issue}")

    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
