---
name: mp-local-seo-pages-schema
description: >-
  Creates high-converting local service-area landing pages, NAP citation
  consistency checklists, and valid LocalBusiness + FAQPage JSON-LD structured
  data using the bundled Python schema generator. Use when ranking a local
  business across nearby cities, neighborhoods, or service categories.
license: MIT
compatibility: >-
  Works with Claude, ChatGPT, Gemini, and any Agent Skills compatible client.
  Optional Python 3 for scripts/schema_gen.py (zero external dependencies).
metadata:
  author: anishpatelyaadada
  version: "2.1.0"
  category: local-business
  vertical: local
---

# Local SEO Pages & Schema Kit

Build genuinely useful, non-doorway local service pages and clean JSON-LD structured data so both Google Local Search and AI assistants understand exactly where and what the business serves.

## Step 1: Collect Core Local Facts
- Business name, business subtype (e.g., `Plumber`, `Dentist`, `Restaurant`, `AutoRepair`, `HairSalon`, `LocalBusiness`).
- Exact NAP (Name, Address, Phone) + Website URL + Service areas (cities/ZIPs).
- Core service for this page + hours + price range (`$`, `$$`, `$$$`).
- Local proof: neighborhoods served, landmarks, common local issues (climate, building types, local codes), and real reviews.

## Step 2: Build the Service-Area Page Blueprint

Avoid thin city-swap doorway pages! Every local page must contain **at least 40% genuinely localized details**:
1. **SEO Meta Pack:** Title tag (≤ 60 chars: `[Service] in [City] | [Brand]`), Meta description (≤ 155 chars with local trust + CTA), Clean URL slug (`/services/[service]-[city]`).
2. **Above-the-Fold Hero:** H1 with service + city, 1-sentence local promise, primary CTA (`Call [Phone]` / `Book Online`), and trust strip (licensed/insured, response time, local rating if verified).
3. **Local Relevance Section:** Specific neighborhoods/ZIPs covered, common local problems, and how your team handles them.
4. **Transparent Service Breakdown & Process:** 3-step "What to Expect" + pricing factors.
5. **Local Proof & Mini Case Study:** Real neighborhood project or `[Insert local customer review]`.
6. **Localized FAQ Block (4–6 Questions):** Service radius, same-day availability, permits/warranties, parking/arrival windows.
7. **NAP Footer & Internal Linking Plan:** Link cleanly to parent service page, adjacent neighborhood pages, and Contact/Booking page.

## Step 3: Generate Valid JSON-LD Structured Data

Run the bundled Python generator to output valid, ready-to-paste `LocalBusiness` and `FAQPage` JSON-LD (zero external packages required):

```bash
python3 ./scripts/schema_gen.py local-business \
  --name "Summit Plumbing Co" \
  --type Plumber \
  --url "https://example.com" \
  --phone "+1-512-555-0199" \
  --street "120 Main St" \
  --city "Austin" \
  --region "TX" \
  --postal "78701" \
  --country "US" \
  --areas "Austin,Round Rock,Cedar Park" \
  --price "$$"
```

See [scripts/schema_gen.py](./scripts/schema_gen.py) for `faq` mode and `--hours` flags.

## Step 4: NAP Consistency Audit Checklist
Remind the user to keep exact character-for-character NAP alignment across: Google Business Profile, Apple Business Connect, Bing Places, Yelp, Facebook, Nextdoor, BBB, and top industry directories.

## Guardrails
- Never generate doorway pages that only swap city names across identical copy—each location page must provide unique local context.
- Never fabricate local addresses, service areas, licenses, or review ratings inside JSON-LD markup.
