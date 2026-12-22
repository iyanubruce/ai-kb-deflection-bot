---
id: OBS-004
title: "macOS Screen Capture Is Black or Blank"
slug: obs-004-macos-screen-capture-blank
platforms: [macOS]
category: Capture and permissions
tags: [macOS, black screen, Screen Recording permission, macOS Screen Capture, ScreenCaptureKit]
last_reviewed: 2026-12-22
sources:
  - title: "macOS Permissions Guide"
    url: "https://obsproject.com/kb/macos-permissions-guide"
  - title: "macOS Screen Capture Source"
    url: "https://obsproject.com/kb/macos-screen-capture-source"
  - title: "macOS Desktop Audio Capture Guide"
    url: "https://obsproject.com/kb/macos-desktop-audio-capture-guide"
---

# macOS Screen Capture Is Black or Blank

## Quick answer

On macOS, a black or blank capture is usually a missing permission or a deprecated capture source. Open the **OBS Studio** menu → **Review App Permissions**, enable **Screen Recording** (and Camera, Microphone, and Accessibility as needed), restart OBS, and on macOS 13 or later use the **macOS Screen Capture** source instead of Display Capture or Window Capture.

## Symptom

- The OBS preview is black when capturing the desktop, a window, or an application.
- Screen capture worked before a macOS update or a fresh OBS install.
- The OBS preview is visible, but the desktop does not appear and macOS permission prompts may not appear inside OBS.
- Desktop audio is also missing when trying to capture an application.

## Likely causes

1. OBS does not have **Screen Recording** permission, or the permission was granted while OBS was running and has not taken effect.
2. An old **Display Capture** or **Window Capture** source is still being used on macOS 13 or later.
3. OBS was not restarted after changing permissions.
4. Camera, Microphone, or Accessibility permissions are missing for related features.
5. The specific application uses protected/DRM content that blocks screen capture, even when permissions are correct.
6. OBS is outdated for the installed macOS version.

## Step-by-step fix

1. **Update OBS and check your source type.** On macOS 13 (Ventura) and later, remove the old Display Capture/Window Capture source and add **macOS Screen Capture**. It uses ScreenCaptureKit and can capture a display, a window, or an application, including audio on macOS 13+.
2. **Use the built-in permission review.** In OBS, click the **OBS Studio** menu → **Review App Permissions** and enable:
   - **Screen Recording** for desktop, window, and application capture
   - **Camera** for webcams and capture cards
   - **Microphone** for microphones and audio devices
   - **Accessibility** if you need hotkeys while OBS is not the frontmost app
3. **Verify permission in System Settings.** Open **System Settings → Privacy & Security** and confirm OBS is enabled under the screen capture section (the exact label varies by macOS version, such as **Screen Recording** or **Screen & System Audio Recording**). Quit OBS completely with Cmd+Q and reopen it.
4. **Re-add the source and choose the capture mode.** Select **macOS Screen Capture**, then choose **Display**, **Application**, or **Window** capture. Turn on **Show cursor** if the pointer should appear, and enable fullscreen/hidden windows if the target is hidden.
5. **Test whether a single app is the problem.** Capture a normal desktop window or browser page. Some apps intentionally block capture of protected content; if only one app is black, permissions are probably fine and the app itself is the cause.
6. **Confirm audio capture separately.** On macOS 13+ with OBS 30 or later, macOS Screen Capture and application audio capture can include desktop/app audio. If audio is also missing, see OBS-005.

## Verify the fix

The OBS preview should immediately show the desktop, application, or window. Record a 20-second test clip and play it back; if audio is expected, confirm the Audio Mixer meter moves during playback and the recorded file contains sound.

## Escalate to Tier 2/3 if

- Screen Recording is enabled in System Settings, OBS has been restarted, and the preview is still black with a fresh macOS Screen Capture source.
- A managed work/school Mac may be enforcing permissions via MDM or a configuration profile.
- Only protected/DRM apps fail while normal windows capture correctly.

Collect: macOS version, OBS version, source type(s), screenshot of the Privacy & Security permission screen, OBS log, list of affected apps, and whether the Mac is managed by an organization.

## Related articles

- [OBS-005 — No Desktop or Game Audio on macOS](./OBS-005-macos-missing-desktop-audio.md)
- [OBS-010 — Virtual Camera Not Showing](./OBS-010-virtual-camera-not-showing.md)
- [OBS-015 — Hotkeys Only Work When OBS Is Focused](./OBS-015-hotkeys-not-working.md)

## Sources

- OBS Project — [macOS Permissions Guide](https://obsproject.com/kb/macos-permissions-guide) (reviewed 2026-12-22)
- OBS Project — [macOS Screen Capture Source](https://obsproject.com/kb/macos-screen-capture-source) (reviewed 2026-12-22)
- OBS Project — [macOS Desktop Audio Capture Guide](https://obsproject.com/kb/macos-desktop-audio-capture-guide) (reviewed 2026-12-22)
