---
id: OBS-001
title: "Dropped Frames While Streaming"
slug: obs-001-dropped-frames-streaming
platforms: [Windows, macOS, Linux]
category: Streaming and network
tags: [dropped frames, stream disconnects, unstable bitrate, upload speed, ingest server]
last_reviewed: 2026-12-22
sources:
  - title: "Stream Connection Troubleshooting"
    url: "https://obsproject.com/kb/stream-connection-troubleshooting"
---

# Dropped Frames While Streaming

## Quick answer

Rising dropped frames while streaming usually point to the network path between the computer and the streaming server, not OBS itself. Start by switching to a wired connection, lowering the video bitrate to about 75% of your stable upload speed, and choosing a different ingest server.

## Symptom

- The **Dropped Frames** counter rises during a stream, often together with a warning that the stream is unstable.
- The stream freezes, buffers, or disconnects for viewers while the local game and OBS preview still look smooth.
- A speed test shows decent download speed, but upload speed, stability, or the route to the streaming server is inconsistent.

## Likely causes

1. Streaming over Wi-Fi or a congested/restricted network.
2. Video bitrate set higher than the connection can sustain consistently.
3. A distant, congested, or poorly peered streaming ingest server.
4. VPN, firewall, or security software interfering with the connection.
5. Network "optimizer" software deprioritizing OBS (for example, Lenovo Vantage Network Boost or Killer NIC software).
6. Outdated network drivers, faulty cabling, or an unstable modem/router.
7. An incorrect **Bind to IP** selection or an IPv6 routing problem.

## Step-by-step fix

1. **Use a wired connection and free up upload bandwidth.** Connect with Ethernet if possible, pause cloud sync, game updates, and other uploads, then test again.
2. **Lower the video bitrate.** Go to **Settings → Output** and lower the **Video Bitrate**. A safe starting point is roughly 75% of your stable upload speed, while staying within the streaming service's limits.
3. **Change the ingest server.** Go to **Settings → Stream** and choose a different **Server**. If streaming to Twitch on Windows, TwitchTest can help identify the server with the best quality score.
4. **Test a different service if possible.** For example, try streaming to YouTube instead of Twitch. If the problem disappears, the issue is likely related to the original service or route, not OBS.
5. **Check network settings.** Go to **Settings → Advanced → Network** and confirm **Bind to IP** is set to **Default**. You can also test **IPv4 Only**; revert to **IPv4 and IPv6** if it makes no difference.
6. **Try OBS network options (Windows).** Still under **Settings → Advanced → Network**, enable **Enable network optimizations** and **Enable TCP pacing**. You can also enable **Dynamically change bitrate to manage congestion (Beta)** as a workaround; it lowers quality when the connection cannot keep up and does not fix the root cause.
7. **Isolate VPN and security software.** Disconnect the VPN and retest. Temporarily disable third-party firewall/antivirus to see whether it is interfering; if the stream stabilizes, add an exception for OBS and re-enable protection.
8. **Check network-boosting software.** Disable **Network Boost** in Lenovo Vantage, remove the Killer NIC Software Suite while keeping only the hardware drivers, and turn off similar "optimizer" tools.
9. **Update drivers and restart hardware.** Install the latest network driver from the PC or motherboard manufacturer, then restart the modem and router.
10. **Contact the ISP if the problem continues.** Share the evidence collected below. OBS depends on a stable connection beyond your computer.

## Verify the fix

Run a 10–15 minute test stream at your normal bitrate. Confirm that the **Dropped Frames** counter stays near 0% and that the stream does not reconnect.

## Escalate to Tier 2/3 if

- Dropped frames continue on a wired connection after lowering bitrate to 75% of stable upload and changing servers.
- The same problem occurs on another streaming service or on another device on the same network.
- The connection drops even when OBS is not streaming.

Collect: current OBS log, upload/download speed test result, streaming service and ingest server, configured bitrate, connection type (Wi-Fi/Ethernet), VPN/security software in use, and whether the issue affects other devices.

## Related articles

- [OBS-002 — Encoding Overloaded or Choppy Output](./OBS-002-encoding-overloaded.md)
- [OBS-012 — Recording Stutters While Streaming Is Fine](./OBS-012-recording-stutter.md)

## Sources

- OBS Project — [Stream Connection Troubleshooting](https://obsproject.com/kb/stream-connection-troubleshooting) (reviewed 2026-12-22)
