# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versioning: [SemVer](https://semver.org/); 0.x is preview.

## [Unreleased]

## [0.1.1] - 2026-12-06

### Changed
- First npm release, as the preview package `@gvchaudhary22/shiprocket-sdk`. 0.1.0 was taken by an incomplete
  publish attempt and was never available.

## [0.1.0] - not published

### Added
- First preview, generated from the Shiprocket API v1 spec snapshot in `spec/VERSION` (75 operations).
- `Shiprocket` client: Bearer token, per-operation host routing (serviceability operations go to
  serviceability.shiprocket.in), timeout, User-Agent, typed `ShiprocketError`, redirects not followed.
- Automatic retries for GET only (5xx, timeouts, connection errors; 429 only with `Retry-After` <= 60 s, waited in
  full). A 429 without `Retry-After` is raised at once with a "wait 60 s" message. Writes are never retried unless
  the call opts in.
