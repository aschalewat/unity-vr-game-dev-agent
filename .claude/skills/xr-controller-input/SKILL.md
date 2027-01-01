---
name: xr-controller-input
description: Create and verify action-based XR controller input with the Input System.
---

# xr-controller-input

## When to use
- Defining actions, bindings and the input abstraction.

## Inputs
- Design requirements for interactions.

## Procedure
1. List needed actions by purpose (Select, Activate, Move, Turn, Menu, Haptic out) not by button.
2. Define an Input Actions asset with Left Hand and Right Hand maps; bind to the Oculus Touch Controller profile paths shown by the Input System binding picker in the installed version.
3. Create an `IPlayerInput` style interface in the XR assembly; implement it over the Input System and a fake for tests.
4. Read values through the interface in gameplay; no direct `Input` calls.
5. Handle disconnected controllers: actions disabled, UI hint, no exceptions.
6. Haptics through the action/haptic API with bounded amplitude and duration.
7. Test the interface fake in Edit Mode; headset binding check is manual.

## Outputs
- `.inputactions` change plan or file
- Interface and implementations
- Tests
- Manual binding checklist

## Validation
- No hard-coded button references.
- Fake input drives a headless test.

## References
- .claude/rules/xr-openxr-input.md
- Unity Manual and package documentation for the installed versions (open them from Package Manager, or the Unity documentation site for the exact version). Do not rely on memory of API names.
