# Gemini & Antigravity Integration (`.gemini/`)

MarketPilot ships with `gemini-extension.json`, `GEMINI.md`, and `.agents/skills.json` for native discovery in **Gemini CLI**, **Antigravity**, and **Gemini Web / App**.

## Install Locally into Gemini (`~/.gemini/skills/`)

```bash
# Install all 24 skills
python3 scripts/install_local.py --target gemini

# Or install a focused pack
python3 scripts/install_local.py --target gemini --pack local
python3 scripts/install_local.py --target gemini --pack ecommerce
```

## Upload to Gemini Web / App
1. Build uploadable `.zip` archives:
   ```bash
   python3 scripts/package_zips.py
   ```
2. Open **Sidebar → Customize → Skills → Upload**.
3. Select any skill archive from `dist/zips/<skill-name>.zip`.
