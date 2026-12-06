# spec/

`openapi.json` and `overlay.safety.yaml` are a **scrubbed snapshot** of the public Shiprocket API v1 spec
(https://apidocs.shiprocket.in/api/v1/openapi.json) and its safety-label overlay. `VERSION` records the source,
date and sha256 of both the upstream files and the snapshot. Do not edit these files by hand: run
`npm run sync-spec` (see CONTRIBUTING.md).

## Scrub rules (`scripts/lib/scrub.mjs`)

Applied by `scripts/sync-spec.mjs` before anything is written, so raw upstream bytes never enter git history.
The same rules, in detect mode, are the CI leak gate (`scripts/check-leaks.mjs`).

| What | Rewritten to |
|---|---|
| Links to the docs preview host | the same path on `apidocs.shiprocket.in` |
| URLs on any host other than `apiv2` / `serviceability` / `apidocs` `.shiprocket.in`, `shiprocket.in`, example domains, `jwt.io` (S3 buckets, tracking links, third-party sites) | `https://example.com/<last path segment>` |
| Email addresses other than `*@example.com/.org/.net`, `support@` / `noreply@` `shiprocket.com/.in` | `user@example.com` |
| 10-digit Indian mobile numbers not in the placeholder allowlist (`9876543210`, `9999999999`, …) | `9876543210` |
| IPv4 addresses outside the RFC 5737 documentation ranges | `192.0.2.1` |
| JWT-looking strings | `<token>` |
| Database replica host aliases | `read replica` |
| Source-provenance extension keys (code source, collection origin) | removed |

The generators do not read this snapshot directly: `scripts/normalize-spec.mjs` derives a per-generator input in
`build/` (see CONTRIBUTING.md for the rules and why each exists).
