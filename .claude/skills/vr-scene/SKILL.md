---
name: vr-scene
description: Plan or implement scene and prefab changes.
argument-hint: "<scene or prefab description>"
disable-model-invocation: true
---

# /vr-scene

Arguments: `$ARGUMENTS`

## Inputs
- Requirements and the scene map from the architecture.

## Agents involved
- unity-vr-architect
- unity-art-technical-artist
- unity-xr-interaction-engineer
- unity-ui-audio-engineer

## Allowed changes
- Plans and Editor scripts only. Scene and prefab YAML are changed by the Unity Editor, not by hand. Existing assets are never deleted or moved without approval.

## Procedure
1. Read the scene map and existing scenes (as text) to list objects and references.
2. Produce a plan: hierarchy, prefabs, serialised references, layers, tags, lighting, audio.
3. Run `asset-prefab-validation` against assets involved.
4. Give numbered Editor steps for the human, or a reviewed Editor script that does them.
5. Define a validation test (Edit/Play Mode reference checks).

## Expected outputs
- Scene and prefab plan
- Editor steps or reviewed script
- Validation checklist

## Validation
- Every serialised reference has an owner and a validation.
- Assets used appear in the asset register.

## Stop conditions
- Request needs assets without provenance: stop and ask.

Common rules: no fabricated facts, headset tests are NOT RUN unless a real session is recorded, no commit or publish without human approval. Report in the format of `.claude/rules/agent-handoff.md`.
