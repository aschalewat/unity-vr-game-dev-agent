# Permissions and secrets

## Layers (outermost first)

1. **Permission rules** in `.claude/settings.json`. Evaluated deny, then ask, then allow.
2. **Hooks** (`docs/hooks/hook-reference.md`): a second text-pattern guard and an audit log.
3. **Rules and agent instructions**: behavioural, not enforced by software.

## Defaults in `.claude/settings.json`

| Class | Examples |
|---|---|
| Allow | Read, Glob, Grep; read-only `git status/diff/log`; `python scripts/validate-workspace.py` |
| Ask | Edit, Write; `git add/commit/push/checkout/merge/rebase`; package installs; `curl`, web requests, WebFetch, WebSearch; `gh` |
| Deny | Reading `.env*`, `*.pem`, `*.key`, `*.pfx`, `*.p12`, credentials files, `settings.local.json`; force push, `reset --hard`, `git clean`; recursive deletes; pipe-to-shell; `Invoke-Expression` |

`defaultMode` is `default` (interactive approval). Bypass modes are not used. The validator fails if a blanket shell allow or `bypassPermissions` default appears.

## Secrets policy

- No secrets, tokens, keys or machine-specific absolute paths in Git. The validator scans text files for common secret patterns and Windows user paths.
- Local values go in `.claude/settings.local.json` (gitignored; copy from `settings.local.json.example`) or in OS environment variables. The example holds names and placeholders only.
- CI uses no secrets. `permissions: contents: read` and `persist-credentials: false` are set in the workflow.
- If a secret is committed by mistake: revoke it first, then clean history with the human's approval (history rewriting is denied by default).

## CI action pinning

`.github/workflows/validate.yml` pins actions to commit SHAs. The SHAs for `actions/checkout` (v7.0.1) and `actions/setup-python` (v7.1.0) were taken from the actions' public tags pages on 2026-12-29 by a page read, not from a signed or API source. **Before the first run, a human should confirm each SHA matches the tag on GitHub.**

## Known limits

- Hook and permission patterns match text. They reduce mistakes; they do not sandbox a determined adversary. Use OS-level isolation for untrusted projects.
- Permission rule behaviour (for example bare `git status` versus `git status *`) has not been exercised in a live session beyond what built this workspace.
