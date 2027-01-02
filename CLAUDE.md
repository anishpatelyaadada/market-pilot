# MarketPilot — Claude Instructions (`CLAUDE.md`)

See [AGENTS.md](./AGENTS.md) for the full repository contract.

## Claude Code Quick Notes
- Canonical skills live in `./skills/mp-*/SKILL.md` (type `/mp-` in Claude Code to list all 30 MarketPilot skills together).
- Plugin & marketplace definitions live in `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json`. Both intentionally omit a static `version` field so Claude Code tracks the live `main` commit SHA and never gets stuck on a stale cached version.
- **Keep Claude Code automatically synced with `main`:**
  1. Add marketplace: `claude plugin marketplace add anishpatelyaadada/market-pilot`
  2. Install plugin: `claude plugin install market-pilot@market-pilot`
  3. Enable background updates inside Claude Code: `/plugin` → **Marketplaces** → **`market-pilot`** → **Enable auto-update**
  4. Force an immediate refresh anytime:
     ```bash
     claude plugin marketplace update market-pilot
     claude plugin update market-pilot@market-pilot
     ```
     Then run `/reload-plugins` in Claude Code.
- Or install/update directly into `~/.claude/skills/`:
  ```bash
  npx -y github:anishpatelyaadada/market-pilot update --target claude
  python3 scripts/install_local.py --target claude --pack all        # All 30 skills
  python3 scripts/install_local.py --target claude --pack local      # Mom-and-pop & local business
  python3 scripts/install_local.py --target claude --pack ecommerce  # E-commerce & DTC stores
  python3 scripts/install_local.py --target claude --pack b2b        # B2B, agency & enterprise
  ```
- Connect live MCP tools: `claude mcp add market-pilot -- npx -y github:anishpatelyaadada/market-pilot mcp`
