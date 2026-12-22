---
id: OBS-014
title: "Plugin Not Loading After an Update"
slug: obs-014-plugin-not-loading
platforms: [Windows, macOS, Linux]
category: Plugins and versions
tags: [plugin, update, missing menu, crash on launch, architecture, plugins folder]
last_reviewed: 2026-12-22
sources:
  - title: "Plugins Guide"
    url: "https://obsproject.com/kb/plugins-guide"
---

# Plugin Not Loading After an Update

## Quick answer

Plugins must match the OBS version, operating system, and CPU architecture. After an OBS update, download a compatible plugin build from the plugin's official source, remove the old copy, install to the correct location for your platform, and restart OBS. If OBS crashes on launch, move the plugin out first to confirm it is the cause.

## Symptom

- A plugin's source, filter, or menu item disappears after installing or updating OBS.
- OBS shows a plugin load error, or crashes at startup right after a plugin was added.
- A plugin works on one computer but not another with the same OBS version.
- The plugin appeared before an OBS update and vanished afterward.
- A plugin installed manually is not listed even though its files are present.

## Likely causes

1. The plugin has not been updated for the installed OBS version.
2. The plugin build is for a different OS or CPU architecture (for example, Intel/x86_64 vs Apple Silicon/ARM64).
3. The plugin was installed to the wrong folder, especially with a custom or portable OBS install, or a Flatpak install on Linux.
4. An old version is still present alongside the new version.
5. The OS blocked/quarantined the plugin binary, or it was downloaded from an untrusted source.
6. The plugin is not compatible with the OBS version or platform at all.

## Step-by-step fix

1. **Confirm your OBS version and architecture.** Open **Help → About** in OBS. Check the plugin's release notes or download page for the matching OBS version, OS, and architecture.
2. **Close OBS and remove the old plugin.** Use the plugin's uninstaller if it has one, or follow its documentation to remove only that plugin's files. Do not delete unrelated OBS files or other working plugins.
3. **Download from the plugin's official/trusted source.** Avoid random DLL bundles or unofficial mirrors.
4. **Install the compatible build.**
   - Prefer the plugin's installer when available.
   - **Windows (recommended manual path):** `C:\ProgramData\obs-studio\plugins`. The plugin folder must contain `bin\64bit\<plugin-name>.dll` and `data\locale\*.ini`; the DLL name must match the plugin folder name.
   - **Windows (legacy path):** `C:\Program Files\obs-studio\obs-plugins\64bit`. Plugins in this location will stop working in a future OBS version, so prefer the ProgramData path when the plugin supports it.
   - **macOS:** `~/Library/Application Support/obs-studio/plugins`, with each plugin as a `.plugin` bundle.
   - **Linux:** `~/.config/obs-studio/plugins`. For Flatpak OBS, install plugins through Flatpak instead.
   - **Custom/portable OBS:** install to the custom location's `data/plugins` folder, or use the `OBS_PLUGINS_PATH` and `OBS_PLUGINS_DATA_PATH` environment variables as described by the plugin.
5. **Restart OBS and check for the plugin.** Look for its source/filter/menu entry. Test it in a throwaway scene.
6. **If OBS crashes at startup:** close OBS, move the plugin folder/bundle out of the plugins directory, and reopen OBS. If OBS is stable again, the plugin is the cause; verify the version/architecture and try an updated build, or contact the plugin author.
7. **Before future OBS major updates**, check whether your essential plugins support the new version. Remove incompatible plugins before updating or delay the OBS update.

## Verify the fix

Confirm the plugin appears in OBS, can be added and used in a scene, and that OBS restarts cleanly without crashing.

## Escalate to Tier 2/3 if

- The plugin matches OBS version/OS/architecture and is installed in the correct location, but it still does not load.
- OBS crashes before the UI opens and the log does not clearly identify the failing plugin.
- Multiple plugins fail after an update, suggesting a broader install or runtime issue.

Collect: OBS version, OS and architecture, plugin name/version/source URL, exact install path and files, OBS log (and crash report if OBS closed unexpectedly), screenshot of any error dialog, and steps already tried.

## Related articles

- [OBS-010 — Virtual Camera Not Showing](./OBS-010-virtual-camera-not-showing.md)

## Sources

- OBS Project — [Plugins Guide](https://obsproject.com/kb/plugins-guide) (reviewed 2026-12-22)
