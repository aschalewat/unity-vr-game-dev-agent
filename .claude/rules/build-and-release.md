---
paths:
  - "UnityProject/Assets/**/Editor/**"
  - "UnityProject/ProjectSettings/**"
  - "docs/release/**"
  - ".github/workflows/**"
  - "scripts/build*"
---
# Build, packaging and release

- Windows x64 Standalone, OpenXR. Keep build settings in a committed build profile or an Editor build script; do not rely on someone's local Editor state.
- Versioning: semantic version in `ProjectSettings` plus Git tag. Version bumps and tags need human approval.
- A build is reproducible when the Unity version, package lock (`Packages/packages-lock.json`), scripting backend and command are recorded in the build manifest.
- Artefact manifest lists file hashes, Unity version, commit SHA and build date. Rollback instructions accompany every release candidate.
- No signing keys or certificates in the repository. Use external secret storage.
- Never publish, upload or distribute without explicit human approval for that release.
- CI uses pinned or controlled action versions, no Unity credentials in the repo, and uploads artefacts only from approved workflows.
