---
id: OBS-011
title: "Corrupted Recording After a Crash"
slug: obs-011-corrupted-recording-after-crash
platforms: [Windows, macOS, Linux]
category: Recording
tags: [corrupted recording, MP4 won't play, crash, power loss, Hybrid MP4, MKV, remux]
last_reviewed: 2026-12-22
sources:
  - title: "Hybrid MP4 & Hybrid MOV Formats"
    url: "https://obsproject.com/kb/hybrid-mp4"
  - title: "Standard Recording Output Guide"
    url: "https://obsproject.com/kb/standard-recording-output-guide"
---

# Corrupted Recording After a Crash

## Quick answer

Use **Hybrid MP4** (OBS 30.2+) or **MKV** with automatic remuxing to MP4 so an interrupted recording stays recoverable. If an MKV from a crash will not open, work on a copy and try **File → Remux Recordings**. Legacy MP4 files that were never finalized cannot be repaired reliably by OBS, so preserve the original before trying recovery tools.

## Symptom

- The recording file will not open, shows as 0 bytes, or fails to finalize after OBS crashes, the PC loses power, or OBS is force-quit.
- A long recording is missing its ending or shows "file is corrupt" in a media player.
- OBS was recording to an external drive when the cable disconnected or the drive filled up.
- The recording works on the recording PC but fails on another device.

## Likely causes

1. A legacy MP4 (or old fragmented MP4) was not finalized because OBS did not stop normally.
2. Power loss, system crash, forced quit, or the storage device disconnecting mid-recording.
3. The destination drive filled up, is failing, or is a slow/unreliable network or removeable drive.
4. The recording was written to a location or file system with connectivity or permission problems.
5. OBS is outdated and lacks recoverable container formats.

## Step-by-step fix

### Prevent the problem for future recordings

1. **Update OBS.** OBS 30.2 introduced **Hybrid MP4**; OBS 32.0 introduced **Hybrid MOV**. Hybrid MP4 is designed to remain recoverable if writing is aborted (for example, by a crash or power outage) while still behaving like a normal MP4 for editors and players.
2. **Choose a resilient format.** Go to **Settings → Output → Recording → Recording Format** and select **Hybrid MP4**. Use **Hybrid MOV** only when you need codecs such as ProRes or ALAC that Hybrid MP4 does not support.
3. **Or use MKV with automatic remuxing.** MKV is resistant to corruption when a recording is not stopped gracefully. If you record to MKV, enable **Settings → Advanced → Recording → Automatically remux to mp4** so OBS creates a standard MP4 when you stop recording.
4. **Record to a healthy local drive.** Confirm free space before starting, avoid removeable/network drives for long recordings, and keep cables secure.

### Recover a recording that is already damaged

5. **Preserve the original file.** Copy it to a safe location before attempting any recovery. Do not record over it or rename the extension as a "fix."
6. **For an incomplete MKV:** open **File → Remux Recordings**, select the MKV file, and remux it to MP4. If remuxing fails, keep the original MKV and try a media repair tool on a copy.
7. **For a legacy MP4 that will not play:** OBS does not provide a reliable repair workflow for an unfinalized MP4. Try a reputable video repair tool on a copy, or contact a data recovery professional if the recording is critical. Recovery is not guaranteed.
8. **Check the root cause.** Look at free disk space, drive health, USB/power stability, and the OBS log for disk-write errors before recording again.
9. **Test the new setup.** Record a 1-minute test, stop normally, confirm the file appears and plays, and confirm the auto-remuxed MP4 exists if using MKV.

## Verify the fix

Start a test recording, stop it normally, and confirm both playback and file size. If you enabled automatic remuxing, check that the MP4 version opens in a standard player. Repeat after intentionally rebooting between recordings to confirm the workflow is stable.

## Escalate to Tier 2/3 if

- Recordings still fail to finalize on a local drive with plenty of free space and a healthy connection.
- The OBS log shows repeated disk-write errors, dropped frames due to disk, or encoder crashes.
- Multiple recordings are damaged on the same drive or file system.

Collect: OBS version, recording format and settings screenshot, drive type (SSD/HDD/USB/network), file system, free space, OBS log, crash dump (if any), time of crash relative to recording, whether streaming was active, and the damaged file's size/duration (do not attach sensitive footage).

## Related articles

- [OBS-012 — Recording Stutters While Streaming Is Fine](./OBS-012-recording-stutter.md)
- [OBS-002 — Encoding Overloaded or Choppy Output](./OBS-002-encoding-overloaded.md)

## Sources

- OBS Project — [Hybrid MP4 & Hybrid MOV Formats](https://obsproject.com/kb/hybrid-mp4) (reviewed 2026-12-22)
- OBS Project — [Standard Recording Output Guide](https://obsproject.com/kb/standard-recording-output-guide) (reviewed 2026-12-22)
