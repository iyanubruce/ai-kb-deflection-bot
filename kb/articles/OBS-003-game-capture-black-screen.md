---
id: OBS-003
title: "Game Capture Is Black or Blank"
slug: obs-003-game-capture-black-screen
platforms: [Windows]
category: Capture
tags: [game capture, black screen, window capture, overlays, administrator, fullscreen]
last_reviewed: 2026-12-22
sources:
  - title: "Game Capture Troubleshooting"
    url: "https://obsproject.com/kb/game-capture-troubleshooting"
  - title: "Sources Guide"
    url: "https://obsproject.com/kb/sources-guide"
---

# Game Capture Is Black or Blank

## Quick answer

A black Game Capture usually means OBS and the game are not hooking correctly. On Windows, run OBS as administrator, close overlays such as RTSS/MSI Afterburner, and use Window Capture or Display Capture for games that block Game Capture. Then reset and fit the source transform.

## Symptom

- Game Capture shows a black or blank preview while Display Capture shows the desktop normally.
- The Game Capture source may show a red dot in the upper-left corner of the preview.
- One game captures fine while another stays black.
- The game looks fine on screen, but the recorded test clip is missing gameplay or is sized incorrectly.

## Likely causes

1. OBS lacks the privilege level required to hook the game (OBS is not running as administrator).
2. Overlay, FPS-counter, or anti-cheat software is conflicting with the capture hook (for example, RTSS/MSI Afterburner).
3. The game does not support Game Capture; many titles require Window Capture or Display Capture instead.
4. A fullscreen game stops rendering when minimized or alt-tabbed.
5. Laptops/All-in-ones with two GPUs assign OBS and the game to different GPUs.
6. A DirectX 12 capture issue causes crashes or strange frames.
7. The Game Capture source's transform or size is stuck.

## Step-by-step fix

1. **Run OBS as administrator (Windows).** Close OBS, right-click its shortcut, choose **Run as administrator**, then launch the game and select it in the Game Capture source. This is required for titles such as Call of Duty, Valorant, Genshin Impact, Honkai: Star Rail, and Zenless Zone Zero.
2. **Close conflicting overlays and capture tools.** Disable overlays and FPS counters from RTSS/MSI Afterburner, Discord, GeForce Experience, and similar software. For RTSS 7.3.2 or newer, enable **Use Microsoft Detours API hooking** in RTSS setup. Check the OBS Known Application Conflicts list if the problem persists.
3. **Switch capture method for unsupported games.**
   - Counter-Strike 2 and Destiny 2: run the game in Windowed or Borderless Fullscreen mode and use **Window Capture** instead of Game Capture.
   - Roblox, some emulators, and older games: try **Window Capture** or **Display Capture**.
4. **Avoid judging capture while alt-tabbed out of a fullscreen game.** A fullscreen game may stop rendering when minimized, so OBS will not see it. Test with a short recording, or keep OBS visible on a second monitor.
5. **Match GPUs on laptops and All-in-ones.** In Windows graphics settings, set both OBS and the game to the high-performance GPU, then restart OBS and the game. Minecraft: Java Edition and osu! commonly default to the integrated GPU.
6. **Reset the source transform.** Right-click the Game Capture source → **Transform → Reset Transform** (Ctrl+R), then **Transform → Fit to Screen** (Ctrl+F). This fixes a stuck source size or red-dot indicator.
7. **Try DirectX 11 for affected DX12 titles.** For example, if Fortnite on DX12 crashes or renders oddly with OBS, switch the game to DX11 mode.
8. **Update OBS and GPU drivers**, then re-add the Game Capture source and test again.

## Verify the fix

Confirm the game is visible in the OBS preview, then record a 30-second test clip and play it back to make sure gameplay was actually captured at the correct size.

## Escalate to Tier 2/3 if

- Game Capture remains black after running OBS as administrator, closing overlays, and testing Window Capture.
- OBS crashes when the Game Capture source is added or when the game launches.
- Only one specific game fails while everything else captures correctly.

Collect: game title and graphics API (DX11/DX12/Vulkan), Windows version, GPU/laptop model, OBS and driver versions, OBS log, test recording, screenshot of the Game Capture source properties, and a list of overlays/anti-cheat software running.

## Related articles

- [OBS-002 — Encoding Overloaded or Choppy Output](./OBS-002-encoding-overloaded.md)
- [OBS-004 — macOS Screen Capture Is Black or Blank](./OBS-004-macos-screen-capture-blank.md)

## Sources

- OBS Project — [Game Capture Troubleshooting](https://obsproject.com/kb/game-capture-troubleshooting) (reviewed 2026-12-22)
- OBS Project — [Sources Guide](https://obsproject.com/kb/sources-guide) (reviewed 2026-12-22)
