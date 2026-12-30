#!/usr/bin/env python3
"""Zero-dependency JSON-LD generator for LocalBusiness and FAQPage structured data."""

from __future__ import annotations

import argparse
import json
import sys


def build_local_business(args: argparse.Namespace) -> dict:
    data: dict = {
        "@context": "https://schema.org",
        "@type": args.type,
        "name": args.name,
        "url": args.url,
        "telephone": args.phone,
        "address": {
            "@type": "PostalAddress",
            "streetAddress": args.street,
            "addressLocality": args.city,
            "addressRegion": args.region,
            "postalCode": args.postal,
            "addressCountry": args.country,
        },
    }
    if args.price:
        data["priceRange"] = args.price
    if args.areas:
        data["areaServed"] = [
            {"@type": "City", "name": area.strip()}
            for area in args.areas.split(",")
            if area.strip()
        ]
    if args.hours:
        data["openingHours"] = [h.strip() for h in args.hours.split(";") if h.strip()]
    if args.same_as:
        data["sameAs"] = [u.strip() for u in args.same_as.split(",") if u.strip()]
    return data


def build_faq(pairs: list[str]) -> dict:
    entities = []
    for item in pairs:
        if "::" not in item:
            raise ValueError(f"FAQ entry must use 'Question::Answer' format: {item!r}")
        q, a = item.split("::", 1)
        entities.append(
            {
                "@type": "Question",
                "name": q.strip(),
                "acceptedAnswer": {"@type": "Answer", "text": a.strip()},
            }
        )
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": entities,
    }


def render_script_tag(payload: dict, raw_json: bool) -> str:
    formatted = json.dumps(payload, indent=2, ensure_ascii=False)
    if raw_json:
        return formatted
    return f'<script type="application/ld+json">\n{formatted}\n</script>'


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate LocalBusiness or FAQPage JSON-LD.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    lb = sub.add_parser("local-business", help="Generate LocalBusiness JSON-LD")
    lb.add_argument("--name", required=True)
    lb.add_argument("--type", default="LocalBusiness", help="Schema.org subtype (e.g., Plumber, Dentist, Restaurant)")
    lb.add_argument("--url", required=True)
    lb.add_argument("--phone", required=True)
    lb.add_argument("--street", required=True)
    lb.add_argument("--city", required=True)
    lb.add_argument("--region", required=True)
    lb.add_argument("--postal", required=True)
    lb.add_argument("--country", default="US")
    lb.add_argument("--areas", default="", help="Comma-separated cities/neighborhoods served")
    lb.add_argument("--hours", default="", help="Semicolon-separated hours, e.g. 'Mo-Fr 08:00-18:00;Sa 09:00-14:00'")
    lb.add_argument("--price", default="", help="Price range e.g. $$")
    lb.add_argument("--same-as", default="", help="Comma-separated social/profile URLs")
    lb.add_argument("--raw", action="store_true", help="Output raw JSON without <script> wrapper")

    faq = sub.add_parser("faq", help="Generate FAQPage JSON-LD")
    faq.add_argument("--qa", action="append", required=True, help="Question::Answer pair (repeatable)")
    faq.add_argument("--raw", action="store_true", help="Output raw JSON without <script> wrapper")

    args = parser.parse_args()
    try:
        payload = build_local_business(args) if args.cmd == "local-business" else build_faq(args.qa)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print(render_script_tag(payload, args.raw))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
