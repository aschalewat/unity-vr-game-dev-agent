---
paths:
  - "UnityProject/Assets/**/XR/**"
  - "UnityProject/Assets/**/Input/**"
  - "UnityProject/Assets/**/*.inputactions"
  - "UnityProject/ProjectSettings/XR*"
  - "UnityProject/Packages/manifest.json"
---
# XR, OpenXR and input conventions

- Target: PC VR via OpenXR with the Oculus/Meta runtime selected as the active OpenXR runtime. Start Windows build target and Standalone only; no Android settings in the PC profile.
- Headset is an **Oculus Rift CV1**: outside-in tracking (sensors and play area), Oculus Touch controllers. Do not assume Rift S, Quest Link or other devices behave identically. Record differences in `docs/setup/openxr-rift-setup.md`.
- Use Input System actions and an `.inputactions` asset. No hard-coded buttons or `Input.GetKey` for XR.
- Enable only the OpenXR interaction profiles and features the project needs. Check the exact feature names and package versions in the installed packages (`Packages/manifest.json`, package docs). Mark anything not confirmed `UNVERIFIED`.
- Do not use Quest-only features (hand tracking, passthrough, Meta XR SDK specifics) unless an ADR approves them and they are verified on PC runtime.
- Abstract device input behind an interface so gameplay logic runs without a headset (tests, editor simulator).
- Handle missing headset or controllers gracefully: no exceptions, a visible fallback state, and a log message with the cause.
- Comfort: provide snap turn, vignette option, seated and standing modes. Never move the camera without player input unless explicitly designed and reviewed.
- Haptics through the action system with amplitude and duration limits.
