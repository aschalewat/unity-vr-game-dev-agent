---
name: rift-runtime-troubleshooting
description: Diagnose common Oculus Rift CV1 and OpenXR runtime problems on Windows.
---

# rift-runtime-troubleshooting

## When to use
- Headset not detected, black screen, wrong runtime, tracking loss, low frame rate.

## Inputs
- Symptoms, what changed, logs.

## Procedure
1. Check the Oculus/Meta PC app is running and `OVRService` is running.
2. Check the headset and sensors are connected (USB 3.0 for sensors and HDMI to the GPU) in the Oculus app device setup.
3. Check the active OpenXR runtime is the Oculus runtime (registry `ActiveRuntime` key); switch only with the user's approval, via the Meta app setting.
4. Check Unity: OpenXR enabled on the Windows Standalone tab, Touch profile enabled, correct Initialize XR on Startup, Editor Play mode runs in the headset.
5. Check the Unity log and OVR logs for runtime initialisation errors.
6. Differentiate: tracking (sensors, lighting, USB), runtime (version, OpenXR active), Unity (settings), GPU (driver, load).
7. Document the fix and the evidence in `docs/troubleshooting/`.

## Outputs
- Diagnosis and ordered fix list

## Validation
- Each cause is supported by evidence you saw; guesses are labelled.

## References
- Meta and Oculus support documentation for the current runtime (confirm CV1 support before advising).
