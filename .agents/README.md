# Universal Agent Skills Integration (`.agents/`)

`.agents/skills.json` registers all 24 canonical skills stored in `../skills/` for Antigravity and Agent Skills-compatible clients without duplicating files.

To copy skills into your personal global `.agents/skills/` directory:

```bash
python3 scripts/install_local.py --target agents
```
