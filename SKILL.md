---
name: market-pilot
description: >-
  End-to-end business marketing skill suite for local businesses and e-commerce
  stores covering brand voice, Google Business Profile, local SEO schema, GEO/AI
  shopping visibility, product pages, cart recovery, Reels/TikTok scripts,
  WhatsApp/SMS commerce, compliance, and profit math. Use when planning or
  executing local or e-commerce marketing campaigns.
license: MIT
compatibility: >-
  Works with Claude, ChatGPT, Gemini, Codex, Cursor, and Antigravity. Includes
  24 modular skills under skills/ and optional zero-dependency Python 3 tools.
metadata:
  author: anishpatelyaadada
  version: "2.0.0"
  category: marketing
---

# MarketPilot — Local Business & E-Commerce Marketing Suite

MarketPilot is a 24-skill modular marketing system built specifically for **local businesses** (brick-and-mortar shops, restaurants, clinics, salons, home services) and **e-commerce stores** (Shopify, WooCommerce, Amazon, DTC brands).

## Core Operating Rules

1. **Ground in brand context first.** Never write generic marketing fluff. Start with [mp-brand-voice-dna](./skills/mp-brand-voice-dna/SKILL.md) or ask up to 5 concise intake questions before drafting.
2. **Route to the specialist skill.** Pick the exact specialist skill below rather than using generic advice.
3. **Run the bundled Python scripts when precision matters.** Use the zero-dependency Python utilities for character limits, JSON-LD schemas, `llms.txt`, email spam audits, CSV calendars, UTMs, and ROAS/A-B math.
4. **Never fabricate proof or violate compliance.** Use `[Insert verified ...]` placeholders whenever metrics, reviews, or offers are missing.

---

## Specialist Skill Router (24 `mp-` Prefixed Skills)

> **Tip:** Every MarketPilot skill uses the `mp-` prefix—type `/mp-` or `mp-` in Claude, ChatGPT/Codex, Gemini, Cursor, or Antigravity to surface all 24 skills together.

### Foundation & Brand Intelligence
- [mp-brand-voice-dna](./skills/mp-brand-voice-dna/SKILL.md) — Brand voice guide, ICP avatar, proof bank, anti-cliché rules
- [mp-customer-review-voc-miner](./skills/mp-customer-review-voc-miner/SKILL.md) — Extract copy hooks & objections from raw reviews
- [mp-competitor-store-audit](./skills/mp-competitor-store-audit/SKILL.md) — Local & e-commerce competitor teardown & counter-plays

### Local Business & Map-Pack Growth
- [mp-google-business-profile](./skills/mp-google-business-profile/SKILL.md) — GBP categories, 750-char description, services, posts, Q&As
- [mp-review-reputation-manager](./skills/mp-review-reputation-manager/SKILL.md) — 1–5 star replies, de-escalation & compliant review asks
- [mp-local-seo-pages-schema](./skills/mp-local-seo-pages-schema/SKILL.md) — Service-area pages + `LocalBusiness`/`FAQPage` JSON-LD (`Python`)
- [mp-local-promo-event-campaigns](./skills/mp-local-promo-event-campaigns/SKILL.md) — Margin-safe promos, flyers, Nextdoor & partner pitches
- [mp-appointment-booking-followups](./skills/mp-appointment-booking-followups/SKILL.md) — Missed-call text-back, quote follow-ups & no-show reminders
- [mp-hyperlocal-paid-ads](./skills/mp-hyperlocal-paid-ads/SKILL.md) — Geo-targeted Meta/Google RSA/Nextdoor ads + copy linter (`Python`)

### E-Commerce & AI Shopping Visibility (GEO)
- [mp-ecommerce-pdp-optimizer](./skills/mp-ecommerce-pdp-optimizer/SKILL.md) — High-converting PDPs + `Product`/`Offer`/`FAQ` JSON-LD (`Python`)
- [mp-amazon-marketplace-listing](./skills/mp-amazon-marketplace-listing/SKILL.md) — Amazon/Etsy/Walmart titles, bullets & 249-byte backend terms (`Python`)
- [mp-geo-ai-shopping-visibility](./skills/mp-geo-ai-shopping-visibility/SKILL.md) — ChatGPT/Gemini/Perplexity citation optimization + `llms.txt` (`Python`)
- [mp-cart-checkout-recovery](./skills/mp-cart-checkout-recovery/SKILL.md) — Margin-smart abandoned checkout & browse flows
- [mp-post-purchase-retention-flows](./skills/mp-post-purchase-retention-flows/SKILL.md) — Anti-remorse, reviews, replenishment & win-back flows
- [mp-bundle-offer-pricing-architect](./skills/mp-bundle-offer-pricing-architect/SKILL.md) — AOV bundles, shipping thresholds, GWPs & BFCM promos

### Short-Form Video, Social, UGC & Messaging
- [mp-short-form-reels-tiktok](./skills/mp-short-form-reels-tiktok/SKILL.md) — 20–45s Reels, TikTok & Shorts storyboards + 3 hook tests
- [mp-ugc-creator-briefs](./skills/mp-ugc-creator-briefs/SKILL.md) — Creator outreach, shot lists, 3-hook briefs & usage rights
- [mp-content-repurposing-engine](./skills/mp-content-repurposing-engine/SKILL.md) — 1 pillar asset → 8 channel-native deliverables
- [mp-whatsapp-sms-commerce](./skills/mp-whatsapp-sms-commerce/SKILL.md) — Compliant WhatsApp Business & SMS drops and DM scripts
- [mp-social-calendar-campaign-kit](./skills/mp-social-calendar-campaign-kit/SKILL.md) — 30-day calendar CSV/Markdown exporter & launch kit (`Python`)

### Conversion, Compliance & Profit Math
- [mp-storefront-landing-cro](./skills/mp-storefront-landing-cro/SKILL.md) — 7-point mobile CRO audit & rewritten hero
- [mp-email-deliverability-copy-qa](./skills/mp-email-deliverability-copy-qa/SKILL.md) — Email copywriter + spam/length auditor (`Python`)
- [mp-ad-policy-ftc-compliance](./skills/mp-ad-policy-ftc-compliance/SKILL.md) — Meta/Google/TikTok ad policy, FTC, TCPA & AI disclosure audit
- [mp-ecommerce-local-profit-math](./skills/mp-ecommerce-local-profit-math/SKILL.md) — Break-even ROAS, local lead ROI, A/B math & UTM builder (`Python`)

---

## Shared Master Templates & References
- [Brand Profile Template](./references/brand-profile-template.md)
- [Channel Playbooks](./references/channel-playbooks.md)
- [Copywriting Frameworks](./references/copywriting-frameworks.md)
- [Pre-Publish QA Checklist](./references/qa-checklist.md)
- [Campaign Brief](./assets/templates/campaign-brief.md) · [Content Calendar](./assets/templates/content-calendar.md) · [Email Sequences](./assets/templates/email-sequence.md) · [Launch Playbook](./assets/templates/launch-playbook.md)
