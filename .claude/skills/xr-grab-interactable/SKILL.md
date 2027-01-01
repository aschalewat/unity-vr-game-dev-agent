---
name: xr-grab-interactable
description: Implement grab and interactable objects with the XR Interaction Toolkit.
---

# xr-grab-interactable

## When to use
- Weapons, props and manipulable objects.

## Inputs
- Interaction design and XRI version.

## Procedure
1. Confirm XRI version and its interactable/interactor class names in the installed package; mark UNVERIFIED if not seen.
2. Create a prefab plan: collider, Rigidbody settings, interactable component, attach transform, throw settings.
3. Separate item behaviour (fire, reload) into a component reacting to select and activate events.
4. Subscribe to events in `OnEnable` and unsubscribe in `OnDisable`.
5. Provide haptic and audio feedback hooks.
6. Add a test for item logic with a fake interactor event source.
7. Write manual Rift checks: grab, release, throw, drop on floor, reach limits.

## Outputs
- Prefab/Editor steps
- Item component
- Tests
- Manual checklist

## Validation
- Item logic works headless; grab feel is NOT RUN until tested on device.

## References
- Unity Manual and package documentation for the installed versions (open them from Package Manager, or the Unity documentation site for the exact version). Do not rely on memory of API names.
