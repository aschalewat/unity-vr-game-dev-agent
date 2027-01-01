---
name: world-space-ui-vr
description: Build readable, comfortable world-space UI that is operable with VR controllers.
---

# world-space-ui-vr

## When to use
- Menus, HUD, score displays, settings screens.

## Inputs
- UI requirements and distance/size targets.

## Procedure
1. Use a world-space Canvas at 1 to 2 m, scaled so text subtends a readable angle; start from a body text height of roughly 1.5 to 2 degrees and verify in headset.
2. Avoid head-locked UI; use lazy-follow or fixed-in-world panels.
3. Use XR UI interaction (ray or poke) from the installed XRI version; confirm component names in the package.
4. High contrast, large hit targets, no thin fonts, subtitles for important audio.
5. Provide pause, restart and quit with confirmation.
6. Test UI logic headless; readability checks are NOT RUN until viewed on the Rift.

## Outputs
- UI prefabs plan/scripts
- Accessibility checklist

## Validation
- Readability and reach distances are tested on a headset or labelled NOT RUN.

## References
- Unity Manual and package documentation for the installed versions (open them from Package Manager, or the Unity documentation site for the exact version). Do not rely on memory of API names.
