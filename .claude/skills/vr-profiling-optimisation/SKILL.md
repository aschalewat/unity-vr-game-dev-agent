---
name: vr-profiling-optimisation
description: Profile a VR scene and make evidence-based optimisation proposals.
---

# vr-profiling-optimisation

## When to use
- Frame-time, memory or loading concerns.

## Inputs
- Scene, build type and target hardware.

## Procedure
1. Define a repeatable scenario (camera path, enemies, duration).
2. Record settings: render scale, MSAA, refresh rate, Unity version, build type (development build with profiler for details, release for final).
3. Capture baseline: CPU main thread, render thread, GPU time, draw calls, SetPass calls, GC allocations per frame, memory.
4. Decide CPU-bound or GPU-bound from the captures.
5. Rank causes; propose one change at a time with expected effect.
6. Re-capture after each approved change and compare against the 11.1 ms frame budget.
7. Record in `docs/performance/` with capture file names.

## Outputs
- Performance report with numbers
- Proposals ranked

## Validation
- No claims without captures; missing data is NOT MEASURED.

## References
- .claude/rules/performance-and-comfort.md
- Unity Manual and package documentation for the installed versions (open them from Package Manager, or the Unity documentation site for the exact version). Do not rely on memory of API names.
