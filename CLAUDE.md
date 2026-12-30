# MarketPilot — Claude Instructions (`CLAUDE.md`)

See [AGENTS.md](./AGENTS.md) for the full repository contract.

## Claude Quick Notes
- Canonical skills live in `./skills/<skill-name>/SKILL.md`.
- Plugin & marketplace definitions live in `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json`.
- To install all 24 skills into your local Claude directory (`~/.claude/skills/`), run:
  ```bash
  python3 scripts/install_local.py --target claude
  ```
- To install only local business or only e-commerce skills:
  ```bash
  python3 scripts/install_local.py --target claude --pack local
  python3 scripts/install_local.py --target claude --pack ecommerce
  ```
- When editing skills or scripts, run `python3 scripts/validate_skills.py --write-manifest` before committing.
