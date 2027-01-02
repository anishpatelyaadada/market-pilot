<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/logo-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="docs/assets/logo-light.svg">
    <img alt="MarketPilot — AI Marketing Skills for Any Business" src="docs/assets/logo-light.svg" width="380">
  </picture>
</p>

<p align="center">
  <a href="https://skills.sh/anishpatelyaadada/market-pilot"><img src="https://img.shields.io/endpoint?style=flat-square&url=https%3A%2F%2Fskills.sh%2Fapi%2Fbadge%2Fanishpatelyaadada%2Fmarket-pilot" alt="Skills downloads"></a>
  <img src="https://img.shields.io/badge/skills-30%20mp--*%20modular-38BDF8?style=flat-square" alt="30 Modular Skills">
  <img src="https://img.shields.io/badge/scale-Mom--and--Pop%20to%20Enterprise-34D399?style=flat-square" alt="Mom and Pop to Enterprise">
  <img src="https://img.shields.io/badge/MCP-stdio%20%2B%20HTTP-10B981?style=flat-square" alt="MCP Ready">
  <img src="https://img.shields.io/badge/works%20with-Claude%20%7C%20ChatGPT%20%7C%20Gemini-818CF8?style=flat-square" alt="Claude ChatGPT Gemini">
  <a href="https://github.com/anishpatelyaadada/market-pilot/actions/workflows/ci.yml"><img src="https://github.com/anishpatelyaadada/market-pilot/actions/workflows/ci.yml/badge.svg" alt="CI Status"></a>
  <a href="https://github.com/anishpatelyaadada/market-pilot/actions/workflows/codeql.yml"><img src="https://github.com/anishpatelyaadada/market-pilot/actions/workflows/codeql.yml/badge.svg" alt="CodeQL Security"></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue?style=flat-square" alt="MIT License"></a>
  <a href="https://github.com/sponsors/anishpatelyaadada"><img src="https://img.shields.io/badge/Sponsor-%E2%9D%A4-EA4AAA?style=flat-square&logo=githubsponsors&logoColor=white" alt="Sponsor on GitHub"></a>
</p>

<h1 align="center">MarketPilot — Open-Source AI Marketing Skills &amp; MCP Server</h1>

<p align="center"><b>30 open-source AI marketing skills (<code>mp-*</code>) + 13 zero-dependency MCP server &amp; Python 3 tools for SEO, GEO, copywriting, CRO, Google &amp; Meta ads, email marketing, local SEO, Shopify/Amazon, and B2B growth—built for ANY business.</b></p>

<p align="center">Install once into <b>Claude Code / Claude.ai</b>, <b>ChatGPT / OpenAI Codex</b>, <b>Gemini CLI / Antigravity</b>, <b>Cursor</b>, or any <b>Agent Skills / MCP</b> client.</p>

<p align="center">
  <a href="https://github.com/anishpatelyaadada/market-pilot/releases/latest"><img src="docs/assets/btn-download-zip.svg" height="50" alt="Download .zip Pack"></a>&nbsp;&nbsp;
  <a href="#connect-via-mcp-one-click--custom-mcp"><img src="docs/assets/btn-connect-mcp.svg" height="50" alt="Connect via MCP"></a>
</p>

<p align="center">
  <a href="https://anishpatelyaadada.github.io/market-pilot/">Studio Web App</a> ·
  <a href="#about-this-repository">About</a> ·
  <a href="#why-marketpilot-helps">Why</a> ·
  <a href="#before--after-examples">Before &amp; After</a> ·
  <a href="#how-to-install-on-each-ai-platform">Install Guide</a> ·
  <a href="#connect-via-mcp-one-click--custom-mcp">MCP Connect</a> ·
  <a href="#the-30-skill-catalog">30 Skills</a> ·
  <a href="#frequently-asked-questions-faq">FAQ</a>
</p>

<p align="center">
  <img src="docs/assets/hero-animated.svg" alt="MarketPilot animated workflow connecting Claude Code, ChatGPT, Codex, Gemini, and Cursor to 30 AI marketing skills and MCP tools" width="880">
</p>

---

## About This Repository

**MarketPilot** is a free, MIT-licensed library of **30 modular AI marketing skills** (`skills/mp-*/SKILL.md`) paired with a **zero-dependency Model Context Protocol (MCP) server** (Node.js & Python 3) and **13 deterministic marketing calculators, linters, and schema generators**.

Most AI marketing prompt collections only work for one platform or only cover SaaS copywriting. MarketPilot follows the open **Agent Skills (`SKILL.md`)** and **MCP** standards so founders, marketers, agencies, and developers can run structured, policy-safe marketing workflows across every major AI assistant—calibrated to real business scale:

- **Mom-and-Pop & Local Service Businesses:** Google Business Profile optimization, local SEO city/service pages with `LocalBusiness` JSON-LD, calm 1–5 star review management, hyperlocal Google RSA & Meta ads, slow-day promos, and missed-call/appointment follow-ups.
- **E-Commerce, Shopify, WooCommerce & Amazon Brands:** High-converting product detail pages (PDPs) with `Product`/`Offer`/`FAQ` JSON-LD, Amazon 249-byte backend search term linting, AI search / GEO (`llms.txt`) visibility, margin-safe cart recovery, post-purchase retention, bundles, and break-even ROAS math.
- **B2B Startups, Consultants & Marketing Agencies:** Executive LinkedIn demand generation, high-reply cold email & LinkedIn DM outreach with spam-score auditing, customer case studies, 3-tier proposals, PR/podcast pitching, SEO keyword clustering, and B2B CAC/LTV payback modeling.
- **Mid-Market & Enterprise Marketing Teams:** Brand voice governance (`mp-brand-voice-dna`), Meta/Google/TikTok ad policy & FTC/TCPA/AI-disclosure compliance audits, executive board-ready ROI reporting, and zero-dependency Docker/OCI MCP deployment (`ghcr.io`).

| Capability | Raw AI Prompt | Playbook-Only Skill Repos | **MarketPilot (`mp-*` + MCP)** |
| :--- | :--- | :--- | :--- |
| **Structured Marketing Workflows** | Generic, inconsistent | Markdown instructions only | **30 modular `mp-*` skills** with brand-voice & anti-cliché guardrails |
| **Deterministic Math & Linters** | Hallucinates ROAS, char counts & JSON-LD | None (LLM guesses limits) | **13 live MCP & Python 3 tools** (ROAS, CPL, CAC/LTV, A/B z-test, RSA/Amazon linters, spam score, JSON-LD, `llms.txt`, UTM, CSV calendar) |
| **Business Scale Coverage** | One-size-fits-all | Mostly B2B SaaS only | **4 full tracks:** Mom-and-Pop / Local, E-Commerce / DTC, B2B / Agency & Enterprise |
| **Cross-Platform Support** | Copy-paste only | Usually Claude-only | **Claude, Claude Code, ChatGPT, Codex, Gemini, Antigravity, Cursor & Docker HTTP MCP** |
| **Supply-Chain Security** | N/A | Varies | **0 third-party npm/PyPI deps**, CodeQL scanned, Sigstore Cosign verified, MIT licensed |

---

## Why MarketPilot Helps

Ask generic AI to *"write marketing copy"* and you get corporate buzzwords, rejected ad character counts, hallucinated stats, and margin-destroying discounts. **MarketPilot** fixes that with 30 structured playbooks + 13 deterministic Python/Node MCP tools:

- **Zero AI Slop:** Grounds every asset in your **Brand Voice DNA** (`/mp-brand-voice-dna`) and bans robotic clichés.
- **Exact Math & Platform Limits:** Verifies Google RSA 30-char headlines, Amazon 249-byte backend terms, email spam scores, `LocalBusiness`/`Product` JSON-LD, `llms.txt`, break-even ROAS, local CPL, and B2B CAC/LTV payback automatically.
- **Policy & FTC Safe:** Catches Meta ad-account ban triggers, fake urgency, TCPA SMS rules, and AI disclosure requirements *before* publishing.
- **100% Safe & Zero Dependencies:** Standard library only (0 npm / PyPI packages), CodeQL scanned, Cosign verified, and zero hidden telemetry.

---

## Before & After Examples

<p align="center">
  <img src="docs/assets/before-after-visual.svg" alt="Before vs After MarketPilot comparison showing generic AI copy vs verified MarketPilot output" width="880">
</p>

| Scenario | ❌ Before (Generic AI Prompt) | ✅ After (MarketPilot `/mp-*` + Live Tools) |
| :--- | :--- | :--- |
| **Mom-and-Pop Local Ads** | 62-char headline (rejected by Google RSA), *"unlock seamless #1 plumbing!"* | **`/mp-hyperlocal-paid-ads`**: `[PASS] 23/30 chars` *"Same-Day Austin Plumber"*, 0 AI clichés, exact Max CPL `$102.38` |
| **E-Commerce Promo & PDP** | Blind *"20% off today only!"* (destroys margin + fake scarcity), no JSON-LD | **`/mp-ecommerce-pdp-optimizer` + `mp_calc_ecom_margin`**: warns 15% off needs `+32.7%` extra orders (ROAS `1.91x`) + valid `Product` JSON-LD |
| **B2B Cold Outreach** | ALL-CAPS subject + 220-word *"I hope this email finds you well"* spam blast | **`/mp-cold-outreach-prospecting` + `mp_audit_email`**: `100/100` deliverability score, 75-word trigger email + `17.3x` LTV:CAC funnel math |
| **Enterprise Compliance & GEO** | *"Tired of your acne? Cures in 7 days!"* (Meta account ban + FTC risk) | **`/mp-ad-policy-ftc-compliance` + `/mp-geo-ai-shopping-visibility`**: policy-safe rewrite + verified `/llms.txt` for AI search |

---

## How It Works & When to Use It

<p align="center">
  <img src="docs/assets/workflow-architecture.svg" alt="How MarketPilot works in 3 simple steps: Install Once, Type /mp-, Verify and Ship" width="880">
</p>

<p align="center">
  <img src="docs/assets/business-scales-visual.svg" alt="When to use MarketPilot across mom-and-pop, e-commerce, B2B, and enterprise businesses" width="880">
</p>

Whether you're a **solo mom-and-pop shop**, a **growing online store**, a **B2B agency/startup**, or an **enterprise marketing organization**, MarketPilot adapts every workflow to your real budget, team size, and channels:

| Business Scale | Recommended Pack | Top Skills You'll Use First |
| :--- | :--- | :--- |
| **Mom-and-Pop & Local Services** | `--pack local` | `mp-google-business-profile`, `mp-review-reputation-manager`, `mp-local-promo-event-campaigns`, `mp-appointment-booking-followups`, `mp-hyperlocal-paid-ads` |
| **E-Commerce & Retail Brands** | `--pack ecommerce` | `mp-ecommerce-pdp-optimizer`, `mp-amazon-marketplace-listing`, `mp-cart-checkout-recovery`, `mp-post-purchase-retention-flows`, `mp-ugc-creator-briefs` |
| **B2B, Startups & Agencies** | `--pack b2b` | `mp-b2b-linkedin-demand-gen`, `mp-cold-outreach-prospecting`, `mp-case-study-proposal-writer`, `mp-seo-content-strategy`, `mp-executive-roi-reporter` |
| **Mid-Market & Enterprise Firms** | `--pack all` | `mp-brand-voice-dna`, `mp-ad-policy-ftc-compliance`, `mp-executive-roi-reporter`, `mp-pr-press-podcast-pitch`, `mp-geo-ai-shopping-visibility`, `mp-ecommerce-local-profit-math` |

---

## How to Install on Each AI Platform

MarketPilot follows the open **Agent Skills (`SKILL.md`)** standard and ships native manifests for every major AI client:

| Platform | Best Install Method | Time |
| :--- | :--- | :--- |
| **Claude (Web / Desktop)** | Upload `.zip` in **Settings → Customize → Skills** | ~1 min |
| **Claude Code (CLI)** | `npx skills add` or `npx -y github:anishpatelyaadada/market-pilot install --target claude` | ~15 sec |
| **ChatGPT (Web / Desktop)** | Upload `.zip` in **Skills** (or paste into a **ChatGPT Project**) | ~1 min |
| **OpenAI Codex (CLI)** | `npx skills add` or `npx -y github:anishpatelyaadada/market-pilot install --target codex` | ~15 sec |
| **Gemini (Web / App)** | Upload `.zip` in **Customize → Skills** (or paste into a **Gem**) | ~1 min |
| **Gemini CLI / Antigravity** | `npx skills add` or `npx -y github:anishpatelyaadada/market-pilot install --target gemini` | ~15 sec |
| **Cursor** | One-Click MCP button below or `npx skills add anishpatelyaadada/market-pilot` | ~15 sec |

> **Zero-clone one-command install:** Run `npx -y github:anishpatelyaadada/market-pilot install --target all` (add `--pack local`, `--pack ecommerce`, or `--pack b2b` to install a focused bundle).
> **One-click `.zip` packs (for Web & Desktop apps):** Download ready-made `.zip` archives directly from **[GitHub Releases](https://github.com/anishpatelyaadada/market-pilot/releases/latest)**, or build them locally with `python3 scripts/package_zips.py`.

---

### 1. Claude (Claude.ai, Claude Desktop & Claude Code)

#### A. Claude.ai & Claude Desktop
1. Download `.zip` archives from **[GitHub Releases](https://github.com/anishpatelyaadada/market-pilot/releases/latest)** (or build locally with `python3 scripts/package_zips.py`).
2. In Claude, open **Settings → Capabilities** and confirm **Skills** / **Code execution** are enabled.
3. Open **Settings → Customize → Skills** → **Add / Upload skill** and select any `mp-*.zip` file (each archive is rooted at `mp-<skill>/SKILL.md`).
4. Toggle the skill **On**.

#### B. Claude Code (CLI & Plugin Marketplace — Auto-Synced With `main`)
```bash
# Option 1: Claude Code Plugin Marketplace (tracks every commit merged to main)
claude plugin marketplace add anishpatelyaadada/market-pilot
claude plugin install market-pilot@market-pilot
# Inside Claude Code: /plugin → Marketplaces → market-pilot → Enable auto-update
# Manual refresh anytime:
claude plugin marketplace update market-pilot && claude plugin update market-pilot@market-pilot

# Option 2: Universal CLI (all 30 skills)
npx skills add anishpatelyaadada/market-pilot

# Option 3: Zero-clone installer / instant updater into ~/.claude/skills/
npx -y github:anishpatelyaadada/market-pilot install --target claude --pack all
npx -y github:anishpatelyaadada/market-pilot update --target claude
# Focused packs: --pack local | --pack ecommerce | --pack b2b
```

> **Automatic Sync on Every Merge to `main`:** Every PR merged into `main` automatically publishes a new versioned **GitHub Release (`releases/latest` `.zip` packs)**, pushes updated **GHCR Docker images (`:latest` + `:vX.Y.Z`)**, updates the **Official MCP Registry**, redeploys **GitHub Pages**, and triggers **Claude Code** commit-SHA updates (`.claude-plugin/plugin.json` omits a static version so Claude Code never gets stuck on a stale cache). Run `npx -y github:anishpatelyaadada/market-pilot update` anytime to sync local skill folders in one command.

---

### 2. ChatGPT & OpenAI Codex

#### A. ChatGPT Web & Desktop (Skills Tab)
1. Download your chosen `mp-*.zip` (or `market-pilot-router.zip`) from **[GitHub Releases](https://github.com/anishpatelyaadada/market-pilot/releases/latest)**.
2. Open ChatGPT → **Skills** (sidebar or **Settings → Skills**) → **Add / Upload from computer**.
3. Upload the `.zip` archive (or `SKILL.md`).

#### B. ChatGPT Projects / Custom GPT Fallback
If your plan does not expose the **Skills** uploader:
1. Create a **ChatGPT Project** or **Custom GPT**.
2. Paste [`SKILL.md`](./SKILL.md) (or any `skills/mp-*/SKILL.md`) into **Instructions**.
3. Attach your filled [`references/brand-profile-template.md`](./references/brand-profile-template.md) and any helper scripts from `skills/mp-*/scripts/`.

#### C. OpenAI Codex (CLI)
```bash
npx skills add anishpatelyaadada/market-pilot
# Or install directly into ~/.codex/skills/:
npx -y github:anishpatelyaadada/market-pilot install --target codex --pack all
```

---

### 3. Gemini & Google Antigravity

#### A. Gemini Web & Mobile/Desktop App
1. Download any `mp-*.zip` from **[GitHub Releases](https://github.com/anishpatelyaadada/market-pilot/releases/latest)**.
2. Open the sidebar → **Customize → Skills → Upload** and select your `.zip` archive.
3. *(Gem Alternative)*: Create a new **Gem**, paste any `skills/mp-*/SKILL.md` into **Instructions**, and attach [`references/brand-profile-template.md`](./references/brand-profile-template.md).

#### B. Gemini CLI & Google Antigravity
MarketPilot ships native [`gemini-extension.json`](./gemini-extension.json), [`GEMINI.md`](./GEMINI.md), and [`.agents/skills.json`](./.agents/skills.json):
```bash
npx skills add anishpatelyaadada/market-pilot
# Or install directly into ~/.gemini/skills/ and ~/.agents/skills/:
npx -y github:anishpatelyaadada/market-pilot install --target gemini --pack all
npx -y github:anishpatelyaadada/market-pilot install --target agents --pack all
```

---

### 4. Cursor & Other Agent-Skills Clients

MarketPilot ships [`.cursor-plugin/plugin.json`](./.cursor-plugin/plugin.json) and universal [`plugin.json`](./plugin.json):
```bash
npx skills add anishpatelyaadada/market-pilot
# Or install into every local agent directory at once (~/.claude, ~/.gemini, ~/.codex, ~/.agents):
npx -y github:anishpatelyaadada/market-pilot install --target all
```

---

## Connect via MCP (One-Click & Custom MCP)

MarketPilot ships a **zero-dependency Model Context Protocol (MCP) server** in both **Node.js** (`bin/market-pilot.mjs mcp`) and **Python 3** (`mcp/server.py`), plus an official [`server.json`](./server.json) for the MCP Registry.

Connecting via MCP gives your AI client live access to **all 30 `mp-*` skills (Prompts + Resources)** AND **live deterministic marketing tools** (ROAS/margin math, local lead ROI, B2B CAC/LTV payback, A/B z-test, copy character linter, email spam auditor, JSON-LD generators, `llms.txt`, UTM builder, and 30-day calendar exporter).

### One-Click & One-Command MCP Setup

| Client | One-Click / One-Command Connection |
| :--- | :--- |
| **Cursor (One-Click)** | [![Install MCP Server in Cursor](https://img.shields.io/badge/Cursor-One--Click%20Install%20MCP-0F172A?style=for-the-badge&logo=cursor&logoColor=white)](cursor://anysphere.cursor-deeplink/mcp/install?name=market-pilot&config=eyJjb21tYW5kIjoibnB4IiwiYXJncyI6WyIteSIsImdpdGh1YjphbmlzaHBhdGVseWFhZGFkYS9tYXJrZXQtcGlsb3QiLCJtY3AiXX0%3D) |
| **Claude Code** | `claude mcp add market-pilot -- npx -y github:anishpatelyaadada/market-pilot mcp` |
| **OpenAI Codex CLI** | `codex mcp add market-pilot -- npx -y github:anishpatelyaadada/market-pilot mcp` |
| **Gemini CLI** | `gemini mcp add market-pilot npx -y github:anishpatelyaadada/market-pilot mcp` |

### Custom MCP Config JSON (Claude Desktop, Antigravity, Cursor, Windsurf)

```json
{
  "mcpServers": {
    "market-pilot": {
      "command": "npx",
      "args": ["-y", "github:anishpatelyaadada/market-pilot", "mcp"]
    }
  }
}
```

Or run the **Python 3 MCP server** locally (exact same 13 tools + 30 prompts):

```json
{
  "mcpServers": {
    "market-pilot": {
      "command": "python3",
      "args": ["/absolute/path/to/market-pilot/mcp/server.py"]
    }
  }
}
```

### Remote Custom MCP Connector & Docker Image (GitHub Packages `ghcr.io`)

Run directly from our official zero-dependency OCI container published on **GitHub Packages (`ghcr.io`)**:

```bash
# Local stdio MCP container
docker run -i --rm ghcr.io/anishpatelyaadada/market-pilot:latest

# Hosted Streamable HTTP MCP server (for Claude Web & ChatGPT Custom Connectors)
docker run -p 8787:8787 ghcr.io/anishpatelyaadada/market-pilot:latest --http --host 0.0.0.0 --port 8787
```

Or run directly with Python 3:
```bash
python3 mcp/server.py --http --host 0.0.0.0 --port 8787
# Health check: GET  https://your-domain.com/health
# MCP endpoint: POST https://your-domain.com/mcp
```

---

## How to Call Each Skill (`mp-` Prefix)

Every skill in this repository starts with **`mp-`** (`mp-brand-voice-dna`, `mp-google-business-profile`, `mp-b2b-linkedin-demand-gen`, etc.).

**Why `mp-`?** Type **`/mp-`** or **`mp-`** in your AI assistant's prompt box or slash-command menu and **all 30 MarketPilot skills filter together in one clean list**—with zero naming collisions against other installed packs.

| AI Platform | Direct Skill Call | Natural Language / Auto-Trigger |
| :--- | :--- | :--- |
| **Claude Code (CLI)** | `/mp-brand-voice-dna` *(type `/mp-` for autocomplete)* | `"Build a brand voice guide for my family bakery"` |
| **Claude.ai / Desktop** | `"Use mp-executive-roi-reporter to ..."` | Describe your marketing task—Claude auto-loads the matching `mp-*` skill |
| **ChatGPT Web / Desktop** | `"Use mp-seo-content-strategy to ..."` | Describe your task—ChatGPT triggers the matching `mp-*` skill |
| **OpenAI Codex (CLI)** | `$mp-cold-outreach-prospecting` or `/mp-cold-outreach-prospecting` | `"Write a 4-touch B2B cold email sequence"` |
| **Gemini CLI / Antigravity** | `/mp-geo-ai-shopping-visibility` *(type `/mp-` for autocomplete)* | `"Generate an llms.txt file for our website"` |
| **Gemini Web / App** | `"Use mp-short-form-reels-tiktok to ..."` | Describe your task—Gemini loads the matching `mp-*` skill |
| **Cursor** | `/mp-storefront-landing-cro` | `"Audit our landing page for mobile CRO leaks"` |

### Chaining Multiple Skills in One Prompt
> *"First run `mp-brand-voice-dna` on our company notes, then use `mp-seo-content-strategy` for our Q3 pillar plan, and audit the final landing copy with `mp-ad-policy-ftc-compliance`."*

*(Not sure which skill to pick? Call `/market-pilot` and the root router will select the right `mp-*` skill for your business scale automatically.)*

<details>
<summary><b>Copy-Paste Quick-Call Prompts for All 30 Skills</b></summary>

| Slash / Skill Call | Ready-to-Paste Prompt |
| :--- | :--- |
| `/mp-brand-voice-dna` | *"Use `mp-brand-voice-dna` to interview me in 5 questions and build our 1-page brand voice guide."* |
| `/mp-customer-review-voc-miner` | *"Use `mp-customer-review-voc-miner` on these reviews/tickets to extract top buying hooks and objections."* |
| `/mp-competitor-store-audit` | *"Use `mp-competitor-store-audit` to compare us against these 2 competitors and find 3 positioning gaps."* |
| `/mp-google-business-profile` | *"Use `mp-google-business-profile` to write our 750-char GBP description, services, Q&As, and 4 weekly posts."* |
| `/mp-review-reputation-manager` | *"Use `mp-review-reputation-manager` to draft calm replies to these 1-star and 5-star reviews plus a compliant review-ask kit."* |
| `/mp-local-seo-pages-schema` | *"Use `mp-local-seo-pages-schema` to write our city service page and generate LocalBusiness JSON-LD."* |
| `/mp-local-promo-event-campaigns` | *"Use `mp-local-promo-event-campaigns` to plan a slow-day neighborhood promo with flyer, GBP, and Nextdoor copy."* |
| `/mp-appointment-booking-followups` | *"Use `mp-appointment-booking-followups` to write our missed-call text-back, 5-touch quote follow-up, and no-show reminders."* |
| `/mp-hyperlocal-paid-ads` | *"Use `mp-hyperlocal-paid-ads` to write geo-targeted Meta + Google RSA ads and lint every character limit."* |
| `/mp-ecommerce-pdp-optimizer` | *"Use `mp-ecommerce-pdp-optimizer` to rewrite this product page and generate Product + Offer + FAQ JSON-LD."* |
| `/mp-amazon-marketplace-listing` | *"Use `mp-amazon-marketplace-listing` to write our Amazon title, 5 bullets, A+ outline, and 249-byte backend terms."* |
| `/mp-geo-ai-shopping-visibility` | *"Use `mp-geo-ai-shopping-visibility` to generate our `llms.txt` file and 6 citation-ready FAQ blocks for AI search."* |
| `/mp-cart-checkout-recovery` | *"Use `mp-cart-checkout-recovery` to build a 4-touch abandoned checkout flow without discounting Email 1."* |
| `/mp-post-purchase-retention-flows` | *"Use `mp-post-purchase-retention-flows` to write our post-purchase welcome, care guide, review ask, and win-back flow."* |
| `/mp-bundle-offer-pricing-architect` | *"Use `mp-bundle-offer-pricing-architect` to design 3 margin-safe Good/Better/Best tiers or AOV bundles."* |
| `/mp-b2b-linkedin-demand-gen` | *"Use `mp-b2b-linkedin-demand-gen` to write 3 executive LinkedIn posts and a 10-slide PDF carousel outline."* |
| `/mp-cold-outreach-prospecting` | *"Use `mp-cold-outreach-prospecting` to write a 4-touch B2B/partnership cold email and LinkedIn DM sequence."* |
| `/mp-case-study-proposal-writer` | *"Use `mp-case-study-proposal-writer` to turn these client call notes into a 1-page case study and 3-tier proposal."* |
| `/mp-pr-press-podcast-pitch` | *"Use `mp-pr-press-podcast-pitch` to draft a clean press release, journalist email, and 3 podcast episode pitches."* |
| `/mp-short-form-reels-tiktok` | *"Use `mp-short-form-reels-tiktok` to script 3 vertical 30-second videos with 3 testable 0–3s hooks each."* |
| `/mp-ugc-creator-briefs` | *"Use `mp-ugc-creator-briefs` to write a creator outreach DM, 8-clip shot list, 3-hook script, and usage-rights checklist."* |
| `/mp-content-repurposing-engine` | *"Use `mp-content-repurposing-engine` to turn this customer win into 8 channel-native assets without losing our voice."* |
| `/mp-whatsapp-sms-commerce` | *"Use `mp-whatsapp-sms-commerce` to write a TCPA-compliant VIP drop, restock alert, and guided DM sales script."* |
| `/mp-social-calendar-campaign-kit` | *"Use `mp-social-calendar-campaign-kit` to export a 30-day Q2 content calendar as CSV for our team."* |
| `/mp-seo-content-strategy` | *"Use `mp-seo-content-strategy` to build a revenue-first keyword cluster plan and a detailed writer SEO brief."* |
| `/mp-storefront-landing-cro` | *"Use `mp-storefront-landing-cro` to audit our landing page across 7 CRO dimensions and rewrite the hero."* |
| `/mp-email-deliverability-copy-qa` | *"Use `mp-email-deliverability-copy-qa` to draft our campaign email and run the Python spam-trigger audit."* |
| `/mp-ad-policy-ftc-compliance` | *"Use `mp-ad-policy-ftc-compliance` to audit these ads and influencer scripts for Meta/Google/FTC/AI disclosure risks."* |
| `/mp-ecommerce-local-profit-math` | *"Use `mp-ecommerce-local-profit-math` to calculate our break-even ROAS, local CPL, or B2B CAC/LTV payback."* |
| `/mp-executive-roi-reporter` | *"Use `mp-executive-roi-reporter` to turn these monthly GA4/ad/CRM metrics into an executive ROI report."* |

</details>

---

## The 30-Skill Catalog

### 1. Foundation & Brand Intelligence (3 Skills)
| Skill | Best For | What It Delivers |
| :--- | :--- | :--- |
| [`mp-brand-voice-dna`](./skills/mp-brand-voice-dna/SKILL.md) | Any Business | 1-page brand voice guide + **Business Scale Adapter** (mom-and-pop to enterprise) |
| [`mp-customer-review-voc-miner`](./skills/mp-customer-review-voc-miner/SKILL.md) | Any Business | Mines reviews, support tickets & call notes into verbatim copy hooks & FAQs |
| [`mp-competitor-store-audit`](./skills/mp-competitor-store-audit/SKILL.md) | Any Business | Side-by-side competitor teardown + 30-day counter-strategy |

### 2. Local Business & Brick-and-Mortar Growth (6 Skills)
| Skill | Best For | What It Delivers |
| :--- | :--- | :--- |
| [`mp-google-business-profile`](./skills/mp-google-business-profile/SKILL.md) | Local / Retail | GBP categories, 750-char description, services, 4 weekly posts & Q&As |
| [`mp-review-reputation-manager`](./skills/mp-review-reputation-manager/SKILL.md) | Any Business | 1–5 star review replies with de-escalation rules + compliant review-ask kit |
| [`mp-local-seo-pages-schema`](./skills/mp-local-seo-pages-schema/SKILL.md) | Local · 🐍 Python | Localized service-area pages + `LocalBusiness` & `FAQPage` JSON-LD generator |
| [`mp-local-promo-event-campaigns`](./skills/mp-local-promo-event-campaigns/SKILL.md) | Local / Retail | Margin-safe promos, flyers, Nextdoor posts & neighbor partner pitches |
| [`mp-appointment-booking-followups`](./skills/mp-appointment-booking-followups/SKILL.md) | Services | Missed-call text-back, 5-touch quote follow-ups & no-show reminders |
| [`mp-hyperlocal-paid-ads`](./skills/mp-hyperlocal-paid-ads/SKILL.md) | Local · 🐍 Python | Geo-targeted Meta, Google RSA & Nextdoor ads + strict character linter |

### 3. E-Commerce, Retail & AI Search / GEO (6 Skills)
| Skill | Best For | What It Delivers |
| :--- | :--- | :--- |
| [`mp-ecommerce-pdp-optimizer`](./skills/mp-ecommerce-pdp-optimizer/SKILL.md) | E-Com · 🐍 Python | High-converting PDPs + `Product`/`Offer`/`FAQ` JSON-LD generator |
| [`mp-amazon-marketplace-listing`](./skills/mp-amazon-marketplace-listing/SKILL.md) | E-Com · 🐍 Python | Amazon/Etsy/Walmart titles, 5 bullets, A+ wireframe & 249-byte backend linter |
| [`mp-geo-ai-shopping-visibility`](./skills/mp-geo-ai-shopping-visibility/SKILL.md) | Any Business · 🐍 Python | ChatGPT/Gemini/Perplexity citation optimization + `llms.txt` generator |
| [`mp-cart-checkout-recovery`](./skills/mp-cart-checkout-recovery/SKILL.md) | E-Com | Margin-smart 4-touch abandoned checkout + browse abandonment flows |
| [`mp-post-purchase-retention-flows`](./skills/mp-post-purchase-retention-flows/SKILL.md) | E-Com | Anti-remorse welcome, delivery check-ins, replenishment & win-back flows |
| [`mp-bundle-offer-pricing-architect`](./skills/mp-bundle-offer-pricing-architect/SKILL.md) | Any Business | Pricing tiers, product/service bundles, shipping thresholds & promo calendars |

### 4. B2B, Startups, Agencies & Enterprise (4 Skills)
| Skill | Best For | What It Delivers |
| :--- | :--- | :--- |
| [`mp-b2b-linkedin-demand-gen`](./skills/mp-b2b-linkedin-demand-gen/SKILL.md) | B2B / Enterprise | Founder & executive LinkedIn posts, PDF carousels & comment-to-DM funnels |
| [`mp-cold-outreach-prospecting`](./skills/mp-cold-outreach-prospecting/SKILL.md) | B2B / Wholesale | High-reply 4-touch cold email & LinkedIn DM sequences with deliverability rules |
| [`mp-case-study-proposal-writer`](./skills/mp-case-study-proposal-writer/SKILL.md) | Any Business | Customer case studies, executive one-pagers, RFP summaries & proposals |
| [`mp-pr-press-podcast-pitch`](./skills/mp-pr-press-podcast-pitch/SKILL.md) | Any Business | Press releases, local/trade media pitches, podcast outreach & crisis comms |

### 5. Short-Form Video, Social, UGC & Direct Messaging (5 Skills)
| Skill | Best For | What It Delivers |
| :--- | :--- | :--- |
| [`mp-short-form-reels-tiktok`](./skills/mp-short-form-reels-tiktok/SKILL.md) | Any Business | Timestamped 20–45s Reels/TikTok/Shorts scripts + 3 testable 0–3s hooks |
| [`mp-ugc-creator-briefs`](./skills/mp-ugc-creator-briefs/SKILL.md) | Any Business | Creator outreach DMs, filming shot lists, 3-hook scripts & usage rights |
| [`mp-content-repurposing-engine`](./skills/mp-content-repurposing-engine/SKILL.md) | Any Business | 1 pillar asset → 8 channel-native deliverables without voice dilution |
| [`mp-whatsapp-sms-commerce`](./skills/mp-whatsapp-sms-commerce/SKILL.md) | Any Business | Compliant WhatsApp Business & SMS campaigns, alerts & DM sales scripts |
| [`mp-social-calendar-campaign-kit`](./skills/mp-social-calendar-campaign-kit/SKILL.md) | Any Business · 🐍 Python | Campaign brief, 3-phase launch playbook & 30-day CSV/Markdown calendar (`universal`/`local`/`ecommerce`/`b2b`) |

### 6. SEO, Conversion, Compliance & Executive Analytics (6 Skills)
| Skill | Best For | What It Delivers |
| :--- | :--- | :--- |
| [`mp-seo-content-strategy`](./skills/mp-seo-content-strategy/SKILL.md) | Any Business | Search-intent keyword clustering, pillar plans, writer briefs & internal linking |
| [`mp-storefront-landing-cro`](./skills/mp-storefront-landing-cro/SKILL.md) | Any Business | 7-point mobile/web CRO scorecard, top 5 quick wins & rewritten hero |
| [`mp-email-deliverability-copy-qa`](./skills/mp-email-deliverability-copy-qa/SKILL.md) | Any Business · 🐍 Python | Email copywriter + spam-trigger, subject length & deliverability auditor |
| [`mp-ad-policy-ftc-compliance`](./skills/mp-ad-policy-ftc-compliance/SKILL.md) | Any Business | Meta/Google/TikTok ad policy, FTC pricing/review, TCPA SMS & AI disclosure audit |
| [`mp-ecommerce-local-profit-math`](./skills/mp-ecommerce-local-profit-math/SKILL.md) | Any Business · 🐍 Python | E-com ROAS, local lead ROI, B2B CAC/LTV payback, A/B math & UTM builder |
| [`mp-executive-roi-reporter`](./skills/mp-executive-roi-reporter/SKILL.md) | Any Business | Owner, agency client & board-ready ROI reports + root-cause anomaly diagnostics |

---

## Bundled Python 3 Tools

All Python scripts use the **Python 3 standard library only** (`pip install` not required):

```bash
# 1. Validate all 30 mp-* skills + links and refresh skills-manifest.json
python3 scripts/validate_skills.py --write-manifest

# 2. Build clean POSIX-safe .zip archives for Claude, ChatGPT & Gemini
python3 scripts/package_zips.py

# 3. E-commerce break-even ROAS & discount margin impact
python3 skills/mp-ecommerce-local-profit-math/scripts/growth_math.py ecom-margin \
  --aov 85 --cogs 24 --shipping 8 --discount-pct 15

# 4. Local business lead-to-job ROI & max break-even Cost Per Lead
python3 skills/mp-ecommerce-local-profit-math/scripts/growth_math.py local-roi \
  --avg-job 450 --gross-margin-pct 65 --close-rate-pct 35 --ad-spend 1500 --leads 40

# 5. B2B / Agency / Enterprise CAC, LTV:CAC & payback months
python3 skills/mp-ecommerce-local-profit-math/scripts/growth_math.py b2b-funnel \
  --spend 5000 --leads 80 --mql-rate-pct 30 --close-rate-pct 20 --acv 12000

# 6. Export a 30-day universal, local, e-commerce, or B2B content calendar as CSV
python3 skills/mp-social-calendar-campaign-kit/scripts/calendar_export.py \
  --vertical universal --start-date 2026-05-01 --days 30 --theme "Q2 Growth Push" --format csv
```

---

## Multi-Platform Architecture

```text
market-pilot/
├── README.md                    # Animated SVG hero, CTA buttons, MCP docs & 30-skill catalog
├── SKILL.md                     # Root suite router skill
├── AGENTS.md / CLAUDE.md / GEMINI.md
├── package.json                 # Zero-dependency npx CLI & MCP launcher
├── plugin.json                  # Universal agent-plugins.org manifest
├── server.json                  # Official MCP Registry manifest
├── gemini-extension.json        # Native Gemini extension manifest
├── skills-manifest.json         # Auto-generated SHA-256 skill registry (30 skills)
├── bin/market-pilot.mjs         # Zero-dependency Node CLI + stdio MCP server
├── mcp/server.py                # Zero-dependency Python MCP server (stdio + Streamable HTTP)
├── .claude/ & .claude-plugin/   # Claude Code & Marketplace packs (all / local / ecommerce / b2b)
├── .codex-plugin/               # OpenAI Codex / ChatGPT plugin manifest
├── .cursor-plugin/              # Cursor plugin manifest
├── .gemini/ & .agents/          # Gemini CLI & Antigravity workspace discovery
├── .github/workflows/           # CI validation, automated .zip Releases & MCP Registry publish
├── docs/assets/                 # Dark/light logos, CTA buttons & animated SVG hero
├── scripts/                     # validate_skills.py, package_zips.py, install_local.py
└── skills/                      # 30 self-contained mp-* universal business marketing skills
```

---

## Frequently Asked Questions (FAQ)

### What are AI marketing skills (`SKILL.md`) and how do they work?
Agent Skills (`SKILL.md`) are portable, modular instruction packages recognized natively by **Claude Code**, **Claude.ai**, **ChatGPT**, **OpenAI Codex**, **Gemini**, **Google Antigravity**, and **Cursor**. Instead of pasting fragile prompts every session, installing MarketPilot gives your AI assistant 30 domain-specific marketing playbooks (`mp-*`) that trigger automatically—or on demand when you type `/mp-`.

### Which AI platforms and MCP clients work with MarketPilot?
MarketPilot works out of the box with **Claude (`claude.ai`, Claude Desktop, Claude Code)**, **ChatGPT & OpenAI Codex**, **Google Gemini & Antigravity**, **Cursor**, **Windsurf**, and any **Model Context Protocol (MCP)** or `agentskills.io`-compatible agent. You can install via `npx skills add anishpatelyaadada/market-pilot`, upload ready-made `.zip` bundles from GitHub Releases, or connect the stdio / Streamable HTTP MCP server.

### What do the 13 built-in MCP and Python 3 tools do?
LLMs frequently miscount character/byte limits, guess ROAS/CAC math, or emit malformed JSON-LD. MarketPilot's 13 deterministic tools run locally via Node.js or Python 3 (standard library only) to calculate **e-commerce break-even ROAS & discount margin impact**, **local business lead-to-job ROI & max CPL**, **B2B CAC/LTV payback**, **A/B test statistical significance**, **Google RSA / Meta / Amazon 249-byte copy limits**, **email spam-trigger scores**, **`LocalBusiness` / `Product` / `FAQPage` JSON-LD**, **`llms.txt` files**, **UTM links**, and **30-day CSV content calendars**.

### Does MarketPilot work for local small businesses, e-commerce stores, and B2B agencies?
Yes. Start with `/mp-brand-voice-dna` to calibrate tone, budget, and channel mix to your exact business scale, or install a focused pack (`--pack local` for neighborhood shops/clinics/trades, `--pack ecommerce` for Shopify/WooCommerce/Amazon DTC brands, `--pack b2b` for startups/agencies/enterprise, or `--pack all` for all 30 skills).

### Is MarketPilot free, open-source, and safe for business teams?
Yes. MarketPilot is **100% free and MIT-licensed**, uses **zero third-party npm or PyPI dependencies** (Python 3 and Node.js standard libraries only), collects zero hidden telemetry, and runs automated CI validation, **CodeQL security scanning**, and **Sigstore Cosign** verification.

---

## Community & Policies

- **Interactive Skill Directory:** [MarketPilot Studio Web App](https://anishpatelyaadada.github.io/market-pilot/) ([`llms.txt`](https://anishpatelyaadada.github.io/market-pilot/llms.txt))
- **Sponsor the Project:** [GitHub Sponsors](https://github.com/sponsors/anishpatelyaadada)
- **Bugs & Skill Requests:** [GitHub Issues](https://github.com/anishpatelyaadada/market-pilot/issues)
- **Releases & `.zip` Packs:** [GitHub Releases](https://github.com/anishpatelyaadada/market-pilot/releases)
- **Contributing Guide:** [CONTRIBUTING.md](./CONTRIBUTING.md)
- **Code of Conduct:** [CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md)
- **Security Policy:** [SECURITY.md](./SECURITY.md)

---

## License

MIT — see [LICENSE](./LICENSE).
