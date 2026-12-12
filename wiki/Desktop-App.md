# Desktop App

[Home](Home.md) / Desktop

**[Download the Windows release](https://github.com/Herbertofury/Modhunter/releases/latest)** · **[Installation and verification](Rust-Desktop.md)** · **[Build from source](../native/README.md)**

Extract the complete **Modhunter-Rust-Windows.zip** and open `Modhunter.exe`, or use the Windows installer. Rust runs the desktop and CLI. WebView2 renders the dashboard and games. No Node.js or Electron installation is required.

**Offline:** choose **Import MO2** for read-only metadata inspection. Use **Instance INI** or **Mods path** for split directories. **Refresh** reuses unchanged metadata.

**Live:** install the matching plugin from the same release, open MO2 and wait for the profile to load. **Find MO2** reconnects on demand. The plugin owns the authenticated session and install prompts. Opening the old Quest Board first is no longer required.

**Moving progress:** exports go to Windows Downloads. Import your saved dashboard backup to transfer progress. The launcher does not copy or delete earlier browser profiles. MO2 Chronicle data remains plugin-owned.

## Source checkout

[Desktop launcher and checks](../desktop/README.md) explain how to select the native release build and run `desktop\Run_ModHunter.bat --check` without opening the app. Earlier screenshots, shell source and historical archives describe an older edition, not an installation method or proof of current Windows behavior.
