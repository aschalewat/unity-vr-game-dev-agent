# mcp/

Example MCP configuration only. Nothing here is active: Claude Code reads a project's servers from `.mcp.json` at the repository root, which this workspace deliberately does not contain.

| File | Purpose | Status |
|---|---|---|
| `examples/github-readonly-docker.example.json` | GitHub MCP server, local Docker, read-only flag, token from an environment variable | Example. Not installed, not connected, read-only flag UNVERIFIED |

To use it, follow the procedure in [docs/mcp/mcp-catalogue.md](../docs/mcp/mcp-catalogue.md). Never put a token in these files. JSON has no comments, so explanations live in the catalogue.
