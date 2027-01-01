---
name: windows-build-packaging
description: Create and package a reproducible Windows x64 PC VR build.
---

# windows-build-packaging

## When to use
- Producing a build or release candidate.

## Inputs
- Build type, `UNITY_EDITOR_PATH`, version.

## Procedure
1. Confirm Unity version and a clean or recorded Git state.
2. Prefer a committed Editor build script exposing a `BuildPipeline` entry method; invoke it in batch mode with `-executeMethod`. Review that script before running it.
3. Set scripting backend and settings in the script or profile, not by hand.
4. Run the build with log output to a file; check for errors.
5. Create the manifest: Unity version, commit SHA, hash of `packages-lock.json`, command, SHA-256 of each artefact.
6. Zip the build; write rollback steps (previous artefact and version).
7. Do not sign or upload without approval.

## Outputs
- Build folder
- Manifest
- Zip
- Rollback notes

## Validation
- Build runs without a headset and fails gracefully (manual check).
- Manifest hashes match the files.

## References
- .claude/rules/build-and-release.md
- Unity Manual and package documentation for the installed versions (open them from Package Manager, or the Unity documentation site for the exact version). Do not rely on memory of API names.
