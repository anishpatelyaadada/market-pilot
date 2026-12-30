# Claude Integration (`.claude/`)

MarketPilot works with **Claude Code**, **Claude Desktop**, and **Claude.ai**.

## Install Locally into Claude Code (`~/.claude/skills/`)

```bash
# Install all 24 skills
python3 scripts/install_local.py --target claude

# Or install a focused pack
python3 scripts/install_local.py --target claude --pack local
python3 scripts/install_local.py --target claude --pack ecommerce
```

Or via the universal CLI:
```bash
npx skills add anishpatelyaadada/market-pilot
```

## Upload to Claude.ai / Claude Desktop
1. Build uploadable `.zip` archives:
   ```bash
   python3 scripts/package_zips.py
   ```
2. Open **Settings → Customize → Skills** (or **Capabilities → Skills**).
3. Upload any individual skill archive from `dist/zips/<skill-name>.zip` (each archive is rooted at `<skill-name>/SKILL.md`).
