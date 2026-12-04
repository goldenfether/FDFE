# Free Download For Ever — private Windows build

This folder is a private, branded derivative of Mister Download Manager (MDM) for personal use.
The upstream project remains the implementation base for the download engine and existing feature
set. This fork changes the product-facing identity and selected Windows behaviours; it is not a
rewrite of the download engine.

## Product decisions

- Product name: **Free Download For Ever**
- Target: Windows 11 x64
- Target hardware: Intel Core i5-4200U / 16 GB RAM
- Themes: a custom light/dark theme, following the system appearance, with the existing manual
  dark-mode option retained
- Browser integration: Chrome and Firefox
- Windows sign-in: the installer and the app's `/startup` path open the main window visibly
- Installer target: `Free Download For Ever Setup.exe`

## What this source customizes

- A new original application icon, ICO resource, extension icons and video-button artwork.
- A new Free Download For Ever theme with light and dark palettes; it is the default for fresh
  profiles. Existing saved settings are respected.
- Product name in the main window, settings/about surfaces, menus, tray actions, most full-name
  interface references and browser extension text.
- Browser extension status and error text; a disconnected browser extension no longer directs
  the user to the upstream public MDM download page. It offers retry instead.
- Chrome and Firefox extension labels. Native Messaging host names, Chrome extension key,
  Firefox extension ID and protocol identifiers are preserved for compatibility.
- Windows sign-in behavior: `/startup` opens the main window visibly. Browser hand-offs can still
  start hidden so that capturing a browser download does not steal focus.
- Application self-update checks are disabled in this private fork because there is no separate
  Free Download For Ever release feed. Helper updates remain enabled for media compatibility.
- Installer name, publisher labels, output filename and startup task wording.
- English and Persian product-facing extension labels and the changed application strings.

## Existing functionality retained from MDM

The existing engine and modules are retained for HTTP(S)/FTP(S) downloads, multi-connection
transfers, resume, queues, scheduling, speed limits, torrent/magnet handling, yt-dlp video and
gallery workflows, archive extraction, browser capture, history and related tools. The exact
availability of a feature remains subject to its upstream implementation, external helper tools,
and the source site or server.

## Important UI limitation

The custom theme changes colours, control styling and visual assets, but the upstream main-window
layout and download-list organisation are still in place. A complete redesign of navigation,
download-list composition and every dialog is **not** implemented in this source package. The
current build must not be described as a fully redesigned UI.

## Build target and prerequisites

- Windows 11 x64
- Rust stable 1.98 or later with the `x86_64-pc-windows-msvc` target
- Visual Studio Build Tools with the MSVC C/C++ toolchain and Windows SDK
- CMake, LLVM (clang + libclang), NASM
- Inno Setup 6.3 or later
- Python 3 and Pillow for regenerating icon assets

The repository's `CONTRIBUTING.md` and `README.md` contain upstream toolchain notes. The installer
build entry point is `tools/installer/build.ps1`.

## Build the Windows installer

Open a Developer PowerShell / PowerShell window on Windows after installing the prerequisites,
then run from the repository root:

```powershell
rustup target add x86_64-pc-windows-msvc
python tools/installer/languages.py
python -I tools/icon/build_icon.py
.\tools\installer\build.ps1 -Arch x64
```

The installer is written to `target/dist/Free Download For Ever Setup.exe`. The script also
creates portable and installed-mode ZIP archives and a SHA-256 manifest. The exact build must be
run and tested on Windows; this source archive is not a precompiled installer.

## Browser extension installation

The Chrome and Firefox extension source and the installer packaging are included. The installer
registers the Native Messaging host and copies the unpacked Chromium extension plus the Firefox
XPI. The extension may still need to be installed/enabled in the browser using the supported
browser installation flow; this private build is not published to either browser's add-on store.

## Internal compatibility identifiers

The Rust executable and native-messaging host keep their upstream internal filenames so the
existing packaging and browser bridge continue to find them. Chrome's extension key, Firefox's
extension ID, native-messaging host name, Windows registry namespace, ProgIDs and Inno Setup AppId
also remain MDM protocol identifiers. They are compatibility identifiers, not the user-facing
product name.

## Licensing and attribution

The upstream project declares `GPL-3.0-or-later`. Its `LICENSE` and `ATTRIBUTION.md` are retained.
This archive is intended for private use. Any distribution of this modified build must follow the
applicable GPL terms and notices.

## Verification status

Static validation performed in the editing environment:

- 21 Cargo manifests parsed successfully as TOML.
- 123 JSON files parsed successfully.
- The custom theme TOML parsed successfully.
- 15 icon/image resources validated.
- `node --check` passed for all top-level extension JavaScript files.
- The extension test runner printed `151 checks passed`; however, its Node process remained alive
  after printing the summary and had to be stopped by the command timeout. This is not a clean
  process-exit result.
- Rust unit tests, `cargo check`, Windows linking, Inno Setup compilation, installation and runtime
  tests were **not** performed.

This editing environment does not contain Rust/Cargo, the Windows MSVC toolchain, PowerShell, or
Inno Setup. Therefore no Windows executable or installer has been compiled or run here. The
installer output is a build target, not a claim that an EXE is already available or tested.
