---
id: OBS-009
title: "Audio and Video Out of Sync"
slug: obs-009-audio-video-desync
platforms: [Windows, macOS, Linux]
category: Audio
tags: [desync, lip sync, sync offset, sample rate, Bluetooth audio, audio delay]
last_reviewed: 2026-12-22
sources:
  - title: "Audio Mixer Guide"
    url: "https://obsproject.com/kb/audio-mixer-guide"
  - title: "Audio Sources"
    url: "https://obsproject.com/kb/audio-sources"
  - title: "Encoding Performance Troubleshooting"
    url: "https://obsproject.com/kb/encoding-performance-troubleshooting"
---

# Audio and Video Out of Sync

## Quick answer

First decide whether the gap is constant or gets worse over time. For a constant delay, use **Sync Offset** in Advanced Audio Properties to compensate for the affected source. For drifting sync, crackles, or robot audio, match the sample rate across OBS and the OS (48 kHz is a common baseline), switch to wired audio if possible, and reduce encoding load.

## Symptom

- The user's voice or desktop audio is ahead of or behind the video (lip-sync is off).
- The gap is identical at the start and end of a recording, or it grows noticeably over several minutes.
- Audio may crackle, sound robotic, or cut out when the system is under load.
- Only the microphone is out of sync, or only game/desktop audio is out of sync.

## Likely causes

1. A constant capture/processing delay from a device, virtual cable, or wireless audio path.
2. Sample-rate mismatch between OBS and the microphone/output device (for example, 44.1 kHz vs 48 kHz).
3. Bluetooth or other wireless audio hardware adding latency or clock drift.
4. GPU/CPU overload causing OBS to drop or delay audio/video data (see OBS-002).
5. A third-party audio routing or processing tool adding latency.
6. A stale or incorrect Sync Offset value on one source.
7. On Windows, device timestamp behavior that does not match the capture device.

## Step-by-step fix

1. **Classify the problem with a test recording.** Record 60–120 seconds and clap or show a visual marker at the start and again near the end. Play it back:
   - **Same offset start to finish** → constant delay; go to step 5 for Sync Offset.
   - **Gap grows over time, or audio crackles/drops** → drift/clock/load issue; work through steps 2–4 first.
2. **Match sample rates and restart OBS.**
   - In OBS: **Settings → Audio → Sample Rate** → **48 kHz** (or the same rate every device uses). Restart OBS after changing it.
   - On Windows: **Sound Control Panel → Recording/Playback → device → Properties → Advanced** and choose a supported 2-channel 48,000 Hz format.
   - On macOS: open **Audio MIDI Setup**, select the device, and set the format to 48,000 Hz if the device supports it.
   - Do not force a sample rate the hardware does not support.
3. **Remove wireless and extra routing from the path.** Test with a wired microphone/headphones and without Bluetooth, virtual cables, or third-party audio processors between the device and OBS.
4. **Reduce system load.** If sync issues appear with crackling or dropped frames, lower output resolution/FPS, choose a supported hardware encoder, simplify scenes, and check the OBS log for rendering/encoding lag.
5. **Compensate for a constant delay.** Open **Edit → Advanced Audio Properties**, find the affected source, and adjust its **Sync Offset** in milliseconds. Change the value in small increments, record a new clap test, and compare playback. Use this for a consistent offset only; it will not fix drift that grows over time.
6. **Test device timestamps on Windows (if applicable).** For an **Audio Input Capture** or **Audio Output Capture** source, open the source properties and test **Use Device Timestamps**. If it improves sync, keep it; if it makes no difference or worsens the delay, revert it.
7. **Reset and rebuild the source if needed.** Remove and re-add the audio source after changing sample rates, then re-test.

## Verify the fix

Record a 2–3 minute test clip with a clap or visual marker at the beginning, middle, and end. Check the audio waveform against the video in a media player or editor. The offset should be consistent and small at all three points, with no crackling.

## Escalate to Tier 2/3 if

- Sync drifts or audio crackles after matching sample rates, using wired devices, and reducing load to a simple scene.
- Sync is correct in local playback but wrong only on a specific streaming platform or recording player.
- A third-party virtual audio device is in the chain and cannot be removed.

Collect: OS and OBS versions, audio devices and connection type (USB/3.5 mm/Bluetooth/XLR), sample rates in OBS and the OS, OBS log, Sync Offset and timestamp settings, short test recording, and whether the issue affects mic, desktop audio, or both.

## Related articles

- [OBS-006 — Microphone Not Detected or Silent](./OBS-006-microphone-not-detected.md)
- [OBS-002 — Encoding Overloaded or Choppy Output](./OBS-002-encoding-overloaded.md)
- [OBS-012 — Recording Stutters While Streaming Is Fine](./OBS-012-recording-stutter.md)

## Sources

- OBS Project — [Audio Mixer Guide](https://obsproject.com/kb/audio-mixer-guide) (reviewed 2026-12-22)
- OBS Project — [Audio Sources](https://obsproject.com/kb/audio-sources) (reviewed 2026-12-22)
- OBS Project — [Encoding Performance Troubleshooting](https://obsproject.com/kb/encoding-performance-troubleshooting) (reviewed 2026-12-22)
