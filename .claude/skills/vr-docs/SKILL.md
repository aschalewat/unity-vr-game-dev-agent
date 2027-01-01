---
name: vr-docs
description: Update documentation from verified repository state.
argument-hint: "[area or file]"
---

# /vr-docs

Arguments: `$ARGUMENTS`

## Inputs
- The area to update.

## Agents involved
- documentation-engineer (lead)

## Allowed changes
- `docs/**`, README, CHANGELOG, CONTRIBUTING only.

## Procedure
1. Read the actual files, settings and scripts in the area.
2. Update docs to match; run any documented command you quote, or label it UNVERIFIED.
3. Run `python scripts/validate-workspace.py` for link checks.
4. Report mismatches found in code or settings to the Orchestrator.

## Expected outputs
- Updated docs
- Mismatch list

## Validation
- Relative links resolve.
- Commands are verified or labelled.

## Stop conditions
- Doc requires a decision the human has not made: ask.

Common rules: no fabricated facts, headset tests are NOT RUN unless a real session is recorded, no commit or publish without human approval. Report in the format of `.claude/rules/agent-handoff.md`.
