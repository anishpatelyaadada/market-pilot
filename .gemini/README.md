# Gemini & Antigravity Integration (`.gemini/`)

MarketPilot ships with `gemini-extension.json`, `GEMINI.md`, and `.agents/skills.json` for native discovery in **Gemini CLI**, **Antigravity**, and **Gemini Web / App**.

## Install & Sync Locally into Gemini / Antigravity

```bash
# Universal CLI (all 30 skills)
npx skills add anishpatelyaadada/market-pilot

# Zero-clone installer / updater
npx -y github:anishpatelyaadada/market-pilot install --target gemini --pack all
npx -y github:anishpatelyaadada/market-pilot update --target gemini
# Focused packs: --pack local | --pack ecommerce | --pack b2b
```

## Upload to Gemini Web / App
1. Download the latest auto-synced `.zip` archives from **[GitHub Releases](https://github.com/anishpatelyaadada/market-pilot/releases/latest)** (rebuilt automatically on every merge to `main`), or run `python3 scripts/package_zips.py`.
2. Open **Sidebar → Customize → Skills → Upload**.
3. Select any skill archive (`mp-*.zip`).
