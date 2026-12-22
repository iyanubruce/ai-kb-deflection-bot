---
id: OBS-005
title: "No Desktop or Game Audio on macOS"
slug: obs-005-macos-missing-desktop-audio
platforms: [macOS]
category: Audio
tags: [macOS, no audio, desktop audio, application audio, VB-CABLE, multi-output device]
last_reviewed: 2026-12-22
sources:
  - title: "macOS Desktop Audio Capture Guide"
    url: "https://obsproject.com/kb/macos-desktop-audio-capture-guide"
  - title: "macOS Screen Capture Source"
    url: "https://obsproject.com/kb/macos-screen-capture-source"
  - title: "Audio Mixer Guide"
    url: "https://obsproject.com/kb/audio-mixer-guide"
---

# No Desktop or Game Audio on macOS

## Quick answer

On macOS 13 or later with OBS 30 or later, add a **macOS Screen Capture** source or a **macOS Audio Capture** source to capture desktop or per-application audio. On older macOS versions, OBS has no built-in desktop audio capture, so route audio through a virtual device such as VB-CABLE with a Multi-Output Device.

## Symptom

- The microphone works, but viewers/recordings hear no game, browser, or desktop audio.
- The Audio Mixer has no meter for the sound you expect to capture, or the meter moves for the mic only.
- Audio worked before an OBS or macOS update, or after switching to per-application capture.
- On OBS 28/29 with macOS 13+, hiding a macOS Screen Capture source makes its audio disappear.

## Likely causes

1. No desktop or application audio source has been added to the active scene.
2. On macOS 12 and earlier, OBS cannot capture desktop audio without third-party routing software.
3. On macOS 13+ with OBS 28/29, the capturing source is hidden or not in the active scene; hiding the source removes its audio.
4. The wrong application, window, or output device is selected.
5. On older macOS, the system output is not routed to the Multi-Output Device, or OBS is listening to the wrong Desktop Audio device.
6. The source is muted, its fader is down, or the same audio is captured twice.

## Step-by-step fix

### macOS 13+ with OBS 30 or later

1. **Add the right source.** In the active scene, click **+** under Sources and add **macOS Screen Capture** (to capture a display, application, or window with audio) or add **macOS Audio Capture** for audio-only capture.
2. **Choose what to capture.** In the source properties, pick the display, application, or window. Confirm the source is visible in the active scene; hidden sources do not contribute audio.
3. **If you only need audio from macOS Screen Capture**, keep the source visible behind other sources or set its transform to zero width and height so it contributes audio without covering the scene.
4. **Check the Audio Mixer.** Confirm the new source appears, is not muted, and its fader is raised. Play a sound and watch for meter movement.

### macOS 12 and earlier

1. **Install a virtual audio device.** Install VB-CABLE for macOS (download from VB-Audio or `brew install --cask vb-cable`), or use a loopback tool such as Loopback or Sound Siphon.
2. **Create a Multi-Output Device.** Open **Audio MIDI Setup**, click **+**, and choose **Create Multi-Output Device**.
3. **Order the devices correctly.** Uncheck VB-CABLE first, check one device you want to hear audio from (speakers or headphones), re-check VB-CABLE, and make sure your speakers/headphones are set as the Master Device.
4. **Route system audio.** In **System Settings → Sound → Output**, select the Multi-Output Device you created.
5. **Point OBS at VB-CABLE.** In OBS, go to **Settings → Audio** and set **Desktop Audio** to VB-CABLE. Play a test sound and check the OBS meter.

### All versions

6. **Remove duplicate audio paths.** If you are capturing per-application audio, do not also capture the entire desktop output. Two paths cause echo or doubled audio; see OBS-007.

## Verify the fix

Play a known sound (a local video or system alert), confirm the correct OBS Audio Mixer meter moves, and record a 20-second test clip. Play the clip back and confirm the sound is present and not doubled.

## Escalate to Tier 2/3 if

- The OBS meter moves but the recording has no audio; check track assignments and mute states before escalating.
- Only one application is silent while other apps capture correctly; some apps use output paths that per-app capture cannot isolate.
- Audio still fails after routing through VB-CABLE and selecting the correct Multi-Output Device.

Collect: macOS version, OBS version, source type and properties screenshot, Audio Mixer screenshot with source names, app that is missing audio, output device chain (including any virtual audio tools), and current OBS log.

## Related articles

- [OBS-004 — macOS Screen Capture Is Black or Blank](./OBS-004-macos-screen-capture-blank.md)
- [OBS-007 — Echo or Double Audio](./OBS-007-echo-or-double-audio.md)
- [OBS-008 — Game Audio Missing on Windows](./OBS-008-windows-game-audio-missing.md)

## Sources

- OBS Project — [macOS Desktop Audio Capture Guide](https://obsproject.com/kb/macos-desktop-audio-capture-guide) (reviewed 2026-12-22)
- OBS Project — [macOS Screen Capture Source](https://obsproject.com/kb/macos-screen-capture-source) (reviewed 2026-12-22)
- OBS Project — [Audio Mixer Guide](https://obsproject.com/kb/audio-mixer-guide) (reviewed 2026-12-22)
