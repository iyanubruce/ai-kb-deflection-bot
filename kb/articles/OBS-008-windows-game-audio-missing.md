---
id: OBS-008
title: "Game Audio Missing on Windows"
slug: obs-008-windows-game-audio-missing
platforms: [Windows]
category: Audio
tags: [Windows, game audio, application audio capture, capture audio, VB-Cable, desktop audio]
last_reviewed: 2026-12-22
sources:
  - title: "Application Audio Capture Guide"
    url: "https://obsproject.com/kb/application-audio-capture-guide"
  - title: "Audio Mixer Guide"
    url: "https://obsproject.com/kb/audio-mixer-guide"
  - title: "Audio Sources"
    url: "https://obsproject.com/kb/audio-sources"
---

# Game Audio Missing on Windows

## Quick answer

On Windows 10 (version 2004 or later) and Windows 11, enable **Capture Audio (BETA)** in the Game Capture or Window Capture source properties (OBS 30.1+), or add an **Application Audio Capture (BETA)** source for the game. If you use per-app capture, disable Desktop Audio to avoid echo. For apps that do not work with per-app capture, route them through VB-CABLE.

## Symptom

- The game is visible in the stream or recording, but there is no game sound; the microphone and other audio work.
- No Audio Mixer meter responds when the game makes sound.
- Game audio is audible in local speakers/headphones but absent from the recorded file or stream.
- Audio works for one game but not another, often a game with voice chat or anti-cheat software.

## Likely causes

1. **Desktop Audio** is disabled, muted, or set to the wrong output device, and no per-app audio source is configured.
2. The Game Capture source is capturing video only; audio capture was never enabled.
3. **Application Audio Capture (BETA)** selected the wrong window or window-match rule.
4. The app's output is routed to a different playback device, or the app is muted in the Windows Volume Mixer.
5. Some applications (especially certain in-game voice chat paths) are incompatible with Application Audio Capture and need a virtual audio cable.
6. The per-app source is configured at the same time as Desktop Audio, causing echo/double audio.
7. OBS is too old for the audio capture feature being used.

## Step-by-step fix

1. **Confirm platform and update OBS.** Per-application capture requires Windows 10 version 2004+ or Windows 11 and OBS 28 or later. Capturing audio directly with Game Capture/Window Capture requires OBS 30.1 or later.
2. **Use capture audio in the existing source (OBS 30.1+).** Open the properties of your **Game Capture** or **Window Capture** source and enable **Capture Audio (BETA)**. Apply the change and test the game sound.
3. **Or add an Application Audio Capture source.**
   - Click **+** in Sources and choose **Application Audio Capture (BETA)**.
   - Give it a clear name (for example, "Game Audio").
   - Select the game's window.
   - Choose the **Window Match Priority**. Matching by window title/type is usually recommended; for apps whose titles change often (such as Chrome or Spotify), match by executable name instead.
4. **Avoid double capture.** If you use Application Audio Capture, set **Desktop Audio** to **Disabled** in **Settings → Audio**. If you are not using per-app capture, make sure Desktop Audio is enabled, set to the correct playback device, unmuted, and raised in the Audio Mixer.
5. **Check Windows output and Volume Mixer.** Right-click the speaker icon in the system tray and open the Volume Mixer. Confirm the game is not muted and is outputting to the same device Windows uses for the capture.
6. **Fall back to VB-CABLE for incompatible apps.**
   - Install VB-CABLE as administrator.
   - In Windows Sound settings, open **More sound settings → Recording tab → CABLE Output → Properties → Listen** and enable **Listen to this device** so you can still hear the audio.
   - In OBS, add an **Audio Input Capture** source and choose **CABLE Output**.
   - In the Windows Volume Mixer (or the app's voice settings), set the game/app output device to **CABLE Input**.
7. **Verify the mixer.** With the game making sound, confirm its source meter moves and is not muted.

## Verify the fix

Launch the game, trigger a known sound, and confirm the correct Audio Mixer meter moves. Record a 20-second clip and play it back to confirm game audio is present and not doubled.

## Escalate to Tier 2/3 if

- No game audio source (Capture Audio, Application Audio Capture, or VB-CABLE) produces a meter.
- Game audio is present in the recording but missing from the live stream, or vice versa.
- Only the in-game voice chat is missing while other game audio works.

Collect: game title, Windows version/build, OBS version, playback device(s), screenshot of source properties and Audio Mixer, OBS log, short test recording, and whether VB-CABLE was tried.

## Related articles

- [OBS-007 — Echo or Double Audio](./OBS-007-echo-or-double-audio.md)
- [OBS-005 — No Desktop or Game Audio on macOS](./OBS-005-macos-missing-desktop-audio.md)
- [OBS-012 — Recording Stutters While Streaming Is Fine](./OBS-012-recording-stutter.md)

## Sources

- OBS Project — [Application Audio Capture Guide](https://obsproject.com/kb/application-audio-capture-guide) (reviewed 2026-12-22)
- OBS Project — [Audio Mixer Guide](https://obsproject.com/kb/audio-mixer-guide) (reviewed 2026-12-22)
- OBS Project — [Audio Sources](https://obsproject.com/kb/audio-sources) (reviewed 2026-12-22)
