---
id: OBS-013
title: "Browser Source Is Blank"
slug: obs-013-browser-source-blank
platforms: [Windows, macOS, Linux]
category: Sources
tags: [browser source, blank, white screen, alert box, widget, cache, custom CSS]
last_reviewed: 2026-12-22
sources:
  - title: "Browser Source"
    url: "https://obsproject.com/kb/browser-source"
  - title: "Sources Guide"
    url: "https://obsproject.com/kb/sources-guide"
  - title: "Encoding Performance Troubleshooting"
    url: "https://obsproject.com/kb/encoding-performance-troubleshooting"
---

# Browser Source Is Blank

## Quick answer

Check visibility, layer order, size, and the **Local file** setting first, then click **Refresh cache of current page**. Add a temporary Browser Source pointing to a known-good URL such as `https://obsproject.com/browser-source` to separate an OBS problem from a widget/URL problem.

## Symptom

- A Browser Source is blank, white, or transparent in the preview; alert boxes, chat widgets, or overlays do not appear.
- The same URL loads correctly in Chrome or Edge, and other Browser Sources work.
- The source worked before a scene change, widget change, or OBS update.
- The Browser Source's audio or animation still works, but the image is missing or hidden.

## Likely causes

1. The source is hidden (eye icon off), placed below an opaque source, positioned off-canvas, or sized too small.
2. **Local file** is checked when a URL should be used (or the reverse), or the URL is missing `https://` or contains a typo.
3. A stale cached page or widget script; OBS needs a cache refresh or scene refresh.
4. Custom CSS hides or moves the page content.
5. The widget URL is expired, requires authentication, has a revoked token, or the widget service is down.
6. The URL works in a full browser but blocks embedded/headless rendering or relies on a feature unavailable in the OBS Browser Source.
7. OBS/CEF or GPU driver issue, or a very heavy page failing to render.

## Step-by-step fix

1. **Check visibility and layout.** Confirm the source's eye icon is on, it is above any opaque source in the Sources list, the transform is not off-canvas (right-click → **Transform → Reset Transform**, then **Fit to Screen**), and the Width/Height are large enough for the widget.
2. **Verify Local file and URL.**
   - For a web widget: uncheck **Local file** and paste the complete URL, including `https://`.
   - For a local HTML file: check **Local file** and browse to the file.
3. **Test the URL outside OBS.** Open the exact URL in Chrome or Edge. If it is blank there too, the problem is the URL, token, widget service, or network—not OBS.
4. **Refresh the page in OBS.** Open the source properties and click **Refresh cache of current page**. If the widget only loads on scene entry, enable **Refresh browser source when scene becomes active**; if it leaks resources when hidden, enable **Shutdown source when not visible**.
5. **Isolate with a known-good test source.** Add a temporary Browser Source with URL `https://obsproject.com/browser-source` and default Width/Height.
   - If the test page loads, OBS Browser Source works; focus on the widget URL, token, and Custom CSS.
   - If the test page is also blank, suspect OBS/CEF, GPU driver, or local network/firewall issues.
6. **Reset Custom CSS.** Click the reset/default option or replace custom CSS with the default:
   ```css
   body { background-color: rgba(0, 0, 0, 0); margin: 0px auto; overflow: hidden; }
   ```
   Then re-add custom rules one at a time to find the breaking rule.
7. **Regenerate credentials and check widget status.** For alert/chat widgets, generate a fresh widget URL/token from the provider, verify the service is online, and avoid sharing the URL publicly because it may contain a token.
8. **Update OBS and GPU drivers.** Then remove and re-add the Browser Source. For performance, keep Browser Sources as small as possible and replace static browser overlays with Image or Text Sources.

## Verify the fix

Confirm the widget appears in the OBS preview, switch away and back to the scene to confirm it reloads correctly, then record a 20-second test clip. Redact tokens before sharing screenshots or logs.

## Escalate to Tier 2/3 if

- The known-good test URL works, the widget URL works in a regular Chromium browser, but the widget stays blank in OBS after a cache refresh and CSS reset.
- All Browser Sources are blank, including the test URL, after updating OBS/drivers.
- OBS crashes or freezes when the Browser Source is visible.

Collect: OBS version, OS, Browser Source properties screenshot, test URL result, widget URL with tokens redacted, Custom CSS, widget provider/status, OBS log, and whether the issue affects every scene or only one.

## Related articles

- [OBS-002 — Encoding Overloaded or Choppy Output](./OBS-002-encoding-overloaded.md)
- [OBS-012 — Recording Stutters While Streaming Is Fine](./OBS-012-recording-stutter.md)

## Sources

- OBS Project — [Browser Source](https://obsproject.com/kb/browser-source) (reviewed 2026-12-22)
- OBS Project — [Sources Guide](https://obsproject.com/kb/sources-guide) (reviewed 2026-12-22)
- OBS Project — [Encoding Performance Troubleshooting](https://obsproject.com/kb/encoding-performance-troubleshooting) (reviewed 2026-12-22)
