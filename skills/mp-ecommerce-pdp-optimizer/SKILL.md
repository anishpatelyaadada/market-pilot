---
name: mp-ecommerce-pdp-optimizer
description: >-
  Rewrites Shopify, WooCommerce, and DTC product detail pages (PDPs) for human
  conversion and AI shopping agents, including above-the-fold copy, benefit
  bullets, objection-crushing FAQs, and valid Product + Offer + FAQ JSON-LD
  using the bundled Python schema generator. Use when launching or optimizing
  online store product pages.
license: MIT
compatibility: >-
  Works with Claude, ChatGPT, Gemini, and any Agent Skills compatible client.
  Optional Python 3 for scripts/schema_gen.py (zero external dependencies).
metadata:
  author: anishpatelyaadada
  version: "2.0.0"
  category: ecommerce
  vertical: ecommerce
---

# E-Commerce Product Page (PDP) Optimizer

Engineer product pages that convert skeptical mobile shoppers AND give AI shopping agents (ChatGPT, Gemini, Perplexity) crystal-clear structured facts to recommend your product.

## Step 1: Gather Product Facts
Ask for (or extract from pasted product copy):
- Product name, SKU, brand, price, currency, availability, and target buyer.
- Core specs (dimensions, materials, ingredients, compatibility, weight, care).
- Top 3 customer outcomes/benefits + shipping speed + return/warranty policy.
- Real reviews or top customer questions (never invent ratings or certifications).

## Step 2: Build the High-Converting PDP Copy Architecture

1. **SEO Meta Pack:** Title (≤ 60 chars) + Meta Description (≤ 155 chars) + Clean handle.
2. **Above-the-Fold Buy Box:**
   - **Product Title:** Clear category + key differentiator (not cryptic internal names).
   - **1-Line Value Hook:** Who it's for + main outcome (≤ 18 words).
   - **3–5 Scannable Benefit Bullets:** Translate every feature → tangible outcome (`[Bold Benefit]: [How the spec delivers it]`).
   - **Micro-Trust Strip:** Shipping dispatch time, return window, warranty (only verified policies).
3. **"Who It's For / Who It's NOT For" Block:** Increases buyer confidence and lowers return rates (also heavily cited by AI shopping assistants!).
4. **Comparison Table ("This Product vs. Standard Alternatives"):** 4–5 concrete spec/material rows.
5. **Specs, Sizing / Fit & Care Accordion:** Exact structured table so shoppers and LLMs never have to guess.
6. **Objection-Crushing FAQ (5–6 Q&As):** Shipping, sizing/compatibility, durability, usage, returns.
7. **Product Image Gallery Shot List (6–8 Images):** Hero on clean background, in-use lifestyle, scale/dimensions callout, material close-up, comparison infographic, unboxing/what's-in-the-box.

## Step 3: Generate Valid `Product` + `Offer` + `FAQPage` JSON-LD

Run the bundled Python generator [scripts/schema_gen.py](./scripts/schema_gen.py):

```bash
python3 ./scripts/schema_gen.py product \
  --name "TrailDry Merino Crew Socks (3-Pack)" \
  --brand "Ridgecraft Goods" \
  --sku "RC-SOCK-3PK" \
  --url "https://example.com/products/traildry-socks" \
  --image "https://example.com/images/traildry.jpg" \
  --description "Cushioned merino wool hiking socks with seamless toes and blister-free arch support." \
  --price "42.00" \
  --currency "USD" \
  --availability InStock \
  --return-days 30
```

## Guardrails
- Never invent aggregate star ratings or review counts inside JSON-LD `aggregateRating`—Google penalizes unverified or missing on-page review markup.
- Never make unverified medical, waterproof, organic, or safety certification claims.
