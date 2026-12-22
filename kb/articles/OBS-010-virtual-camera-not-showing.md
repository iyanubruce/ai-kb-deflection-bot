---
id: OBS-010
title: "Virtual Camera Not Showing"
slug: obs-010-virtual-camera-not-showing
platforms: [Windows, macOS, Linux]
category: Virtual camera
tags: [virtual camera, Zoom, Discord, Teams, Meets, virtualcam-install, system extension]
last_reviewed: 2026-12-22
sources:
  - title: "Virtual Camera Troubleshooting"
    url: "https://obsproject.com/kb/virtual-camera-troubleshooting"
  - title: "Virtual Camera Guide"
    url: "https://obsproject.com/kb/virtual-camera-guide"
---

# Virtual Camera Not Showing

## Quick answer

Update OBS to the latest version first. On Windows, if **Start Virtual Camera** is missing, run `virtualcam-install.bat` as administrator from the OBS install folder. On macOS 13 or later, allow the OBS system extension in **System Settings → Privacy & Security** and restart OBS. Then choose **OBS Virtual Camera** in the target app.

## Symptom

- The **Start Virtual Camera** button is missing from the Controls dock.
- OBS's virtual camera starts, but Zoom, Discord, Teams, Meet, or another app does not list **OBS Virtual Camera**.
- The target app shows a black, frozen, or wrong feed.
- Virtual camera worked before an OBS update or macOS upgrade.
- On Linux, no virtual camera device appears in other applications.

## Likely causes

1. The virtual camera component is not installed or was blocked by the OS.
2. On macOS 13+, the OBS system extension was blocked and never allowed in System Settings.
3. On macOS 14 (Sonoma), OBS 29.1 or earlier virtual camera is not compatible at all.
4. The target app needs to be fully restarted after OBS installs/updates the virtual camera, or it lacks camera permission.
5. On Linux, the `v4l2loopback` kernel module is not installed.
6. The virtual camera settings are set to a scene, preview, or source that does not show the intended content.
7. Another virtual camera product conflicts with the OBS virtual camera.

## Step-by-step fix

1. **Update OBS.** Use the latest OBS release. OBS 30.0+ on macOS 13+ includes a virtual camera component compatible with all Mac apps; older OBS versions are not compatible with macOS 14 (Sonoma).
2. **Install the virtual camera on Windows if the button is missing.**
   - Open File Explorer and go to `C:\Program Files\obs-studio\core\win-dshow\data`.
   - Right-click `virtualcam-install.bat` and choose **Run as administrator**.
   - If OBS is installed elsewhere or in portable mode, right-click the OBS shortcut → **Open File Location** to find the same folder.
   - If a conflicting virtual camera is installed, run `virtualcam-uninstall.bat` as administrator first, then run the install script again.
3. **Allow the OBS system extension on macOS 13 or later.**
   - When OBS first opens, a **"System Extension Blocked"** prompt may appear. Choose **Open System Settings**.
   - Go to **System Settings → Privacy & Security → Security** on macOS 13/14, or **System Settings → General → Login Items & Extensions → Camera Extensions** on macOS 15 and later.
   - Under the message that OBS system software was blocked, click **Allow**, authenticate, and restart OBS.
4. **Handle older macOS versions (11/12).** The virtual camera installs the first time **Start Virtual Camera** is clicked. If it conflicts with other software, remove `/Library/CoreMediaIO/Plug-Ins/DAL/obs-mac-virtualcam.plugin`. Using OBS 30+ with newer macOS avoids this legacy component.
5. **Install the Linux dependency.** Ensure `v4l2loopback` is installed for your distribution and restart OBS.
6. **Choose the right camera in the target app.** Click **Start Virtual Camera**, then fully quit and reopen Zoom/Discord/Teams/Meet and select **OBS Virtual Camera** as the camera. Check the target app's camera permission in the OS as well.
7. **Check what the virtual camera is outputting.** Click the gear icon in the Controls dock next to the virtual camera button. Choose:
   - **Program** — what OBS sends to stream/recording (normal choice)
   - **Preview** — the Studio Mode preview, which shows scene edits as you make them
   - **Scene** — one specific scene regardless of the current output
   - **Source** — one specific source

## Verify the fix

Start the virtual camera, open the target app's camera preview, and confirm the expected scene appears. Switch scenes in OBS (with Program output selected) and confirm the target app updates. Stop the virtual camera when finished.

## Escalate to Tier 2/3 if

- The virtual camera component is installed/allowed, OBS has been restarted, and the target app still does not list the camera.
- OBS crashes when starting the virtual camera, or a black feed persists across all target apps.
- The system extension cannot be allowed because the Mac is managed by an organization.

Collect: OS version, OBS version, target app and version, screenshot of the Security/Extensions or plugin permission screen, OBS log, any error shown by the installer, and whether the issue occurs in more than one target app.

## Related articles

- [OBS-004 — macOS Screen Capture Is Black or Blank](./OBS-004-macos-screen-capture-blank.md)
- [OBS-014 — Plugin Not Loading After an Update](./OBS-014-plugin-not-loading.md)
- [OBS-015 — Hotkeys Only Work When OBS Is Focused](./OBS-015-hotkeys-not-working.md)

## Sources

- OBS Project — [Virtual Camera Troubleshooting](https://obsproject.com/kb/virtual-camera-troubleshooting) (reviewed 2026-12-22)
- OBS Project — [Virtual Camera Guide](https://obsproject.com/kb/virtual-camera-guide) (reviewed 2026-12-22)
