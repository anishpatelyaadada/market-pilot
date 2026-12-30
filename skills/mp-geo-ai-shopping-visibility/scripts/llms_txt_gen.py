#!/usr/bin/env python3
"""Zero-dependency llms.txt generator for local businesses and e-commerce storefronts."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def build_llms_txt(
    name: str,
    summary: str,
    url: str,
    links: list[str],
    facts: list[str],
    contact: str,
) -> str:
    lines = [
        f"# {name}",
        "",
        f"> {summary}",
        "",
        f"Website: {url}",
    ]
    if contact:
        lines.append(f"Contact: {contact}")

    if facts:
        lines.extend(["", "## Key Verified Facts", ""])
        for fact in facts:
            lines.append(f"- {fact.strip()}")

    if links:
        lines.extend(["", "## Canonical Pages", ""])
        for item in links:
            parts = [p.strip() for p in item.split("::")]
            if len(parts) < 2:
                raise ValueError(f"Link must use 'Title::URL::Optional Description': {item!r}")
            title, href = parts[0], parts[1]
            desc = f": {parts[2]}" if len(parts) >= 3 and parts[2] else ""
            lines.append(f"- [{title}]({href}){desc}")

    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate a clean llms.txt file for AI search discovery.")
    parser.add_argument("--name", required=True, help="Business or store name")
    parser.add_argument("--summary", required=True, help="1-sentence factual summary of what you sell and where")
    parser.add_argument("--url", required=True, help="Canonical homepage URL")
    parser.add_argument("--contact", default="", help="Support email, phone, or physical city/address")
    parser.add_argument(
        "--link",
        action="append",
        default=[],
        help="Canonical page in 'Title::URL::Description' format (repeatable)",
    )
    parser.add_argument("--fact", action="append", default=[], help="Key verified business fact (repeatable)")
    parser.add_argument("--out", type=Path, default=None, help="Optional file path to write llms.txt")
    args = parser.parse_args()

    try:
        output = build_llms_txt(args.name, args.summary, args.url, args.link, args.fact, args.contact)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if args.out:
        args.out.write_text(output, encoding="utf-8")
        print(f"Wrote {args.out}")
    else:
        print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
