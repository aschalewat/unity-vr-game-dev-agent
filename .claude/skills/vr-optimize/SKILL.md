---
name: vr-optimize
description: Profile and propose evidence-based VR performance improvements.
argument-hint: "<scene or symptom>"
disable-model-invocation: true
---

# /vr-optimize

Arguments: `$ARGUMENTS`

## Inputs
- Scene and target (Rift CV1 at 90 Hz). Existing captures if any.

## Agents involved
- vr-performance-engineer (lead)
- unity-vr-architect
- unity-gameplay-engineer (applies approved changes)

## Allowed changes
- Reports under `docs/performance/`. Code changes only after the human approves a specific proposal.

## Procedure
1. Run the skill `vr-profiling-optimisation`: define scenario, capture a baseline, identify the bottleneck (CPU or GPU).
2. Propose changes ranked by evidence, effort and risk.
3. After an approved change, capture again and compare.

## Expected outputs
- Baseline and after measurements
- Ranked proposals

## Validation
- Every claim cites a capture, scene, hardware and settings.
- Unmeasured items are labelled NOT MEASURED.

## Stop conditions
- No Unity or no capture available: write the capture plan and stop.

Common rules: no fabricated facts, headset tests are NOT RUN unless a real session is recorded, no commit or publish without human approval. Report in the format of `.claude/rules/agent-handoff.md`.
