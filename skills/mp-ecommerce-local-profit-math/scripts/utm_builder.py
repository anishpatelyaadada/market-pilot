#!/usr/bin/env python3
"""Zero-dependency UTM campaign URL builder with strict lowercase/hyphen hygiene for clean GA4 attribution."""

from __future__ import annotations

import argparse
import re
import sys
from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse


def clean_param(value: str) -> str:
    slug = value.strip().lower()
    slug = re.sub(r"[^a-z0-9_-]+", "-", slug)
    slug = re.sub(r"-{2,}", "-", slug).strip("-")
    return slug


def build_utm_url(
    base_url: str,
    source: str,
    medium: str,
    campaign: str,
    content: str = "",
    term: str = "",
) -> str:
    parsed = urlparse(base_url.strip())
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise ValueError(f"Invalid URL (must start with http:// or https://): {base_url!r}")

    existing = dict(parse_qsl(parsed.query, keep_blank_values=True))
    existing["utm_source"] = clean_param(source)
    existing["utm_medium"] = clean_param(medium)
    existing["utm_campaign"] = clean_param(campaign)
    if content:
        existing["utm_content"] = clean_param(content)
    if term:
        existing["utm_term"] = clean_param(term)

    new_query = urlencode(existing)
    return urlunparse((parsed.scheme, parsed.netloc, parsed.path, parsed.params, new_query, parsed.fragment))


def main() -> int:
    parser = argparse.ArgumentParser(description="Build a clean, normalized UTM tracking URL.")
    parser.add_argument("--url", required=True, help="Destination URL (https://...)")
    parser.add_argument("--source", required=True, help="Traffic source (e.g., meta, google, gbp, klaviyo, sms)")
    parser.add_argument("--medium", required=True, help="Marketing medium (e.g., paid_social, cpc, organic_local, email, qr)")
    parser.add_argument("--campaign", required=True, help="Campaign slug (e.g., spring-bundle-2026)")
    parser.add_argument("--content", default="", help="Optional creative/link variant (e.g., ugc-hook-2)")
    parser.add_argument("--term", default="", help="Optional search term or audience segment")
    args = parser.parse_args()

    try:
        print(build_utm_url(args.url, args.source, args.medium, args.campaign, args.content, args.term))
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
