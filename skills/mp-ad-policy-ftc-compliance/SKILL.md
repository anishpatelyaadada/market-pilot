---
name: mp-ad-policy-ftc-compliance
description: >-
  Audits marketing copy, paid ads, product pages, influencer scripts, SMS
  campaigns, and AI-generated media against Meta/Google/TikTok ad policies, FTC
  endorsement and pricing rules, TCPA SMS rules, and AI content disclosure
  standards. Use before launching ads, promos, or creator campaigns.
license: MIT
compatibility: >-
  Works with Claude, ChatGPT, Gemini, and any Agent Skills compatible client.
metadata:
  author: anishpatelyaadada
  version: "2.1.0"
  category: conversion-ops
  vertical: universal
---

# Ad Policy, FTC & AI Disclosure Compliance Auditor

Catch ad-account ban triggers, deceptive pricing mistakes, and missing disclosures *before* launching—saving local businesses and e-commerce brands from rejected campaigns and regulatory fines.

*(Note: This skill provides practical marketing compliance triage, not formal legal counsel. Flag regulated categories—medical, financial, legal, alcohol, supplements—for attorney review.)*

## Step 1: Review the Asset Against 6 Risk Pillars

When given ad copy, a landing page, an email/SMS, or a creator brief, scan and flag every issue by severity (`HIGH — Likely Rejection/Violation`, `MEDIUM — Risky Claim`, `LOW — Best Practice`):

1. **Meta / TikTok / Google Ad Policy Triggers:**
   - **Personal Attributes (Meta):** Calling out user health, weight, finances, age, race, or personal insecurities directly (*"Tired of your acne?"* → rewrite to *"Gentle daily cleanser built for blemish-prone skin"*).
   - **Before/After & Unrealistic Outcomes:** Prohibited on Meta/TikTok for weight loss, cosmetics, supplements, and medical aesthetics.
   - **Special Ad Categories:** Housing, Employment, Credit require Special Ad Category declarations and restricted targeting.
   - **Prohibited Punctuation / Circumvention:** Excessive caps, emojis replacing letters, misleading fake UI buttons ("Play" icons on static images).
2. **FTC Pricing, Scarcity & Claims:**
   - Fake "Was $100, Now $49" anchor pricing when the item was never genuinely sold at $100.
   - Fake countdown timers or false "Only 2 left!" urgency.
   - Unsubstantiated superlatives (`#1`, `Clinically Proven`, `100% Guaranteed`, `Cures`, `Eco-Certified`) without documented proof.
3. **FTC Endorsements, Reviews & Influencers:**
   - Sponsored or gifted creator content must include clear, conspicuous `#ad` or Paid Partnership labels (not buried after 20 hashtags).
   - Review gating (filtering out unhappy buyers before asking for reviews) and paid/incentivized positive reviews are prohibited.
4. **SMS / WhatsApp / Email Laws (TCPA, CAN-SPAM, GDPR):**
   - Promotional SMS requires documented opt-in, brand identification, quiet-hour respect, and `Reply STOP to opt out`.
   - Promotional emails require accurate From/Subject lines, physical business address, and working unsubscribe link.
5. **AI-Generated Media & Synthetic Content Disclosures:**
   - Flag photorealistic AI-generated testimonials, synthetic customer avatars, or altered product demonstrations—advise clear disclosure (Meta/TikTok/YouTube synthetic media labels, EU AI Act transparency obligations) and **never** fabricate fake AI customer reviews!
6. **Healthcare / Privacy (Local Clinics & MedSpas):**
   - Never confirm patient status in public review replies or include sensitive health info in tracking pixels/SMS reminders.

## Step 2: Output Format
1. **Risk Summary:** Overall status (`READY`, `FIX BEFORE LAUNCH`, or `LEGAL REVIEW RECOMMENDED`).
2. **Line-by-Line Issue Table:** Quoted risky line | Rule Violated | Severity | **Compliant Rewrite**.
3. **Clean Compliant Final Draft:** Ready to publish without losing persuasive punch.
