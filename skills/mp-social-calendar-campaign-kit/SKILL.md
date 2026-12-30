---
name: mp-social-calendar-campaign-kit
description: >-
  Creates 30-day multi-channel content calendars, 1-page campaign briefs, and
  3-phase launch playbooks for any business (local, e-commerce, B2B, or
  enterprise), including a bundled Python CSV and Markdown calendar exporter.
  Use when planning monthly content or seasonal campaigns.
license: MIT
compatibility: >-
  Works with Claude, ChatGPT, Gemini, and any Agent Skills compatible client.
  Optional Python 3 for scripts/calendar_export.py (zero external dependencies).
metadata:
  author: anishpatelyaadada
  version: "2.1.0"
  category: social-video
  vertical: universal
---

# Social Calendar & Campaign Launch Kit

Turn scattered marketing ideas into an organized 30-day publishing schedule and launch plan that balances value, proof, and direct offers.

## Step 1: Collect Campaign Inputs
- Business type (`local` or `ecommerce`), hero offer/seasonal theme, start date, and weekly publishing capacity (realistic: 3–5 posts/week + 1 email/week).
- Active channels (e.g., Instagram Reels, TikTok, YouTube Shorts, Google Business Profile, Email, SMS).

## Step 2: Balance the 40 / 25 / 20 / 15 Content Pillar Mix
- **Educate / How-To (40%):** Tips, demos, buying guides, mistakes to avoid.
- **Proof / Results (25%):** Reviews, before/after transformations, unboxings, FAQs.
- **Story / Local / Behind-the-Scenes (20%):** Team spotlight, packing orders, community tie-ins.
- **Direct Offer / Promo (15%):** Bundles, seasonal specials, bookings, flash drops.

## Step 3: Deliver the Campaign Brief, Launch Playbook & Calendar

1. **1-Page Campaign Brief:** Objective + primary KPI, target segment, core offer, 3 messaging angles, and asset checklist.
2. **3-Phase Launch Cadence (when launching an offer/product):**
   - **Pre-Launch (T-7 to T-1):** Teasers, behind-the-scenes, VIP SMS/email waitlist.
   - **Launch Window (Day 0 to Day 4):** Announcement, demo/proof, FAQ/objection buster, clear last call.
   - **Post-Launch (T+1 to T+7):** Thank-you, customer highlights, evergreen repurposing.
3. **Exportable 30-Day Schedule:** Use the bundled Python generator [scripts/calendar_export.py](./scripts/calendar_export.py) to create a clean CSV (ready for Notion, Google Sheets, Buffer, or Airtable) or Markdown table:

```bash
python3 ./scripts/calendar_export.py \
  --vertical ecommerce \
  --start-date 2026-05-01 \
  --days 30 \
  --theme "Summer Trail Launch" \
  --format markdown
```

Pass `--format csv --out calendar.csv` to export a spreadsheet file directly.

## Guardrails
- Never schedule unrealistic posting volumes for a solo/mom-and-pop team—match cadence strictly to the user's real weekly bandwidth.
- Never invent holiday deadlines, fake discounts, or unverified customer proof inside calendar hooks.
