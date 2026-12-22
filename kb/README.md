# OBS Studio Troubleshooting Knowledge Base

A structured, retrieval-ready support knowledge base for OBS Studio. Each article follows the same format so a human support agent and an AI deflection bot can find the symptom, isolate the cause, apply a fix, verify it, and escalate cleanly when needed.

> Independent portfolio project. Not affiliated with or endorsed by the OBS Project. Articles are synthesized from the official OBS Project knowledge base and reviewed on 2026-12-22. OBS Studio settings and version behavior can change; re-verify before reusing.

## Start here

- **New to OBS support?** Start with [OBS-001 — Dropped Frames While Streaming](./articles/OBS-001-dropped-frames-streaming.md) for networking, [OBS-002 — Encoding Overloaded](./articles/OBS-002-encoding-overloaded.md) for performance, and [OBS-006 — Microphone Not Detected](./articles/OBS-006-microphone-not-detected.md) for audio basics.
- **On macOS?** See [OBS-004 — macOS Screen Capture Blank](./articles/OBS-004-macos-screen-capture-blank.md), [OBS-005 — macOS Missing Desktop Audio](./articles/OBS-005-macos-missing-desktop-audio.md), and [OBS-010 — Virtual Camera Not Showing](./articles/OBS-010-virtual-camera-not-showing.md).
- **Need to escalate?** Every article ends with what to collect for Tier 2/3 before opening an engineering ticket.

## Article index

| ID | Article | Category | Platforms |
| --- | --- | --- | --- |
| OBS-001 | [Dropped Frames While Streaming](./articles/OBS-001-dropped-frames-streaming.md) | Streaming and network | Windows, macOS, Linux |
| OBS-002 | [Encoding Overloaded or Choppy Output](./articles/OBS-002-encoding-overloaded.md) | Performance and encoding | Windows, macOS, Linux |
| OBS-003 | [Game Capture Is Black or Blank](./articles/OBS-003-game-capture-black-screen.md) | Capture | Windows |
| OBS-004 | [macOS Screen Capture Is Black or Blank](./articles/OBS-004-macos-screen-capture-blank.md) | Capture and permissions | macOS |
| OBS-005 | [No Desktop or Game Audio on macOS](./articles/OBS-005-macos-missing-desktop-audio.md) | Audio | macOS |
| OBS-006 | [Microphone Not Detected or Silent](./articles/OBS-006-microphone-not-detected.md) | Audio | Windows, macOS, Linux |
| OBS-007 | [Echo or Double Audio](./articles/OBS-007-echo-or-double-audio.md) | Audio | Windows, macOS, Linux |
| OBS-008 | [Game Audio Missing on Windows](./articles/OBS-008-windows-game-audio-missing.md) | Audio | Windows |
| OBS-009 | [Audio and Video Out of Sync](./articles/OBS-009-audio-video-desync.md) | Audio | Windows, macOS, Linux |
| OBS-010 | [Virtual Camera Not Showing](./articles/OBS-010-virtual-camera-not-showing.md) | Virtual camera | Windows, macOS, Linux |
| OBS-011 | [Corrupted Recording After a Crash](./articles/OBS-011-corrupted-recording-after-crash.md) | Recording | Windows, macOS, Linux |
| OBS-012 | [Recording Stutters While Streaming Is Fine](./articles/OBS-012-recording-stutter.md) | Recording and performance | Windows, macOS, Linux |
| OBS-013 | [Browser Source Is Blank](./articles/OBS-013-browser-source-blank.md) | Sources | Windows, macOS, Linux |
| OBS-014 | [Plugin Not Loading After an Update](./articles/OBS-014-plugin-not-loading.md) | Plugins and versions | Windows, macOS, Linux |
| OBS-015 | [Hotkeys Only Work When OBS Is Focused](./articles/OBS-015-hotkeys-not-working.md) | Settings and permissions | Windows, macOS, Linux |

## Article template

Every article uses these sections, in this order:

1. YAML frontmatter: `id`, `title`, `slug`, `platforms`, `category`, `tags`, `last_reviewed`, `sources`
2. `# Title`
3. `## Quick answer` — one short paragraph a Tier 1 agent can send immediately
4. `## Symptom` — what the user sees and reports
5. `## Likely causes` — ranked, specific causes
6. `## Step-by-step fix` — numbered, ordered actions with exact OBS paths
7. `## Verify the fix` — how the user confirms success
8. `## Escalate to Tier 2/3 if` — triggers plus the evidence to collect
9. `## Related articles` — linked OBS article IDs
10. `## Sources` — official OBS Project pages used

## Why this structure works for AI retrieval

- **Predictable headings** help chunking and retrieval find the right section instead of returning an entire article.
- **"Quick answer"** gives the model a concise, safe first response.
- **Explicit causes and numbered steps** reduce improvisation.
- **Verification and escalation sections** teach the bot when to stop guessing.
- **Article IDs** make citations easy to verify in the bot's replies.
- **Frontmatter** exposes platform and symptom tags for filtering and future metadata-aware retrieval.

## Writing rules for new articles

- Use exact OBS menu paths in bold, for example **Settings → Output → Recording**.
- State platform and version limits (for example, "Windows only" or "OBS 30.2+").
- Do not invent settings, registry edits, scripts, or guarantees.
- Give one "Quick answer" that a customer could act on.
- End escalation criteria with the exact artifacts to collect (logs, screenshots, test recording, speed test).
- Cite at least one official `obsproject.com` source.

## Disclaimer

This is an independent educational portfolio project and is not affiliated with, sponsored by, or endorsed by the OBS Project. "OBS", "OBS Studio", and the OBS Studio logo are trademarks of Wizards of OBS LLC. Official documentation is available at <https://obsproject.com/kb>.
