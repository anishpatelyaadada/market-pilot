<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/logo-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="docs/assets/logo-light.svg">
    <img alt="MarketPilot — Local Business & E-Commerce AI Skills" src="docs/assets/logo-light.svg" width="380">
  </picture>
</p>

<p align="center">
  <a href="https://skills.sh/anishpatelyaadada/market-pilot"><img src="https://img.shields.io/endpoint?style=flat-square&url=https%3A%2F%2Fskills.sh%2Fapi%2Fbadge%2Fanishpatelyaadada%2Fmarket-pilot" alt="Skills downloads"></a>
  <img src="https://img.shields.io/badge/skills-24%20mp--*%20modular-38BDF8?style=flat-square" alt="24 Modular Skills">
  <img src="https://img.shields.io/badge/MCP-stdio%20%2B%20HTTP-34D399?style=flat-square" alt="MCP Ready">
  <img src="https://img.shields.io/badge/works%20with-Claude%20%7C%20ChatGPT%20%7C%20Gemini-818CF8?style=flat-square" alt="Claude ChatGPT Gemini">
  <img src="https://img.shields.io/badge/runtime-Python%203%20%7C%20Node%2018%2B-F59E0B?style=flat-square" alt="Python 3 and Node 18+">
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue?style=flat-square" alt="MIT License"></a>
</p>

<p align="center"><b>24 open-source AI marketing skills + zero-dependency MCP server &amp; Python 3 tools built specifically for local businesses and e-commerce stores.</b></p>

<p align="center">Install once into <b>Claude</b>, <b>ChatGPT / Codex</b>, <b>Gemini / Antigravity</b>, or <b>Cursor</b>.</p>

<p align="center">
  <a href="https://github.com/anishpatelyaadada/market-pilot/releases/latest"><img src="docs/assets/btn-download-zip.svg" height="50" alt="Download .zip Pack"></a>&nbsp;&nbsp;
  <a href="#connect-via-mcp-one-click--custom-mcp"><img src="docs/assets/btn-connect-mcp.svg" height="50" alt="Connect via MCP"></a>
</p>

<p align="center">
  <a href="#how-to-install-on-each-ai-platform">Install Guide</a> ·
  <a href="#connect-via-mcp-one-click--custom-mcp">MCP Connect</a> ·
  <a href="#how-to-call-each-skill-mp--prefix">How to Call Skills</a> ·
  <a href="#the-24-skill-catalog">24-Skill Catalog</a> ·
  <a href="#bundled-python-3-tools">Python Tools</a>
</p>

<p align="center">
  <img src="docs/assets/hero-animated.svg" alt="MarketPilot animated workflow connecting Claude, ChatGPT, and Gemini to 24 Local Business and E-Commerce marketing skills" width="880">
</p>

---

## Why MarketPilot?

Most open-source AI marketing libraries are built for B2B SaaS startups—leaving **local businesses** (shops, restaurants, clinics, salons, home services) and **e-commerce stores** (Shopify, WooCommerce, Amazon, DTC brands) with generic copy prompts and zero deterministic tooling.

**MarketPilot** closes that gap with:
- **24 focused, non-generic `SKILL.md` playbooks** grounded in real local-pack SEO, review de-escalation, AI shopping visibility (GEO/AEO), Shopify/Amazon PDPs, cart recovery, Reels/TikTok retention scripts, WhatsApp/SMS commerce, and FTC/ad-policy compliance.
- **8 zero-dependency Python 3 utilities** bundled right inside the skills that need precision (JSON-LD schema builders, `llms.txt` generator, platform character/byte linters, email spam auditor, 30-day calendar CSV exporter, UTM builder, and ROAS / local lead ROI / A-B test calculators).
- **Native multi-platform structure** (`.claude-plugin/`, `.codex-plugin/`, `.cursor-plugin/`, `.gemini/`, `.agents/`, `gemini-extension.json`, `plugin.json`, `CLAUDE.md`, `GEMINI.md`, `AGENTS.md`).

---

## How to Install on Each AI Platform

MarketPilot follows the open **Agent Skills (`SKILL.md`)** standard and ships native manifests for every major AI client. Pick your platform below:

| Platform | Best Install Method | Time |
| :--- | :--- | :--- |
| **Claude (Web / Desktop)** | Upload `.zip` in **Settings → Customize → Skills** | ~1 min |
| **Claude Code (CLI)** | `npx skills add` or `python3 scripts/install_local.py --target claude` | ~15 sec |
| **ChatGPT (Web / Desktop)** | Upload `.zip` in **Skills** (or paste into a **ChatGPT Project**) | ~1 min |
| **OpenAI Codex (CLI)** | `npx skills add` or `python3 scripts/install_local.py --target codex` | ~15 sec |
| **Gemini (Web / App)** | Upload `.zip` in **Customize → Skills** (or paste into a **Gem**) | ~1 min |
| **Gemini CLI / Antigravity** | `npx skills add` or `python3 scripts/install_local.py --target gemini` | ~15 sec |
| **Cursor** | `npx skills add` or open repo directly (`.cursor-plugin/plugin.json`) | ~15 sec |

> **Zero-clone one-command install:** Run `npx -y github:anishpatelyaadada/market-pilot install --target all` (or `--pack local` / `--pack ecommerce`) to install directly without cloning!
> **One-click `.zip` packs (for Web & Desktop apps):** Download ready-made `.zip` archives directly from **[GitHub Releases](https://github.com/anishpatelyaadada/market-pilot/releases/latest)**, or build them locally with `python3 scripts/package_zips.py`.

---

## Connect via MCP (One-Click & Custom MCP)

MarketPilot ships a **zero-dependency Model Context Protocol (MCP) server** in both **Node.js** (`bin/market-pilot.mjs mcp`) and **Python 3** (`mcp/server.py`), plus an official [`server.json`](./server.json) for the MCP Registry.

Connecting MarketPilot via MCP gives Claude, ChatGPT/Codex, Gemini, Cursor, and Antigravity live access to **all 24 `mp-*` skills (Prompts + Resources)** AND **live deterministic marketing tools** (ROAS/margin calculator, local lead ROI, A/B z-test, copy character linter, email spam auditor, JSON-LD generators, `llms.txt`, UTM builder, and 30-day calendar exporter).

### One-Click & One-Command MCP Setup

| Client | One-Click / One-Command Connection |
| :--- | :--- |
| **Cursor (One-Click)** | [![Install MCP Server in Cursor](https://img.shields.io/badge/Cursor-One--Click%20Install%20MCP-0F172A?style=for-the-badge&logo=cursor&logoColor=white)](cursor://anysphere.cursor-deeplink/mcp/install?name=market-pilot&config=eyJjb21tYW5kIjoibnB4IiwiYXJncyI6WyIteSIsImdpdGh1YjphbmlzaHBhdGVseWFhZGFkYS9tYXJrZXQtcGlsb3QiLCJtY3AiXX0%3D) |
| **Claude Code** | `claude mcp add market-pilot -- npx -y github:anishpatelyaadada/market-pilot mcp` |
| **OpenAI Codex CLI** | `codex mcp add market-pilot -- npx -y github:anishpatelyaadada/market-pilot mcp` |
| **Gemini CLI** | `gemini mcp add market-pilot npx -y github:anishpatelyaadada/market-pilot mcp` |

### Custom MCP Config JSON (Claude Desktop, Antigravity, Cursor, Windsurf)

Add this block to your `claude_desktop_config.json` or `mcp_config.json` (**no git clone required**):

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

Or run the **Python 3 MCP server** from a local clone (exposes all 12 tools including JSON-LD, `llms.txt`, and calendar export):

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

### Remote Custom MCP Connector (Claude Web / ChatGPT Custom Connectors)

To connect from **Claude.ai** or **ChatGPT Web** (Settings → Connectors → Add Custom MCP), host the built-in Streamable HTTP endpoint anywhere that runs Python 3 (Render, Railway, Fly.io, Cloud Run, or a VPS):

```bash
python3 mcp/server.py --http --host 0.0.0.0 --port 8787
# Health check: GET  https://your-domain.com/health
# MCP endpoint: POST https://your-domain.com/mcp
```

Then paste `https://your-domain.com/mcp` into Claude or ChatGPT's **Add Custom Connector** dialog.

### Publishing & Automated Releases (Like HyperFrames)
- **GitHub Releases (`.github/workflows/release.yml`):** Tagging a release (`git tag v2.0.0 && git push --tags`) or triggering the workflow automatically validates all 24 skills, builds all POSIX `.zip` files, and attaches them to the GitHub Release for one-click download.
- **Official MCP Registry (`.github/workflows/publish-mcp-registry.yml`):** Bumping `version` in [`server.json`](./server.json) on `main` (or running `workflow_dispatch`) publishes `io.github.anishpatelyaadada/market-pilot` via GitHub Actions OIDC.
- **skills.sh Discovery:** Anyone running `npx skills add anishpatelyaadada/market-pilot` automatically indexes MarketPilot on `skills.sh`.

---

### 1. Claude (Claude.ai, Claude Desktop & Claude Code)

#### A. Claude.ai & Claude Desktop (No Terminal Required After Packaging)
1. Generate uploadable archives with `python3 scripts/package_zips.py` (outputs to `dist/zips/<skill-name>.zip`).
2. In Claude, open **Settings → Capabilities** and make sure **Code execution and file creation** / **Skills** are enabled.
3. Go to **Settings → Customize → Skills** (or **Plugins / Skills**).
4. Click **Add / Upload skill** and upload any `.zip` from `dist/zips/` (for example, `dist/zips/mp-google-business-profile.zip` or `dist/zips/mp-ecommerce-pdp-optimizer.zip`).
5. Toggle the skill **On**. Claude will now load it automatically whenever your prompt matches.

#### B. Claude Code (CLI)
Install all 24 skills in one command:
```bash
npx skills add anishpatelyaadada/market-pilot
```
Or install a single skill:
```bash
npx skills add anishpatelyaadada/market-pilot --skill mp-google-business-profile
```
Or clone and install into `~/.claude/skills/` by business focus:
```bash
git clone https://github.com/anishpatelyaadada/market-pilot.git
cd market-pilot
python3 scripts/install_local.py --target claude --pack all        # All 24 skills
python3 scripts/install_local.py --target claude --pack local      # 16 local-business skills
python3 scripts/install_local.py --target claude --pack ecommerce  # 18 e-commerce skills
```

---

### 2. ChatGPT & OpenAI Codex

#### A. ChatGPT Web & Desktop (Skills Tab)
1. Run `python3 scripts/package_zips.py` to create `dist/zips/<skill-name>.zip`.
2. Open ChatGPT and navigate to **Skills** in the sidebar (or **Settings → Skills**).
3. Click **Add / Create → Upload from your computer** and select the `.zip` archive (or `SKILL.md`) for the skill you want.
4. Repeat for any additional skills from `dist/zips/` (or upload `dist/market-pilot-router.zip` as your main marketing router).

#### B. ChatGPT Projects or Custom GPTs (Fallback for Any Plan)
If your workspace plan does not show the **Skills** uploader:
1. Create a new **ChatGPT Project** (e.g., *"My Store Marketing"*) or **Custom GPT**.
2. Copy the contents of [`SKILL.md`](./SKILL.md) (or any specific `skills/<name>/SKILL.md`) into **Instructions**.
3. Upload your filled [`references/brand-profile-template.md`](./references/brand-profile-template.md) and any scripts from `skills/<name>/scripts/` into **Project Files** / **Knowledge**.

#### C. OpenAI Codex (CLI)
```bash
npx skills add anishpatelyaadada/market-pilot
# Or install directly into ~/.codex/skills/:
python3 scripts/install_local.py --target codex --pack all
```

---

### 3. Gemini & Google Antigravity

#### A. Gemini Web & Mobile/Desktop App
1. Run `python3 scripts/package_zips.py` to generate `dist/zips/<skill-name>.zip`.
2. In Gemini, open the left sidebar → **Customize → Skills**.
3. Click **Create / Upload** and select your chosen `.zip` archive from `dist/zips/`.
4. *(Gem Alternative)*: Create a new **Gem**, paste any `skills/<name>/SKILL.md` into **Instructions**, and attach [`references/brand-profile-template.md`](./references/brand-profile-template.md) as a knowledge file.

#### B. Gemini CLI & Google Antigravity
MarketPilot includes native [`gemini-extension.json`](./gemini-extension.json), [`GEMINI.md`](./GEMINI.md), and [`.agents/skills.json`](./.agents/skills.json) discovery files:
```bash
# Universal CLI
npx skills add anishpatelyaadada/market-pilot

# Or install locally into ~/.gemini/skills/ and ~/.agents/skills/
python3 scripts/install_local.py --target gemini --pack all
python3 scripts/install_local.py --target agents --pack all
```
*(If you open this repository directly as a workspace in Antigravity, all 24 skills are discovered automatically via `.agents/skills.json`.)*

---

### 4. Cursor & Other Agent-Skills Clients

MarketPilot ships with [`.cursor-plugin/plugin.json`](./.cursor-plugin/plugin.json) and universal [`plugin.json`](./plugin.json):
```bash
# Install via universal skills CLI
npx skills add anishpatelyaadada/market-pilot

# Or install into every supported local agent directory at once (~/.claude, ~/.gemini, ~/.codex, ~/.agents)
python3 scripts/install_local.py --target all
```

---

### 5. Verify Your Installation

After installing on any platform, start a new chat and test with a quick prompt:
> *"Using `mp-brand-voice-dna`, interview me in 5 questions to build a 1-page brand voice profile for my [local business / online store]."*

Or test a Python-powered skill directly:
> *"Use `mp-ecommerce-local-profit-math` to check if a 15% discount on our $85 AOV / $24 COGS / $8 shipping product is profitable."*

---

## How to Call Each Skill (`mp-` Prefix)

Every skill in this repository uses the **`mp-` prefix** (`mp-google-business-profile`, `mp-ecommerce-pdp-optimizer`, `mp-cart-checkout-recovery`, etc.).

**Why `mp-`?** When you type **`/mp-`** or **`mp-`** in your AI assistant's prompt box or slash-command menu, **all 24 MarketPilot skills instantly filter together in one list**—making them easy to find and preventing name clashes with other installed skill packs.

### Calling Syntax by Platform

| AI Platform | Direct Skill Call | Natural Language / Auto-Trigger |
| :--- | :--- | :--- |
| **Claude Code (CLI)** | `/mp-google-business-profile` *(type `/mp-` for autocomplete)* | `"Optimize my Google Business Profile for my Austin bakery"` |
| **Claude.ai / Desktop** | `"Use mp-google-business-profile to ..."` | Describe your marketing task—Claude auto-loads the matching `mp-*` skill |
| **ChatGPT Web / Desktop** | `"Use mp-ecommerce-pdp-optimizer to ..."` | Describe your task—ChatGPT triggers the matching `mp-*` skill from its description |
| **OpenAI Codex (CLI)** | `$mp-ecommerce-pdp-optimizer` or `/mp-ecommerce-pdp-optimizer` | `"Rewrite my Shopify product page with Product JSON-LD"` |
| **Gemini CLI / Antigravity** | `/mp-geo-ai-shopping-visibility` *(type `/mp-` for autocomplete)* | `"Generate an llms.txt file for my online coffee store"` |
| **Gemini Web / App** | `"Use mp-short-form-reels-tiktok to ..."` | Describe your task—Gemini loads the matching `mp-*` skill |
| **Cursor** | `/mp-storefront-landing-cro` | `"Audit our mobile homepage copy for CRO leaks"` |

### Chaining Multiple Skills in One Prompt
You can combine 2–3 `mp-` skills in a single request for an end-to-end campaign:
> *"First run `mp-brand-voice-dna` on our shop notes, then use `mp-google-business-profile` for 4 weekly posts, and run `mp-ad-policy-ftc-compliance` before finalizing."*

### Complete 24-Skill Quick-Call Cheat Sheet

| Slash / Skill Call | Ready-to-Paste Example Prompt |
| :--- | :--- |
| `/mp-brand-voice-dna` | *"Use `mp-brand-voice-dna` to interview me in 5 questions and build our 1-page brand voice guide."* |
| `/mp-customer-review-voc-miner` | *"Use `mp-customer-review-voc-miner` on these 30 Google/Shopify reviews to pull top hooks and objections."* |
| `/mp-competitor-store-audit` | *"Use `mp-competitor-store-audit` to compare our store against these 2 rival stores and find 3 positioning gaps."* |
| `/mp-google-business-profile` | *"Use `mp-google-business-profile` to write our 750-char GBP description, services, Q&As, and 4 weekly posts."* |
| `/mp-review-reputation-manager` | *"Use `mp-review-reputation-manager` to draft calm replies to these 1-star and 5-star reviews plus a post-visit SMS ask."* |
| `/mp-local-seo-pages-schema` | *"Use `mp-local-seo-pages-schema` to write our Austin emergency plumbing page and generate LocalBusiness JSON-LD."* |
| `/mp-local-promo-event-campaigns` | *"Use `mp-local-promo-event-campaigns` to plan a slow-Tuesday neighborhood promo with flyer, GBP, and Nextdoor copy."* |
| `/mp-appointment-booking-followups` | *"Use `mp-appointment-booking-followups` to write our missed-call text-back, 5-touch quote follow-up, and reminders."* |
| `/mp-hyperlocal-paid-ads` | *"Use `mp-hyperlocal-paid-ads` to write Meta + Google RSA local ads within 10 miles of Plano and lint every char limit."* |
| `/mp-ecommerce-pdp-optimizer` | *"Use `mp-ecommerce-pdp-optimizer` to rewrite this Shopify PDP and generate Product + Offer + FAQ JSON-LD."* |
| `/mp-amazon-marketplace-listing` | *"Use `mp-amazon-marketplace-listing` to write our Amazon title, 5 bullets, A+ outline, and 249-byte backend terms."* |
| `/mp-geo-ai-shopping-visibility` | *"Use `mp-geo-ai-shopping-visibility` to build our `llms.txt` file and 6 citation-ready FAQ blocks for AI search."* |
| `/mp-cart-checkout-recovery` | *"Use `mp-cart-checkout-recovery` to build a 4-touch abandoned checkout email + SMS flow without discounting Email 1."* |
| `/mp-post-purchase-retention-flows` | *"Use `mp-post-purchase-retention-flows` to write our post-purchase welcome, care guide, review ask, and win-back flow."* |
| `/mp-bundle-offer-pricing-architect` | *"Use `mp-bundle-offer-pricing-architect` to design 3 AOV-boosting product bundles and a free-shipping threshold."* |
| `/mp-short-form-reels-tiktok` | *"Use `mp-short-form-reels-tiktok` to script 3 before/after Reels/TikTok videos with 3 testable 0–3s hooks each."* |
| `/mp-ugc-creator-briefs` | *"Use `mp-ugc-creator-briefs` to create a creator outreach DM, 8-clip shot list, 3-hook script, and usage-rights checklist."* |
| `/mp-content-repurposing-engine` | *"Use `mp-content-repurposing-engine` to turn this customer story into 8 assets (Reels, Carousel, Email, GBP, SMS, X)."* |
| `/mp-whatsapp-sms-commerce` | *"Use `mp-whatsapp-sms-commerce` to write a TCPA-compliant VIP early-access drop and back-in-stock WhatsApp/SMS flow."* |
| `/mp-social-calendar-campaign-kit` | *"Use `mp-social-calendar-campaign-kit` to export a 30-day May content calendar as CSV for our local coffee shop."* |
| `/mp-storefront-landing-cro` | *"Use `mp-storefront-landing-cro` to audit our mobile homepage copy, score all 7 CRO areas, and rewrite the hero."* |
| `/mp-email-deliverability-copy-qa` | *"Use `mp-email-deliverability-copy-qa` to write our spring promo email and run the Python spam-trigger audit."* |
| `/mp-ad-policy-ftc-compliance` | *"Use `mp-ad-policy-ftc-compliance` to audit these 5 Meta skincare ads and influencer scripts for policy/FTC risks."* |
| `/mp-ecommerce-local-profit-math` | *"Use `mp-ecommerce-local-profit-math` to compute break-even ROAS at 15% off, A/B test significance, and clean UTM links."* |

*(Not sure which skill to pick? Call `/market-pilot` or ask `"Use market-pilot to pick the best workflow for ..."` and the root router will select the right `mp-*` skill automatically.)*

---

## The 24-Skill Catalog

### 1. Foundation & Brand Intelligence (3 Skills)
| Skill | Focus | What It Delivers |
| :--- | :--- | :--- |
| [`mp-brand-voice-dna`](./skills/mp-brand-voice-dna/SKILL.md) | Both | 1-page brand voice guide, ICP avatar, proof bank, anti-cliché rules |
| [`mp-customer-review-voc-miner`](./skills/mp-customer-review-voc-miner/SKILL.md) | Both | Mines raw Google/Yelp/Shopify/Amazon reviews into verbatim hooks & FAQs |
| [`mp-competitor-store-audit`](./skills/mp-competitor-store-audit/SKILL.md) | Both | Side-by-side local or rival store teardown + 30-day counter-attack plan |

### 2. Local Business & Map-Pack Growth (6 Skills)
| Skill | Focus | What It Delivers |
| :--- | :--- | :--- |
| [`mp-google-business-profile`](./skills/mp-google-business-profile/SKILL.md) | Local | GBP categories, 750-char description, services, 4 weekly posts, Q&As |
| [`mp-review-reputation-manager`](./skills/mp-review-reputation-manager/SKILL.md) | Local + E-Com | 1–5 star replies with de-escalation rules + compliant review-ask SMS/QR kit |
| [`mp-local-seo-pages-schema`](./skills/mp-local-seo-pages-schema/SKILL.md) | Local · 🐍 Python | Localized service-area pages + `LocalBusiness` & `FAQPage` JSON-LD generator |
| [`mp-local-promo-event-campaigns`](./skills/mp-local-promo-event-campaigns/SKILL.md) | Local | Margin-safe promos, print flyers, Nextdoor posts & neighbor partner pitches |
| [`mp-appointment-booking-followups`](./skills/mp-appointment-booking-followups/SKILL.md) | Local | Missed-call text-back, 5-touch estimate follow-ups & no-show reminders |
| [`mp-hyperlocal-paid-ads`](./skills/mp-hyperlocal-paid-ads/SKILL.md) | Local · 🐍 Python | Geo-targeted Meta, Google RSA & Nextdoor ads + strict character linter |

### 3. E-Commerce & AI Shopping Visibility / GEO (6 Skills)
| Skill | Focus | What It Delivers |
| :--- | :--- | :--- |
| [`mp-ecommerce-pdp-optimizer`](./skills/mp-ecommerce-pdp-optimizer/SKILL.md) | E-Com · 🐍 Python | High-converting Shopify/DTC PDPs + `Product`/`Offer`/`FAQ` JSON-LD generator |
| [`mp-amazon-marketplace-listing`](./skills/mp-amazon-marketplace-listing/SKILL.md) | E-Com · 🐍 Python | Amazon/Etsy/Walmart titles, 5 bullets, A+ wireframe & 249-byte backend linter |
| [`mp-geo-ai-shopping-visibility`](./skills/mp-geo-ai-shopping-visibility/SKILL.md) | Both · 🐍 Python | ChatGPT/Gemini/Perplexity citation optimization + `llms.txt` generator |
| [`mp-cart-checkout-recovery`](./skills/mp-cart-checkout-recovery/SKILL.md) | E-Com | Margin-smart 4-touch abandoned checkout + browse abandonment flows |
| [`mp-post-purchase-retention-flows`](./skills/mp-post-purchase-retention-flows/SKILL.md) | E-Com | Anti-remorse welcome, delivery check-ins, replenishment & win-back flows |
| [`mp-bundle-offer-pricing-architect`](./skills/mp-bundle-offer-pricing-architect/SKILL.md) | Both | AOV bundles, free-shipping thresholds, GWPs, tiered pricing & BFCM plans |

### 4. Short-Form Video, Social, UGC & Messaging (5 Skills)
| Skill | Focus | What It Delivers |
| :--- | :--- | :--- |
| [`mp-short-form-reels-tiktok`](./skills/mp-short-form-reels-tiktok/SKILL.md) | Both | Timestamped 20–45s Reels/TikTok/Shorts scripts + 3 testable 0–3s hooks |
| [`mp-ugc-creator-briefs`](./skills/mp-ugc-creator-briefs/SKILL.md) | Both | Creator outreach DMs, filming shot lists, 3-hook ad scripts & usage rights |
| [`mp-content-repurposing-engine`](./skills/mp-content-repurposing-engine/SKILL.md) | Both | 1 pillar asset → 8 channel-native deliverables without voice dilution |
| [`mp-whatsapp-sms-commerce`](./skills/mp-whatsapp-sms-commerce/SKILL.md) | Both | Compliant WhatsApp Business & SMS VIP drops, restock alerts & DM scripts |
| [`mp-social-calendar-campaign-kit`](./skills/mp-social-calendar-campaign-kit/SKILL.md) | Both · 🐍 Python | Campaign brief, 3-phase launch playbook & 30-day CSV/Markdown calendar exporter |

### 5. Conversion, Compliance & Profit Math (4 Skills)
| Skill | Focus | What It Delivers |
| :--- | :--- | :--- |
| [`mp-storefront-landing-cro`](./skills/mp-storefront-landing-cro/SKILL.md) | Both | 7-point mobile CRO scorecard, top 5 quick wins & rewritten hero block |
| [`mp-email-deliverability-copy-qa`](./skills/mp-email-deliverability-copy-qa/SKILL.md) | Both · 🐍 Python | Email campaign copywriter + spam-trigger, length & deliverability auditor |
| [`mp-ad-policy-ftc-compliance`](./skills/mp-ad-policy-ftc-compliance/SKILL.md) | Both | Meta/Google/TikTok policy, FTC pricing/review, TCPA SMS & AI disclosure audit |
| [`mp-ecommerce-local-profit-math`](./skills/mp-ecommerce-local-profit-math/SKILL.md) | Both · 🐍 Python | Break-even ROAS, discount margin impact, local lead ROI, A/B math & UTM builder |

---

## Bundled Python 3 Tools

All Python scripts use the **Python 3 standard library only** (`pip install` not required):

```bash
# 1. Validate all 24 SKILL.md files + links and refresh skills-manifest.json
python3 scripts/validate_skills.py --write-manifest

# 2. Build clean POSIX-safe .zip archives for Claude, ChatGPT & Gemini
python3 scripts/package_zips.py

# 3. Calculate e-commerce break-even ROAS & 15%-discount margin impact
python3 skills/mp-ecommerce-local-profit-math/scripts/growth_math.py ecom-margin \
  --aov 85 --cogs 24 --shipping 8 --discount-pct 15

# 4. Calculate local service ad ROI & max break-even Cost Per Lead
python3 skills/mp-ecommerce-local-profit-math/scripts/growth_math.py local-roi \
  --avg-job 450 --gross-margin-pct 65 --close-rate-pct 35 --ad-spend 1500 --leads 40

# 5. Generate valid LocalBusiness JSON-LD schema
python3 skills/mp-local-seo-pages-schema/scripts/schema_gen.py local-business \
  --name "Summit Plumbing Co" --type Plumber --url "https://example.com" \
  --phone "+1-512-555-0199" --street "120 Main St" --city "Austin" --region "TX" --postal "78701"

# 6. Audit an email subject, preview text, and body for spam triggers
python3 skills/mp-email-deliverability-copy-qa/scripts/email_audit.py \
  --subject "Spring bundle restocked" --preview "Free US shipping over $60 through Sunday." \
  --body "Hi Alex, Our Trail Kit is back in stock with 30-day free exchanges."

# 7. Export a 30-day local or e-commerce content calendar as CSV
python3 skills/mp-social-calendar-campaign-kit/scripts/calendar_export.py \
  --vertical local --start-date 2026-05-01 --days 30 --theme "Spring Tune-Up Special" --format csv
```

---

## Multi-Platform Architecture

```text
market-pilot/
├── README.md                    # Animated SVG hero, badges & 24-skill catalog
├── SKILL.md                     # Root suite router skill
├── AGENTS.md / CLAUDE.md / GEMINI.md
├── plugin.json                  # Universal agent-plugins.org manifest
├── gemini-extension.json        # Native Gemini extension manifest
├── skills-manifest.json         # Auto-generated SHA-256 skill registry
├── .claude/ & .claude-plugin/   # Claude Code & Marketplace bundles (all / local / ecommerce)
├── .codex-plugin/               # OpenAI Codex / ChatGPT plugin manifest
├── .cursor-plugin/              # Cursor plugin manifest
├── .gemini/ & .agents/          # Gemini CLI & Antigravity workspace discovery
├── docs/assets/                 # Dark/light logos & animated SVG hero
├── scripts/                     # validate_skills.py, package_zips.py, install_local.py
└── skills/                      # 24 self-contained local business & e-commerce skills
```

---

## Example Prompts

- *"Use `mp-google-business-profile` to rewrite my Austin dental clinic's GBP description, services, and 4 weekly posts."*
- *"Use `mp-ecommerce-pdp-optimizer` to rewrite this Shopify product page and output valid `Product` + `FAQPage` JSON-LD."*
- *"Use `mp-geo-ai-shopping-visibility` to generate an `llms.txt` file and 6 citation-ready FAQ blocks for my coffee roastery."*
- *"Use `mp-ecommerce-local-profit-math` to check whether a 20%-off BFCM sale on our $75 AOV / $22 COGS kit is profitable."*
- *"Use `mp-ad-policy-ftc-compliance` to audit these 5 Meta skincare ads before we launch."*
- *"Use `mp-short-form-reels-tiktok` to write 3 before/after Reels scripts for our mobile auto detailing shop with 3 hook variations."*

---

## Community & Policies

- **Bugs & Skill Requests:** [GitHub Issues](https://github.com/anishpatelyaadada/market-pilot/issues)
- **Releases & `.zip` Packs:** [GitHub Releases](https://github.com/anishpatelyaadada/market-pilot/releases)
- **Contributing Guide:** [CONTRIBUTING.md](./CONTRIBUTING.md)
- **Code of Conduct:** [CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md)
- **Security Policy:** [SECURITY.md](./SECURITY.md)

---

## License

MIT — see [LICENSE](./LICENSE).
