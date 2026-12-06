# @shiprocket/sdk

Shiprocket API SDK for TypeScript and JavaScript. **Preview.** Published on npm as `@gvchaudhary22/shiprocket-sdk`; it will move to `@shiprocket/sdk`.

```ts
import { Shiprocket, ShiprocketError } from '@gvchaudhary22/shiprocket-sdk';

const sr = new Shiprocket({ token: process.env.SHIPROCKET_TOKEN });
try {
  const countries = await sr.listCountries();
} catch (e) {
  if (e instanceof ShiprocketError) console.error(e.kind, e.status, e.body);
}
```

- One method per `operationId` (75), fully typed from the spec; request and response types are exported.
- Options: `token`, `baseUrl`, `serviceabilityBaseUrl`, `timeoutMs` (30000), `maxRetries` for GETs (2),
  `fetch`, `debug`. Per call: `timeoutMs`, `signal`, `retries` (writes: opt-in only).
- ESM + CommonJS + type declarations. Node >= 18, browsers, Deno, Bun (any runtime with `fetch`). In browsers,
  never ship a seller token to end users.

Docs: https://apidocs.shiprocket.in. Licence: see LICENSE (proprietary). Support: support@shiprocket.in.
