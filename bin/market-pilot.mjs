#!/usr/bin/env node
/**
 * MarketPilot CLI & Zero-Dependency MCP Server (Node 18+ ESM)
 *
 * Usage:
 *   npx -y github:anishpatelyaadada/market-pilot install --target claude|gemini|codex|agents|all [--pack all|local|ecommerce|b2b]
 *   npx -y github:anishpatelyaadada/market-pilot update [--target claude|gemini|codex|agents|all] [--pack all|local|ecommerce|b2b]
 *   npx -y github:anishpatelyaadada/market-pilot list [--pack all|local|ecommerce|b2b]
 *   npx -y github:anishpatelyaadada/market-pilot mcp
 */

import { execFileSync } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import readline from "node:readline";
import { fileURLToPath } from "node:url";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT = path.resolve(__dirname, "..");
const SKILLS_DIR = path.join(ROOT, "skills");

function loadVersion() {
  try {
    const pkg = JSON.parse(fs.readFileSync(path.join(ROOT, "package.json"), "utf8"));
    if (typeof pkg.version === "string" && pkg.version.trim()) return pkg.version.trim();
  } catch {
    // Fallback if package.json is unavailable
  }
  return "2.1.1";
}

const SERVER_INFO = { name: "market-pilot", version: loadVersion() };

const UNIVERSAL_CORE = [
  "mp-brand-voice-dna",
  "mp-customer-review-voc-miner",
  "mp-competitor-store-audit",
  "mp-geo-ai-shopping-visibility",
  "mp-short-form-reels-tiktok",
  "mp-content-repurposing-engine",
  "mp-social-calendar-campaign-kit",
  "mp-storefront-landing-cro",
  "mp-email-deliverability-copy-qa",
  "mp-ad-policy-ftc-compliance",
  "mp-ecommerce-local-profit-math",
  "mp-executive-roi-reporter",
  "mp-seo-content-strategy",
  "mp-pr-press-podcast-pitch",
];

const PACKS = {
  local: new Set([
    ...UNIVERSAL_CORE,
    "mp-google-business-profile",
    "mp-review-reputation-manager",
    "mp-local-seo-pages-schema",
    "mp-local-promo-event-campaigns",
    "mp-appointment-booking-followups",
    "mp-hyperlocal-paid-ads",
    "mp-whatsapp-sms-commerce",
  ]),
  ecommerce: new Set([
    ...UNIVERSAL_CORE,
    "mp-ecommerce-pdp-optimizer",
    "mp-amazon-marketplace-listing",
    "mp-cart-checkout-recovery",
    "mp-post-purchase-retention-flows",
    "mp-bundle-offer-pricing-architect",
    "mp-ugc-creator-briefs",
    "mp-whatsapp-sms-commerce",
  ]),
  b2b: new Set([
    ...UNIVERSAL_CORE,
    "mp-b2b-linkedin-demand-gen",
    "mp-cold-outreach-prospecting",
    "mp-case-study-proposal-writer",
    "mp-bundle-offer-pricing-architect",
  ]),
};

function parseFrontmatter(text) {
  const m = text.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n?([\s\S]*)$/);
  if (!m) return { fm: {}, body: text };
  const lines = m[1].split(/\r?\n/);
  const fm = {};
  let i = 0;
  while (i < lines.length) {
    const line = lines[i];
    if (!line.trim() || line.trim().startsWith("#") || !line.includes(":")) {
      i++;
      continue;
    }
    const idx = line.indexOf(":");
    const key = line.slice(0, idx).trim();
    const val = line.slice(idx + 1).trim();
    if ([">-", ">", "|", "|-"].includes(val)) {
      const parts = [];
      i++;
      while (i < lines.length && (lines[i].startsWith("  ") || !lines[i].trim())) {
        if (lines[i].trim()) parts.push(lines[i].trim());
        i++;
      }
      fm[key] = parts.join(" ");
      continue;
    }
    if (val === "") {
      const nested = {};
      i++;
      while (i < lines.length && lines[i].startsWith("  ")) {
        const sub = lines[i].trim();
        if (sub.includes(":")) {
          const si = sub.indexOf(":");
          nested[sub.slice(0, si).trim()] = sub.slice(si + 1).trim().replace(/^["']|["']$/g, "");
        }
        i++;
      }
      fm[key] = nested;
      continue;
    }
    fm[key] = val.replace(/^["']|["']$/g, "");
    i++;
  }
  return { fm, body: m[2] };
}

function loadSkills() {
  const map = new Map();
  if (!fs.existsSync(SKILLS_DIR)) return map;
  for (const name of fs.readdirSync(SKILLS_DIR).sort()) {
    const dir = path.join(SKILLS_DIR, name);
    const skillFile = path.join(dir, "SKILL.md");
    if (!fs.statSync(dir).isDirectory() || !fs.existsSync(skillFile)) continue;
    const content = fs.readFileSync(skillFile, "utf8");
    const { fm } = parseFrontmatter(content);
    const meta = typeof fm.metadata === "object" && fm.metadata ? fm.metadata : {};
    map.set(name, {
      name,
      description: String(fm.description || ""),
      category: String(meta.category || "marketing"),
      vertical: String(meta.vertical || "both"),
      dir,
      content,
    });
  }
  return map;
}

// --- Pure JS Marketing Calculators & Auditors (zero dependencies) ---

const PLATFORM_LIMITS = {
  google_rsa_headline: 30,
  google_rsa_description: 90,
  meta_primary_fold: 125,
  meta_primary: 500,
  meta_headline: 40,
  meta_description: 30,
  gbp_description: 750,
  gbp_service: 300,
  amazon_title: 200,
  amazon_bullet: 500,
  amazon_backend_bytes: 249,
  x_post: 280,
  youtube_shorts_title: 100,
  instagram_caption: 2200,
  sms_single: 160,
  seo_title: 60,
  seo_meta_description: 155,
  email_subject: 50,
};

const BANNED_CLICHES = [
  "in today's fast-paced",
  "unlock your potential",
  "unlock the power",
  "elevate your",
  "game-changer",
  "game changer",
  "seamless solution",
  "delve into",
  "cutting-edge",
  "revolutionize",
  "synergy",
  "unleash",
];

const SPAM_TRIGGERS = [
  "act now",
  "buy direct",
  "click here",
  "free money",
  "100% free",
  "guaranteed",
  "no obligation",
  "winner",
  "urgent!",
  "make money fast",
  "risk-free",
  "order now!",
  "cash bonus",
  "miracle",
];

function erfc(x) {
  const z = Math.abs(x);
  const t = 1 / (1 + 0.5 * z);
  const r =
    t *
    Math.exp(
      -z * z -
        1.26551223 +
        t *
          (1.00002368 +
            t *
              (0.37409196 +
                t *
                  (0.09678418 +
                    t *
                      (-0.18628806 +
                        t *
                          (0.27886807 +
                            t *
                              (-1.13520398 +
                                t * (1.48851587 + t * (-0.82215223 + t * 0.17087277))))))))
    );
  return x >= 0 ? r : 2 - r;
}

function lintCopy(platform, text) {
  const clean = String(text || "").trim();
  const limit = PLATFORM_LIMITS[platform];
  if (!limit) return { error: `Unknown platform: ${platform}` };
  const isBytes = platform === "amazon_backend_bytes";
  const length = isBytes ? Buffer.byteLength(clean, "utf8") : clean.length;
  const unit = isBytes ? "bytes" : "chars";
  const lower = clean.toLowerCase();
  const cliches = BANNED_CLICHES.filter((c) => lower.includes(c));
  const issues = [];
  if (length > limit) issues.push(`Exceeds ${platform} limit: ${length}/${limit} ${unit}`);
  if (cliches.length) issues.push(`Contains generic AI cliché(s): ${cliches.join(", ")}`);
  return { platform, length, limit, unit, remaining: limit - length, passed: issues.length === 0, cliches_found: cliches, issues };
}

function auditEmail(subject, preview = "", body = "") {
  const subj = String(subject || "").trim();
  const prev = String(preview || "").trim();
  const text = String(body || "").trim();
  const errors = [];
  const warnings = [];
  if (!subj) errors.push("Subject line is empty.");
  else if (subj.length > 60) errors.push(`Subject line too long (${subj.length} chars; aim <= 50).`);
  else if (subj.length > 50) warnings.push(`Subject line slightly long (${subj.length} chars; ideal 30-50).`);
  if (prev && (prev.length < 35 || prev.length > 95)) warnings.push(`Preview text is ${prev.length} chars (ideal 40-90).`);
  const lower = `${subj}\n${prev}\n${text}`.toLowerCase();
  const hits = SPAM_TRIGGERS.filter((p) => lower.includes(p));
  if (hits.length) errors.push(`Spam-trigger phrase(s): ${hits.join(", ")}`);
  if (lower.includes("!!!") || lower.includes("$$$")) errors.push("Repeated '!!!' or '$$$' hurts inbox placement.");
  const words = (text.match(/[A-Za-z0-9']+/g) || []).length;
  const urls = (text.match(/https?:\/\/\S+/g) || []).length;
  if (urls > 5) warnings.push(`High link count (${urls}); focus on 1 primary CTA.`);
  const score = Math.max(0, 100 - errors.length * 20 - warnings.length * 8);
  return { score, passed: errors.length === 0, subject_chars: subj.length, preview_chars: prev.length, body_words: words, url_count: urls, errors, warnings };
}

function calcEcomMargin({ aov, cogs, shipping = 0, discount_pct = 0, payment_fee_pct = 2.9, payment_fee_fixed = 0.3 }) {
  const effectiveAov = aov * (1 - discount_pct / 100);
  const fee = effectiveAov * (payment_fee_pct / 100) + payment_fee_fixed;
  const contrib = effectiveAov - cogs - shipping - fee;
  const marginPct = effectiveAov > 0 ? (contrib / effectiveAov) * 100 : 0;
  const beRoas = contrib > 0 ? effectiveAov / contrib : null;
  const baseContrib = aov - cogs - shipping - (aov * (payment_fee_pct / 100) + payment_fee_fixed);
  const baseRoas = baseContrib > 0 ? aov / baseContrib : null;
  const extraPct = contrib > 0 && baseContrib > 0 && discount_pct > 0 ? (baseContrib / contrib - 1) * 100 : 0;
  return {
    original_aov: +aov.toFixed(2),
    discount_pct,
    effective_aov: +effectiveAov.toFixed(2),
    contribution_profit_per_order: +contrib.toFixed(2),
    contribution_margin_pct: +marginPct.toFixed(2),
    max_breakeven_cpa: +Math.max(0, contrib).toFixed(2),
    breakeven_roas: beRoas ? +beRoas.toFixed(2) : "UNPROFITABLE",
    base_breakeven_roas_no_discount: baseRoas ? +baseRoas.toFixed(2) : "UNPROFITABLE",
    extra_orders_needed_for_same_profit_pct: +extraPct.toFixed(1),
  };
}

function calcLocalRoi({ avg_job, gross_margin_pct, close_rate_pct, ad_spend, leads }) {
  const profitPerJob = avg_job * (gross_margin_pct / 100);
  const closeRate = close_rate_pct / 100;
  const jobs = leads * closeRate;
  const revenue = jobs * avg_job;
  const grossProfit = jobs * profitPerJob;
  const net = grossProfit - ad_spend;
  return {
    leads,
    expected_booked_jobs: +jobs.toFixed(2),
    expected_revenue: +revenue.toFixed(2),
    expected_gross_profit: +grossProfit.toFixed(2),
    net_profit_after_ads: +net.toFixed(2),
    actual_cpl: leads > 0 ? +(ad_spend / leads).toFixed(2) : 0,
    max_breakeven_cpl: +(profitPerJob * closeRate).toFixed(2),
    roas: ad_spend > 0 ? +(revenue / ad_spend).toFixed(2) : 0,
    net_roi_pct: ad_spend > 0 ? +((net / ad_spend) * 100).toFixed(1) : 0,
  };
}

function calcAbTest({ visitors_a, conversions_a, visitors_b, conversions_b }) {
  const pA = conversions_a / visitors_a;
  const pB = conversions_b / visitors_b;
  const pooled = (conversions_a + conversions_b) / (visitors_a + visitors_b);
  const se = Math.sqrt(pooled * (1 - pooled) * (1 / visitors_a + 1 / visitors_b));
  const z = se > 0 ? (pB - pA) / se : 0;
  const pVal = erfc(Math.abs(z) / Math.SQRT2);
  const relLift = pA > 0 ? ((pB - pA) / pA) * 100 : 0;
  return {
    conversion_rate_a_pct: +(pA * 100).toFixed(2),
    conversion_rate_b_pct: +(pB * 100).toFixed(2),
    relative_lift_pct: +relLift.toFixed(2),
    z_score: +z.toFixed(3),
    p_value: +pVal.toFixed(4),
    confidence_pct: +((1 - pVal) * 100).toFixed(2),
    statistically_significant_95: pVal < 0.05,
    winner: pVal < 0.05 ? (pB > pA ? "Variant B" : "Control A") : "Inconclusive (keep running)",
  };
}

function calcB2bFunnel({ spend, leads, acv, mql_rate_pct = 30, close_rate_pct = 20, gross_margin_pct = 75, retention_months = 24 }) {
  const mqls = leads * (mql_rate_pct / 100);
  const customers = mqls * (close_rate_pct / 100);
  const cac = customers > 0 ? spend / customers : null;
  const monthlyGp = (acv / 12) * (gross_margin_pct / 100);
  const ltv = monthlyGp * retention_months;
  const ltvCac = cac && cac > 0 ? ltv / cac : null;
  const payback = cac && monthlyGp > 0 ? cac / monthlyGp : null;
  const rev = customers * acv;
  return {
    leads,
    expected_qualified_opps: +mqls.toFixed(2),
    expected_new_customers: +customers.toFixed(2),
    cac: cac !== null ? +cac.toFixed(2) : "NO_CLOSES",
    ltv_gross_profit: +ltv.toFixed(2),
    ltv_to_cac_ratio: ltvCac !== null ? +ltvCac.toFixed(2) : "N/A",
    cac_payback_months: payback !== null ? +payback.toFixed(1) : "N/A",
    first_year_revenue: +rev.toFixed(2),
    first_year_roas: spend > 0 ? +(rev / spend).toFixed(2) : 0,
  };
}

function buildUtm({ url, source, medium, campaign, content = "", term = "" }) {
  const norm = (v) => String(v).trim().toLowerCase().replace(/[^a-z0-9_-]+/g, "-").replace(/-{2,}/g, "-").replace(/^-|-$/g, "");
  const u = new URL(url);
  if (u.protocol !== "http:" && u.protocol !== "https:") {
    throw new Error(`Invalid URL protocol (must be http: or https:): ${u.protocol}`);
  }
  u.searchParams.set("utm_source", norm(source));
  u.searchParams.set("utm_medium", norm(medium));
  u.searchParams.set("utm_campaign", norm(campaign));
  if (content) u.searchParams.set("utm_content", norm(content));
  if (term) u.searchParams.set("utm_term", norm(term));
  return u.toString();
}

function generateLocalSchema({ name, type = "LocalBusiness", url, phone, street, city, region, postal, country = "US", areas = "", price = "" }) {
  const payload = {
    "@context": "https://schema.org",
    "@type": type,
    name,
    url,
    telephone: phone,
    address: {
      "@type": "PostalAddress",
      streetAddress: street,
      addressLocality: city,
      addressRegion: region,
      postalCode: postal,
      addressCountry: country,
    },
  };
  if (price) payload.priceRange = price;
  if (areas) payload.areaServed = areas.split(",").map((s) => s.trim()).filter(Boolean).map((n) => ({ "@type": "City", name: n }));
  return `<script type="application/ld+json">\n${JSON.stringify(payload, null, 2)}\n</script>`;
}

function generateProductSchema({ name, brand, sku, url, description, price, currency = "USD", availability = "InStock", return_days }) {
  const availMap = {
    InStock: "https://schema.org/InStock",
    OutOfStock: "https://schema.org/OutOfStock",
    PreOrder: "https://schema.org/PreOrder",
    BackOrder: "https://schema.org/BackOrder",
  };
  const offer = {
    "@type": "Offer",
    url,
    priceCurrency: String(currency).toUpperCase(),
    price: Number(price).toFixed(2),
    availability: availMap[availability] || availMap.InStock,
    itemCondition: "https://schema.org/NewCondition",
  };
  if (return_days !== undefined && return_days !== null) {
    offer.hasMerchantReturnPolicy = {
      "@type": "MerchantReturnPolicy",
      applicableCountry: "US",
      returnPolicyCategory: "https://schema.org/MerchantReturnFiniteReturnWindow",
      merchantReturnDays: Number(return_days),
    };
  }
  const payload = {
    "@context": "https://schema.org",
    "@type": "Product",
    name,
    description,
    sku,
    brand: { "@type": "Brand", name: brand },
    offers: offer,
  };
  return `<script type="application/ld+json">\n${JSON.stringify(payload, null, 2)}\n</script>`;
}

function generateLlmsTxt({ name, summary, url, contact = "", facts = [], links = [] }) {
  const lines = [`# ${name}`, "", `> ${summary}`, "", `Website: ${url}`];
  if (contact) lines.push(`Contact: ${contact}`);
  if (facts.length) {
    lines.push("", "## Key Verified Facts", "");
    for (const f of facts) lines.push(`- ${String(f).trim()}`);
  }
  if (links.length) {
    lines.push("", "## Canonical Pages", "");
    for (const item of links) {
      const [title, href, desc = ""] = String(item).split("::").map((p) => p.trim());
      if (title && href) lines.push(`- [${title}](${href})${desc ? `: ${desc}` : ""}`);
    }
  }
  return lines.join("\n") + "\n";
}

function exportCalendar({ vertical = "universal", start_date, days = 30, theme = "Monthly Growth Campaign", format = "markdown" }) {
  const templates = {
    local: {
      1: ["Google Business Profile", "Educate", "GBP Update + Photo", `Answer #1 customer question for ${theme}`, "Call / Book"],
      2: ["Instagram Reels / TikTok", "Proof", "30s Before & After", `Real customer transformation tied to ${theme}`, "Link in bio"],
      4: ["Facebook / Nextdoor", "Story", "Local Behind-the-Scenes", `Meet the team & neighborhood spotlight (${theme})`, "Comment / DM"],
      5: ["Email / SMS", "Offer", "Weekend Special", `Margin-safe value-add promo for ${theme}`, "Claim Spot"],
    },
    ecommerce: {
      1: ["Instagram Reels / TikTok", "Educate", "30s Product Demo", `3-second problem hook + live demo (${theme})`, "Shop Link"],
      2: ["Email Newsletter", "Story", "Founder / Customer Story", `Why we built this + verified customer win (${theme})`, "Explore Collection"],
      4: ["Instagram Carousel", "Proof", "6-Slide Comparison", `Us vs. generic alternatives + sizing/care guide (${theme})`, "Save & Shop"],
      5: ["SMS / WhatsApp + Shorts", "Offer", "VIP Bundle Drop", `Bundle / free-shipping threshold spotlight (${theme})`, "Shop Bundle"],
    },
    b2b: {
      1: ["LinkedIn", "Educate", "Framework Text Post", `Tactical teardown or costly mistake tied to ${theme}`, "Comment / Save"],
      2: ["Email Newsletter", "Proof", "Mini Case Study", `How a client solved ${theme} with concrete steps`, "Book Walkthrough"],
      4: ["LinkedIn + YouTube Shorts", "Story", "PDF Carousel / 45s Clip", `Executive POV or behind-the-scenes process (${theme})`, "Download Guide"],
      5: ["Email / LinkedIn DM", "Offer", "Direct Lead Magnet", `Free audit, template, or briefing for ${theme}`, "Request Access"],
    },
    universal: {
      1: ["Primary Social Channel", "Educate", "How-To / Checklist", `Solve the #1 customer question around ${theme}`, "Save / Share"],
      2: ["Short-Form Video", "Proof", "30-45s Demo or Result", `Real customer win or visual proof (${theme})`, "Visit Link"],
      4: ["Email Newsletter", "Story", "Behind-the-Scenes / POV", `Practical lesson + honest takeaway on ${theme}`, "Reply / Read"],
      5: ["Primary Social + Direct", "Offer", "Clear Value Offer", `Direct pitch with risk reversal for ${theme}`, "Get Started"],
    },
  };
  const dayNames = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
  const tpl = templates[vertical] || templates.universal;
  const start = new Date(`${start_date}T00:00:00Z`);
  const rows = [];
  for (let i = 0; i < Math.max(1, Number(days)); i++) {
    const d = new Date(start.getTime() + i * 86400000);
    const dow = d.getUTCDay();
    if (tpl[dow]) {
      const [ch, pillar, fmt, hook, cta] = tpl[dow];
      rows.push([d.toISOString().slice(0, 10), dayNames[dow], ch, pillar, fmt, hook, cta, "Planned"]);
    }
  }
  const headers = ["Date", "Day", "Channel", "Pillar", "Format", "Working_Hook", "Primary_CTA", "Status"];
  if (format === "csv") {
    const esc = (v) => (/[",\n]/.test(v) ? `"${v.replace(/"/g, '""')}"` : v);
    return [headers.join(","), ...rows.map((r) => r.map(esc).join(","))].join("\n") + "\n";
  }
  return [
    `| ${headers.join(" | ")} |`,
    `| ${headers.map(() => "---").join(" | ")} |`,
    ...rows.map((r) => `| ${r.join(" | ")} |`),
  ].join("\n") + "\n";
}

const MCP_TOOLS = [
  {
    name: "mp_list_skills",
    description: "List all 30 MarketPilot (mp-*) marketing skills for any business (mom-and-pop, local, e-commerce, B2B, or enterprise).",
    inputSchema: { type: "object", properties: { vertical: { type: "string", enum: ["all", "universal", "local", "ecommerce", "b2b"] } } },
  },
  {
    name: "mp_get_skill",
    description: "Retrieve the full SKILL.md playbook for any mp-* MarketPilot skill.",
    inputSchema: { type: "object", required: ["name"], properties: { name: { type: "string" } } },
  },
  {
    name: "mp_lint_copy",
    description: "Validate marketing copy against platform character/byte limits and AI clichés.",
    inputSchema: {
      type: "object",
      required: ["platform", "text"],
      properties: { platform: { type: "string", enum: Object.keys(PLATFORM_LIMITS) }, text: { type: "string" } },
    },
  },
  {
    name: "mp_audit_email",
    description: "Audit email subject line, preview text, and body for spam triggers and mobile length.",
    inputSchema: {
      type: "object",
      required: ["subject", "body"],
      properties: { subject: { type: "string" }, preview: { type: "string" }, body: { type: "string" } },
    },
  },
  {
    name: "mp_calc_ecom_margin",
    description: "Calculate e-commerce contribution margin, break-even ROAS, max CPA, and discount impact.",
    inputSchema: {
      type: "object",
      required: ["aov", "cogs"],
      properties: {
        aov: { type: "number" },
        cogs: { type: "number" },
        shipping: { type: "number" },
        discount_pct: { type: "number" },
      },
    },
  },
  {
    name: "mp_calc_local_roi",
    description: "Calculate local service ad ROI, break-even Cost Per Lead, booked jobs, and net profit.",
    inputSchema: {
      type: "object",
      required: ["avg_job", "gross_margin_pct", "close_rate_pct", "ad_spend", "leads"],
      properties: {
        avg_job: { type: "number" },
        gross_margin_pct: { type: "number" },
        close_rate_pct: { type: "number" },
        ad_spend: { type: "number" },
        leads: { type: "integer" },
      },
    },
  },
  {
    name: "mp_calc_ab_test",
    description: "Calculate A/B test conversion lift, z-score, p-value, and 95% confidence.",
    inputSchema: {
      type: "object",
      required: ["visitors_a", "conversions_a", "visitors_b", "conversions_b"],
      properties: {
        visitors_a: { type: "integer" },
        conversions_a: { type: "integer" },
        visitors_b: { type: "integer" },
        conversions_b: { type: "integer" },
      },
    },
  },
  {
    name: "mp_calc_b2b_funnel",
    description: "Calculate B2B/agency/enterprise CAC, LTV, LTV:CAC ratio, payback months, and first-year pipeline ROAS.",
    inputSchema: {
      type: "object",
      required: ["spend", "leads", "acv"],
      properties: {
        spend: { type: "number" },
        leads: { type: "integer" },
        acv: { type: "number" },
        mql_rate_pct: { type: "number" },
        close_rate_pct: { type: "number" },
        gross_margin_pct: { type: "number" },
        retention_months: { type: "number" },
      },
    },
  },
  {
    name: "mp_generate_local_schema",
    description: "Generate valid LocalBusiness JSON-LD structured data for local SEO.",
    inputSchema: {
      type: "object",
      required: ["name", "url", "phone", "street", "city", "region", "postal"],
      properties: {
        name: { type: "string" },
        type: { type: "string" },
        url: { type: "string" },
        phone: { type: "string" },
        street: { type: "string" },
        city: { type: "string" },
        region: { type: "string" },
        postal: { type: "string" },
        country: { type: "string" },
        areas: { type: "string" },
        price: { type: "string" },
      },
    },
  },
  {
    name: "mp_generate_product_schema",
    description: "Generate valid Product + Offer JSON-LD structured data for e-commerce PDPs and AI shopping agents.",
    inputSchema: {
      type: "object",
      required: ["name", "brand", "sku", "url", "description", "price"],
      properties: {
        name: { type: "string" },
        brand: { type: "string" },
        sku: { type: "string" },
        url: { type: "string" },
        description: { type: "string" },
        price: { type: "number" },
        currency: { type: "string" },
        availability: { type: "string" },
        return_days: { type: "integer" },
      },
    },
  },
  {
    name: "mp_generate_llms_txt",
    description: "Generate an AI-search ready llms.txt file for any business website (GEO/AEO).",
    inputSchema: {
      type: "object",
      required: ["name", "summary", "url"],
      properties: {
        name: { type: "string" },
        summary: { type: "string" },
        url: { type: "string" },
        contact: { type: "string" },
        facts: { type: "array", items: { type: "string" } },
        links: { type: "array", items: { type: "string" } },
      },
    },
  },
  {
    name: "mp_export_calendar",
    description: "Generate a 30-day universal, local, e-commerce, or B2B content calendar in Markdown or CSV.",
    inputSchema: {
      type: "object",
      required: ["start_date"],
      properties: {
        vertical: { type: "string", enum: ["universal", "local", "ecommerce", "b2b"] },
        start_date: { type: "string" },
        days: { type: "integer" },
        theme: { type: "string" },
        format: { type: "string", enum: ["markdown", "csv"] },
      },
    },
  },
  {
    name: "mp_build_utm",
    description: "Build a clean normalized UTM tracking URL for GA4 and Shopify.",
    inputSchema: {
      type: "object",
      required: ["url", "source", "medium", "campaign"],
      properties: {
        url: { type: "string" },
        source: { type: "string" },
        medium: { type: "string" },
        campaign: { type: "string" },
        content: { type: "string" },
        term: { type: "string" },
      },
    },
  },
];

function serveMcpStdio() {
  const skills = loadSkills();
  const rl = readline.createInterface({ input: process.stdin, crlfDelay: Infinity });
  rl.on("line", (line) => {
    const raw = line.trim();
    if (!raw) return;
    let req;
    try {
      req = JSON.parse(raw);
    } catch {
      process.stdout.write(JSON.stringify({ jsonrpc: "2.0", id: null, error: { code: -32700, message: "Parse error" } }) + "\n");
      return;
    }
    const { id, method, params = {} } = req;
    if (method === "notifications/initialized") return;

    const send = (result) => process.stdout.write(JSON.stringify({ jsonrpc: "2.0", id, result }) + "\n");
    const sendErr = (code, message) => process.stdout.write(JSON.stringify({ jsonrpc: "2.0", id, error: { code, message } }) + "\n");

    if (method === "ping") return send({});
    if (method === "initialize") {
      return send({
        protocolVersion: params.protocolVersion || "2024-11-05",
        serverInfo: SERVER_INFO,
        capabilities: { tools: {}, prompts: {}, resources: {} },
      });
    }
    if (method === "tools/list") return send({ tools: MCP_TOOLS });
    if (method === "tools/call") {
      const tname = params.name;
      const a = params.arguments || {};
      try {
        let out;
        if (tname === "mp_list_skills") {
          const v = a.vertical || "all";
          out = [...skills.values()]
            .filter((s) => v === "all" || s.vertical === v || s.vertical === "both" || s.vertical === "universal")
            .map(({ name, category, vertical, description }) => ({ name, category, vertical, description }));
          return send({ content: [{ type: "text", text: JSON.stringify(out, null, 2) }] });
        }
        if (tname === "mp_get_skill") {
          let key = String(a.name || "").trim();
          if (!key.startsWith("mp-") && skills.has(`mp-${key}`)) key = `mp-${key}`;
          const found = skills.get(key);
          if (!found) return send({ isError: true, content: [{ type: "text", text: `Unknown skill: ${key}` }] });
          return send({ content: [{ type: "text", text: found.content }] });
        }
        if (tname === "mp_lint_copy") out = lintCopy(a.platform, a.text);
        else if (tname === "mp_audit_email") out = auditEmail(a.subject, a.preview, a.body);
        else if (tname === "mp_calc_ecom_margin") out = calcEcomMargin(a);
        else if (tname === "mp_calc_local_roi") out = calcLocalRoi(a);
        else if (tname === "mp_calc_ab_test") out = calcAbTest(a);
        else if (tname === "mp_calc_b2b_funnel") out = calcB2bFunnel(a);
        else if (tname === "mp_generate_local_schema") return send({ content: [{ type: "text", text: generateLocalSchema(a) }] });
        else if (tname === "mp_generate_product_schema") return send({ content: [{ type: "text", text: generateProductSchema(a) }] });
        else if (tname === "mp_generate_llms_txt") return send({ content: [{ type: "text", text: generateLlmsTxt(a) }] });
        else if (tname === "mp_export_calendar") return send({ content: [{ type: "text", text: exportCalendar(a) }] });
        else if (tname === "mp_build_utm") return send({ content: [{ type: "text", text: buildUtm(a) }] });
        else return send({ isError: true, content: [{ type: "text", text: `Unknown tool: ${tname}` }] });
        return send({ content: [{ type: "text", text: JSON.stringify(out, null, 2) }] });
      } catch (err) {
        return send({ isError: true, content: [{ type: "text", text: String(err.message || err) }] });
      }
    }
    if (method === "prompts/list") {
      return send({
        prompts: [...skills.values()].map((s) => ({
          name: s.name,
          description: s.description,
          arguments: [{ name: "context", description: "Business or campaign context", required: false }],
        })),
      });
    }
    if (method === "prompts/get") {
      const s = skills.get(params.name);
      if (!s) return sendErr(-32602, `Unknown prompt: ${params.name}`);
      const ctx = params.arguments?.context ? `\n\n---\nUser Business Context:\n${params.arguments.context}` : "";
      return send({
        description: s.description,
        messages: [{ role: "user", content: { type: "text", text: s.content + ctx } }],
      });
    }
    if (method === "resources/list") {
      return send({
        resources: [...skills.values()].map((s) => ({
          uri: `market-pilot://skills/${s.name}`,
          name: s.name,
          description: s.description,
          mimeType: "text/markdown",
        })),
      });
    }
    if (method === "resources/read") {
      const uri = String(params.uri || "");
      const sname = uri.startsWith("market-pilot://skills/") ? uri.slice("market-pilot://skills/".length) : "";
      const s = skills.get(sname);
      if (!s) return sendErr(-32602, `Resource not found: ${uri}`);
      return send({ contents: [{ uri, mimeType: "text/markdown", text: s.content }] });
    }
    if (id !== undefined) sendErr(-32601, `Method not found: ${method}`);
  });
}

function parseFlags(argv) {
  const flags = {};
  for (let i = 0; i < argv.length; i++) {
    if (argv[i].startsWith("--")) {
      const key = argv[i].slice(2);
      const next = argv[i + 1];
      if (!next || next.startsWith("--")) {
        flags[key] = true;
      } else {
        flags[key] = next;
        i++;
      }
    }
  }
  return flags;
}

function copyDir(src, dest) {
  fs.mkdirSync(dest, { recursive: true });
  for (const entry of fs.readdirSync(src, { withFileTypes: true })) {
    if (entry.name === "__pycache__" || entry.name.endsWith(".pyc")) continue;
    const s = path.join(src, entry.name);
    const d = path.join(dest, entry.name);
    if (entry.isDirectory()) copyDir(s, d);
    else fs.copyFileSync(s, d);
  }
}

function runInstall(flags) {
  const target = flags.target || "all";
  const pack = flags.pack || "all";
  const singleSkill = flags.skill;
  const dryRun = Boolean(flags["dry-run"]);
  const home = os.homedir();
  const destMap = {
    claude: path.join(home, ".claude", "skills"),
    gemini: path.join(home, ".gemini", "skills"),
    codex: path.join(home, ".codex", "skills"),
    agents: path.join(home, ".agents", "skills"),
  };
  const destinations = target === "all" ? Object.values(destMap) : [destMap[target]];
  if (!destinations[0]) {
    console.error(`Invalid --target: ${target}. Use claude, gemini, codex, agents, or all.`);
    process.exit(1);
  }

  const skills = loadSkills();
  let selected = [...skills.values()];
  if (singleSkill) {
    selected = selected.filter((s) => s.name === singleSkill || s.name === `mp-${singleSkill}`);
    if (!selected.length) {
      console.error(`Unknown skill: ${singleSkill}`);
      process.exit(1);
    }
  } else if (pack !== "all") {
    if (!PACKS[pack]) {
      console.error(`Invalid --pack: ${pack}. Use all, local, ecommerce, or b2b.`);
      process.exit(1);
    }
    const allowed = PACKS[pack];
    selected = selected.filter((s) => allowed.has(s.name));
  }

  for (const rootDest of destinations) {
    if (!dryRun) fs.mkdirSync(rootDest, { recursive: true });
    for (const s of selected) {
      const destSkill = path.join(rootDest, s.name);
      if (dryRun) {
        console.log(`[dry-run] ${s.name} -> ${destSkill}`);
      } else {
        if (fs.existsSync(destSkill)) fs.rmSync(destSkill, { recursive: true, force: true });
        copyDir(s.dir, destSkill);
      }
    }
    console.log(`Synced ${selected.length} skill(s) (v${SERVER_INFO.version}) into ${rootDest}`);
  }
}

function runUpdate(flags) {
  const home = os.homedir();
  const destMap = {
    claude: path.join(home, ".claude", "skills"),
    gemini: path.join(home, ".gemini", "skills"),
    codex: path.join(home, ".codex", "skills"),
    agents: path.join(home, ".agents", "skills"),
  };

  if (flags.target) {
    runInstall(flags);
  } else {
    const existingTargets = Object.entries(destMap)
      .filter(([, dir]) => {
        if (!fs.existsSync(dir)) return false;
        try {
          return fs.readdirSync(dir).some((entry) => entry.startsWith("mp-"));
        } catch {
          return false;
        }
      })
      .map(([name]) => name);

    if (existingTargets.length) {
      for (const target of existingTargets) {
        runInstall({ ...flags, target });
      }
    } else {
      runInstall({ ...flags, target: "all" });
    }
  }

  // Also fast-forward any local Claude Code marketplace clone if present
  const marketplaceCandidates = [
    path.join(home, ".claude", "plugins", "marketplaces", "market-pilot"),
    path.join(home, ".claude", "plugins", "marketplaces", "anishpatelyaadada-market-pilot"),
  ];
  for (const mpDir of marketplaceCandidates) {
    if (fs.existsSync(path.join(mpDir, ".git"))) {
      try {
        execFileSync("git", ["-C", mpDir, "pull", "--ff-only", "origin", "main"], {
          stdio: "pipe",
          timeout: 15000,
        });
        console.log(`Updated Claude Code marketplace checkout at ${mpDir}`);
        console.log("Tip: Run `claude plugin update market-pilot@market-pilot` and `/reload-plugins` in Claude Code.");
      } catch {
        console.log(`Note: Could not auto-pull ${mpDir}. Run \`claude plugin marketplace update market-pilot\`.`);
      }
    }
  }
}

function runList(flags) {
  const skills = loadSkills();
  const pack = flags.pack || "all";
  for (const s of skills.values()) {
    if (pack !== "all" && PACKS[pack] && !PACKS[pack].has(s.name)) continue;
    console.log(`/${s.name.padEnd(36)} [${s.vertical}]  ${s.description.slice(0, 78)}...`);
  }
}

const [cmd, ...rest] = process.argv.slice(2);
const flags = parseFlags(rest);

if (cmd === "mcp") {
  serveMcpStdio();
} else if (cmd === "install") {
  runInstall(flags);
} else if (cmd === "update" || cmd === "sync") {
  runUpdate(flags);
} else if (cmd === "list") {
  runList(flags);
} else {
  console.log(`MarketPilot CLI v${SERVER_INFO.version}

Commands:
  market-pilot install --target claude|gemini|codex|agents|all [--pack all|local|ecommerce|b2b] [--skill mp-...]
  market-pilot update [--target claude|gemini|codex|agents|all] [--pack all|local|ecommerce|b2b]
  market-pilot list [--pack all|local|ecommerce|b2b]
  market-pilot mcp`);
}
