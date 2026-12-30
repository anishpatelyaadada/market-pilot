# MarketPilot — Claude Instructions (`CLAUDE.md`)

See [AGENTS.md](./AGENTS.md) for the full repository contract.

## Claude Quick Notes
- Canonical skills live in `./skills/mp-*/SKILL.md` (type `/mp-` in Claude Code to list all 30 MarketPilot skills together).
- Plugin & marketplace definitions live in `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json`.
- Install locally into `~/.claude/skills/`:
  ```bash
  python3 scripts/install_local.py --target claude --pack all        # All 30 skills
  python3 scripts/install_local.py --target claude --pack local      # Mom-and-pop & local business
  python3 scripts/install_local.py --target claude --pack ecommerce  # E-commerce & DTC stores
  python3 scripts/install_local.py --target claude --pack b2b        # B2B, agency & enterprise
  ```
- Connect live MCP tools: `claude mcp add market-pilot -- npx -y github:anishpatelyaadada/market-pilot mcp`
