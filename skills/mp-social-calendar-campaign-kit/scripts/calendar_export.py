#!/usr/bin/env python3
"""Zero-dependency 30-day local business & e-commerce content calendar exporter (CSV or Markdown)."""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import io
from pathlib import Path

LOCAL_TEMPLATE = [
    ("Mon", "Google Business Profile", "Educate", "GBP Update + Photo", "Answer #1 customer question for {theme}", "Call / Book"),
    ("Tue", "Instagram Reels / TikTok", "Proof", "30s Before & After", "Real customer transformation tied to {theme}", "Link in bio"),
    ("Thu", "Facebook / Nextdoor", "Story", "Local Behind-the-Scenes", "Meet the team & neighborhood spotlight ({theme})", "Comment / DM"),
    ("Fri", "Email / SMS", "Offer", "Weekend Special", "Margin-safe value-add promo for {theme}", "Claim Spot"),
]

ECOM_TEMPLATE = [
    ("Mon", "Instagram Reels / TikTok", "Educate", "30s Product Demo", "3-second problem hook + live demo ({theme})", "Shop Link"),
    ("Tue", "Email Newsletter", "Story", "Founder / Customer Story", "Why we built this + verified customer win ({theme})", "Explore Collection"),
    ("Thu", "Instagram Carousel", "Proof", "6-Slide Comparison", "Us vs. generic alternatives + sizing/care guide ({theme})", "Save & Shop"),
    ("Fri", "SMS / WhatsApp + Shorts", "Offer", "VIP Bundle Drop", "Bundle / free-shipping threshold spotlight ({theme})", "Shop Bundle"),
]

B2B_TEMPLATE = [
    ("Mon", "LinkedIn", "Educate", "Framework Text Post", "Tactical teardown or costly mistake tied to {theme}", "Comment / Save"),
    ("Tue", "Email Newsletter", "Proof", "Mini Case Study", "How a client solved {theme} with concrete steps", "Book Walkthrough"),
    ("Thu", "LinkedIn + YouTube Shorts", "Story", "PDF Carousel / 45s Clip", "Executive POV or behind-the-scenes process ({theme})", "Download Guide"),
    ("Fri", "Email / LinkedIn DM", "Offer", "Direct Lead Magnet", "Free audit, template, or briefing for {theme}", "Request Access"),
]

UNIVERSAL_TEMPLATE = [
    ("Mon", "Primary Social Channel", "Educate", "How-To / Checklist", "Solve the #1 customer question around {theme}", "Save / Share"),
    ("Tue", "Short-Form Video", "Proof", "30-45s Demo or Result", "Real customer win or visual proof ({theme})", "Visit Link"),
    ("Thu", "Email Newsletter", "Story", "Behind-the-Scenes / POV", "Practical lesson + honest takeaway on {theme}", "Reply / Read"),
    ("Fri", "Primary Social + Direct", "Offer", "Clear Value Offer", "Direct pitch with risk reversal for {theme}", "Get Started"),
]


def build_rows(vertical: str, start_date: dt.date, days: int, theme: str) -> list[dict[str, str]]:
    templates = {
        "local": LOCAL_TEMPLATE,
        "ecommerce": ECOM_TEMPLATE,
        "b2b": B2B_TEMPLATE,
        "universal": UNIVERSAL_TEMPLATE,
    }
    template = templates[vertical]
    day_lookup = {item[0]: item for item in template}
    rows: list[dict[str, str]] = []
    for offset in range(days):
        current = start_date + dt.timedelta(days=offset)
        weekday = current.strftime("%a")
        if weekday in day_lookup:
            _, channel, pillar, fmt, hook, cta = day_lookup[weekday]
            rows.append(
                {
                    "Date": current.isoformat(),
                    "Day": weekday,
                    "Channel": channel,
                    "Pillar": pillar,
                    "Format": fmt,
                    "Working_Hook": hook.format(theme=theme),
                    "Primary_CTA": cta,
                    "Status": "Planned",
                }
            )
    return rows


def to_markdown(rows: list[dict[str, str]]) -> str:
    headers = ["Date", "Day", "Channel", "Pillar", "Format", "Working_Hook", "Primary_CTA", "Status"]
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |",
    ]
    for r in rows:
        lines.append("| " + " | ".join(r[h] for h in headers) + " |")
    return "\n".join(lines) + "\n"


def to_csv(rows: list[dict[str, str]]) -> str:
    buf = io.StringIO()
    headers = ["Date", "Day", "Channel", "Pillar", "Format", "Working_Hook", "Primary_CTA", "Status"]
    writer = csv.DictWriter(buf, fieldnames=headers, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue()


def main() -> int:
    parser = argparse.ArgumentParser(description="Export a structured local/e-commerce content calendar.")
    parser.add_argument("--vertical", default="universal", choices=["universal", "local", "ecommerce", "b2b"])
    parser.add_argument("--start-date", required=True, help="Start date in YYYY-MM-DD format")
    parser.add_argument("--days", type=int, default=30, help="Number of days to schedule (default: 30)")
    parser.add_argument("--theme", default="Monthly Growth Campaign", help="Campaign theme or hero offer")
    parser.add_argument("--format", choices=["markdown", "csv"], default="markdown")
    parser.add_argument("--out", type=Path, default=None, help="Optional output file path")
    args = parser.parse_args()

    start = dt.date.fromisoformat(args.start_date)
    rows = build_rows(args.vertical, start, max(1, args.days), args.theme)
    rendered = to_markdown(rows) if args.format == "markdown" else to_csv(rows)

    if args.out:
        args.out.write_text(rendered, encoding="utf-8")
        print(f"Wrote {len(rows)} scheduled entries to {args.out}")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
