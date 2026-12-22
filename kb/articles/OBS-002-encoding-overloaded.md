---
id: OBS-002
title: "Encoding Overloaded or Choppy Output"
slug: obs-002-encoding-overloaded
platforms: [Windows, macOS, Linux]
category: Performance and encoding
tags: [encoding overloaded, laggy stream, choppy recording, skipped frames, GPU overload]
last_reviewed: 2026-12-22
sources:
  - title: "Encoding Performance Troubleshooting"
    url: "https://obsproject.com/kb/encoding-performance-troubleshooting"
  - title: "Quick Start Guide"
    url: "https://obsproject.com/kb/quick-start-guide"
---

# Encoding Overloaded or Choppy Output

## Quick answer

"Encoding overloaded" means OBS is not getting enough GPU or CPU time to render and encode your scene. On Windows, first try running OBS as administrator, then cap the game's frame rate, lower the output resolution or FPS, and remove expensive sources and filters.

## Symptom

- OBS shows **"Encoding overloaded! Consider reducing settings..."** or similar warnings.
- The stream or recording is choppy, laggy, or stutters while the game itself runs at a high frame rate.
- OBS preview may stutter, and recording playback has dropped frames even though the network is fine.
- The OBS log or Stats panel shows rendering or encoding lag.

## Likely causes

1. The GPU is saturated by an uncapped game frame rate or other GPU-heavy applications.
2. Output resolution or frame rate is too high for the hardware.
3. A complex scene with many Browser Sources, high-resolution Media Sources, or heavy filters.
4. **Multi-adapter Compatibility** is enabled on a single-GPU system where it is not needed.
5. Older Windows gaming features (Game Mode/Game DVR) are competing for resources. On Windows 10 versions older than 1809, Game Mode should be disabled.
6. The chosen encoder is CPU-heavy and the CPU is the bottleneck.

## Step-by-step fix

1. **Run OBS as administrator (Windows).** Close OBS, right-click the OBS shortcut, and choose **Run as administrator**. This lets OBS ask Windows to reserve GPU capacity.
2. **Close unnecessary GPU-heavy apps.** Check Task Manager (Windows) or Activity Monitor (macOS) and close apps you opened that are using significant GPU resources.
3. **Cap the game's frame rate.** Limit the game to your monitor's refresh rate or enable V-Sync. If problems persist, cap it to match the OBS frame rate. Lower the game's graphics settings if needed.
4. **Disable Multi-adapter Compatibility when it is not required.** Open the Game Capture source properties and uncheck **Multi-adapter Compatibility**. Only leave it on for setups that truly need it, such as SLI/CrossFire or some multi-GPU laptops.
5. **Lower output resolution, then frame rate.** Go to **Settings → Video**. Reduce **Output (Scaled) Resolution** first (for example, 1080p to 720p), then reduce the common FPS value (for example, 60 to 30). Changing Base (Canvas) Resolution is a last resort and requires repositioning sources.
6. **Simplify the scene.**
   - Remove unused sources and filters.
   - Reduce the resolution of webcam/capture sources and media files.
   - Shrink Browser Sources to the smallest size that works; replace static browser overlays with Image Sources.
   - Split an oversized Scene Collection into smaller, focused collections.
7. **Check older Windows gaming features.** On Windows 10 versions older than 1809, disable Game Mode. Disable Game DVR if it is running in the background while you use OBS.
8. **Test a hardware encoder if the CPU is the bottleneck.** Run **Tools → Auto-Configuration Wizard** or choose a supported hardware encoder (such as NVENC, Quick Sync, AMF, or Apple VT) for a baseline, then adjust quality as needed.

## Verify the fix

Play under the same conditions for 5–10 minutes with a test stream or recording. Confirm that no "Encoding overloaded" warning appears, the OBS Stats panel shows no growing encoding/rendering lag, and the output plays smoothly.

## Escalate to Tier 2/3 if

- Overload continues with a minimal scene (one game capture, no filters, 720p at 30 FPS) on hardware that should handle it.
- OBS crashes or the log shows repeated encoder initialization failures.

Collect: OBS log, CPU/GPU/RAM specs, GPU driver version, game and graphics API (DX11/DX12/Vulkan), encoder, base/output resolution and FPS, screenshot of the OBS Stats panel, and a short sample recording.

## Related articles

- [OBS-001 — Dropped Frames While Streaming](./OBS-001-dropped-frames-streaming.md)
- [OBS-012 — Recording Stutters While Streaming Is Fine](./OBS-012-recording-stutter.md)
- [OBS-003 — Game Capture Is Black or Blank](./OBS-003-game-capture-black-screen.md)

## Sources

- OBS Project — [Encoding Performance Troubleshooting](https://obsproject.com/kb/encoding-performance-troubleshooting) (reviewed 2026-12-22)
- OBS Project — [Quick Start Guide](https://obsproject.com/kb/quick-start-guide) (reviewed 2026-12-22)
