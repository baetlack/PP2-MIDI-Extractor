# PP2 MIDI Extractor

[简体中文](README_zh-CN.md)

An unofficial, offline desktop utility for recovering embedded Standard MIDI Files from Roland Piano Partner 2 Android backups.

## Usage

Download the Windows executable from the repository's Releases page (after the first release is built). Open it, select a Xiaomi local backup ZIP or a PP2 BAK file, choose an output directory and click **Extract MIDI**. Existing files are not overwritten. No Python installation is required for the executable.

## Compatibility

The extraction approach was reported working with a Xiaomi 15 / Android 16 local backup. Other backup formats are unverified. Only uncompressed embedded MIDI chunks are supported; encrypted or internally compressed data is not decoded. Chunk structure is checked, not every MIDI event. File order reflects byte offsets, not recording dates. Large BAK files are loaded into memory. No network access, root or ADB is required by the extractor. Original backups are read-only.

## Development

Python 3.10+ with Tkinter. Run `python src/main.py`. Test with `python -m unittest discover -s tests -v`. On Windows run `build.bat` to create an executable in `dist/`. GitHub Actions builds on manual dispatch, pull requests and version tags; version tags also publish a release.

## License

MIT (see LICENSE). Independent project; not affiliated with Roland or Xiaomi. Product names belong to their respective owners.
