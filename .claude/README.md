# Claude Integration (`.claude/`)

MarketPilot works with **Claude Code**, **Claude Desktop**, and **Claude.ai**.

## Install & Auto-Sync in Claude Code

### Option 1 — Plugin Marketplace (Tracks Every `main` Commit)
```bash
claude plugin marketplace add anishpatelyaadada/market-pilot
claude plugin install market-pilot@market-pilot
```

Enable automatic background updates inside Claude Code:
1. Run `/plugin` → **Marketplaces** → select **`market-pilot`** → **Enable auto-update**.
2. To sync immediately at any time:
   ```bash
   claude plugin marketplace update market-pilot
   claude plugin update market-pilot@market-pilot
   ```
   Then run `/reload-plugins` inside your Claude Code session.

*(MarketPilot intentionally omits a static `version` field from `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json` per Claude Code's marketplace guidelines so Claude Code compares the live `main` commit SHA and always pulls the latest merged code.)*

### Option 2 — Local Skills Directory (`~/.claude/skills/`)
```bash
# Universal CLI (all 30 skills)
npx skills add anishpatelyaadada/market-pilot

# Or zero-clone installer / updater
npx -y github:anishpatelyaadada/market-pilot install --target claude --pack all
npx -y github:anishpatelyaadada/market-pilot update --target claude
# Focused packs: --pack local | --pack ecommerce | --pack b2b
```

## Upload to Claude.ai / Claude Desktop
1. Download the latest auto-synced `.zip` archives from **[GitHub Releases](https://github.com/anishpatelyaadada/market-pilot/releases/latest)** (rebuilt automatically on every merge to `main`), or run `python3 scripts/package_zips.py`.
2. Open **Settings → Customize → Skills** (or **Capabilities → Skills**).
3. Upload any `mp-*.zip` archive (each archive is rooted at `mp-<skill>/SKILL.md`).
