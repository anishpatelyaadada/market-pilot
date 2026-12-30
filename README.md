<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/logo-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="docs/assets/logo-light.svg">
    <img alt="MarketPilot — Local Business & E-Commerce AI Skills" src="docs/assets/logo-light.svg" width="380">
  </picture>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/skills-24%20modular-38BDF8?style=flat-square" alt="24 Modular Skills">
  <img src="https://img.shields.io/badge/focus-Local%20Business%20%26%20E--Commerce-34D399?style=flat-square" alt="Local Business and E-Commerce">
  <img src="https://img.shields.io/badge/works%20with-Claude%20%7C%20ChatGPT%20%7C%20Gemini-818CF8?style=flat-square" alt="Claude ChatGPT Gemini">
  <img src="https://img.shields.io/badge/python-3.10%2B%20zero--deps-F59E0B?style=flat-square" alt="Python 3 Zero Dependencies">
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue?style=flat-square" alt="MIT License"></a>
</p>

<p align="center"><b>24 open-source AI marketing skills + zero-dependency Python 3 tools built specifically for local businesses and e-commerce stores.</b></p>

<p align="center">Install once into <b>Claude</b>, <b>ChatGPT / Codex</b>, <b>Gemini / Antigravity</b>, or <b>Cursor</b>.</p>

<p align="center">
  <a href="#quick-install">Quick Install</a> ·
  <a href="#the-24-skill-catalog">24-Skill Catalog</a> ·
  <a href="#bundled-python-3-tools">Python Tools</a> ·
  <a href="#multi-platform-architecture">Platform Setup</a> ·
  <a href="#example-prompts">Example Prompts</a>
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

## Quick Install

| Method | Best For | Command / Steps |
| :--- | :--- | :--- |
| **Universal CLI** | Claude Code, Codex, Gemini CLI, Cursor, Antigravity | `npx skills add anishpatelyaadada/market-pilot` |
| **Single Skill CLI** | Installing just 1 skill | `npx skills add anishpatelyaadada/market-pilot --skill google-business-profile` |
| **Local Python Installer** | Installing all 24, `--pack local`, or `--pack ecommerce` | `python3 scripts/install_local.py --target all` |
| **Web / Desktop `.zip`** | Claude.ai, ChatGPT Web/Desktop, Gemini Web/App | `python3 scripts/package_zips.py` → upload any file from `dist/zips/` |

### Install by Platform

<details>
<summary><b>Claude (Claude.ai, Claude Desktop, Claude Code)</b></summary>

- **Claude Code CLI:**
  ```bash
  npx skills add anishpatelyaadada/market-pilot
  # Or clone & install locally:
  python3 scripts/install_local.py --target claude --pack all
  # Focused packs: --pack local | --pack ecommerce
  ```
- **Claude.ai / Claude Desktop:** Run `python3 scripts/package_zips.py`, open **Settings → Customize → Skills → Upload**, and select any `.zip` from `dist/zips/` (each archive is POSIX-safe and rooted at `<skill-name>/SKILL.md`).

</details>

<details>
<summary><b>ChatGPT & OpenAI Codex</b></summary>

- **Codex CLI:**
  ```bash
  npx skills add anishpatelyaadada/market-pilot
  # Or:
  python3 scripts/install_local.py --target codex
  ```
- **ChatGPT Web / Desktop:** Run `python3 scripts/package_zips.py`, open **Skills → Upload from computer**, and upload any `.zip` from `dist/zips/`. *(For ChatGPT Projects, paste `SKILL.md` into Project Instructions and attach any referenced files.)*

</details>

<details>
<summary><b>Gemini & Antigravity</b></summary>

- **Gemini CLI / Antigravity:**
  ```bash
  npx skills add anishpatelyaadada/market-pilot
  # Or install into ~/.gemini/skills/ and ~/.agents/skills/:
  python3 scripts/install_local.py --target gemini
  python3 scripts/install_local.py --target agents
  ```
- **Gemini Web / App:** Run `python3 scripts/package_zips.py`, open **Customize → Skills → Upload**, and select any `.zip` from `dist/zips/`.

</details>

---

## The 24-Skill Catalog

### 1. Foundation & Brand Intelligence (3 Skills)
| Skill | Focus | What It Delivers |
| :--- | :--- | :--- |
| [`brand-voice-dna`](./skills/brand-voice-dna/SKILL.md) | Both | 1-page brand voice guide, ICP avatar, proof bank, anti-cliché rules |
| [`customer-review-voc-miner`](./skills/customer-review-voc-miner/SKILL.md) | Both | Mines raw Google/Yelp/Shopify/Amazon reviews into verbatim hooks & FAQs |
| [`competitor-store-audit`](./skills/competitor-store-audit/SKILL.md) | Both | Side-by-side local or rival store teardown + 30-day counter-attack plan |

### 2. Local Business & Map-Pack Growth (6 Skills)
| Skill | Focus | What It Delivers |
| :--- | :--- | :--- |
| [`google-business-profile`](./skills/google-business-profile/SKILL.md) | Local | GBP categories, 750-char description, services, 4 weekly posts, Q&As |
| [`review-reputation-manager`](./skills/review-reputation-manager/SKILL.md) | Local + E-Com | 1–5 star replies with de-escalation rules + compliant review-ask SMS/QR kit |
| [`local-seo-pages-schema`](./skills/local-seo-pages-schema/SKILL.md) | Local · 🐍 Python | Localized service-area pages + `LocalBusiness` & `FAQPage` JSON-LD generator |
| [`local-promo-event-campaigns`](./skills/local-promo-event-campaigns/SKILL.md) | Local | Margin-safe promos, print flyers, Nextdoor posts & neighbor partner pitches |
| [`appointment-booking-followups`](./skills/appointment-booking-followups/SKILL.md) | Local | Missed-call text-back, 5-touch estimate follow-ups & no-show reminders |
| [`hyperlocal-paid-ads`](./skills/hyperlocal-paid-ads/SKILL.md) | Local · 🐍 Python | Geo-targeted Meta, Google RSA & Nextdoor ads + strict character linter |

### 3. E-Commerce & AI Shopping Visibility / GEO (6 Skills)
| Skill | Focus | What It Delivers |
| :--- | :--- | :--- |
| [`ecommerce-pdp-optimizer`](./skills/ecommerce-pdp-optimizer/SKILL.md) | E-Com · 🐍 Python | High-converting Shopify/DTC PDPs + `Product`/`Offer`/`FAQ` JSON-LD generator |
| [`amazon-marketplace-listing`](./skills/amazon-marketplace-listing/SKILL.md) | E-Com · 🐍 Python | Amazon/Etsy/Walmart titles, 5 bullets, A+ wireframe & 249-byte backend linter |
| [`geo-ai-shopping-visibility`](./skills/geo-ai-shopping-visibility/SKILL.md) | Both · 🐍 Python | ChatGPT/Gemini/Perplexity citation optimization + `llms.txt` generator |
| [`cart-checkout-recovery`](./skills/cart-checkout-recovery/SKILL.md) | E-Com | Margin-smart 4-touch abandoned checkout + browse abandonment flows |
| [`post-purchase-retention-flows`](./skills/post-purchase-retention-flows/SKILL.md) | E-Com | Anti-remorse welcome, delivery check-ins, replenishment & win-back flows |
| [`bundle-offer-pricing-architect`](./skills/bundle-offer-pricing-architect/SKILL.md) | Both | AOV bundles, free-shipping thresholds, GWPs, tiered pricing & BFCM plans |

### 4. Short-Form Video, Social, UGC & Messaging (5 Skills)
| Skill | Focus | What It Delivers |
| :--- | :--- | :--- |
| [`short-form-reels-tiktok`](./skills/short-form-reels-tiktok/SKILL.md) | Both | Timestamped 20–45s Reels/TikTok/Shorts scripts + 3 testable 0–3s hooks |
| [`ugc-creator-briefs`](./skills/ugc-creator-briefs/SKILL.md) | Both | Creator outreach DMs, filming shot lists, 3-hook ad scripts & usage rights |
| [`content-repurposing-engine`](./skills/content-repurposing-engine/SKILL.md) | Both | 1 pillar asset → 8 channel-native deliverables without voice dilution |
| [`whatsapp-sms-commerce`](./skills/whatsapp-sms-commerce/SKILL.md) | Both | Compliant WhatsApp Business & SMS VIP drops, restock alerts & DM scripts |
| [`social-calendar-campaign-kit`](./skills/social-calendar-campaign-kit/SKILL.md) | Both · 🐍 Python | Campaign brief, 3-phase launch playbook & 30-day CSV/Markdown calendar exporter |

### 5. Conversion, Compliance & Profit Math (4 Skills)
| Skill | Focus | What It Delivers |
| :--- | :--- | :--- |
| [`storefront-landing-cro`](./skills/storefront-landing-cro/SKILL.md) | Both | 7-point mobile CRO scorecard, top 5 quick wins & rewritten hero block |
| [`email-deliverability-copy-qa`](./skills/email-deliverability-copy-qa/SKILL.md) | Both · 🐍 Python | Email campaign copywriter + spam-trigger, length & deliverability auditor |
| [`ad-policy-ftc-compliance`](./skills/ad-policy-ftc-compliance/SKILL.md) | Both | Meta/Google/TikTok policy, FTC pricing/review, TCPA SMS & AI disclosure audit |
| [`ecommerce-local-profit-math`](./skills/ecommerce-local-profit-math/SKILL.md) | Both · 🐍 Python | Break-even ROAS, discount margin impact, local lead ROI, A/B math & UTM builder |

---

## Bundled Python 3 Tools

All Python scripts use the **Python 3 standard library only** (`pip install` not required):

```bash
# 1. Validate all 24 SKILL.md files + links and refresh skills-manifest.json
python3 scripts/validate_skills.py --write-manifest

# 2. Build clean POSIX-safe .zip archives for Claude, ChatGPT & Gemini
python3 scripts/package_zips.py

# 3. Calculate e-commerce break-even ROAS & 15%-discount margin impact
python3 skills/ecommerce-local-profit-math/scripts/growth_math.py ecom-margin \
  --aov 85 --cogs 24 --shipping 8 --discount-pct 15

# 4. Calculate local service ad ROI & max break-even Cost Per Lead
python3 skills/ecommerce-local-profit-math/scripts/growth_math.py local-roi \
  --avg-job 450 --gross-margin-pct 65 --close-rate-pct 35 --ad-spend 1500 --leads 40

# 5. Generate valid LocalBusiness JSON-LD schema
python3 skills/local-seo-pages-schema/scripts/schema_gen.py local-business \
  --name "Summit Plumbing Co" --type Plumber --url "https://example.com" \
  --phone "+1-512-555-0199" --street "120 Main St" --city "Austin" --region "TX" --postal "78701"

# 6. Audit an email subject, preview text, and body for spam triggers
python3 skills/email-deliverability-copy-qa/scripts/email_audit.py \
  --subject "Spring bundle restocked" --preview "Free US shipping over $60 through Sunday." \
  --body "Hi Alex, Our Trail Kit is back in stock with 30-day free exchanges."

# 7. Export a 30-day local or e-commerce content calendar as CSV
python3 skills/social-calendar-campaign-kit/scripts/calendar_export.py \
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

- *"Use `google-business-profile` to rewrite my Austin dental clinic's GBP description, services, and 4 weekly posts."*
- *"Use `ecommerce-pdp-optimizer` to rewrite this Shopify product page and output valid `Product` + `FAQPage` JSON-LD."*
- *"Use `geo-ai-shopping-visibility` to generate an `llms.txt` file and 6 citation-ready FAQ blocks for my coffee roastery."*
- *"Use `ecommerce-local-profit-math` to check whether a 20%-off BFCM sale on our $75 AOV / $22 COGS kit is profitable."*
- *"Use `ad-policy-ftc-compliance` to audit these 5 Meta skincare ads before we launch."*
- *"Use `short-form-reels-tiktok` to write 3 before/after Reels scripts for our mobile auto detailing shop with 3 hook variations."*

---

## License

MIT — see [LICENSE](./LICENSE).
