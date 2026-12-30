---
name: mp-cart-checkout-recovery
description: >-
  Builds high-converting abandoned cart, abandoned checkout, and browse
  abandonment email and SMS flows for e-commerce stores without training buyers
  to wait for discounts. Use when recovering lost online checkout revenue.
license: MIT
compatibility: >-
  Works with Claude, ChatGPT, Gemini, and any Agent Skills compatible client.
metadata:
  author: anishpatelyaadada
  version: "2.1.0"
  category: ecommerce
  vertical: ecommerce
---

# Cart & Checkout Recovery Builder

Recover 10–25% of abandoned checkouts by diagnosing *why* shoppers left (unexpected shipping, sizing doubt, distraction, trust) instead of immediately slashing margins with a discount on Email 1.

## Step 1: Collect Store Context
- Store name, hero category, average order value (AOV), shipping threshold, and return/warranty policy.
- Whether the brand allows a **final-step incentive** (e.g., free shipping or 10% off for first-time buyers only—never train repeat buyers to abandon carts for coupons!).
- Top 3 buying hesitations (fit/sizing, compatibility, shipping ETA, durability).

## Step 2: Build the 4-Touch Abandoned Checkout Flow (Email + SMS)

For every email provide **3 Subject Line Options (≤ 50 chars)**, **Preview Text (40–90 chars)**, **Body**, **CTA**, and **Dynamic Merge Tag Notes** (`{{ first_name }}`, `{{ cart_items }}`, `{{ checkout_url }}`).

1. **Touch 1 — T+45 to 60 Minutes (Helpful Reminder, NO Discount):**
   - Assume distraction. Show saved cart item(s), shipping/return reassurance, and 1-click "Return to Checkout" CTA.
   - Optional companion **SMS 1 (T+1–2 hrs, ≤ 160 chars)** for SMS-opted-in shoppers.
2. **Touch 2 — T+18 to 24 Hours (Objection & Social Proof):**
   - Address the #1 hesitation (sizing, fit, ingredients, or warranty) + 1–2 verified customer quotes (`[Insert verified review]`).
   - Offer a quick reply option (*"Reply with any sizing/compatibility question—real humans answer"*).
3. **Touch 3 — T+48 Hours (Risk Reversal or Conditional Incentive):**
   - Split logic recommendation:
     - **First-time buyer / high-margin cart:** Optional small incentive (free shipping or modest dollar/percent off with real 48-hour expiration).
     - **Repeat buyer / no-discount brand:** Strongest guarantee, comparison vs. cheap alternatives, or bundle upgrade.
4. **Touch 4 — T+72 to 96 Hours (Plain-Text Founder / Support Check-In):**
   - Short 4-line plain-text email asking if something broke at checkout or if they have a question before the cart expires.

## Step 3: Optional Browse Abandonment Mini-Flow (2 Emails)
- **Email 1 (T+2 hrs):** "Still deciding on `{{ product_name }}`?" + key benefit + FAQ link (avoid creepy "We saw you looking at..." phrasing).
- **Email 2 (T+24 hrs):** Category guide / how to choose the right variant + customer proof.

## Compliance Guardrails
- Never send cart SMS to shoppers who did not explicitly opt into SMS marketing; respect quiet hours (typically 8 AM–8 PM recipient local time) and include `Reply STOP to opt out`.
- Suppress buyers immediately once an order is placed (`Placed Order = 0 since starting flow`).
