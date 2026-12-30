---
name: mp-post-purchase-retention-flows
description: >-
  Creates e-commerce post-purchase email and SMS journeys that reduce buyer's
  remorse, drive second orders, collect reviews, trigger replenishment, and
  win back lapsed buyers. Use when increasing e-commerce LTV and repeat order
  rates.
license: MIT
compatibility: >-
  Works with Claude, ChatGPT, Gemini, and any Agent Skills compatible client.
metadata:
  author: anishpatelyaadada
  version: "2.1.0"
  category: ecommerce
  vertical: ecommerce
---

# Post-Purchase & Retention Flows

Turn one-time buyers into repeat customers and brand advocates. The highest email open rates in e-commerce happen right after checkout—use that window strategically.

## Step 1: Gather Product Lifecycle Facts
- Average transit/delivery window (e.g., 3–5 days).
- Product type: **Consumable** (needs replenishment timing, e.g., 30/45/60 days) vs. **Durable** (needs complementary cross-sells & care tips).
- Complementary accessories/upsells, loyalty/referral program (if any), and review link.

## Step 2: Build the Full Post-Purchase Journey

### Sequence 1: New Customer Welcome & Anti-Remorse (Days 0–14)
1. **Email 1 (Immediate — Order Confirmed + Founder Thank-You):** Reinforce they made a smart choice, set clear shipping expectations, and split copy for **1st-time buyer** vs. **repeat VIP**.
2. **Email 2 (Pre-Delivery / Day 2–3 — Prep & How-To-Use):** Excitement builder: care instructions, setup guide, or pro tip so they love it on Day 1 (cuts support tickets and returns).
3. **Email 3 (Delivery + 3 Days — Check-In):** Plain-text check-in making sure everything arrived right—catches unhappy customers privately *before* a 1-star public review.
4. **Email 4 (Delivery + 10–14 Days — Review & UGC Ask):** Warm review request (photo/video encouraged, zero gating or rating bribery).

### Sequence 2: Second-Order Cross-Sell & Replenishment
- **Cross-Sell (Delivery + 14–21 Days):** Recommend the single most logical companion product based on what they bought (not a noisy 12-item catalog dump).
- **Replenishment Reminder (Consumables — 7 Days Before Expected Run-Out):** "Running low on `{{ product_name }}`?" with 1-click reorder + optional Subscribe & Save pitch.

### Sequence 3: Win-Back / Lapsed Customer Flow (60–120 Days Post-Order)
1. **Email 1 (What's New):** Highlight top new arrivals or bestsellers—no discount yet.
2. **Email 2 (Strongest Offer / VIP Perk):** Time-bound comeback offer (`[Insert real offer]`).
3. **Email 3 (Feedback / Sunset):** Polite 3-line note asking what they'd like to see or letting them pause emails to protect list deliverability.

## Guardrails
- Always separate **first-time buyers** from **repeat buyers** so loyal customers never receive "Welcome to our store!" copy.
- Always suppress active buyers from win-back flows and include easy unsubscribe links.
