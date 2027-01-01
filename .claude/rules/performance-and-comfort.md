---
paths:
  - "UnityProject/**/*.cs"
  - "UnityProject/ProjectSettings/**"
  - "docs/performance/**"
---
# Performance and VR comfort

- Rift CV1 display is 2160x1200 at 90 Hz, so the frame budget is about 11.1 ms for CPU and GPU together on one machine. Confirm the supersampling and refresh rate actually in use from the runtime before quoting budgets.
- Frame drops cause discomfort. Prefer stable frame time over peak fidelity.
- Never claim an improvement without a before and after measurement (Unity Profiler, Frame Debugger, `FrameTimingManager` or the Meta/Oculus performance tools) captured on the target hardware, with the scene, build type and settings recorded.
- Avoid per-frame allocations, expensive physics queries per frame, and real-time shadows or transparency overdraw without measurement.
- URP settings (MSAA, render scale, shadow distance, post-processing) are tuned per measurement and recorded in an ADR.
- Comfort: no artificial camera motion or rotation without player control, snap turn default, vignette during locomotion, UI at a comfortable distance (about 1 to 2 m) and readable size, avoid head-locked UI.
- Provide a quality tier or render-scale option for lower-spec GPUs.
