# Free Download For Ever — source modification report

## Files and areas changed

- `crates/app`: visible product naming, main-window title, about/settings titles, startup display
  policy, default theme registration, theme menu, update-check policy and user-facing application
  text.
- `crates/app/assets`: new branded ICO/PNG resources and custom light/dark theme.
- `extension`: Chrome/Firefox extension naming, locale text, video button artwork, removal of the
  public upstream download fallback, and corresponding test expectations.
- `tools/icon`: icon generation now uses the new artwork while preserving resource filenames.
- `tools/installer`: branded Inno Setup metadata, output filename, startup task wording, localized
  app-name substitution and build comments.
- `i18n`: regenerated English catalogue and adjusted Persian rows for changed labels.
- `FREE-DOWNLOAD-FOR-EVER.md`: build instructions, compatibility details and verification status.

## Deliberately preserved

- MDM's engine and existing feature modules.
- Internal executable names, native-messaging identifiers, browser extension IDs/keys, Windows
  registry identifiers, ProgIDs, saved-data layout and Inno Setup AppId.
- The upstream copyright/license and attribution files.

These items have compatibility or attribution consequences and were not renamed merely for
cosmetic consistency.

## Not yet verified

No Rust compilation or unit tests, Windows EXE build, Inno Setup build, Windows installation,
Chrome/Firefox live integration test, or runtime performance benchmark was possible in the current
Linux editing environment. The current window layout is also inherited from upstream; the palette
and assets are branded, but the full screen architecture has not been redesigned.
