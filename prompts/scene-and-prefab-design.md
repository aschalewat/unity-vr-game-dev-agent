# Scene and prefab design

Fill the `{{placeholders}}` before use. Paste into Claude Code or reference from a command.

## Context
Scene: {{scene_name}}. Requirements: {{requirements}}. Architecture: `docs/architecture/`.

## Objective
Plan the hierarchy, prefabs, serialised references, lighting, audio and Editor steps.

## Constraints
- British spelling.
- Follow `CLAUDE.md` and `.claude/rules/`.
- No secrets or machine-specific absolute paths in outputs.
- Do not hand-edit scene or prefab YAML.
- Only registered assets.

## Expected artefacts
- Scene and prefab plan
- Numbered Editor steps or a reviewed Editor script
- Validation checklist

## Acceptance criteria
- Each reference has an owner and a check.
- Asset licences recorded.

## Evidence required
- Asset register entries and the validation result.

## Do not assume
- That a headset is connected.
- Package versions or API names you have not read from files or official docs.
- That Unity code compiles unless Unity compiled it.
- That any binary asset exists.
