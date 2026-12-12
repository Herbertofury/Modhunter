# Modhunter Desktop on Windows

**Using the app?** [Get the current Windows release](https://github.com/Herbertofury/Modhunter/releases/latest). Extract all of `Modhunter-Rust-Windows.zip` together, verify the published checksums, and open `Modhunter.exe`. The Windows installer is the alternative. No source checkout, Node.js or plugin is needed for offline use. Rust owns the desktop and the diagnostics CLI; Windows WebView2 renders the shared dashboard. This is not a pure-Rust browser.

## Working from source

Follow [the native build](../native/README.md#build-from-source) and [the pinned Windows build steps](../.github/workflows/native-rust.yml). From the repository root:

```bat
desktop\Run_ModHunter.bat --check
native\target\release\modhunter-cli.exe --version
native\target\release\modhunter-cli.exe --help
desktop\Run_ModHunter.bat
```

The first command returns one JSON object without launching anything: exit 0 means the source marker and both nonempty release files are present; 1 means the set is incomplete. Invalid options return 2 and a usage hint on stderr. This check does **not** verify file integrity, version, WebView2 or UI behavior.

The last command opens just `native\target\release\Modhunter.exe` from this checkout. Verify the build before opening it. Standalone use does not require the CLI. The launcher never installs dependencies, searches PATH for another app or falls back to a different desktop. If you use a custom Cargo target directory, start your reviewed build there directly.

## Moving from an older desktop

- **Progress:** browser storage is separate. Import a dashboard backup you exported from the earlier edition. The launcher never copies or deletes old profiles, sessions or settings. Live Chronicle data stays with the MO2 plugin.
- **Offline:** use **Import MO2** with your profile’s `modlist.txt`. Select **Instance INI** or **Mods path** for split locations. **Refresh** reuses unchanged metadata. A read-only import is not a live update or authenticated download.
- **Live:** use the [matching MO2 plugin and Find MO2](../native/README.md). Its bridge starts with MO2; opening the old Quest Board first is unnecessary. Nexus sign-in and install decisions remain in MO2.
- **Offline snapshot:** the earlier shell saved a private catalog. The native app remembers its own import settings and can reread a profile at startup. Select the profile in this app rather than moving the old cache.
- **Tabs and external links:** Mods, Siege and Realm remain separate modes. The old offline external action revealed a file in Explorer. The [native handler](../native/crates/modhunter-desktop/src/windows.rs) opens an exported local dashboard; it does not select the file in Explorer.
- **Acceptance:** test tab and session behavior, external links, progress mapping, exports and live updates separately in Windows/WebView2 and MO2. Source-level command coverage is not proof those workflows behave identically.

The earlier shell source stays here for comparison and offline importer tests, not as a runtime or distribution target. `npm start` is a Windows compatibility alias for the same launcher. `npm run check` only checks source syntax and runs the importer tests; neither command needs a dependency install. The old `dist:win` target is retired. Use the native workflow above, not the historical source archive, to build a Windows package.
