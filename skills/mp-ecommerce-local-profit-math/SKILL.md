---
name: mp-ecommerce-local-profit-math
description: >-
  Calculates marketing unit economics for any business—e-commerce break-even
  ROAS and discount margin impact, local service lead-to-job ROI, B2B/enterprise
  CAC/LTV payback, and A/B test statistical significance—plus normalized UTM
  URLs using bundled Python calculators. Use when evaluating spend, offers, or tests.
license: MIT
compatibility: >-
  Works with Claude, ChatGPT, Gemini, and any Agent Skills compatible client.
  Requires Python 3 for scripts/growth_math.py and scripts/utm_builder.py
  (zero external dependencies).
metadata:
  author: anishpatelyaadada
  version: "2.1.0"
  category: conversion-ops
  vertical: universal
---

# E-Commerce & Local Business Profit Math + UTM Builder

Never guess whether a 20%-off promo, a Facebook ad campaign, or an A/B test is actually profitable. Run exact unit-economics math and build clean UTM tracking links using the bundled zero-dependency Python tools.

## Tool 1: Marketing Profit & A/B Math ([scripts/growth_math.py](./scripts/growth_math.py))

Always run the Python calculator instead of doing mental arithmetic:

### A. E-Commerce Unit Economics & Discount Impact
Computes contribution margin, **break-even ROAS**, **max allowable CPA**, and how much extra volume a discount requires just to break even on profit:

```bash
python3 ./scripts/growth_math.py ecom-margin \
  --aov 85 \
  --cogs 24 \
  --shipping 8 \
  --payment-fee-pct 2.9 \
  --payment-fee-fixed 0.30 \
  --discount-pct 15
```

### B. Local Service Lead-to-Job ROI
Computes max profitable Cost Per Lead (CPL), projected gross profit, and ROAS for local ads:

```bash
python3 ./scripts/growth_math.py local-roi \
  --avg-job 450 \
  --gross-margin-pct 65 \
  --close-rate-pct 35 \
  --ad-spend 1500 \
  --leads 40
```

### C. A/B Test Two-Proportion Significance Calculator
Computes conversion lift, z-score, two-tailed p-value, and whether a landing page, ad, or email split test reached 95% confidence:

```bash
python3 ./scripts/growth_math.py ab-test \
  --visitors-a 1200 --conversions-a 42 \
  --visitors-b 1200 --conversions-b 61
```

### D. B2B / Agency / Enterprise Pipeline & CAC/LTV Calculator
Computes qualified opportunities, CAC, gross-profit LTV, LTV:CAC ratio, CAC payback months, and first-year ROAS:

```bash
python3 ./scripts/growth_math.py b2b-funnel \
  --spend 5000 --leads 80 --mql-rate-pct 30 --close-rate-pct 20 --acv 12000
```

---

## Tool 2: Validated UTM Campaign Link Builder ([scripts/utm_builder.py](./scripts/utm_builder.py))

Generates clean, lowercase, hyphenated UTM URLs so GA4 and Shopify Analytics never fragment traffic (`Facebook` vs `facebook` vs `fb`):

```bash
python3 ./scripts/utm_builder.py \
  --url "https://example.com/collections/summer" \
  --source meta \
  --medium paid_social \
  --campaign spring-bundle-2026 \
  --content ugc-hook-2
```

## Output Standards
- Present the exact numbers returned by the scripts inside a concise executive summary table.
- Translate every metric into a **plain-English business decision** (e.g., *"At a 15% discount your break-even ROAS jumps from 1.70x to 2.24x—consider a free gift add-on instead"*).

## Guardrails
- Always execute the bundled Python calculators instead of doing mental arithmetic.
- Never invent baseline conversion rates, margins, or ad costs—clearly label any assumed inputs as `[Assumption]`.
