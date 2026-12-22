---
id: OBS-007
title: "Echo or Double Audio"
slug: obs-007-echo-or-double-audio
platforms: [Windows, macOS, Linux]
category: Audio
tags: [echo, double audio, duplicate audio, monitoring, audio feedback, audio input capture]
last_reviewed: 2026-12-22
sources:
  - title: "Audio Sources"
    url: "https://obsproject.com/kb/audio-sources"
  - title: "Audio Mixer Guide"
    url: "https://obsproject.com/kb/audio-mixer-guide"
  - title: "Application Audio Capture Guide"
    url: "https://obsproject.com/kb/application-audio-capture-guide"
  - title: "macOS Desktop Audio Capture Guide"
    url: "https://obsproject.com/kb/macos-desktop-audio-capture-guide"
---

# Echo or Double Audio

## Quick answer

Echo or doubled audio usually means the same sound is being captured twice or is being monitored through speakers. Apply one sound at a time, watch which Audio Mixer meters move, remove the duplicate capture path, and set monitoring to **Monitor Off** unless you are using headphones.

## Symptom

- Viewers hear the user's voice twice, or the user's voice comes back as an echo.
- Game or desktop audio sounds doubled, hollow, or flanged in the stream or recording.
- Two Audio Mixer meters move when only one sound is playing.
- Audio sounds fine in the OBS preview or local speakers, but the recorded file has echo.

## Likely causes

1. The same device is selected globally in **Settings → Audio** and also added as an **Audio Input Capture** or **Audio Output Capture** source in a scene. OBS explicitly warns that this causes an echo effect.
2. **Desktop Audio** is capturing the same sound as an **Application Audio Capture** source, or two per-application sources overlap.
3. A source's **Audio Monitoring** is set to monitor through speakers, creating an acoustic feedback loop.
4. The microphone picks up speaker output (acoustic echo) rather than a software duplication.
5. Duplicate or forgotten sources exist in other scenes or nested scenes.

## Step-by-step fix

1. **Isolate the duplicate.** Play one sound at a time: speak into the mic, then play game audio, then play desktop audio. Watch the Audio Mixer meters. If two meters move for one sound, you have found a duplicate capture path.
2. **Keep one path per device.**
   - If you added **Audio Input Capture** or **Audio Output Capture** in a scene, open **Settings → Audio** and set the matching global device to **Disabled**.
   - If you use **Application Audio Capture (BETA)** or macOS per-application audio, set **Desktop Audio** to **Disabled** in **Settings → Audio**.
   - On macOS 13+ with OBS 30+, do not capture the same app with both macOS Screen Capture audio and a separate application audio source.
3. **Turn off unnecessary monitoring.** Click the gear icon in the Audio Mixer (or **Edit → Advanced Audio Properties**). Set **Audio Monitoring** to **Monitor Off** for the microphone and desktop audio unless you deliberately need to hear that source through headphones. If you do need monitoring, use headphones, not speakers.
4. **Check the physical room.** If the mic picks up speakers, use headphones, lower speaker volume, move the mic away from speakers, or reduce mic gain. Noise Suppression is not a substitute for removing the feedback path.
5. **Clean up scenes and sources.** Remove unused duplicate sources, then check every scene for leftovers. A source you forgot in another scene can become active later.
6. **Record a clean test.** After making changes, record a 30-second clip with headphones on and listen for doubling before going live.

## Verify the fix

With one sound playing, only one Audio Mixer meter should respond. A 30-second recording should contain a single clean voice/game track, and a remote viewer or call participant should confirm there is no echo.

## Escalate to Tier 2/3 if

- Only one meter moves per source and monitoring is off, but echo remains in the output.
- Third-party audio routing software (for example, VoiceMeeter, Loopback, or virtual cables) is installed and the routing path is unclear.
- The echo appears only on one platform or only during streams, not in local recordings.

Collect: screenshot of the Audio Mixer with source names, screenshot of Advanced Audio Properties (monitoring and sync columns), OBS log, audio devices in use, third-party audio software installed, and a short test recording that demonstrates the echo.

## Related articles

- [OBS-006 — Microphone Not Detected or Silent](./OBS-006-microphone-not-detected.md)
- [OBS-005 — No Desktop or Game Audio on macOS](./OBS-005-macos-missing-desktop-audio.md)
- [OBS-008 — Game Audio Missing on Windows](./OBS-008-windows-game-audio-missing.md)

## Sources

- OBS Project — [Audio Sources](https://obsproject.com/kb/audio-sources) (reviewed 2026-12-22)
- OBS Project — [Audio Mixer Guide](https://obsproject.com/kb/audio-mixer-guide) (reviewed 2026-12-22)
- OBS Project — [Application Audio Capture Guide](https://obsproject.com/kb/application-audio-capture-guide) (reviewed 2026-12-22)
- OBS Project — [macOS Desktop Audio Capture Guide](https://obsproject.com/kb/macos-desktop-audio-capture-guide) (reviewed 2026-12-22)
