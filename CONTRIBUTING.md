# Contributing

## Layout

| Path | What | Edit by hand? |
|---|---|---|
| `spec/` | Scrubbed snapshot of the public spec + safety overlay, `VERSION` | No: `npm run sync-spec` |
| `scripts/` | Spec sync, scrub rules, normalize step, operation-table generator, leak gate | Yes |
| `typescript/src/generated/`, `typescript/src/operations.gen.ts` | Generated TypeScript | **No** |
| `typescript/src/*.ts` (others), `typescript/test/` | Hand-written client and tests | Yes |
| `python/src/shiprocket_sdk/_generated/`, `python/src/shiprocket_sdk/_operations.py` | Generated Python | **No** |
| `python/src/shiprocket_sdk/*.py` (others), `python/tests/` | Hand-written client and tests | Yes |

Generated code is never edited by hand. To change it, change the spec upstream (apidocs), the normalize rules, the
generator config or the generator version, then regenerate. CI regenerates and fails on any diff.

## Prerequisites

Node >= 22.18 (build and tooling; the published package supports Node >= 18), [uv](https://docs.astral.sh/uv/),
Python >= 3.11.

```sh
npm ci                         # repo tooling
npm --prefix typescript ci
(cd python && uv sync --frozen)
```

## Refresh the spec

```sh
npm run sync-spec              # fetches https://apidocs.shiprocket.in/api/v1/{openapi.json,overlay.safety.yaml}
npm run generate:typescript
npm run generate:python
```

`sync-spec` applies the scrub rules in `spec/README.md` before writing; it never commits raw upstream bytes.
Add a CHANGELOG entry to each package whose generated code changed.

## Normalize step (`scripts/normalize-spec.mjs`)

The snapshot is never modified. Each generator gets a derived input in `build/`:

- **TypeScript** (`@hey-api/openapi-ts`): no rewrites needed.
- **Python** (`openapi-python-client`):
  - enums mixing JSON types (e.g. `order_type: [0, 1, "ESSENTIALS", "NON ESSENTIALS"]`) lose `enum`; the values move
    to the description. Without this the generator drops `createInternationalOrder`.
  - `type: [object, array]` with object `properties` and untyped `items: {}` collapses to `object`. Without this
    the generator emits two models with one name and drops one.

Both generators ignore per-operation `servers`; host routing comes from the generated operation table
(`scripts/gen-operations.mjs`), which also records `x-idempotent` from the overlay.

## Checks

```sh
npm test                       # scrub-rule unit tests
npm run check:leaks            # repo-wide leak gate (also runs inside both test suites)
npm --prefix typescript run typecheck && npm --prefix typescript test && npm --prefix typescript run build
(cd python && uv run --frozen pytest)
```

Maintainers with access to the private internal-name list can also run
`node scripts/check-internal-names.mjs <path-to-list>`; the list is never committed here.

## Tests never call the live API

All tests use a fake `fetch` / `httpx2.MockTransport`. Do not add tests that call Shiprocket, and never commit a
token. Writes (create, cancel, assign, pickup, manifest) must never be exercised against a real account from CI.

## Releases

Each package is versioned and released on its own: tags `typescript-vX.Y.Z` and `python-vX.Y.Z`, changelogs in
`typescript/CHANGELOG.md` and `python/CHANGELOG.md`. Releases run only by manual dispatch of
`release-npm.yml` / `release-pypi.yml` from a protected environment.
