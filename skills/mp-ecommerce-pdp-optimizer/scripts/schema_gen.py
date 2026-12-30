#!/usr/bin/env python3
"""Zero-dependency JSON-LD generator for E-Commerce Product, Offer, and FAQPage structured data."""

from __future__ import annotations

import argparse
import json
import sys


AVAILABILITY_MAP = {
    "InStock": "https://schema.org/InStock",
    "OutOfStock": "https://schema.org/OutOfStock",
    "PreOrder": "https://schema.org/PreOrder",
    "BackOrder": "https://schema.org/BackOrder",
}


def build_product(args: argparse.Namespace) -> dict:
    offer: dict = {
        "@type": "Offer",
        "url": args.url,
        "priceCurrency": args.currency.upper(),
        "price": f"{float(args.price):.2f}",
        "availability": AVAILABILITY_MAP[args.availability],
        "itemCondition": "https://schema.org/NewCondition",
    }
    if args.return_days is not None:
        offer["hasMerchantReturnPolicy"] = {
            "@type": "MerchantReturnPolicy",
            "applicableCountry": args.country.upper(),
            "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
            "merchantReturnDays": args.return_days,
        }

    payload: dict = {
        "@context": "https://schema.org",
        "@type": "Product",
        "name": args.name,
        "description": args.description,
        "sku": args.sku,
        "brand": {"@type": "Brand", "name": args.brand},
        "offers": offer,
    }
    if args.image:
        payload["image"] = [img.strip() for img in args.image.split(",") if img.strip()]
    if args.gtin:
        payload["gtin"] = args.gtin
    if args.rating_value is not None and args.review_count is not None:
        payload["aggregateRating"] = {
            "@type": "AggregateRating",
            "ratingValue": str(args.rating_value),
            "reviewCount": str(args.review_count),
        }
    return payload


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


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate Product or FAQPage JSON-LD for e-commerce PDPs.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    prod = sub.add_parser("product", help="Generate Product + Offer JSON-LD")
    prod.add_argument("--name", required=True)
    prod.add_argument("--brand", required=True)
    prod.add_argument("--sku", required=True)
    prod.add_argument("--url", required=True)
    prod.add_argument("--description", required=True)
    prod.add_argument("--price", required=True)
    prod.add_argument("--currency", default="USD")
    prod.add_argument("--availability", default="InStock", choices=sorted(AVAILABILITY_MAP.keys()))
    prod.add_argument("--image", default="", help="Comma-separated product image URLs")
    prod.add_argument("--gtin", default="", help="Optional UPC/EAN/GTIN barcode")
    prod.add_argument("--return-days", type=int, default=None)
    prod.add_argument("--country", default="US")
    prod.add_argument("--rating-value", type=float, default=None, help="Verified on-page average rating only")
    prod.add_argument("--review-count", type=int, default=None, help="Verified on-page review count only")
    prod.add_argument("--raw", action="store_true")

    faq = sub.add_parser("faq", help="Generate FAQPage JSON-LD")
    faq.add_argument("--qa", action="append", required=True, help="Question::Answer pair (repeatable)")
    faq.add_argument("--raw", action="store_true")

    args = parser.parse_args()
    try:
        payload = build_product(args) if args.cmd == "product" else build_faq(args.qa)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    formatted = json.dumps(payload, indent=2, ensure_ascii=False)
    print(formatted if args.raw else f'<script type="application/ld+json">\n{formatted}\n</script>')
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
