---
name: unity-project-reconnaissance
description: Inspect a Unity project and the machine to establish Unity version, packages, pipeline, XR settings, tests and compatibility before any change.
---

# unity-project-reconnaissance

## When to use
- Start of any task on a Unity project.
- Before choosing package versions or editing ProjectSettings.

## Inputs
- Project root (or none).

## Procedure
1. `git status` and `git log -5`. Note uncommitted work; do not touch it.
2. Read `ProjectSettings/ProjectVersion.txt` for the Unity version.
3. Read `Packages/manifest.json` and `packages-lock.json`: list render pipeline, XR Management, OpenXR, XR Interaction Toolkit, Input System, Test Framework with exact versions.
4. Read `ProjectSettings/GraphicsSettings.asset` and `QualitySettings` references to identify URP or Built-in.
5. Locate XR settings (`ProjectSettings/XRSettings.asset`, `Assets/XR/`), `.inputactions` files and asmdefs.
6. List tests and their assemblies.
7. Check installed editors: read Unity Hub paths from `%APPDATA%\UnityHub\secondaryInstallPath.json` and look for `Editor\Unity.exe`. Never assume a fixed install folder.
8. Check the active OpenXR runtime (registry `HKLM\SOFTWARE\Khronos\OpenXR\1` value `ActiveRuntime`) and that the Oculus service is running.
9. Compare package versions with the Unity version's verified/recommended set in the package documentation; mark each as VERIFIED (read from files or docs) or UNVERIFIED.

## Outputs
- Reconnaissance report: versions, pipeline, XR state, tests, gaps, risks, UNVERIFIED list

## Validation
- Every version quoted came from a file or document you read.
- No file was modified.

## References
- `templates/project-plan.md`
- Unity Manual and package documentation for the installed versions (open them from Package Manager, or the Unity documentation site for the exact version). Do not rely on memory of API names.
