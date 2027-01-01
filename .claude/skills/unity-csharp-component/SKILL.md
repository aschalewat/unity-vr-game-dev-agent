---
name: unity-csharp-component
description: Implement a small, testable Unity C# component following project lifecycle, serialisation and allocation rules.
---

# unity-csharp-component

## When to use
- Adding or changing gameplay or support MonoBehaviours.

## Inputs
- Approved requirement, target assembly, owner area.

## Procedure
1. Separate pure logic (plain C# class) from the MonoBehaviour that wires it to Unity.
2. Create the class in the right asmdef and namespace.
3. Add `[SerializeField] private` references and an `OnValidate`/`Awake` check with a clear error message naming object and field.
4. Subscribe in `OnEnable`, unsubscribe in `OnDisable`.
5. Avoid allocations in `Update`; cache references; no `Find` by name.
6. Expose tunables via a ScriptableObject if more than a couple of values.
7. Write Edit Mode tests for the plain class, and a Play Mode test if lifecycle matters.
8. State compile status honestly.

## Outputs
- Component and logic classes
- Tests
- Short note on editor wiring steps

## Validation
- Review against `.claude/rules/unity-csharp.md`.
- Tests exist and were run, or are NOT RUN.

## References
- .claude/rules/unity-csharp.md
- Unity Manual and package documentation for the installed versions (open them from Package Manager, or the Unity documentation site for the exact version). Do not rely on memory of API names.
