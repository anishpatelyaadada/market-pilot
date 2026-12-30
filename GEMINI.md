# MarketPilot — Gemini & Antigravity Instructions (`GEMINI.md`)

See [AGENTS.md](./AGENTS.md) for the full repository contract.

## Gemini & Antigravity Quick Notes
- Canonical skills live in `./skills/<skill-name>/SKILL.md` and are registered for automatic workspace discovery in `.agents/skills.json` and `gemini-extension.json`.
- To install all 24 skills into `~/.gemini/skills/` or `~/.agents/skills/`, run:
  ```bash
  python3 scripts/install_local.py --target gemini
  python3 scripts/install_local.py --target agents
  ```
- To generate drag-and-drop `.zip` files for **Gemini Web / App → Customize → Skills**, run:
  ```bash
  python3 scripts/package_zips.py
  ```
- Always prefer executing the bundled Python scripts under `skills/<name>/scripts/` for schema generation, character linting, email audits, calendar CSVs, and ROAS/A-B math.
