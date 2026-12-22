---
id: OBS-006
title: "Microphone Not Detected or Silent"
slug: obs-006-microphone-not-detected
platforms: [Windows, macOS, Linux]
category: Audio
tags: [microphone, no sound, audio input, muted, privacy permission, audio mixer]
last_reviewed: 2026-12-22
sources:
  - title: "Audio Sources"
    url: "https://obsproject.com/kb/audio-sources"
  - title: "Audio Mixer Guide"
    url: "https://obsproject.com/kb/audio-mixer-guide"
  - title: "macOS Permissions Guide"
    url: "https://obsproject.com/kb/macos-permissions-guide"
---

# Microphone Not Detected or Silent

## Quick answer

Confirm the mic works in the operating system, grant OBS microphone permission, then select the correct device under **Settings → Audio → Mic/Auxiliary Audio**, unmute it in the Audio Mixer, and raise the fader. If you added an Audio Input Capture source to a scene, disable the same device globally to avoid duplicate capture.

## Symptom

- The microphone is missing from OBS or the Audio Mixer meter stays flat when speaking.
- The mic works in Zoom, Discord, or the OS sound settings but not in OBS.
- Viewers cannot hear the user, or recordings have no voice track.
- A second meter moves at the same time, or the mic sounds distant/doubled.

## Likely causes

1. The wrong microphone or "Default" device is selected in OBS.
2. The mic is muted in hardware, in the OS, or in the OBS Audio Mixer (speaker icon), or its fader is at minimum.
3. macOS Microphone or Windows microphone privacy permission is not granted to OBS.
4. OBS needs a restart after a permission or device change.
5. The device is disconnected, a USB/Bluetooth connection dropped, or Bluetooth switched to a low-quality headset profile.
6. The microphone is selected both globally and as an Audio Input Capture source.
7. The source is disabled in Advanced Audio Properties, routed to the wrong track, or a filter (such as a gate) is silencing it.

## Step-by-step fix

1. **Test the microphone outside OBS.** Check for a physical mute switch, reseat the cable or USB receiver, and confirm the mic moves the meter in the OS sound settings or another app.
2. **Grant microphone permission.**
   - **macOS:** OBS menu → **Review App Permissions** → enable **Microphone**, or go to **System Settings → Privacy & Security → Microphone** and enable OBS. Quit and reopen OBS.
   - **Windows:** **Settings → Privacy & security → Microphone** and allow desktop apps to access the microphone.
3. **Select the device in OBS.** Open **Settings → Audio** and set **Mic/Auxiliary Audio** to the specific microphone (not a wrong "Default" or **Disabled**). Under Global Audio Devices, make sure nothing else is unintentionally capturing the same device.
4. **Unmute and raise the fader.** In the Audio Mixer, click the speaker icon so the source is unmuted and raise the slider. Speak normally and watch the meter; speech should sit mainly in the upper green/yellow range without constantly clipping in red.
5. **Check Advanced Audio Properties.** Click the gear icon in the Audio Mixer (or **Edit → Advanced Audio Properties**). Confirm the source is not disabled, its volume is not zero, and the correct track is enabled. For standard recording, ensure audio sources are on Track 1. Remember that the **Monitor** button only lets you listen to the source; it is not what sends the mic to the stream.
6. **Use one capture path.** If you added **Audio Input Capture** under Sources, choose the mic there and set the matching global microphone device in **Settings → Audio** to **Disabled**. Capturing the same device twice causes echo and phasing.
7. **Bypass filters for the test.** Temporarily disable Noise Suppression, Noise Gate, or other filters on the mic source to rule out over-aggressive processing.
8. **Restart OBS or reconnect the device.** Fully quit and reopen OBS after changing devices, permissions, or sample-rate settings. Try a different USB port if the device disappears intermittently.

## Verify the fix

Speak normally and confirm the mic meter moves, then record a 15-second test clip and play it back in a media player to confirm the voice is audible and not doubled.

## Escalate to Tier 2/3 if

- The OS and other apps receive audio from the mic, but a fresh OBS install/source still shows no meter.
- The device disconnects repeatedly or only fails in OBS under load.
- Audio is audible in the meter but missing from every recording after checking tracks and mute states.

Collect: OS and OBS versions, microphone make/model and connection type (USB, 3.5 mm, Bluetooth, XLR interface), screenshot of **Settings → Audio**, screenshot of the Audio Mixer and Advanced Audio Properties, OBS log, and whether the device appears in the OS.

## Related articles

- [OBS-007 — Echo or Double Audio](./OBS-007-echo-or-double-audio.md)
- [OBS-009 — Audio and Video Out of Sync](./OBS-009-audio-video-desync.md)
- [OBS-015 — Hotkeys Only Work When OBS Is Focused](./OBS-015-hotkeys-not-working.md)

## Sources

- OBS Project — [Audio Sources](https://obsproject.com/kb/audio-sources) (reviewed 2026-12-22)
- OBS Project — [Audio Mixer Guide](https://obsproject.com/kb/audio-mixer-guide) (reviewed 2026-12-22)
- OBS Project — [macOS Permissions Guide](https://obsproject.com/kb/macos-permissions-guide) (reviewed 2026-12-22)
