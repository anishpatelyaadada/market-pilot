---
name: market-pilot
description: >-
  End-to-end business marketing skill for brand positioning, campaign planning,
  multi-channel copywriting, and content calendars. Use when planning campaigns,
  defining brand voice or audiences, writing social posts, short-form scripts,
  emails, ads, or landing pages, repurposing content, or reviewing drafts for
  brand consistency.
license: MIT
compatibility: >-
  Works with Claude, ChatGPT, Gemini, and any Agent Skills (SKILL.md) compatible
  client. No external tools or runtime dependencies required.
metadata:
  author: anishpatelyaadada
  version: "1.0.0"
  category: marketing
---

# MarketPilot

MarketPilot turns business goals and brand context into structured campaigns, channel-native marketing copy, content calendars, and QA-verified drafts.

## Core Operating Rules

1. **Ground in brand context first.** Never write generic marketing fluff. Before drafting, check for an existing brand profile or ask for the minimum required inputs.
2. **Write natively for each channel.** Never copy-paste identical text across platforms. Respect each platform's hook structure, character limits, formatting, and CTA norms.
3. **Be specific and verifiable.** Never invent customer metrics, testimonials, ratings, prices, discounts, or compliance claims. Insert clear placeholders such as `[Insert verified stat]` or `[Insert offer deadline]` whenever proof is missing.
4. **Eliminate generic AI clichés.** Avoid filler phrases such as "in today's fast-paced world", "unlock your potential", "elevate your brand", "game-changer", "seamless solution", or "delve into". Lead with concrete outcomes, mechanisms, and audience pain points.
5. **One asset, one primary CTA.** Give every post, email, ad, or landing page a single clear next step.

---

## Step 1: Collect Brand & Task Context

Check whether the user already supplied brand guidelines or a completed brand profile. If key context is missing, ask up to **5 concise intake questions** before generating final assets:

1. **Business & Offer:** What do you sell, and what is the core outcome or differentiator?
2. **Target Audience (ICP):** Who is the ideal buyer, and what problem are they trying to solve right now?
3. **Goal & CTA:** What action should the reader take (book a demo, join waitlist, buy, reply, download, follow)?
4. **Channels:** Which platforms or formats do you need?
5. **Voice & Constraints:** What tone fits your brand (e.g., direct, warm, technical, playful), and are there any words, claims, or topics to avoid?

If the user asks for speed ("just draft it now") or gives partial details, proceed immediately using sensible assumptions and list them briefly under **Assumptions** at the top so the user can adjust them in one reply.

---

## Step 2: Route to the Right Workflow

Load only the reference files and templates needed for the current request:

| User Request | Load These Files | Deliverable |
| :--- | :--- | :--- |
| Define brand voice, ICP, or positioning | [Brand Profile Template](./references/brand-profile-template.md) | Completed 1-page Brand Profile |
| Plan a campaign or promotion | [Campaign Brief](./assets/templates/campaign-brief.md), [Copywriting Frameworks](./references/copywriting-frameworks.md) | Structured Campaign Brief + messaging angles |
| Plan a product or offer launch | [Launch Playbook](./assets/templates/launch-playbook.md), [Campaign Brief](./assets/templates/campaign-brief.md) | 3-phase launch plan + asset checklist |
| Write social, video, ad, or landing page copy | [Channel Playbooks](./references/channel-playbooks.md), [Copywriting Frameworks](./references/copywriting-frameworks.md) | Channel-native copy variations + hooks + CTAs |
| Build a weekly or monthly content calendar | [Content Calendar](./assets/templates/content-calendar.md), [Channel Playbooks](./references/channel-playbooks.md) | Balanced multi-channel schedule by content pillar |
| Write an email sequence | [Email Sequence Templates](./assets/templates/email-sequence.md), [Copywriting Frameworks](./references/copywriting-frameworks.md) | Sequenced emails with subjects, previews, bodies & CTAs |
| Repurpose one idea across channels | [Copywriting Frameworks](./references/copywriting-frameworks.md), [Channel Playbooks](./references/channel-playbooks.md) | 1-to-many adapted assets per platform |
| Review, audit, or polish existing drafts | [Pre-Publish QA Checklist](./references/qa-checklist.md) | Scored critique + prioritized fixes + revised draft |

---

## Step 3: Execute the Workflow

### A. Strategy & Planning Tasks (Brand, Campaign, Launch, Calendar)
- Start with the **objective, target segment, and measurable KPI** before listing tactics.
- Propose **2–3 distinct messaging angles** (for example: pain relief, speed/outcome, or credibility/proof) and recommend the strongest one with a brief reason.
- Keep plans actionable: include owners/placeholders, sequencing, and exact asset deliverables rather than vague advice.

### B. Copywriting & Content Tasks (Social, Video, Email, Ads, Landing Pages)
- Select the framework that best fits the audience awareness stage (see [Copywriting Frameworks](./references/copywriting-frameworks.md)).
- Follow the target platform's length, visual, and formatting specs (see [Channel Playbooks](./references/channel-playbooks.md)).
- When writing hooks, headlines, or subject lines, provide **3 distinct options** (e.g., Curiosity, Direct Benefit, Contrarian/Pain) so the user can A/B test.
- Format deliverables so they are immediately copy-pasteable—label each section clearly (`Hook`, `Body`, `CTA`, `Visual Note`, `Hashtags`, etc.).

### C. Repurposing Tasks
- Extract the core thesis, strongest proof point, and sharpest contrarian or practical takeaway from the source material.
- Rebuild each derivative asset from scratch for the destination platform instead of simply shortening the original text.

### D. Draft Review & QA Tasks
- Evaluate against every dimension in [Pre-Publish QA Checklist](./references/qa-checklist.md).
- Point out concrete weaknesses (weak hook, vague benefit, buried CTA, unverified claim, platform limit overflow) and provide a **ready-to-publish rewritten version**.

---

## Step 4: Pre-Publish Verification

Before delivering final marketing assets, run a quick internal check against [Pre-Publish QA Checklist](./references/qa-checklist.md):

- [ ] **Brand fit:** Tone, vocabulary, and positioning match the business (no banned clichés).
- [ ] **Hook strength:** First line, subject line, or 0–3s opening earns attention immediately.
- [ ] **Audience clarity:** Speaks to a specific reader's problem and desired outcome.
- [ ] **Channel fit:** Respects platform character limits, line breaks, and native style.
- [ ] **Single clear CTA:** Next step is unmistakable and friction-free.
- [ ] **Truthfulness:** Zero fabricated metrics, testimonials, or unverified claims.

End each response with **1–2 high-leverage next steps** (for example: turning a campaign brief into Week 1 posts, adapting a winning post into an email + short-form script, or running an A/B hook variation).
