---
id: OBS-012
title: "Recording Stutters While Streaming Is Fine"
slug: obs-012-recording-stutter
platforms: [Windows, macOS, Linux]
category: Recording and performance
tags: [recording stutter, choppy recording, encoding overloaded, external drive, recording quality, hardware encoder]
last_reviewed: 2026-12-22
sources:
  - title: "Standard Recording Output Guide"
    url: "https://obsproject.com/kb/standard-recording-output-guide"
  - title: "Encoding Performance Troubleshooting"
    url: "https://obsproject.com/kb/encoding-performance-troubleshooting"
  - title: "Quick Start Guide"
    url: "https://obsproject.com/kb/quick-start-guide"
---

# Recording Stutters While Streaming Is Fine

## Quick answer

A smooth stream with a stuttering recording usually means the recording path is heavier than the stream path: a higher recording quality preset, a second encoder, or a slow/full destination drive. Record to a local SSD with free space, use **Same as stream** or a supported hardware encoder, and lower recording resolution/FPS or quality if needed.

## Symptom

- The live stream looks smooth, but the local recording stutters, freezes, or has dropped frames.
- "Encoding overloaded" appears only after starting a recording or while streaming and recording at the same time.
- Recorded audio drifts or sounds choppy in the stuttered sections.
- The recording plays smoothly on one machine but stutters elsewhere; or the issue only happens with a particular recording folder/drive.

## Likely causes

1. **Recording quality/encoder is heavier than streaming.** In Simple output mode, any recording quality other than **Same as stream** uses extra resources and may use a different encoder.
2. **Streaming and recording with separate encoders** on limited GPU/CPU hardware.
3. **Slow or full destination drive**, such as an external USB HDD, network share, cloud-synced folder, or nearly full SSD.
4. Base/output resolution or frame rate is too high for the hardware while gaming.
5. Complex scenes, Browser Sources, or filters consume resources before encoding even begins.
6. CPU-bound software encoding while the CPU is already busy with the game.
7. Windows permissions/background load issues that starve OBS of GPU time.

## Step-by-step fix

1. **Check the recording destination.** Confirm free disk space and switch **Settings → Output → Recording Path** to a fast local SSD. Avoid external USB drives, network shares, and actively syncing cloud folders for testing.
2. **Use the lightest recording encoder/quality that meets your needs.**
   - In Simple output mode, set **Recording Quality** to **Same as stream** for the lowest extra overhead; other presets take extra resources.
   - If you need a separate recording encoder in Advanced mode, choose a hardware encoder supported by your GPU (for example NVENC, Quick Sync, AMF, or Apple VT) rather than a heavy software preset.
3. **If streaming and recording simultaneously, reduce duplicate work.** Use the same encoder where possible, or lower the recording quality/resolution so two encodes are not fighting for the GPU/CPU.
4. **Lower video load.** In **Settings → Video**, try reducing Output (Scaled) Resolution (for example, 1080p to 720p) and/or FPS (60 to 30) to see whether recording smooths out.
5. **Reduce GPU contention.** On Windows, run OBS as administrator, close GPU-heavy background apps, cap the game's frame rate or enable V-Sync, and simplify scenes per OBS-002.
6. **Get a baseline with the Auto-Configuration Wizard.** Run **Tools → Auto-Configuration Wizard** and compare its output/recording settings with your custom settings.
7. **Review the OBS log.** Look for encoding lag, skipped frames, and disk-write warnings after a test recording.

## Verify the fix

Record for 5–10 minutes under your normal game/stream load to the local SSD. Play the recording back and confirm it is smooth, audio stays in sync, and the OBS log no longer reports encoding lag or disk errors.

## Escalate to Tier 2/3 if

- Recording still stutters with a simple scene, 720p at 30 FPS, a supported hardware encoder, and a healthy local SSD.
- The log reports disk-write errors even though free space and drive health are fine.
- Only one specific application/game triggers stutter while recording, even at low settings.

Collect: CPU/GPU/RAM specs, OBS version, OBS log, screenshot of Output/Recording and Video settings, destination drive type/file system/free space, a short sample recording, and whether streaming was running at the same time.

## Related articles

- [OBS-002 — Encoding Overloaded or Choppy Output](./OBS-002-encoding-overloaded.md)
- [OBS-011 — Corrupted Recording After a Crash](./OBS-011-corrupted-recording-after-crash.md)
- [OBS-001 — Dropped Frames While Streaming](./OBS-001-dropped-frames-streaming.md)

## Sources

- OBS Project — [Standard Recording Output Guide](https://obsproject.com/kb/standard-recording-output-guide) (reviewed 2026-12-22)
- OBS Project — [Encoding Performance Troubleshooting](https://obsproject.com/kb/encoding-performance-troubleshooting) (reviewed 2026-12-22)
- OBS Project — [Quick Start Guide](https://obsproject.com/kb/quick-start-guide) (reviewed 2026-12-22)
