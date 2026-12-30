---
name: mp-amazon-marketplace-listing
description: >-
  Writes and audits Amazon, Etsy, and Walmart marketplace product listings:
  keyword-indexed titles, 5 benefit-led bullet points, A+ Content module
  outlines, and deduplicated 249-byte backend search terms using the bundled
  Python linter. Use when launching or improving marketplace SKU conversion.
license: MIT
compatibility: >-
  Works with Claude, ChatGPT, Gemini, and any Agent Skills compatible client.
  Optional Python 3 for scripts/copy_linter.py (zero external dependencies).
metadata:
  author: anishpatelyaadada
  version: "2.1.0"
  category: ecommerce
  vertical: ecommerce
---

# Amazon & Marketplace Listing Optimizer

Maximize organic search indexing and click-to-cart conversion on Amazon, Etsy, and Walmart while staying strictly compliant with marketplace rules.

## Step 1: Collect SKU & Keyword Inputs
- Product specs (size, pack count, material, color, compatibility, target use case).
- Top 10–25 buyer search keywords (or generate a categorized seed keyword list if none provided).
- Target marketplace (`Amazon`, `Etsy`, or `Walmart`).

## Step 2: Build the Complete Marketplace Listing

1. **Keyword-Indexed Title (Amazon ≤ 200 chars, mobile front-loaded in first 80 chars):**
   - Formula: `[Brand] [Primary Keyword + Core Function] – [Key Spec/Material/Compatibility] – [Size/Pack Count] for [Use Case]`
   - Zero promotional words (`Best Seller`, `Free Shipping`, `#1`, `Sale`) and zero decorative symbols (`★`, `!!!`).
2. **5 High-Converting Bullet Points (≤ 250–300 chars each, strict max 500 chars):**
   - Open each bullet with a **2–4 word ALL-CAPS benefit lead-in** (e.g., `ALL-DAY LEAK PROTECTION:`), followed by the exact spec + real-world outcome.
   - Structure: Bullet 1 = #1 Hero Outcome, Bullet 2 = Material/Build Differentiator, Bullet 3 = Ease of Use/Compatibility, Bullet 4 = What's Included/Sizing, Bullet 5 = Care/Warranty/Giftability.
3. **Backend Search Terms (STRICTLY ≤ 249 UTF-8 Bytes for Amazon):**
   - Space-separated lowercase terms only—no commas, no brand names, no competitor ASINs/trademarks, no words already repeated in the Title.
   - Include synonyms, regional spellings, use-case phrases, and Spanish/alternate buyer terms if relevant.
4. **A+ Content / Enhanced Brand Content Wireframe (5 Modules):**
   - Module 1: Brand story banner; Module 2: Problem-solution 3-column feature callouts; Module 3: Close-up quality/material proof; Module 4: How-to-use visual steps; Module 5: Cross-sell SKU comparison chart.

## Step 3: Enforce Strict Character & Byte Limits with Python

Run [scripts/copy_linter.py](./scripts/copy_linter.py) on the title, each bullet, and the backend search string:

```bash
python3 ./scripts/copy_linter.py --platform amazon_title --text "Ridgecraft Merino Wool Hiking Socks (3-Pack) - Cushioned Crew Socks for Men and Women, Blister-Free Arch Support, Medium"
python3 ./scripts/copy_linter.py --platform amazon_backend_bytes --text "trekking camping trail footwear breathable warm thermal gift men women moisture wicking outdoor boot liner"
```

## Compliance Guardrails
- Never include competitor trademarks, medical cure claims, "FDA approved" (unless verified), or promotional discount text inside Amazon titles/bullets/backend terms.
