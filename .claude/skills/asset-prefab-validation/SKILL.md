---
name: asset-prefab-validation
description: Validate assets, import settings, prefabs and references against project conventions.
---

# asset-prefab-validation

## When to use
- Adding or changing scenes, prefabs, materials or imported assets.

## Inputs
- Asset paths.

## Procedure
1. List assets and confirm each has a `.meta` file and register entry with licence.
2. Check naming, folder location and import settings against `.claude/rules/assets-scenes-prefabs.md`.
3. Check prefabs for missing scripts and unset serialised references. Do this with a reviewed Editor script or a documented manual Editor step; do not parse YAML ad hoc to modify it.
4. Check texture sizes and compression, audio load types, mesh read/write flags against budgets.
5. Report violations with asset path and fix.

## Outputs
- Validation report

## Validation
- Zero unregistered assets; zero missing references, or listed.

## References
- .claude/rules/assets-scenes-prefabs.md
- Unity Manual and package documentation for the installed versions (open them from Package Manager, or the Unity documentation site for the exact version). Do not rely on memory of API names.
