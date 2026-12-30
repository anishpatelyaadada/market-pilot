---
name: mp-brand-voice-dna
description: >-
  Builds a reusable Brand Voice DNA profile and Business Scale Adapter for any
  business—from mom-and-pop shops and solo founders to e-commerce brands, B2B
  startups, agencies, and enterprise firms. Use when onboarding a business,
  defining tone of voice, customer avatars, proof points, positioning, or
  banned cliché lists so every marketing asset sounds consistently human.
license: MIT
compatibility: >-
  Works with Claude, ChatGPT, Gemini, and any Agent Skills compatible client.
metadata:
  author: anishpatelyaadada
  version: "2.1.0"
  category: foundation
  vertical: universal
---

# Brand Voice DNA & Business Scale Adapter

Create a single-source-of-truth Brand Voice & Positioning profile that anchors every downstream MarketPilot skill—automatically calibrated to the size and structure of the business.

## Step 1: Identify Business Scale & Input Mode

First detect (or ask) the business scale so all downstream recommendations fit real constraints:
- **Mom-and-Pop / Solo / Local Shop:** Lean budget, owner-led, fast smartphone-friendly execution, phone/walk-in/booking focus.
- **E-Commerce / DTC Brand:** Online store, SKU/AOV/ROAS/retention focus, Shopify/WooCommerce/Amazon workflows.
- **B2B / Startup / Agency:** Pipeline, LinkedIn, outbound, proposals, demos, and case studies.
- **Mid-Market / Enterprise Firm:** Multi-stakeholder messaging, brand governance, compliance reviews, ABM, and board/executive reporting.

Choose input mode:
- **Mode A — Analyze Existing Copy:** If the user pastes 2–5 existing emails, web pages, social posts, or brand docs, extract their real vocabulary, cadence, values, and signature phrasing first.
- **Mode B — 60-Second Intake Interview:** If starting from scratch, ask at most **5 targeted questions**:
  1. **Business & Model:** What do you sell, who buys it (consumers, local customers, or businesses), and what is your flagship offer?
  2. **Ideal Customer (ICP):** Who is your best buyer, and what urgent problem triggers them to look for you?
  3. **Real Differentiator:** Why do customers choose you over competitors or doing nothing?
  4. **Brand Personality (pick 3 words):** e.g., neighborly, sharp/direct, clinical/trustworthy, luxury-minimal, authoritative/enterprise.
  5. **Hard No's:** Any banned words, discount restrictions, legal/compliance boundaries, or tones to avoid?

## Step 2: Build the 1-Page Brand Voice DNA Sheet

Produce a structured Markdown profile containing:

1. **Positioning & Scale Snapshot**
   - Business Scale Tier + Primary Go-To-Market Motion.
   - One-line pitch: `We help [specific audience] achieve [tangible outcome] without [top friction].`
   - Operational facts (service region/shipping/SLA, pricing tier, guarantee/warranty, primary CTA).
2. **Primary Customer Avatar(s) / Buying Committee**
   - Top 3 buying triggers, top 3 objections, and exact everyday buyer language. (For B2B/Enterprise, distinguish Champion vs. Economic Buyer.)
3. **Voice Pillars (3–4 Rules)**
   - For each pillar, include **Do**, **Don't**, and a concrete **Before → After** rewrite on real business copy.
4. **Lexicon & Style Rules**
   - Signature phrases to reuse.
   - **Banned AI Clichés** (always exclude: "elevate", "unlock", "game-changer", "seamless", "in today's fast-paced world", "curated excellence", "delve").
   - Formatting, emoji, reading-level, and channel governance rules.
5. **Verified Proof Bank**
   - Real reviews, case studies, credentials, years in business, certifications, or `[Insert verified proof]` placeholders (never invent numbers).
6. **Compliance & Approval Guardrails**
   - Industry/platform claim restrictions, required legal disclaimers, and stakeholder sign-off notes if enterprise.

## Quality Check
- Every voice rule must include a concrete example rewrite—no vague adjectives like "engaging" or "authentic".
- Keep the final DNA profile concise (~500–700 words) so it can be pasted easily into Claude, ChatGPT, or Gemini instructions.
