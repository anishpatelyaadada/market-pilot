---
name: mp-hyperlocal-paid-ads
description: >-
  Creates geo-targeted paid ad copy and creative briefs for Meta (Facebook and
  Instagram), Google Search Responsive Ads (RSA), Google Local Services, and
  Nextdoor, enforcing strict character limits with the bundled Python copy
  linter. Use when launching or refreshing local paid acquisition ads.
license: MIT
compatibility: >-
  Works with Claude, ChatGPT, Gemini, and any Agent Skills compatible client.
  Optional Python 3 for scripts/copy_linter.py (zero external dependencies).
metadata:
  author: anishpatelyaadada
  version: "2.1.0"
  category: local-business
  vertical: local
---

# Hyperlocal Paid Ads Studio

Write high-intent, geo-relevant paid ads for local businesses while enforcing hard platform character limits and avoiding ad-account disapprovals.

## Step 1: Collect Local Ad Inputs
- Target city / radius (e.g., "within 10 miles of Plano, TX").
- Core offer, starting price or free-estimate hook, and conversion goal (Calls, Lead Form, Messages, Store Visits, Bookings).
- Top 3 customer pains + 1 verified local trust signal (years serving the city, licensed/insured, same-day slots, rating if verified).

## Step 2: Generate Channel-Specific Ad Packs

### A. Meta (Facebook & Instagram) Geo-Targeted Ads
Produce **3 distinct creative angles** (1. Local Pain/Urgency, 2. Before/After or Outcome, 3. Neighbor Proof/Offer):
- **Primary Text:** Hook + city callout in the first **125 chars** before "...See more".
- **Headline:** **≤ 40 chars** (clear offer + city/action).
- **Description:** **≤ 30 chars** (trust cue or guarantee).
- **Creative Direction:** Exact photo or 15s vertical video shot description (real storefront, technician/team, product in use—avoid cheesy stock photos).

### B. Google Search Responsive Search Ads (RSA)
- **10 Headlines (STRICTLY ≤ 30 chars each):**
  - 3 Keyword + City intent headlines
  - 3 Core Benefit / Speed headlines
  - 2 Local Trust / Guarantee headlines
  - 2 Direct CTA headlines
- **4 Descriptions (STRICTLY ≤ 90 chars each):** Value prop + differentiator + CTA.
- **Negative Keyword Starter List:** 10–15 budget-saving negatives (`DIY`, `free`, `jobs`, `salary`, `training`, `cheap parts`, `youtube`, etc.).

### C. Nextdoor Local Deals / Sponsored Posts
- Neighborly headline + helpful local body (≤ 400 chars) + redemption CTA.

## Step 3: Verify Character Limits & Clichés with Python

Always validate ad headlines and descriptions using [scripts/copy_linter.py](./scripts/copy_linter.py):

```bash
python3 ./scripts/copy_linter.py --platform google_rsa_headline --text "Same-Day Austin Plumber"
python3 ./scripts/copy_linter.py --platform google_rsa_description --text "Licensed Austin plumbers on call today. Upfront pricing and 2-year warranty. Book now."
python3 ./scripts/copy_linter.py --platform meta_primary --text "Austin homeowners: AC blowing warm air? Get a same-day diagnostic with upfront pricing."
```

## Compliance Guardrails
- Follow Meta Special Ad Categories rules (Housing, Employment, Credit restrict ZIP/age/gender targeting).
- Never use Meta's prohibited "personal attributes" phrasing (e.g., avoid *"Are you overweight?"* or *"Struggling with bad credit?"*—focus on the service/outcome instead).
