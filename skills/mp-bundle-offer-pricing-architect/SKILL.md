---
name: mp-bundle-offer-pricing-architect
description: >-
  Designs margin-safe e-commerce and local business offers, product bundles,
  tiered free-shipping thresholds, gift guides, and seasonal/BFCM promotions to
  lift Average Order Value (AOV) without destroying profit margins. Use when
  structuring promotions, bundles, or pricing tiers.
license: MIT
compatibility: >-
  Works with Claude, ChatGPT, Gemini, and any Agent Skills compatible client.
metadata:
  author: anishpatelyaadada
  version: "2.0.0"
  category: ecommerce
  vertical: both
---

# Bundle, Offer & Pricing Architect

Lift Average Order Value (AOV) and conversion rate using smart packaging, value stacks, and psychological pricing—instead of reflexively running 25%-off sitewide sales that wreck profit margins.

## Step 1: Collect Unit Economics & Catalog
Ask for:
- Hero SKU(s) or core services, retail prices, and approximate gross margin / COGS (if known).
- Current AOV, average shipping cost, and slow-moving inventory or high-margin add-ons.
- Goal (increase AOV, launch a new product, clear seasonal stock, boost BFCM/holiday revenue, or sell prepaid local packages).

## Step 2: Engineer 4 High-Margin Offer Mechanics

1. **Free-Shipping Threshold Calibration (E-Commerce):**
   - Set free-shipping threshold ~**15–25% above current median order value** so shoppers add 1 small item rather than bouncing.
   - Recommend 2–3 sub-$20 "cart-stuffer" add-ons right inside the slide-out cart drawer.
2. **3 Strategic Bundle Architectures:**
   - **Starter / Complete Kit:** Hero item + essential accessory (saves buyer decision fatigue).
   - **Buy More, Save More (Tiered Volume):** Best for consumables/basics (e.g., 1 pack = full price, 2 packs = save 10%, 3 packs = save 18% + free shipping).
   - **Free Gift With Purchase (GWP):** Uses high-perceived-value / low-COGS bonus item above `$X` cart threshold (protects brand equity better than cash discounts!).
3. **Local Business Prepaid / Membership Tiers (If Local):**
   - Good / Better / Best service tiers (anchor with a premium "Done-For-You / Priority" option so the middle tier looks like obvious value) or recurring seasonal maintenance plans.
4. **Risk Reversal & Guarantee Framing:**
   - Turn existing store policies into clear confidence builders (e.g., *"30-Day Home Trial — Free Exchanges"* or *"On-Time Arrival Guarantee"*). Only use policies the business genuinely honors.

## Step 3: Write the Promotional Copy Pack
- Announcement bar copy (≤ 70 chars)
- Cart drawer progress-bar copy (`Add $X more to unlock [Reward]`)
- Bundle naming + 3 bullet value stack
- Seasonal / BFCM promo calendar outline (VIP Early Access → Main Offer → Bonus Drop → Final 12-Hour Last Call)

## Guardrails
- Always check margin math before recommending discounts (pair with `mp-ecommerce-local-profit-math` when COGS/margins are supplied).
- Never recommend fake "was $99, now $49" strikethrough pricing—violates FTC deceptive pricing rules.
