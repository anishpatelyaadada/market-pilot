---
name: mp-executive-roi-reporter
description: >-
  Transforms raw GA4, ad platform, CRM, POS, or e-commerce metrics into clear
  monthly marketing reports, board/executive summaries, agency client updates,
  anomaly diagnostics, and prioritized next-month action plans for businesses
  of any size. Use when reporting marketing performance and ROI.
license: MIT
compatibility: >-
  Works with Claude, ChatGPT, Gemini, and any Agent Skills compatible client.
metadata:
  author: anishpatelyaadada
  version: "2.1.0"
  category: conversion-ops
  vertical: universal
---

# Executive & Client Marketing ROI Reporter

Turn noisy spreadsheets, ad dashboards, and CRM exports into concise, decision-ready marketing reports that owners, agency clients, and C-suite executives actually read.

## Step 1: Collect Period Data
Ask the user to paste raw numbers for the reporting period (vs. prior period or target):
- Spend by channel, traffic/impressions, leads/bookings/orders, revenue, and CAC/ROAS/MER.
- Audience for the report: **Small Business Owner** (plain English, cash-in/cash-out focus), **Agency Client** (ROI + clear next actions), or **VP / Board / Enterprise Leadership** (pipeline, CAC payback, attribution, forecast).

## Step 2: Deliver the Decision-First Report Structure

1. **3-Bullet Executive TL;DR (Top of Page):**
   - Headline business outcome (Revenue / Pipeline / Bookings vs. target).
   - Biggest win (what drove the lift and why).
   - Biggest bottleneck + exact fix already underway.
2. **KPI Scorecard Table:**
   - Columns: `Metric | This Period | Prior Period | Change (%) | Target | Status (On Track / Watch / Action Needed)`
   - Always tie vanity metrics (impressions, clicks, followers) back to real business outcomes (calls, qualified leads, orders, revenue, profit).
3. **Channel-by-Channel Breakdown:**
   - What worked (top creative/keyword/offer), what underperformed, and budget reallocation recommendations.
4. **Anomaly & Root-Cause Diagnosis:**
   - Flag sudden shifts (e.g., CTR dropped = creative fatigue; clicks rose while conversions fell = landing page/checkout/offer mismatch; CPL rose = audience saturation).
5. **Next-Period 3-Priority Action Plan:**
   - Max 3–5 concrete initiatives with `Owner`, `Expected Impact`, and `Success Metric`.

## Guardrails
- Calculate every percentage and ratio strictly from provided data (pair with `mp-ecommerce-local-profit-math` Python scripts for exact ROAS/ROI/A-B math).
- Never hide underperforming numbers or spin bad periods with vanity metrics—transparent diagnosis + a concrete fix builds lasting executive and client trust.
