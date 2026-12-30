---
name: mp-email-deliverability-copy-qa
description: >-
  Writes promotional and newsletter emails for local businesses and e-commerce
  stores and audits drafts for spam triggers, subject-line truncation, link
  density, and deliverability hygiene using the bundled Python email auditor.
  Use when drafting campaigns or fixing low open and click rates.
license: MIT
compatibility: >-
  Works with Claude, ChatGPT, Gemini, and any Agent Skills compatible client.
  Optional Python 3 for scripts/email_audit.py (zero external dependencies).
metadata:
  author: anishpatelyaadada
  version: "2.0.0"
  category: conversion-ops
  vertical: both
---

# Email Copywriter & Deliverability QA Auditor

Keep business emails out of the Gmail Promotions/Spam graveyard while writing crisp, scannable campaigns that earn real clicks and replies.

## Step 1: Draft or Ingest the Email
For every drafted email, deliver:
- **3 Subject Line Options (30–50 chars each):** Curiosity, Direct Benefit, Specific/Personal.
- **Preview Text (40–90 chars):** Complements the subject line (never repeats it).
- **Scannable Body:** 1–3 sentence paragraphs, single core idea, concrete benefit, zero image-only traps (always maintain healthy text-to-image balance).
- **1 Primary CTA** (clear action verb button/link) + **P.S. Line**.

## Step 2: Run the Bundled Python Email Auditor

Always audit the final subject, preview text, and body with [scripts/email_audit.py](./scripts/email_audit.py):

```bash
python3 ./scripts/email_audit.py \
  --subject "Fresh spring bundle drops at noon" \
  --preview "Free US shipping on orders over $60 through Sunday." \
  --body "Hi Alex, Our Spring Trail Kit is back in stock with free 30-day exchanges. Shop the bundle here: https://example.com/bundle Reply if you need sizing help!"
```

The script checks:
- Subject line mobile length (≤ 50 chars recommended)
- Preview text length (40–90 chars recommended)
- Spam-trigger phrases (`ACT NOW`, `FREE!!!`, `100% FREE`, `GUARANTEED`, `CLICK HERE`, `BUY DIRECT`, etc.)
- ALL-CAPS shouting ratio & excessive exclamation/dollar punctuation
- Word count & URL link count

## Step 3: Deliverability & Authentication Checklist (When Open Rates Drop)
- Verify **SPF**, **DKIM**, and **DMARC** (`p=none` minimum, moving to `p=quarantine`/`p=reject`) on the sending domain (mandatory for Google & Yahoo bulk senders).
- Confirm **one-click unsubscribe** (`List-Unsubscribe` header) and physical mailing address in the footer (CAN-SPAM / GDPR compliance).
- Segment engaged subscribers (opened/clicked in last 60–90 days) before major sales like BFCM or seasonal promos.
