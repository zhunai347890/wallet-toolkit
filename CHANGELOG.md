# Changelog

All notable changes to this project are documented here.
This project follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) style.

## [0.2.3] - 2026-12-13

### Added
- `Support` section linking to the validated onchain address page.

## [0.2.2] - 2026-12-11

### Fixed
- `--validate-file` now strips a leading UTF-8 BOM; the first address in spreadsheet/Windows exports is no longer reported as invalid.
- Missing or non-UTF-8 input files produce a short stderr message and exit code 2 instead of a raw traceback; the supplied path is not echoed.
- `--validate ""` is now reported as `invalid` instead of falling through to the no-action message.

### Added
- Tests for BOM handling, clean CLI errors and empty-argument behavior (11 tests total, all passing).
- README documents exit codes and the address-book CSV export API.

## [0.2.0] - 2026-12-04

### Added
- `--validate-file` for batch validation with line numbers in the report.
- Test for batch validation (6 tests total, all passing).

### Fixed
- README documented batch input that did not exist; feature now implemented.

## [0.1.0] - 2026-11-28

### Added
- Initial documentation and safety policy (EN/中文).
- Core framework skeleton with dry-run default.
- Example configuration and `.env.example`.
- MIT license and `.gitignore`.
- Unit tests for the core data model and dry-run behavior.

### Notes
- No network adapter, no signing code, no private key handling.
- Testnet and authorized environments only.
