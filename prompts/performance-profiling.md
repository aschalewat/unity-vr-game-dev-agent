# Performance profiling and optimisation

Fill the `{{placeholders}}` before use. Paste into Claude Code or reference from a command.

## Context
Scene: {{scene}}. Hardware: {{gpu_cpu}}. Refresh: {{hz}}. Existing captures: {{files}}.

## Objective
Establish baseline, find the bottleneck, propose evidence-based changes.

## Constraints
- British spelling.
- Follow `CLAUDE.md` and `.claude/rules/`.
- No secrets or machine-specific absolute paths in outputs.
- No code changes without approval.

## Expected artefacts
- Performance report in `docs/performance/`

## Acceptance criteria
- Every claim has a capture, scenario and settings; before and after compared.

## Evidence required
- Capture files, frame-time figures, tool and version.

## Do not assume
- That a headset is connected.
- Package versions or API names you have not read from files or official docs.
- That Unity code compiles unless Unity compiled it.
- Any number you did not measure.
