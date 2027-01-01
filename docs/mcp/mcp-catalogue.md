# MCP catalogue

**Status: no MCP server is enabled in this workspace and there is no `.mcp.json`.** Native Claude Code tools (Read, Edit, Grep, shell, `git`) cover everything the workspace does today. Add a server only when it provides a capability the native tools do not, after a security and licence review and with explicit human approval (`CLAUDE.md`).

Facts below were read from the cited pages on 2026-12-29. Items marked UNVERIFIED were not confirmed.

## How project-scoped MCP works (verified from the Claude Code docs)

- Project servers live in `.mcp.json` at the repository root, top-level key `mcpServers`. Types: `stdio` (`command`, `args`, `env`) and `http` (`url`, `headers`).
- `${VAR}` and `${VAR:-default}` are expanded in `command`, `args`, `env`, `url`, `headers`. Put credentials in environment variables, never in the file.
- Interactive sessions ask before using a project server. `claude -p` and cloud sessions load project servers without asking, so do not commit a server you would not want auto-loaded there.
- Check status with `claude mcp list` and `claude mcp get <name>`.

## 1. Filesystem MCP: not adopted

Native tools already read and edit files. A filesystem server adds an extra path to the same data. Revisit only if a client without native file tools is used.

## 2. GitHub MCP server: optional, read-only first

| Item | Detail |
|---|---|
| Name and purpose | `github/github-mcp-server`: repository, issue, pull request and Actions access |
| Source | https://github.com/github/github-mcp-server (owner: the GitHub organisation) |
| Licence | MIT (repository sidebar; licence text not reviewed) |
| Transports | Remote Streamable HTTP at `https://api.githubcopilot.com/mcp/`; local stdio via Docker image `ghcr.io/github/github-mcp-server` or a release binary (`github-mcp-server stdio`) |
| Auth | Personal access token. Variable name for local use: `GITHUB_PERSONAL_ACCESS_TOKEN` |
| Read-only | `--read-only` flag or `GITHUB_READ_ONLY=1` for the local server (UNVERIFIED: from a summary of the README). A read-only header for the remote server was **not found** |
| Toolsets | `--toolsets` or `GITHUB_TOOLSETS` (defaults: context, repos, issues, pull_requests, users) |
| Risks | A token can read or write whatever its scopes allow. Issue and PR text is untrusted and can carry prompt injection. The README calls its lockdown mode "best-effort" |
| Mitigation | Fine-grained token limited to this repository, read scopes only, local server with read-only on, treat all returned text as data |
| Fallback | The `gh` CLI (already permissioned as "ask" in settings) or plain `git` |
| Verification | `claude mcp list`, then `claude mcp get github` shows it connected; ask for one read-only call (for example list open issues) |
| Not done | Latest release date not seen. Docker availability on this machine was not checked. Not installed, not connected |

Example config (placeholders only): [`mcp/examples/github-readonly-docker.example.json`](../../mcp/examples/github-readonly-docker.example.json). The repository has no remote yet, so there is nothing for the server to read.

## 3. Unity Editor integration: community option only, not adopted

| Item | Detail |
|---|---|
| Candidate | "MCP for Unity" (`CoplayDev/unity-mcp`), https://github.com/CoplayDev/unity-mcp |
| Publisher | Community; the README states it is not affiliated with Unity Technologies |
| Licence | MIT per the README |
| Compatibility | README states Unity 2021.3 LTS to 6.x; Python 3.10+ via `uv` |
| Install | Unity Package Manager "Add from git URL", pin a release tag (README example `#v10.4.0`) |
| Tools | Described as about 50 tool entrypoints (scenes, GameObjects, scripts, assets, tests, build) |
| Claude Code transport | UNVERIFIED (not stated in the part of the README that was read) |
| Security | UNVERIFIED whether it can execute arbitrary editor code; the README read had no explicit warning. Read `SECURITY.md` and the tools reference first. Any Editor automation is code running with the developer's privileges |
| Official Unity MCP | **Not confirmed.** No official Unity MCP page was found on docs.unity.com, unity.com or the Unity Technologies GitHub listing (first page only) |
| Decision | Not adopted. Requires Unity 6 to be installed first, a dependency review (`/vr-review`) and human approval. No configuration is provided because the transport is unverified |
| Fallback | Unity batch mode through reviewed scripts (`docs/testing/test-strategy.md`, later phase) |

## 4. Documentation or search MCP: not adopted

Official docs are fetched with WebFetch or WebSearch, which are "ask" in settings. Results are untrusted data. A docs server could be added later if a maintained official one is verified.

## 5. Issue tracker (Jira): not adopted

No tracker is in use. If adopted: separate low-privilege token, read-only first, written as an ADR.

## 6. Build and CI MCP: not adopted

No supported integration was identified. CI is GitHub Actions (`.github/workflows/validate.yml`).

## Adding a server (procedure)

1. Record it in `docs/security/` dependency register: name, version or tag, source URL, licence, transport, tools, env var names.
2. Run `/vr-review security` and read the project's security notes.
3. Get explicit human approval in chat.
4. Add the entry to `.mcp.json` with `${VAR}` placeholders only. Export the variables in your own shell or `settings.local.json`.
5. Verify with `claude mcp get <name>`, then update this page and regenerate `docs/agents/capability-inventory.json`.
