# Contributing to MarketPilot

Thank you for helping improve **MarketPilot** for local businesses and e-commerce stores!

## Ways to Contribute

- **Add a new `mp-*` skill** covering a real local business or e-commerce marketing workflow.
- **Improve existing skills** with sharper checklists, real platform limits, or edge-case compliance guardrails.
- **Add zero-dependency Python 3 or Node.js helpers** for deterministic marketing math, auditing, or schema generation.
- **Report bugs or broken platform instructions** via [GitHub Issues](https://github.com/anishpatelyaadada/market-pilot/issues).

---

## Adding a New Skill

Every skill in `skills/` must follow these strict standards so it works cleanly across Claude, ChatGPT/Codex, Gemini, Cursor, and Antigravity:

1. **Use the `mp-` prefix:** Place the skill in `skills/mp-<your-skill-name>/SKILL.md` (lowercase letters, digits, and hyphens only).
2. **Follow `agentskills.io` frontmatter strictly:**
   ```yaml
   ---
   name: mp-your-skill-name
   description: >-
     Clear third-person description of what the skill does and when an AI
     agent should trigger it (under 1024 characters).
   license: MIT
   compatibility: >-
     Works with Claude, ChatGPT, Gemini, and any Agent Skills compatible client.
   metadata:
     author: your-github-handle
     version: "2.0.0"
     category: local-business # foundation | local-business | ecommerce | social-video | conversion-ops
     vertical: local          # local | ecommerce | both
   ---
   ```
3. **Keep skills practical and verifiable:**
   - Include concrete steps, real platform limits, copy-pasteable output formats, and compliance guardrails.
   - Never fabricate metrics, customer reviews, or legal claims.
   - If adding helper scripts under `skills/mp-<name>/scripts/`, use **zero external dependencies** (Python 3 standard library only) so scripts run anywhere without `pip install`.
4. **Register the skill across platform manifests:**
   - `.claude-plugin/marketplace.json`
   - `.codex-plugin/plugin.json`
   - `.agents/skills.json`
   - `scripts/install_local.py` & `bin/market-pilot.mjs` (`PACKS`)
   - `SKILL.md` & `README.md`

---

## Local Verification Before Opening a PR

Run all checks locally before submitting your pull request:

```bash
# 1. Validate frontmatter, mp- prefix, and all Markdown links, and refresh skills-manifest.json
python3 scripts/validate_skills.py --write-manifest

# 2. Test POSIX .zip packaging
python3 scripts/package_zips.py

# 3. Verify Python and Node MCP servers start cleanly
echo '{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}' | python3 mcp/server.py
echo '{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}' | node bin/market-pilot.mjs mcp
```

## Pull Request Process

1. Fork the repository and create a descriptive feature branch (`feat/mp-my-skill` or `fix/gbp-limits`).
2. Keep PRs focused on a single skill, tool, or documentation improvement.
3. Ensure the **CI — Validate Skills, MCP & Packages** GitHub Action passes cleanly.
4. Follow our [Code of Conduct](./CODE_OF_CONDUCT.md).
