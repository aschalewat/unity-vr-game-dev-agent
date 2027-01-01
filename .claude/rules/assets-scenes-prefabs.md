---
paths:
  - "UnityProject/Assets/**/*.unity"
  - "UnityProject/Assets/**/*.prefab"
  - "UnityProject/Assets/**/*.asset"
  - "UnityProject/Assets/**/*.mat"
  - "UnityProject/Assets/**/*.meta"
---
# Scene, prefab, ScriptableObject and asset organisation

- Layout under `UnityProject/Assets/_Project/`: `Scripts/`, `Prefabs/`, `Scenes/`, `ScriptableObjects/`, `Materials/`, `Art/`, `Audio/`, `Input/`, `Tests/`. Third-party packages stay out of `_Project/`.
- Unity YAML scene/prefab files are edited by the Unity Editor. Do not hand-edit them or fabricate GUIDs. Describe editor steps in docs, or write Editor scripts that are reviewed first.
- Never delete, move or rename assets without their `.meta` file and without checking references. Deleting assets needs human approval.
- Prefab variants over scene overrides. One responsibility per prefab. Keep scenes small; use additive scenes for large content.
- Use only assets with recorded provenance and licence in `docs/security/asset-register.md`. Do not download or import unapproved assets.
- Import settings: textures with explicit max size and compression, audio with explicit load type, models with read/write disabled unless needed.
- Name by purpose: `PascalCase`, prefix by type where helpful (`SO_`, `M_`, `T_`).
