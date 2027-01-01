# Security and licence review

Fill the `{{placeholders}}` before use. Paste into Claude Code or reference from a command.

## Context
Scope: {{dependencies_assets_scripts}}. Registers: `docs/security/`.

## Objective
Review dependencies, assets, scripts and settings for security and licence risk.

## Constraints
- British spelling.
- Follow `CLAUDE.md` and `.claude/rules/`.
- No secrets or machine-specific absolute paths in outputs.
- Read only. Never give a definitive legal opinion.

## Expected artefacts
- Review report
- Register updates proposed
- Recommendations for human decision

## Acceptance criteria
- No unknown licence passes silently.
- No secrets or absolute paths found, or listed.

## Evidence required
- Sources read for each licence and version; unverified items listed.

## Do not assume
- That a headset is connected.
- Package versions or API names you have not read from files or official docs.
- That Unity code compiles unless Unity compiled it.
- That an asset's licence is permissive.
