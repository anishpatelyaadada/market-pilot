#!/usr/bin/env python3
"""Zero-dependency email copy & spam-trigger auditor for local businesses and e-commerce."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

SPAM_TRIGGERS = [
    "act now",
    "buy direct",
    "click here",
    "free money",
    "100% free",
    "guaranteed",
    "no obligation",
    "winner",
    "urgent!",
    "limited time only!!!",
    "make money fast",
    "risk-free",
    "order now!",
    "cash bonus",
    "miracle",
]


def audit_email(subject: str, preview: str, body: str) -> dict:
    warnings: list[str] = []
    errors: list[str] = []

    subj = subject.strip()
    prev = preview.strip()
    text = body.strip()

    if len(subj) == 0:
        errors.append("Subject line is empty.")
    elif len(subj) > 60:
        errors.append(f"Subject line too long ({len(subj)} chars); likely truncated on mobile (aim <= 50).")
    elif len(subj) > 50:
        warnings.append(f"Subject line slightly long ({len(subj)} chars); ideal mobile range is 30-50.")

    if prev and (len(prev) < 35 or len(prev) > 95):
        warnings.append(f"Preview text is {len(prev)} chars; ideal range is 40-90 chars.")

    combined_lower = f"{subj}\n{prev}\n{text}".lower()
    hits = [phrase for phrase in SPAM_TRIGGERS if phrase in combined_lower]
    if hits:
        errors.append(f"Spam-trigger phrase(s) detected: {', '.join(hits)}")

    if "!!!" in combined_lower or "$$$" in combined_lower:
        errors.append("Repeated '!!!' or '$$$' punctuation hurts inbox placement.")

    subj_words = re.findall(r"[A-Za-z]{3,}", subj)
    caps_words = [w for w in subj_words if w.isupper() and w not in {"VIP", "FAQ", "SMS", "USA", "BFCM", "HVAC"}]
    if len(caps_words) >= 2:
        warnings.append(f"Multiple ALL-CAPS words in subject: {', '.join(caps_words)}")

    urls = re.findall(r"https?://\S+", text)
    if len(urls) > 5:
        warnings.append(f"High link count ({len(urls)} URLs); focus on 1 primary CTA for stronger clicks.")

    words = re.findall(r"[A-Za-z0-9']+", text)
    if len(words) > 350:
        warnings.append(f"Body is {len(words)} words; consider trimming under 250 words for mobile scannability.")

    score = max(0, 100 - len(errors) * 20 - len(warnings) * 8)
    return {
        "score": score,
        "passed": len(errors) == 0,
        "subject_chars": len(subj),
        "preview_chars": len(prev),
        "body_words": len(words),
        "url_count": len(urls),
        "spam_triggers_found": hits,
        "errors": errors,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit an email draft for mobile length and spam triggers.")
    parser.add_argument("--subject", required=True)
    parser.add_argument("--preview", default="")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--body", help="Inline email body text")
    group.add_argument("--body-file", type=Path, help="Path to email body file")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    body = args.body if args.body is not None else args.body_file.read_text(encoding="utf-8")
    report = audit_email(args.subject, args.preview, body)

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        status = "PASS" if report["passed"] else "FAIL"
        print(f"[{status}] Deliverability Copy Score: {report['score']}/100")
        print(f"  Subject: {report['subject_chars']} chars | Preview: {report['preview_chars']} chars | Body: {report['body_words']} words | Links: {report['url_count']}")
        for e in report["errors"]:
            print(f"  [ERROR] {e}")
        for w in report["warnings"]:
            print(f"  [WARN]  {w}")

    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
