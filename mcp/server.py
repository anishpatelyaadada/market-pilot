#!/usr/bin/env python3
"""Zero-dependency Model Context Protocol (MCP) server for MarketPilot.

Exposes all 30 `mp-*` universal business marketing skills as MCP
Tools, Prompts, and Resources, plus deterministic marketing calculators,
JSON-LD schema generators, copy linters, email auditor, llms.txt builder,
UTM builder, and 30-day calendar exporter.

Transports:
  - stdio (default):  python3 mcp/server.py
  - Streamable HTTP:  python3 mcp/server.py --http --host 127.0.0.1 --port 8787
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"


def _load_version() -> str:
    pkg = ROOT / "package.json"
    if pkg.is_file():
        try:
            ver = json.loads(pkg.read_text(encoding="utf-8")).get("version")
            if isinstance(ver, str) and ver.strip():
                return ver.strip()
        except Exception:
            pass
    return "2.1.1"


SERVER_INFO = {"name": "market-pilot", "version": _load_version()}
PROTOCOL_VERSION = "2024-11-05"
MAX_BODY_BYTES = 1_048_576  # 1 MiB cap to prevent memory exhaustion DoS
SUBPROCESS_TIMEOUT_SEC = 15

sys.path.insert(0, str(ROOT / "scripts"))
from validate_skills import parse_frontmatter  # noqa: E402


def discover_skills() -> dict[str, dict[str, Any]]:
    catalog: dict[str, dict[str, Any]] = {}
    if not SKILLS_DIR.is_dir():
        return catalog
    for sdir in sorted(SKILLS_DIR.iterdir()):
        sm = sdir / "SKILL.md"
        if not sdir.is_dir() or not sm.exists():
            continue
        text = sm.read_text(encoding="utf-8")
        fm, _ = parse_frontmatter(text)
        meta = fm.get("metadata") if isinstance(fm.get("metadata"), dict) else {}
        catalog[sdir.name] = {
            "name": sdir.name,
            "description": fm.get("description", ""),
            "category": meta.get("category", "marketing"),
            "vertical": meta.get("vertical", "both"),
            "path": sm,
            "content": text,
        }
    return catalog


def run_py_script(rel_script: str, cli_args: list[str]) -> tuple[int, str]:
    script_path = (ROOT / rel_script).resolve()
    if ROOT not in script_path.parents:
        return 1, "Invalid script path"
    try:
        proc = subprocess.run(
            [sys.executable, str(script_path), *cli_args],
            capture_output=True,
            text=True,
            timeout=SUBPROCESS_TIMEOUT_SEC,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return 1, f"Script execution timed out after {SUBPROCESS_TIMEOUT_SEC}s"
    out = proc.stdout.strip() or proc.stderr.strip()
    return proc.returncode, out


TOOLS: list[dict[str, Any]] = [
    {
        "name": "mp_list_skills",
        "description": "List all 30 MarketPilot (mp-*) marketing skills for any business (mom-and-pop, local, e-commerce, B2B, or enterprise).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "vertical": {
                    "type": "string",
                    "enum": ["all", "universal", "local", "ecommerce", "b2b"],
                    "description": "Optional business focus filter.",
                }
            },
        },
    },
    {
        "name": "mp_get_skill",
        "description": "Retrieve the full SKILL.md playbook instructions for any mp-* MarketPilot skill.",
        "inputSchema": {
            "type": "object",
            "required": ["name"],
            "properties": {
                "name": {"type": "string", "description": "Skill slug, e.g. mp-google-business-profile"}
            },
        },
    },
    {
        "name": "mp_generate_local_schema",
        "description": "Generate valid LocalBusiness JSON-LD structured data for local SEO.",
        "inputSchema": {
            "type": "object",
            "required": ["name", "url", "phone", "street", "city", "region", "postal"],
            "properties": {
                "name": {"type": "string"},
                "type": {"type": "string", "default": "LocalBusiness"},
                "url": {"type": "string"},
                "phone": {"type": "string"},
                "street": {"type": "string"},
                "city": {"type": "string"},
                "region": {"type": "string"},
                "postal": {"type": "string"},
                "country": {"type": "string", "default": "US"},
                "areas": {"type": "string", "description": "Comma-separated cities/neighborhoods"},
                "price": {"type": "string", "description": "Price range such as $$"},
            },
        },
    },
    {
        "name": "mp_generate_product_schema",
        "description": "Generate valid Product + Offer JSON-LD structured data for e-commerce PDPs and AI shopping agents.",
        "inputSchema": {
            "type": "object",
            "required": ["name", "brand", "sku", "url", "description", "price"],
            "properties": {
                "name": {"type": "string"},
                "brand": {"type": "string"},
                "sku": {"type": "string"},
                "url": {"type": "string"},
                "description": {"type": "string"},
                "price": {"type": "number"},
                "currency": {"type": "string", "default": "USD"},
                "availability": {"type": "string", "default": "InStock"},
                "return_days": {"type": "integer"},
            },
        },
    },
    {
        "name": "mp_generate_llms_txt",
        "description": "Generate an AI-search ready llms.txt file for local businesses and e-commerce stores (GEO/AEO).",
        "inputSchema": {
            "type": "object",
            "required": ["name", "summary", "url"],
            "properties": {
                "name": {"type": "string"},
                "summary": {"type": "string"},
                "url": {"type": "string"},
                "contact": {"type": "string"},
                "facts": {"type": "array", "items": {"type": "string"}},
                "links": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Entries formatted as Title::URL::Description",
                },
            },
        },
    },
    {
        "name": "mp_lint_copy",
        "description": "Validate marketing copy against exact platform character/byte limits, AI clichés, and readability.",
        "inputSchema": {
            "type": "object",
            "required": ["platform", "text"],
            "properties": {
                "platform": {
                    "type": "string",
                    "enum": [
                        "google_rsa_headline",
                        "google_rsa_description",
                        "meta_primary_fold",
                        "meta_primary",
                        "meta_headline",
                        "meta_description",
                        "gbp_description",
                        "gbp_service",
                        "amazon_title",
                        "amazon_bullet",
                        "amazon_backend_bytes",
                        "x_post",
                        "youtube_shorts_title",
                        "instagram_caption",
                        "sms_single",
                        "seo_title",
                        "seo_meta_description",
                        "email_subject",
                    ],
                },
                "text": {"type": "string"},
            },
        },
    },
    {
        "name": "mp_audit_email",
        "description": "Audit email subject line, preview text, and body for spam triggers, mobile length, and deliverability.",
        "inputSchema": {
            "type": "object",
            "required": ["subject", "body"],
            "properties": {
                "subject": {"type": "string"},
                "preview": {"type": "string", "default": ""},
                "body": {"type": "string"},
            },
        },
    },
    {
        "name": "mp_calc_ecom_margin",
        "description": "Calculate e-commerce contribution margin, break-even ROAS, max CPA, and discount volume impact.",
        "inputSchema": {
            "type": "object",
            "required": ["aov", "cogs"],
            "properties": {
                "aov": {"type": "number"},
                "cogs": {"type": "number"},
                "shipping": {"type": "number", "default": 0},
                "discount_pct": {"type": "number", "default": 0},
                "payment_fee_pct": {"type": "number", "default": 2.9},
                "payment_fee_fixed": {"type": "number", "default": 0.3},
            },
        },
    },
    {
        "name": "mp_calc_local_roi",
        "description": "Calculate local service ad ROI, max break-even Cost Per Lead (CPL), booked jobs, and net profit.",
        "inputSchema": {
            "type": "object",
            "required": ["avg_job", "gross_margin_pct", "close_rate_pct", "ad_spend", "leads"],
            "properties": {
                "avg_job": {"type": "number"},
                "gross_margin_pct": {"type": "number"},
                "close_rate_pct": {"type": "number"},
                "ad_spend": {"type": "number"},
                "leads": {"type": "integer"},
            },
        },
    },
    {
        "name": "mp_calc_ab_test",
        "description": "Run a two-proportion statistical significance z-test on an A/B marketing experiment.",
        "inputSchema": {
            "type": "object",
            "required": ["visitors_a", "conversions_a", "visitors_b", "conversions_b"],
            "properties": {
                "visitors_a": {"type": "integer"},
                "conversions_a": {"type": "integer"},
                "visitors_b": {"type": "integer"},
                "conversions_b": {"type": "integer"},
            },
        },
    },
    {
        "name": "mp_build_utm",
        "description": "Build a clean, normalized lowercase UTM tracking URL for GA4 and Shopify attribution.",
        "inputSchema": {
            "type": "object",
            "required": ["url", "source", "medium", "campaign"],
            "properties": {
                "url": {"type": "string"},
                "source": {"type": "string"},
                "medium": {"type": "string"},
                "campaign": {"type": "string"},
                "content": {"type": "string"},
                "term": {"type": "string"},
            },
        },
    },
    {
        "name": "mp_calc_b2b_funnel",
        "description": "Calculate B2B, agency, or enterprise CAC, LTV, LTV:CAC ratio, payback months, and first-year pipeline ROAS.",
        "inputSchema": {
            "type": "object",
            "required": ["spend", "leads", "acv"],
            "properties": {
                "spend": {"type": "number"},
                "leads": {"type": "integer"},
                "acv": {"type": "number"},
                "mql_rate_pct": {"type": "number", "default": 30},
                "close_rate_pct": {"type": "number", "default": 20},
                "gross_margin_pct": {"type": "number", "default": 75},
                "retention_months": {"type": "number", "default": 24},
            },
        },
    },
    {
        "name": "mp_export_calendar",
        "description": "Generate a 30-day universal, local, e-commerce, or B2B content calendar in Markdown or CSV.",
        "inputSchema": {
            "type": "object",
            "required": ["start_date"],
            "properties": {
                "vertical": {"type": "string", "enum": ["universal", "local", "ecommerce", "b2b"], "default": "universal"},
                "start_date": {"type": "string", "description": "YYYY-MM-DD"},
                "days": {"type": "integer", "default": 30},
                "theme": {"type": "string", "default": "Monthly Growth Campaign"},
                "format": {"type": "string", "enum": ["markdown", "csv"], "default": "markdown"},
            },
        },
    },
]


def call_tool(name: str, args: dict[str, Any], skills: dict[str, dict[str, Any]]) -> dict[str, Any]:
    if name == "mp_list_skills":
        v = args.get("vertical", "all")
        items = [
            {
                "name": s["name"],
                "category": s["category"],
                "vertical": s["vertical"],
                "description": s["description"],
            }
            for s in skills.values()
            if v == "all" or s["vertical"] in (v, "both", "universal")
        ]
        return {"content": [{"type": "text", "text": json.dumps(items, indent=2)}]}

    if name == "mp_get_skill":
        key = str(args.get("name", "")).strip()
        if not key.startswith("mp-") and f"mp-{key}" in skills:
            key = f"mp-{key}"
        if key not in skills:
            return {
                "isError": True,
                "content": [{"type": "text", "text": f"Unknown skill: {key}. Available: {', '.join(skills)}"}],
            }
        return {"content": [{"type": "text", "text": skills[key]["content"]}]}

    if name == "mp_generate_local_schema":
        cli = [
            "local-business",
            "--name", str(args["name"]),
            "--type", str(args.get("type", "LocalBusiness")),
            "--url", str(args["url"]),
            "--phone", str(args["phone"]),
            "--street", str(args["street"]),
            "--city", str(args["city"]),
            "--region", str(args["region"]),
            "--postal", str(args["postal"]),
            "--country", str(args.get("country", "US")),
        ]
        if args.get("areas"):
            cli += ["--areas", str(args["areas"])]
        if args.get("price"):
            cli += ["--price", str(args["price"])]
        code, out = run_py_script("skills/mp-local-seo-pages-schema/scripts/schema_gen.py", cli)
        return {"isError": code != 0, "content": [{"type": "text", "text": out}]}

    if name == "mp_generate_product_schema":
        cli = [
            "product",
            "--name", str(args["name"]),
            "--brand", str(args["brand"]),
            "--sku", str(args["sku"]),
            "--url", str(args["url"]),
            "--description", str(args["description"]),
            "--price", str(args["price"]),
            "--currency", str(args.get("currency", "USD")),
            "--availability", str(args.get("availability", "InStock")),
        ]
        if args.get("return_days") is not None:
            cli += ["--return-days", str(args["return_days"])]
        code, out = run_py_script("skills/mp-ecommerce-pdp-optimizer/scripts/schema_gen.py", cli)
        return {"isError": code != 0, "content": [{"type": "text", "text": out}]}

    if name == "mp_generate_llms_txt":
        cli = [
            "--name", str(args["name"]),
            "--summary", str(args["summary"]),
            "--url", str(args["url"]),
        ]
        if args.get("contact"):
            cli += ["--contact", str(args["contact"])]
        for fact in args.get("facts") or []:
            cli += ["--fact", str(fact)]
        for link in args.get("links") or []:
            cli += ["--link", str(link)]
        code, out = run_py_script("skills/mp-geo-ai-shopping-visibility/scripts/llms_txt_gen.py", cli)
        return {"isError": code != 0, "content": [{"type": "text", "text": out}]}

    if name == "mp_lint_copy":
        cli = ["--platform", str(args["platform"]), "--text", str(args["text"]), "--json"]
        _, out = run_py_script("skills/mp-hyperlocal-paid-ads/scripts/copy_linter.py", cli)
        return {"content": [{"type": "text", "text": out}]}

    if name == "mp_audit_email":
        cli = [
            "--subject", str(args["subject"]),
            "--preview", str(args.get("preview", "")),
            "--body", str(args["body"]),
            "--json",
        ]
        _, out = run_py_script("skills/mp-email-deliverability-copy-qa/scripts/email_audit.py", cli)
        return {"content": [{"type": "text", "text": out}]}

    if name == "mp_calc_ecom_margin":
        cli = [
            "ecom-margin",
            "--aov", str(args["aov"]),
            "--cogs", str(args["cogs"]),
            "--shipping", str(args.get("shipping", 0)),
            "--discount-pct", str(args.get("discount_pct", 0)),
            "--payment-fee-pct", str(args.get("payment_fee_pct", 2.9)),
            "--payment-fee-fixed", str(args.get("payment_fee_fixed", 0.3)),
        ]
        code, out = run_py_script("skills/mp-ecommerce-local-profit-math/scripts/growth_math.py", cli)
        return {"isError": code != 0, "content": [{"type": "text", "text": out}]}

    if name == "mp_calc_local_roi":
        cli = [
            "local-roi",
            "--avg-job", str(args["avg_job"]),
            "--gross-margin-pct", str(args["gross_margin_pct"]),
            "--close-rate-pct", str(args["close_rate_pct"]),
            "--ad-spend", str(args["ad_spend"]),
            "--leads", str(args["leads"]),
        ]
        code, out = run_py_script("skills/mp-ecommerce-local-profit-math/scripts/growth_math.py", cli)
        return {"isError": code != 0, "content": [{"type": "text", "text": out}]}

    if name == "mp_calc_ab_test":
        cli = [
            "ab-test",
            "--visitors-a", str(args["visitors_a"]),
            "--conversions-a", str(args["conversions_a"]),
            "--visitors-b", str(args["visitors_b"]),
            "--conversions-b", str(args["conversions_b"]),
        ]
        code, out = run_py_script("skills/mp-ecommerce-local-profit-math/scripts/growth_math.py", cli)
        return {"isError": code != 0, "content": [{"type": "text", "text": out}]}

    if name == "mp_build_utm":
        cli = [
            "--url", str(args["url"]),
            "--source", str(args["source"]),
            "--medium", str(args["medium"]),
            "--campaign", str(args["campaign"]),
        ]
        if args.get("content"):
            cli += ["--content", str(args["content"])]
        if args.get("term"):
            cli += ["--term", str(args["term"])]
        code, out = run_py_script("skills/mp-ecommerce-local-profit-math/scripts/utm_builder.py", cli)
        return {"isError": code != 0, "content": [{"type": "text", "text": out}]}

    if name == "mp_calc_b2b_funnel":
        cli = [
            "b2b-funnel",
            "--spend", str(args["spend"]),
            "--leads", str(args["leads"]),
            "--acv", str(args["acv"]),
            "--mql-rate-pct", str(args.get("mql_rate_pct", 30)),
            "--close-rate-pct", str(args.get("close_rate_pct", 20)),
            "--gross-margin-pct", str(args.get("gross_margin_pct", 75)),
            "--retention-months", str(args.get("retention_months", 24)),
        ]
        code, out = run_py_script("skills/mp-ecommerce-local-profit-math/scripts/growth_math.py", cli)
        return {"isError": code != 0, "content": [{"type": "text", "text": out}]}

    if name == "mp_export_calendar":
        cli = [
            "--vertical", str(args.get("vertical", "universal")),
            "--start-date", str(args["start_date"]),
            "--days", str(args.get("days", 30)),
            "--theme", str(args.get("theme", "Monthly Growth Campaign")),
            "--format", str(args.get("format", "markdown")),
        ]
        code, out = run_py_script("skills/mp-social-calendar-campaign-kit/scripts/calendar_export.py", cli)
        return {"isError": code != 0, "content": [{"type": "text", "text": out}]}

    return {"isError": True, "content": [{"type": "text", "text": f"Unknown tool: {name}"}]}


def handle_rpc(req: dict[str, Any], skills: dict[str, dict[str, Any]]) -> dict[str, Any] | None:
    req_id = req.get("id")
    method = req.get("method", "")
    params = req.get("params") or {}

    if method == "notifications/initialized":
        return None
    if method == "ping":
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}

    if method == "initialize":
        client_ver = params.get("protocolVersion") or PROTOCOL_VERSION
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": client_ver,
                "serverInfo": SERVER_INFO,
                "capabilities": {
                    "tools": {},
                    "prompts": {},
                    "resources": {},
                },
            },
        }

    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}

    if method == "tools/call":
        res = call_tool(params.get("name", ""), params.get("arguments") or {}, skills)
        return {"jsonrpc": "2.0", "id": req_id, "result": res}

    if method == "prompts/list":
        prompts = [
            {
                "name": s["name"],
                "description": s["description"],
                "arguments": [
                    {
                        "name": "context",
                        "description": "Business, product, or campaign details to apply this skill to.",
                        "required": False,
                    }
                ],
            }
            for s in skills.values()
        ]
        return {"jsonrpc": "2.0", "id": req_id, "result": {"prompts": prompts}}

    if method == "prompts/get":
        pname = params.get("name", "")
        if pname not in skills:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32602, "message": f"Unknown prompt: {pname}"},
            }
        ctx = (params.get("arguments") or {}).get("context", "")
        user_msg = skills[pname]["content"]
        if ctx:
            user_msg += f"\n\n---\nUser Business Context:\n{ctx}"
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "description": skills[pname]["description"],
                "messages": [{"role": "user", "content": {"type": "text", "text": user_msg}}],
            },
        }

    if method == "resources/list":
        resources = [
            {
                "uri": f"market-pilot://skills/{s['name']}",
                "name": s["name"],
                "description": s["description"],
                "mimeType": "text/markdown",
            }
            for s in skills.values()
        ]
        return {"jsonrpc": "2.0", "id": req_id, "result": {"resources": resources}}

    if method == "resources/read":
        uri = str(params.get("uri", ""))
        prefix = "market-pilot://skills/"
        sname = uri[len(prefix) :] if uri.startswith(prefix) else ""
        if sname not in skills:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32602, "message": f"Resource not found: {uri}"},
            }
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "contents": [
                    {
                        "uri": uri,
                        "mimeType": "text/markdown",
                        "text": skills[sname]["content"],
                    }
                ]
            },
        }

    if req_id is None:
        return None
    return {
        "jsonrpc": "2.0",
        "id": req_id,
        "error": {"code": -32601, "message": f"Method not found: {method}"},
    }


def serve_stdio(skills: dict[str, dict[str, Any]]) -> None:
    for line in sys.stdin:
        raw = line.strip()
        if not raw:
            continue
        try:
            req = json.loads(raw)
        except json.JSONDecodeError:
            resp = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Parse error"}}
            sys.stdout.write(json.dumps(resp) + "\n")
            sys.stdout.flush()
            continue
        resp = handle_rpc(req, skills)
        if resp is not None:
            sys.stdout.write(json.dumps(resp) + "\n")
            sys.stdout.flush()


def serve_http(skills: dict[str, dict[str, Any]], host: str, port: int) -> None:
    class MCPHandler(BaseHTTPRequestHandler):
        def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
            return

        def _send_json(self, status: int, body: dict[str, Any]) -> None:
            data = json.dumps(body).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
            self.send_header("Access-Control-Allow-Headers", "Content-Type, Accept, Mcp-Session-Id")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_OPTIONS(self) -> None:  # noqa: N802
            self.send_response(204)
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
            self.send_header("Access-Control-Allow-Headers", "Content-Type, Accept, Mcp-Session-Id")
            self.end_headers()

        def do_GET(self) -> None:  # noqa: N802
            if self.path in ("/", "/health"):
                self._send_json(
                    200,
                    {
                        "status": "ok",
                        "server": SERVER_INFO,
                        "mcp_endpoint": "/mcp",
                        "skills_loaded": len(skills),
                    },
                )
            else:
                self._send_json(404, {"error": "Not found"})

        def do_POST(self) -> None:  # noqa: N802
            if self.path not in ("/mcp", "/"):
                self._send_json(404, {"error": "Use POST /mcp"})
                return
            try:
                length = int(self.headers.get("Content-Length", "0"))
            except ValueError:
                self._send_json(400, {"error": "Invalid Content-Length header"})
                return
            if length < 0 or length > MAX_BODY_BYTES:
                self._send_json(413, {"error": f"Payload exceeds {MAX_BODY_BYTES} byte limit"})
                return
            raw = self.rfile.read(length).decode("utf-8", errors="replace")
            try:
                req = json.loads(raw)
            except json.JSONDecodeError:
                self._send_json(400, {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Parse error"}})
                return
            resp = handle_rpc(req, skills)
            if resp is None:
                self.send_response(202)
                self.end_headers()
                return
            self._send_json(200, resp)

    server = ThreadingHTTPServer((host, port), MCPHandler)
    print(f"MarketPilot MCP HTTP server listening on http://{host}:{port}/mcp ({len(skills)} skills)", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


def main() -> int:
    parser = argparse.ArgumentParser(description="MarketPilot MCP Server (stdio or Streamable HTTP).")
    parser.add_argument("--http", action="store_true", help="Serve Streamable HTTP on /mcp instead of stdio.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8787)
    args = parser.parse_args()

    skills = discover_skills()
    if args.http:
        serve_http(skills, args.host, args.port)
    else:
        serve_stdio(skills)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
