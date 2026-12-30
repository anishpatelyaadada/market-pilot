# MarketPilot (`market-pilot`)

> End-to-end business marketing skill for brand positioning, campaign planning, multi-channel copywriting, and content calendars—built on the open **Agent Skills (`SKILL.md`)** standard so you can install it once into **Claude**, **ChatGPT**, **Gemini**, and CLI/IDE agents.

---

## What MarketPilot Does

- **Brand Positioning & Voice Setup:** Interviews you (or reads your filled brand profile) so every deliverable matches your audience, offer, and tone.
- **Campaign & Launch Planning:** Generates 1-page campaign briefs, 3-phase launch playbooks, and multi-angle messaging tests.
- **Channel-Native Copywriting:** Writes ready-to-publish copy tailored to platform limits and conventions across **YouTube Shorts, Instagram Reels, TikTok, Facebook Reels, LinkedIn, X, Email, Paid Ads, and Landing Pages**.
- **Content Calendars & Repurposing:** Builds balanced weekly/monthly calendars and turns 1 core idea into 8 platform-native assets.
- **Pre-Publish QA Audits:** Scores existing drafts for brand fit, hook strength, clarity, platform limits, CTA focus, and factual safety—then delivers a clean rewrite.

---

## Install in Claude, ChatGPT, or Gemini

### Option 1: Universal CLI (Fastest for Claude Code, Codex, Gemini CLI, Antigravity & more)

```bash
npx skills add anishpatelyaadada/market-pilot
```

### Option 2: Upload `.zip` to Web / Desktop Apps

Download or package `market-pilot.zip` (containing `market-pilot/SKILL.md`, `references/`, and `assets/`), then install on your platform:

#### Claude (Claude Web & Desktop)
1. Open **Settings → Customize → Skills** (or **Capabilities → Skills**).
2. Click **Add / Upload skill**.
3. Upload `market-pilot.zip` (or select the `market-pilot/` folder).

#### ChatGPT (ChatGPT Web & Desktop)
1. Open **Skills** in the sidebar or **Settings → Skills**.
2. Click **Add / Upload from computer** and upload `market-pilot.zip` (or `SKILL.md`).
3. *(Alternative for ChatGPT Projects)*: Create a new **Project**, paste `SKILL.md` into **Project Instructions**, and upload the files from `references/` and `assets/templates/` as Project Files.

#### Gemini (Gemini Web & App)
1. Open the sidebar → **Customize → Skills**.
2. Click **Create / Upload** and select `market-pilot.zip` (or the `market-pilot/` skill folder).

---

## Repository Structure

```text
market-pilot/
├── SKILL.md                              # Core skill metadata & workflow instructions
├── README.md                             # Installation & usage guide
├── LICENSE                               # MIT License
├── references/
│   ├── brand-profile-template.md         # Reusable 1-page brand voice, ICP & proof profile
│   ├── channel-playbooks.md              # Platform specs, character limits & formatting rules
│   ├── copywriting-frameworks.md         # PAS, AIDA, BAB, Hook-Story-Offer, 4U, FAB, 1-to-8 repurposing
│   └── qa-checklist.md                   # Pre-publish brand, hook, limit & compliance rubric
└── assets/
    └── templates/
        ├── campaign-brief.md             # 1-page campaign plan template
        ├── content-calendar.md           # Weekly/monthly multi-channel content calendar
        ├── email-sequence.md             # Welcome, launch & re-engagement sequence blueprints
        └── launch-playbook.md            # 3-phase pre-launch, launch & post-launch playbook
```

---

## Customize for Your Business

For the sharpest, most consistent output:
1. Open [`references/brand-profile-template.md`](./references/brand-profile-template.md).
2. Fill in your business pitch, ICP, proof points, voice pillars, and banned words (or ask your AI: *"Interview me to fill out my MarketPilot brand profile"*).
3. Save your filled profile inside the skill folder before uploading (or paste it at the start of a chat).

---

## Example Prompts to Try

- *"Use MarketPilot to interview me and create our 1-page brand profile."*
- *"Plan a 2-week product launch campaign for our new scheduling app targeting solo creators."*
- *"Turn this blog post into a LinkedIn post, a 35-second Reels/Shorts script, an X thread, and a newsletter email."*
- *"Write a 5-email launch sequence with 3 subject line options per email."*
- *"Audit this landing page copy with the MarketPilot QA checklist and rewrite weak sections."*

---

## Build a Clean Uploadable `.zip`

Claude, ChatGPT, and Gemini expect the `.zip` archive to contain a single top-level `market-pilot/` folder with `SKILL.md` directly inside it (`market-pilot/SKILL.md`).

From the repository root:

**macOS / Linux:**
```bash
rm -rf dist && mkdir -p dist/market-pilot
cp -R SKILL.md references assets LICENSE dist/market-pilot/
(cd dist && zip -r market-pilot.zip market-pilot)
rm -rf dist/market-pilot
```

**Windows (PowerShell):**
```powershell
Remove-Item -Recurse -Force dist -ErrorAction SilentlyContinue
New-Item -ItemType Directory -Force -Path dist/market-pilot | Out-Null
Copy-Item -Recurse SKILL.md, references, assets, LICENSE -Destination dist/market-pilot/
Compress-Archive -Path dist/market-pilot -DestinationPath dist/market-pilot.zip -Force
Remove-Item -Recurse -Force dist/market-pilot
```

---

## License

MIT — see [LICENSE](./LICENSE).
