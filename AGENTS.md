# MarketPilot — Universal Agent Instructions (`AGENTS.md`)

MarketPilot is a 24-skill marketing suite built for **local businesses** (brick-and-mortar shops, home services, restaurants, clinics, salons) and **e-commerce stores** (Shopify, WooCommerce, Amazon, DTC brands).

## How Agents Should Use This Repository

1. **Discover skills in `./skills/`**: Every specialist skill uses the **`mp-` prefix** (`skills/mp-<skill-name>/SKILL.md`) with strict `agentskills.io` frontmatter so typing `/mp-` or `mp-` surfaces all 24 MarketPilot skills together. Load only the skill(s) relevant to the user's request.
2. **Ground in brand context first**: If the user has not provided brand voice, audience, offer, or location/store details, run `skills/mp-brand-voice-dna/SKILL.md` intake (max 5 questions) or clearly state assumptions before writing final assets.
3. **Run bundled Python utilities when available**: Several skills ship with zero-dependency Python 3 scripts under `skills/<name>/scripts/`. Prefer running those scripts for character-limit checks, JSON-LD schema generation, `llms.txt` generation, email spam audits, CSV calendar exports, UTM building, and ROAS/CAC/A-B math instead of doing mental math.
4. **Never fabricate proof or violate compliance**: Never invent customer counts, star ratings, testimonials, prices, or legal claims. Use `[Insert verified ...]` placeholders whenever proof is missing.
5. **Validate repo changes**: After adding or editing any skill, run:
   ```bash
   python3 scripts/validate_skills.py --write-manifest
   python3 scripts/package_zips.py
   ```
