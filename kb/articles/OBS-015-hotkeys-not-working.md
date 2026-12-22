---
id: OBS-015
title: "Hotkeys Only Work When OBS Is Focused"
slug: obs-015-hotkeys-not-working
platforms: [Windows, macOS, Linux]
category: Settings and permissions
tags: [hotkeys, shortcuts, Accessibility permission, background, conflicts, macOS]
last_reviewed: 2026-12-22
sources:
  - title: "macOS Permissions Guide"
    url: "https://obsproject.com/kb/macos-permissions-guide"
  - title: "Keyboard Shortcuts"
    url: "https://obsproject.com/kb/keyboard-shortcuts"
---

# Hotkeys Only Work When OBS Is Focused

## Quick answer

On macOS, OBS needs **Accessibility** permission to receive hotkeys while it is not the frontmost app. Open the **OBS Studio** menu → **Review App Permissions**, enable Accessibility, and restart OBS. Then check **Settings → Hotkeys** for conflicts or unbound/duplicate keys.

## Symptom

- Start/stop recording or streaming hotkeys work only after clicking the OBS window, not while playing a game or using another app.
- One hotkey works while another does nothing.
- A hotkey triggers the wrong scene/action.
- Hotkeys worked before a macOS update or before installing another game/keyboard utility.
- On Windows, hotkeys stop working only when a game is running as administrator.

## Likely causes

1. macOS **Accessibility** permission is not granted to OBS, so global hotkeys are blocked when OBS is not focused.
2. The chosen key combination conflicts with the game, OS, keyboard software, or another recording/overlay app.
3. The hotkey is unbound, duplicated, or assigned to a different action in **Settings → Hotkeys**.
4. On Windows, the game runs with elevated privileges (as administrator) and OBS does not; the game consumes the keypress first.
5. Keyboard layout, media keys, or a macro key intercept the shortcut.
6. Some shortcuts only apply in a specific context (for example, when a source/preview is selected), not globally.

## Step-by-step fix

1. **Grant Accessibility on macOS.** In OBS, click **OBS Studio → Review App Permissions** and enable **Accessibility**. Or open **System Settings → Privacy & Security → Accessibility** and enable OBS. Quit OBS with Cmd+Q and reopen it.
2. **Review hotkeys in OBS.** Open **Settings → Hotkeys**. Find the action (for example, **Start Recording**, **Stop Recording**, **Start Streaming**, **Stop Streaming**, or a scene switch), confirm it is bound, and look for duplicate assignments. Assign a unique combination with at least one strong modifier.
3. **Test focused vs. unfocused.** Press the hotkey while OBS is focused, then switch to another app/game and press it again. If it works only when focused on macOS, revisit step 1.
4. **Find and remove conflicts.** Temporarily close overlays, recording utilities, gaming keyboard/mouse software, and any app with global shortcuts. Check macOS/Windows system keyboard shortcuts for the same combination.
5. **Match privilege levels on Windows.** If the game is running as administrator, close OBS and start it with **Run as administrator** as well. Alternatively, stop running the game elevated if it does not need it.
6. **Rule out hardware/layout issues.** Try a different key combination, confirm the keyboard layout, and test another keyboard if only one physical key fails.
7. **Restart OBS and retest.** Some hotkey changes take effect after applying, but a restart clears stuck input hooks.

## Verify the fix

Minimize or switch away from OBS, press the hotkey while another app is focused, and confirm the recording/stream state or scene changes. Test each hotkey you rely on at least once.

## Escalate to Tier 2/3 if

- Accessibility is enabled, OBS has been restarted, and hotkeys still never work outside OBS.
- Hotkeys stop working only with one specific game or after one specific app is launched.
- OBS displays a hotkey conflict/error that cannot be resolved by rebinding.

Collect: OS and OBS versions, hotkey combination and action, screenshot of **Settings → Hotkeys** and the Accessibility permission screen, conflict software/keyboard utilities, OBS log, whether the game/app is elevated, and a short screen recording showing focus and keypresses.

## Related articles

- [OBS-004 — macOS Screen Capture Is Black or Blank](./OBS-004-macos-screen-capture-blank.md)

## Sources

- OBS Project — [macOS Permissions Guide](https://obsproject.com/kb/macos-permissions-guide) (reviewed 2026-12-22)
- OBS Project — [Keyboard Shortcuts](https://obsproject.com/kb/keyboard-shortcuts) (reviewed 2026-12-22)
