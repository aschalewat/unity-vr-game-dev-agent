---
name: xr-locomotion-comfort
description: Design and implement comfortable VR locomotion and turning.
---

# xr-locomotion-comfort

## When to use
- Adding movement, teleportation or turning.

## Inputs
- Game movement needs and play-area size.

## Procedure
1. Default to teleportation and snap turn; offer smooth locomotion only as an option.
2. Provide seated and standing tracking modes.
3. Add a vignette during smooth motion; allow disabling.
4. Never move or rotate the camera without player input.
5. Keep acceleration low and constant speed; no head bobbing.
6. Respect the room-scale limits of Rift CV1 sensors; avoid forcing players to turn their back to the sensors in normal play.
7. Expose comfort settings in the pause menu and persist them.
8. Prepare a comfort test protocol: 10-minute session, record discomfort score. Mark NOT RUN until done.

## Outputs
- Locomotion plan and code
- Settings UI requirements
- Comfort test protocol

## Validation
- Comfort claims are supported by recorded tests or labelled untested.

## References
- .claude/rules/performance-and-comfort.md
- Unity Manual and package documentation for the installed versions (open them from Package Manager, or the Unity documentation site for the exact version). Do not rely on memory of API names.
