---
paths:
  - "UnityProject/**/*.cs"
  - "UnityProject/**/*.asmdef"
---
# Unity C# conventions and lifecycle safety

- Assemblies: one asmdef per feature area under `UnityProject/Assets/_Project/Scripts/`; Editor code in separate Editor asmdefs; tests in `Tests/EditMode` and `Tests/PlayMode` asmdefs. Pure gameplay logic in a no-engine-reference assembly where practical.
- Namespaces mirror folders, for example `Company.Game.Gameplay`. Replace the placeholder company/game names once, in an ADR.
- Small cohesive MonoBehaviours. Separate gameplay logic from presentation and from device input.
- Serialise references with `[SerializeField] private`. Validate in `OnValidate` or `Awake` with an error naming the object and field. No `GameObject.Find` or name-based lookups.
- Lifecycle: subscribe in `OnEnable`, unsubscribe in `OnDisable`. Do not touch other components in `Awake` unless they are on the same object. Check `destroyed` objects with Unity null semantics, not `?.`/`??` on `UnityEngine.Object`.
- No blocking work on the main thread. Async uses cancellation tokens tied to `destroyCancellationToken` or an explicit owner. No Unity API calls from other threads.
- No per-frame allocations in `Update`/hot paths: no LINQ, string concatenation, closures, `new` collections, `GetComponent` each frame. Cache references.
- Pool frequently spawned objects only when profiling justifies it.
- Tunable data in ScriptableObjects. No hidden global state; singletons need a documented reason.
- Deterministic gameplay logic where practical: inject time and random sources.
- Public APIs get XML summaries only where behaviour is not obvious. Keep comments for the why.
