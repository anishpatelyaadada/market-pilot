#!/usr/bin/env python3
"""Install MarketPilot skills locally for Claude, Gemini, Codex/ChatGPT, or Antigravity (.agents).

Examples:
  python3 scripts/install_local.py --target claude
  python3 scripts/install_local.py --target gemini --pack local
  python3 scripts/install_local.py --target all --pack ecommerce
  python3 scripts/install_local.py --target claude --skill mp-google-business-profile
"""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"

PACKS: dict[str, set[str]] = {
    "local": {
        "mp-brand-voice-dna",
        "mp-customer-review-voc-miner",
        "mp-competitor-store-audit",
        "mp-google-business-profile",
        "mp-review-reputation-manager",
        "mp-local-seo-pages-schema",
        "mp-local-promo-event-campaigns",
        "mp-appointment-booking-followups",
        "mp-hyperlocal-paid-ads",
        "mp-geo-ai-shopping-visibility",
        "mp-short-form-reels-tiktok",
        "mp-whatsapp-sms-commerce",
        "mp-social-calendar-campaign-kit",
        "mp-storefront-landing-cro",
        "mp-ad-policy-ftc-compliance",
        "mp-ecommerce-local-profit-math",
    },
    "ecommerce": {
        "mp-brand-voice-dna",
        "mp-customer-review-voc-miner",
        "mp-competitor-store-audit",
        "mp-ecommerce-pdp-optimizer",
        "mp-amazon-marketplace-listing",
        "mp-geo-ai-shopping-visibility",
        "mp-cart-checkout-recovery",
        "mp-post-purchase-retention-flows",
        "mp-bundle-offer-pricing-architect",
        "mp-short-form-reels-tiktok",
        "mp-ugc-creator-briefs",
        "mp-content-repurposing-engine",
        "mp-whatsapp-sms-commerce",
        "mp-social-calendar-campaign-kit",
        "mp-storefront-landing-cro",
        "mp-email-deliverability-copy-qa",
        "mp-ad-policy-ftc-compliance",
        "mp-ecommerce-local-profit-math",
    },
}


def target_dirs(target: str) -> list[Path]:
    home = Path.home()
    mapping = {
        "claude": home / ".claude" / "skills",
        "gemini": home / ".gemini" / "skills",
        "codex": home / ".codex" / "skills",
        "agents": home / ".agents" / "skills",
    }
    if target == "all":
        return list(mapping.values())
    return [mapping[target]]


def main() -> int:
    parser = argparse.ArgumentParser(description="Install MarketPilot skills into local AI client directories.")
    parser.add_argument(
        "--target",
        required=True,
        choices=["claude", "gemini", "codex", "agents", "all"],
        help="Destination AI client skills directory.",
    )
    parser.add_argument(
        "--pack",
        default="all",
        choices=["all", "local", "ecommerce"],
        help="Install all 24 skills, only local-business skills, or only e-commerce skills.",
    )
    parser.add_argument("--skill", help="Install a single specific skill by folder name.")
    parser.add_argument("--dry-run", action="store_true", help="Print what would be copied without writing files.")
    args = parser.parse_args()

    available = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir() and (p / "SKILL.md").exists())
    if args.skill:
        selected = [p for p in available if p.name == args.skill]
        if not selected:
            raise SystemExit(f"Unknown skill: {args.skill}")
    elif args.pack == "all":
        selected = available
    else:
        allowed = PACKS[args.pack]
        selected = [p for p in available if p.name in allowed]

    destinations = target_dirs(args.target)
    for dest_root in destinations:
        if not args.dry_run:
            dest_root.mkdir(parents=True, exist_ok=True)
        for skill_dir in selected:
            dest_skill = dest_root / skill_dir.name
            if args.dry_run:
                print(f"[dry-run] {skill_dir.name} -> {dest_skill}")
                continue
            if dest_skill.exists():
                shutil.rmtree(dest_skill)
            shutil.copytree(
                skill_dir,
                dest_skill,
                ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
            )
        print(f"Installed {len(selected)} skill(s) into {dest_root}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
