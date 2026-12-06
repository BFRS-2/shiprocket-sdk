# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versioning: [SemVer](https://semver.org/); 0.x is preview.

## [Unreleased]

## [0.1.0] - not yet published

### Added
- First preview, generated from the Shiprocket API v1 spec snapshot in `spec/VERSION` (75 operations).
- `Shiprocket` client: Bearer token, per-operation host routing (serviceability operations go to
  serviceability.shiprocket.in), timeout, User-Agent, typed `ShiprocketError`, redirects not followed.
- Automatic retries for GET only (429, 5xx, timeouts, connection errors). Writes are never retried unless the call
  opts in.
