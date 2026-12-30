# Security Policy

## Security Philosophy for Agent Skills & MCP

Because AI Agent Skills (`SKILL.md`) and MCP servers execute inside developer and business AI environments, **MarketPilot** enforces strict security principles:

1. **Zero Hidden Executables or External Package Installs:** All bundled Python 3 (`scripts/`, `mcp/server.py`, `skills/*/scripts/`) and Node.js (`bin/market-pilot.mjs`) tools use standard libraries only—no third-party `pip` or `npm` supply-chain dependencies.
2. **No Secret Exfiltration or Unrequested Network Calls:** No skill instruction or script reads environment secrets, browser cookies, SSH keys, or phones home to third-party servers.
3. **Human-in-the-Loop Publishing:** Skills draft, audit, lint, and calculate marketing assets locally—they never silently post to live ad accounts, email lists, or social profiles.
4. **Prompt-Injection Defense:** Pull requests introducing obfuscated instructions, hidden Unicode text, unauthorized shell execution, or deceptive redirects are rejected immediately.

## Supported Versions

| Version | Supported |
| :--- | :--- |
| `2.x` (`main`) | Yes |
| `< 2.0` | No — please upgrade to `v2.0+` |

## Reporting a Vulnerability

If you discover a security vulnerability, prompt-injection vector, or unsafe script behavior in MarketPilot:

1. **Do not open a public GitHub Issue** with exploit details.
2. Report privately via **[GitHub Security Advisories](https://github.com/anishpatelyaadada/market-pilot/security/advisories/new)**.
3. Include:
   - Affected file path (e.g., `skills/mp-.../SKILL.md`, `mcp/server.py`, or `bin/market-pilot.mjs`)
   - Reproduction steps or proof-of-concept input
   - Suggested remediation (if known)

We aim to acknowledge reports within **72 hours** and ship a verified fix as quickly as possible.
