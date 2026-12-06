# Shiprocket SDKs

Official SDKs for the [Shiprocket API](https://apidocs.shiprocket.in), generated from the Shiprocket API v1 OpenAPI
spec. The snapshot in `spec/` is taken from the Shiprocket API reference build and recorded in `spec/VERSION`; once
the spec is published it is re-synced from https://apidocs.shiprocket.in/api/v1/openapi.json (`npm run sync-spec`).

> **Preview.** The TypeScript SDK is on npm as a preview build, `@gvchaudhary22/shiprocket-sdk` (0.1.1); it will move to
> `@shiprocket/sdk`. The Python package is not on PyPI yet; until it is, install it from a local checkout (see
> [CONTRIBUTING.md](CONTRIBUTING.md)).

| Language | Package | Import | Directory |
|---|---|---|---|
| TypeScript / JavaScript | `@gvchaudhary22/shiprocket-sdk` (preview on npm; later `@shiprocket/sdk`) | `import { Shiprocket } from '@gvchaudhary22/shiprocket-sdk'` | [typescript/](typescript/) |
| Python >= 3.11 | `shiprocket-python` (not yet published) | `import shiprocket_sdk` | [python/](python/) |

Both SDKs cover all 75 operations of API v1, named after their `operationId` (`createOrder` in TypeScript,
`create_order` in Python). Full reference, guides and the spec: https://apidocs.shiprocket.in

## Quickstart

Get a token by signing in with an API user (Shiprocket panel: Settings > API > Configure), then make a read-only call.

### TypeScript

```sh
npm install @gvchaudhary22/shiprocket-sdk
```

```ts
import { Shiprocket } from '@gvchaudhary22/shiprocket-sdk';

const auth = await new Shiprocket().generateAuthToken({
  body: { email: process.env.SHIPROCKET_EMAIL!, password: process.env.SHIPROCKET_PASSWORD! },
});
const sr = new Shiprocket({ token: auth.token });

const countries = await sr.listCountries();
console.log(countries.data?.length);
```

### Python

```sh
pip install shiprocket-python   # not yet published
```

```python
import os
from shiprocket_sdk import Shiprocket

auth = Shiprocket().generate_auth_token(
    body={"email": os.environ["SHIPROCKET_EMAIL"], "password": os.environ["SHIPROCKET_PASSWORD"]}
)
with Shiprocket(auth["token"]) as sr:
    countries = sr.list_countries()
    print(len(countries["data"]))
```

## Behaviour (both SDKs)

- **Hosts**: `https://apiv2.shiprocket.in/v1/external` by default; the operations the spec routes to
  `https://serviceability.shiprocket.in/v1/external` go there automatically. Both are configurable.
- **Auth**: `Authorization: Bearer <token>` on every operation except sign-in, and only to those two hosts.
- **Retries**: GET operations retry on 5xx, timeouts and connection errors (exponential backoff). On HTTP 429 a
  GET is retried only when the response has `Retry-After` of at most 60 s, after waiting exactly that long; a 429
  without `Retry-After`, or asking for more than 60 s, is raised at once as a `ShiprocketError` (status 429) whose
  message says how long to wait (60 s when the header is absent; an earlier retry is refused again).
  **Writes are never retried automatically.** A write can opt in per call (`retries`) when a duplicate
  is harmless, e.g. `createOrder` with the same `order_id`; each operation's `x-idempotent` label is in
  `Shiprocket.operation(id)` and on https://apidocs.shiprocket.in.
- **Errors**: one typed `ShiprocketError` with `kind` (`http`, `timeout`, `network`, `redirect`, `config`),
  `status` and decoded `body`. Redirects are not followed.
- **Secrets**: the token is never logged; debug events show `Authorization: [redacted]`.

## Repository

| Path | What |
|---|---|
| `spec/` | Scrubbed snapshot of the API reference spec and safety overlay; `spec/VERSION` records source and sha256 |
| `scripts/` | Spec sync + scrub, normalize step, operation-table generator, leak gate |
| `typescript/`, `python/` | One package each; generated code under `generated/` / `_generated/` is never hand-edited |

See [CONTRIBUTING.md](CONTRIBUTING.md) to regenerate and test, [SECURITY.md](SECURITY.md) to report a security issue.

## Support

Questions about the API or the SDKs: **support@shiprocket.in**. Never include a token or password in a message.

## Licence

Proprietary: see [LICENSE](LICENSE). Use is limited to accessing Shiprocket APIs and services.
