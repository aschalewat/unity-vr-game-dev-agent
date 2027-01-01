# Contributing

1. Read [CLAUDE.md](CLAUDE.md) and the rules in `.claude/rules/`.
2. Create a branch per change. Keep changes small.
3. Run `python scripts/validate-workspace.py` before every commit. It must pass.
4. Add or update documentation and `CHANGELOG.md` in the same change.
5. New agents, skills, rules or settings need: a clear purpose, narrow scope, entry in the relevant catalogue doc, and passing validation.
6. New dependencies, MCP servers, assets or hooks need a security and licence review and human approval before merge.
7. Never commit secrets, `settings.local.json`, or machine-specific absolute paths.
8. Implementers must not approve their own change; request an independent review (`/vr-review`).

## Spelling and style

British spelling. Concise, actionable text. No placeholder files.
