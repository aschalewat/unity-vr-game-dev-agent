---
name: xr-origin-openxr-setup
description: Set up or verify XR Origin, XR Plug-in Management and OpenXR for Windows PC VR with an Oculus Rift CV1.
---

# xr-origin-openxr-setup

## When to use
- Configuring or auditing XR in a Unity project.

## Inputs
- Unity project, installed package versions.

## Procedure
1. Run `unity-project-reconnaissance` first.
2. In Project Settings, XR Plug-in Management, Windows Standalone tab: OpenXR enabled, no Android tab changes.
3. OpenXR feature group and interaction profiles: enable the Oculus Touch Controller profile. Confirm the exact profile name in the installed OpenXR package; mark UNVERIFIED if not seen.
4. Ensure the active OpenXR runtime is the Oculus runtime (set from the Meta PC app or via the OpenXR runtime setting; do not edit the registry without approval).
5. Scene: XR Origin (from the XR Interaction Toolkit samples or documented Create menu path) with Camera Offset, main camera, and left/right controller objects. Confirm the exact menu path in the installed XRI version.
6. Tracking origin: Floor for standing, Device for seated, exposed as a setting.
7. Rift CV1 uses outside-in sensors: document sensor count and play area expectations; do not assume Rift S behaviour.
8. List editor steps for the human; record which were verified in the Editor.

## Outputs
- XR config report
- Editor steps
- Doc updates for `docs/setup/openxr-rift-setup.md`

## Validation
- Headset checks NOT RUN until a real Rift session is recorded.
- No Quest-only features enabled.

## References
- .claude/rules/xr-openxr-input.md
- Unity Manual and package documentation for the installed versions (open them from Package Manager, or the Unity documentation site for the exact version). Do not rely on memory of API names.
- Meta Quest/Oculus PC developer documentation for the Rift runtime (verify current support for CV1 before promising compatibility).
