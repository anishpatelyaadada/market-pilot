FROM python:3.15-alpine

LABEL org.opencontainers.image.source="https://github.com/anishpatelyaadada/market-pilot"
LABEL org.opencontainers.image.description="MarketPilot — 30 universal AI marketing skills (mp-*) + zero-dependency MCP server (stdio & Streamable HTTP) for any business"
LABEL org.opencontainers.image.licenses="MIT"
LABEL io.modelcontextprotocol.server.name="io.github.anishpatelyaadada/market-pilot"

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Pull latest Alpine OS security patches and create unprivileged runtime user
RUN apk upgrade --no-cache && adduser -D -H appuser

WORKDIR /app

COPY --chown=appuser:appuser mcp ./mcp
COPY --chown=appuser:appuser scripts ./scripts
COPY --chown=appuser:appuser skills ./skills
COPY --chown=appuser:appuser references ./references
COPY --chown=appuser:appuser assets ./assets
COPY --chown=appuser:appuser package.json SKILL.md skills-manifest.json LICENSE README.md ./

USER appuser

EXPOSE 8787

# Default: stdio MCP server. Pass `--http --host 0.0.0.0 --port 8787` for Streamable HTTP.
ENTRYPOINT ["python3", "/app/mcp/server.py"]
