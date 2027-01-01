FROM python:3.12-alpine

LABEL org.opencontainers.image.source="https://github.com/anishpatelyaadada/market-pilot"
LABEL org.opencontainers.image.description="MarketPilot — 30 universal AI marketing skills (mp-*) + zero-dependency MCP server (stdio & Streamable HTTP) for any business"
LABEL org.opencontainers.image.licenses="MIT"
LABEL io.modelcontextprotocol.server.name="io.github.anishpatelyaadada/market-pilot"

WORKDIR /app

COPY mcp ./mcp
COPY scripts ./scripts
COPY skills ./skills
COPY references ./references
COPY assets ./assets
COPY SKILL.md skills-manifest.json LICENSE README.md ./

RUN adduser -D -H appuser
USER appuser

EXPOSE 8787

# Default: stdio MCP server. Pass `--http --host 0.0.0.0 --port 8787` for Streamable HTTP.
ENTRYPOINT ["python3", "/app/mcp/server.py"]
