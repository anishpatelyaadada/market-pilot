#!/usr/bin/env python3
"""Automated zero-dependency security & supply-chain audit for MarketPilot.

Enforces:
  1. Zero third-party npm or PyPI dependencies
  2. Zero unsafe execution primitives (shell=True, eval, exec, pickle, yaml.load)
  3. Explicit subprocess timeouts & bounded HTTP POST body sizes
  4. XSS escaping & protocol allowlists in JS/HTML
  5. Hardened GitHub Actions workflows (permissions, persist-credentials: false, Cosign verification)
  6. Zero hidden zero-width / bidirectional Unicode prompt-injection characters
  7. Zero hardcoded API keys or credentials
"""

from __future__ import annotations

import ast
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
STDLIB = set(getattr(sys, "stdlib_module_names", set())) | {"validate_skills"}
BIDI_RE = re.compile(r"[\u200b-\u200f\u202a-\u202e\u2066-\u2069\ufeff]")
SECRET_RE = re.compile(
    r"(ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9]{20,}|AIza[0-9A-Za-z\-_]{30,}|AKIA[0-9A-Z]{16})"
)


def main() -> int:
    findings: list[tuple[str, str, str]] = []

    pkg = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
    if pkg.get("dependencies") or pkg.get("devDependencies"):
        findings.append(("HIGH", "package.json", "External npm dependencies are not permitted"))

    for pyf in sorted(ROOT.rglob("*.py")):
        if ".git" in pyf.parts:
            continue
        rel = pyf.relative_to(ROOT).as_posix()
        src = pyf.read_text(encoding="utf-8")
        tree = ast.parse(src, filename=rel)
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    mod = alias.name.split(".")[0]
                    if mod not in STDLIB:
                        findings.append(("HIGH", rel, f"Non-stdlib Python import: {mod}"))
            elif isinstance(node, ast.ImportFrom) and node.module:
                mod = node.module.split(".")[0]
                if mod not in STDLIB:
                    findings.append(("HIGH", rel, f"Non-stdlib Python import: {mod}"))
        if rel != "scripts/security_audit.py":
            if "shell=True" in src:
                findings.append(("CRITICAL", rel, "subprocess shell=True is forbidden"))
            if re.search(r"\b(eval|exec|pickle\.loads|yaml\.load)\s*\(", src):
                findings.append(("HIGH", rel, "Unsafe dynamic execution/deserialization call"))
            if "subprocess.run(" in src and "timeout=" not in src:
                findings.append(("MEDIUM", rel, "subprocess.run missing timeout="))
            if "rfile.read(" in src and "MAX_BODY_BYTES" not in src:
                findings.append(("MEDIUM", rel, "HTTP rfile.read missing MAX_BODY_BYTES cap"))

    for jsf in list(ROOT.rglob("*.mjs")) + list(ROOT.rglob("*.js")) + list(ROOT.rglob("*.html")):
        if ".git" in jsf.parts:
            continue
        rel = jsf.relative_to(ROOT).as_posix()
        src = jsf.read_text(encoding="utf-8")
        if re.search(r"\b(eval|new Function)\s*\(", src):
            findings.append(("HIGH", rel, "Dynamic code execution found"))
        if "innerHTML" in src and "escapeHtml" not in src:
            findings.append(("MEDIUM", rel, "innerHTML without escapeHtml()"))
        if "new URL(" in src and "http:" not in src and "https:" not in src:
            findings.append(("MEDIUM", rel, "new URL() without protocol allowlist"))

    for wf in sorted((ROOT / ".github/workflows").glob("*.yml")):
        rel = wf.relative_to(ROOT).as_posix()
        src = wf.read_text(encoding="utf-8")
        if "actions/checkout" in src and "persist-credentials: false" not in src:
            findings.append(("LOW", rel, "actions/checkout missing persist-credentials: false"))
        if "mcp-publisher" in src and "cosign" not in src:
            findings.append(("HIGH", rel, "mcp-publisher download missing Sigstore Cosign verification"))
        if "permissions:" not in src:
            findings.append(("MEDIUM", rel, "Missing top-level permissions block"))

    for md in sorted(ROOT.rglob("*.md")):
        if ".git" in md.parts:
            continue
        rel = md.relative_to(ROOT).as_posix()
        if BIDI_RE.search(md.read_text(encoding="utf-8")):
            findings.append(("HIGH", rel, "Hidden zero-width/bidirectional Unicode character detected"))

    for f in ROOT.rglob("*"):
        if not f.is_file() or ".git" in f.parts or f.relative_to(ROOT).as_posix() == "scripts/security_audit.py":
            continue
        try:
            src = f.read_text(encoding="utf-8")
        except Exception:
            continue
        if SECRET_RE.search(src):
            findings.append(("CRITICAL", f.relative_to(ROOT).as_posix(), "Possible hardcoded secret/token"))

    if findings:
        print(f"SECURITY AUDIT FAILED: {len(findings)} finding(s):", file=sys.stderr)
        for sev, path, msg in findings:
            print(f"  [{sev}] {path}: {msg}", file=sys.stderr)
        return 1

    print("OK: Security & supply-chain audit passed with 0 findings (0 third-party deps, 0 secrets, 0 unsafe patterns).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
