# MarketPilot — Universal Agent Instructions (`AGENTS.md`)

MarketPilot is a 30-skill universal marketing suite built for **any business**—from solo founders and mom-and-pop shops to e-commerce brands, B2B startups, agencies, and enterprise firms.

## How Agents Should Use This Repository

1. **Discover skills in `./skills/`**: Every specialist skill uses the **`mp-` prefix** (`skills/mp-<skill-name>/SKILL.md`) with strict `agentskills.io` frontmatter so typing `/mp-` or `mp-` surfaces all 30 MarketPilot skills together. Load only the skill(s) relevant to the user's request.
2. **Adapt to Business Scale first**: Calibrate budget, channel mix, tone, and governance depth to whether the user is **Mom-and-Pop / Solo**, **E-Commerce / DTC**, **B2B / Startup / Agency**, or **Mid-Market / Enterprise** (use `skills/mp-brand-voice-dna/SKILL.md` for intake).
3. **Run bundled Python / MCP utilities when precision matters**: Prefer running the zero-dependency scripts or MCP tools for JSON-LD schemas, `llms.txt`, character limits, email spam audits, CSV calendars, UTMs, and ROAS / local ROI / B2B CAC-LTV / A-B math.
4. **Never fabricate proof or violate compliance**: Never invent customer counts, star ratings, testimonials, prices, or legal claims. Use `[Insert verified ...]` placeholders whenever proof is missing.
5. **Validate repo changes**: After adding or editing any skill, run:
   ```bash
   python3 scripts/validate_skills.py --write-manifest
   python3 scripts/package_zips.py
   ```
