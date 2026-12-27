# Changelog

## [0.1.0] - 2026-12-27

Initial public release, published 2026-12-27.

Repository created: 2026-08-02. First commit committer date: 2026-06-23, which predates repository creation and is labelled here for honesty, not as the release date.

### Added

- Python PII prompt filter with ordered regex rules for email, US phone, and SSN format redaction
- Demo entry point and five unittest tests, four passing and one known failure on bracketed phone numbers, documented in the README
- Professional README and community files, with verified limitations including long TLD misses and ten digit false positives
