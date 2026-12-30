# MarketPilot — Gemini & Antigravity Instructions (`GEMINI.md`)

See [AGENTS.md](./AGENTS.md) for the full repository contract.

## Gemini & Antigravity Quick Notes
- All 30 canonical `mp-*` skills live in `./skills/` and are registered automatically via `.agents/skills.json` and `gemini-extension.json`.
- Type `/mp-` or `mp-` to surface all 30 MarketPilot skills together.
- Install locally into `~/.gemini/skills/` or `~/.agents/skills/`:
  ```bash
  python3 scripts/install_local.py --target gemini --pack all
  python3 scripts/install_local.py --target agents --pack all
  ```
- Connect live MCP tools: `gemini mcp add market-pilot npx -y github:anishpatelyaadada/market-pilot mcp`
