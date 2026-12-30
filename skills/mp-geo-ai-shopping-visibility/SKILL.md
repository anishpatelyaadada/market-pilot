---
name: mp-geo-ai-shopping-visibility
description: >-
  Optimizes any business website—local shops, e-commerce stores, B2B firms, or
  enterprises—for Generative Engine Optimization (GEO / AEO) so ChatGPT,
  Gemini, Perplexity, and AI Overviews accurately cite and recommend them,
  including a bundled Python llms.txt generator. Use when improving AI search visibility.
license: MIT
compatibility: >-
  Works with Claude, ChatGPT, Gemini, and any Agent Skills compatible client.
  Optional Python 3 for scripts/llms_txt_gen.py (zero external dependencies).
metadata:
  author: anishpatelyaadada
  version: "2.1.0"
  category: ecommerce
  vertical: universal
---

# GEO & AI Shopping Visibility Optimizer

Traditional SEO ranks blue links; **Generative Engine Optimization (GEO / AEO)** ensures AI assistants recommend your local business or e-commerce products when buyers ask *"What's the best [product/service] for [use case] in [city / under $X]?"*

## Step 1: Audit Entity & Answer Readiness
Evaluate the business or store across the **5 AI Citation Signals**:
1. **Entity Clarity:** Does the site state *who you are, what you sell, where you serve/ship, and price ranges* in plain, structured sentences?
2. **Comparison & Fit Specificity:** Does the page explicitly answer *"Best for [use case]"*, *"Not ideal if [constraint]"*, and *"Compared to [category alternative]"*?
3. **Structured Machine Readability:** Clean `LocalBusiness` / `Product` / `Offer` / `FAQPage` JSON-LD + `llms.txt` index + crisp HTML tables (specs, sizing, service pricing).
4. **Extractable Direct Answers:** 40–60 word self-contained answer blocks directly under question H2/H3 headings.
5. **Off-Site Consensus Signals:** Consistent NAP, verified reviews on Google/Trustpilot/Reddit/niche directories, and transparent shipping/return/warranty pages.

## Step 2: Deliver the GEO Optimization Pack

1. **10 Buyer AI Prompts to Target:** Realistic conversational prompts buyers type into ChatGPT/Gemini/Perplexity (e.g., *"best emergency plumber in Austin with upfront pricing"*, *"best waterproof trail socks under $50 with lifetime warranty"*).
2. **Citation-Ready Content Blocks:** Write 4–6 direct-answer FAQ & comparison blocks formatted for clean LLM extraction (specific facts, zero fluff, clear tables).
3. **Storefront / Local `llms.txt` File:** Generate a clean `/llms.txt` file using the bundled Python script [scripts/llms_txt_gen.py](./scripts/llms_txt_gen.py):

```bash
python3 ./scripts/llms_txt_gen.py \
  --name "Ridgecraft Goods" \
  --summary "Direct-to-consumer merino outdoor apparel with 30-day free returns and US shipping." \
  --url "https://example.com" \
  --link "Best Sellers::https://example.com/collections/best-sellers::Core merino socks and base layers" \
  --link "Sizing Guide::https://example.com/pages/sizing::Exact foot-length and fit charts" \
  --link "Shipping & Returns::https://example.com/pages/returns::Free 30-day US exchanges and returns" \
  --fact "Ships from Denver, CO within 1 business day" \
  --fact "30-day no-questions-asked return policy"
```

4. **Off-Site AI Authority Checklist:** Prioritized list of directories, review platforms, and community touchpoints where AI search engines cross-verify brand credibility.

## Guardrails
- Never stuff hidden text or prompt-injection tricks onto web pages—search engines and AI crawlers penalize deceptive markup.
- Publish only verifiable pricing, specs, hours, and policies inside `llms.txt` and answer blocks.
