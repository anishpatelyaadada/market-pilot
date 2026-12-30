---
name: market-pilot
description: >-
  End-to-end universal business marketing skill suite for any business—from
  mom-and-pop shops and solo founders to e-commerce stores, B2B startups,
  agencies, and enterprise firms. Use when planning campaigns, defining brand
  voice, SEO/GEO, social/video, ads, emails, outbound, proposals, compliance,
  or ROI analytics.
license: MIT
compatibility: >-
  Works with Claude, ChatGPT, Gemini, Codex, Cursor, and Antigravity. Includes
  30 mp-* modular skills under skills/ and zero-dependency Python 3 / Node MCP tools.
metadata:
  author: anishpatelyaadada
  version: "2.1.0"
  category: marketing
---

# MarketPilot — Universal Business Marketing Suite (30 Skills)

MarketPilot adapts to **any business scale**—from a neighborhood mom-and-pop shop or solo service provider to an online store, B2B startup, agency, or enterprise firm.

## Core Operating Rules

1. **Adapt to Business Scale first.** Always calibrate budget, channel mix, tone, and approval depth to whether the user is **Mom-and-Pop / Solo**, **E-Commerce / DTC**, **B2B / Startup / Agency**, or **Mid-Market / Enterprise** (start with [mp-brand-voice-dna](./skills/mp-brand-voice-dna/SKILL.md)).
2. **Route to the specialist `mp-*` skill.** Type `/mp-` or `mp-` to browse all 30 skills together without colliding with other installed packs.
3. **Run the bundled Python / MCP tools for precision.** Use the zero-dependency tools for JSON-LD schemas, `llms.txt`, character limits, email spam audits, CSV calendars, UTMs, and ROAS / local ROI / B2B CAC-LTV / A-B math.
4. **Never fabricate proof or violate compliance.** Use `[Insert verified ...]` placeholders whenever metrics, reviews, or offers are missing.

---

## Specialist Skill Router (30 `mp-` Prefixed Skills)

### 1. Foundation & Brand Intelligence (3)
- [mp-brand-voice-dna](./skills/mp-brand-voice-dna/SKILL.md) — Brand voice guide + Business Scale Adapter (mom-and-pop to enterprise)
- [mp-customer-review-voc-miner](./skills/mp-customer-review-voc-miner/SKILL.md) — Mine reviews, tickets & calls into verbatim copy hooks & objections
- [mp-competitor-store-audit](./skills/mp-competitor-store-audit/SKILL.md) — Competitor teardown & 30-day counter-strategy

### 2. Local Business & Brick-and-Mortar Growth (6)
- [mp-google-business-profile](./skills/mp-google-business-profile/SKILL.md) — GBP categories, 750-char description, services, weekly posts & Q&As
- [mp-review-reputation-manager](./skills/mp-review-reputation-manager/SKILL.md) — 1–5 star replies, de-escalation & compliant review-ask kit
- [mp-local-seo-pages-schema](./skills/mp-local-seo-pages-schema/SKILL.md) — Service-area pages + `LocalBusiness`/`FAQPage` JSON-LD (`Python`)
- [mp-local-promo-event-campaigns](./skills/mp-local-promo-event-campaigns/SKILL.md) — Margin-safe promos, flyers, Nextdoor & local partner pitches
- [mp-appointment-booking-followups](./skills/mp-appointment-booking-followups/SKILL.md) — Missed-call text-back, quote follow-ups & no-show reminders
- [mp-hyperlocal-paid-ads](./skills/mp-hyperlocal-paid-ads/SKILL.md) — Geo-targeted Meta/Google RSA/Nextdoor ads + copy linter (`Python`)

### 3. E-Commerce, Retail & AI Search / GEO (6)
- [mp-ecommerce-pdp-optimizer](./skills/mp-ecommerce-pdp-optimizer/SKILL.md) — High-converting PDPs + `Product`/`Offer`/`FAQ` JSON-LD (`Python`)
- [mp-amazon-marketplace-listing](./skills/mp-amazon-marketplace-listing/SKILL.md) — Amazon/Etsy/Walmart titles, bullets & 249-byte backend terms (`Python`)
- [mp-geo-ai-shopping-visibility](./skills/mp-geo-ai-shopping-visibility/SKILL.md) — ChatGPT/Gemini/Perplexity citation optimization + `llms.txt` (`Python`)
- [mp-cart-checkout-recovery](./skills/mp-cart-checkout-recovery/SKILL.md) — Margin-smart abandoned checkout & browse flows
- [mp-post-purchase-retention-flows](./skills/mp-post-purchase-retention-flows/SKILL.md) — Anti-remorse welcome, reviews, replenishment & win-back flows
- [mp-bundle-offer-pricing-architect](./skills/mp-bundle-offer-pricing-architect/SKILL.md) — Bundles, pricing tiers, shipping thresholds & promo calendars

### 4. B2B, Agencies, Startups & Enterprise (4)
- [mp-b2b-linkedin-demand-gen](./skills/mp-b2b-linkedin-demand-gen/SKILL.md) — Founder & executive LinkedIn posts, carousels & comment-to-DM funnels
- [mp-cold-outreach-prospecting](./skills/mp-cold-outreach-prospecting/SKILL.md) — High-reply B2B, wholesale & partnership cold email/DM sequences
- [mp-case-study-proposal-writer](./skills/mp-case-study-proposal-writer/SKILL.md) — Customer case studies, executive one-pagers & winning proposals
- [mp-pr-press-podcast-pitch](./skills/mp-pr-press-podcast-pitch/SKILL.md) — Press releases, journalist pitches, podcast outreach & crisis comms

### 5. Short-Form Video, Social, UGC & Direct Messaging (5)
- [mp-short-form-reels-tiktok](./skills/mp-short-form-reels-tiktok/SKILL.md) — 20–45s Reels, TikTok & Shorts storyboards + 3 hook tests
- [mp-ugc-creator-briefs](./skills/mp-ugc-creator-briefs/SKILL.md) — Creator outreach, shot lists, 3-hook briefs & usage rights
- [mp-content-repurposing-engine](./skills/mp-content-repurposing-engine/SKILL.md) — 1 pillar asset → 8 channel-native deliverables
- [mp-whatsapp-sms-commerce](./skills/mp-whatsapp-sms-commerce/SKILL.md) — Compliant WhatsApp Business & SMS campaigns and DM scripts
- [mp-social-calendar-campaign-kit](./skills/mp-social-calendar-campaign-kit/SKILL.md) — 30-day calendar CSV/Markdown exporter & launch kit (`Python`)

### 6. SEO, Conversion, Compliance & Executive Analytics (6)
- [mp-seo-content-strategy](./skills/mp-seo-content-strategy/SKILL.md) — Universal search-intent clustering, pillar plans & writer SEO briefs
- [mp-storefront-landing-cro](./skills/mp-storefront-landing-cro/SKILL.md) — 7-point mobile/web CRO audit & rewritten hero
- [mp-email-deliverability-copy-qa](./skills/mp-email-deliverability-copy-qa/SKILL.md) — Email campaign copywriter + spam/length auditor (`Python`)
- [mp-ad-policy-ftc-compliance](./skills/mp-ad-policy-ftc-compliance/SKILL.md) — Meta/Google/TikTok policy, FTC, TCPA & AI disclosure audit
- [mp-ecommerce-local-profit-math](./skills/mp-ecommerce-local-profit-math/SKILL.md) — ROAS, local lead ROI, B2B CAC/LTV, A/B math & UTM builder (`Python`)
- [mp-executive-roi-reporter](./skills/mp-executive-roi-reporter/SKILL.md) — Board-ready executive & client ROI reports + anomaly diagnostics
