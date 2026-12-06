#!/usr/bin/env node
// Refresh spec/ from the PUBLIC Shiprocket API spec, scrubbed. Never reads a private source.
//
//   node scripts/sync-spec.mjs                               # fetch https://apidocs.shiprocket.in/api/v1/...
//   node scripts/sync-spec.mjs --from <dir> --source "<note>" # a local build of the same public files
//
// Writes spec/openapi.json (scrubbed, 2-space JSON), spec/overlay.safety.yaml (scrubbed) and spec/VERSION.
// The raw upstream bytes are hashed for the record but never written to the repo.
import { createHash } from 'node:crypto';
import { readFile, writeFile } from 'node:fs/promises';
import { join } from 'node:path';
import { dropInternalKeys, findLeaks, scrubText } from './lib/scrub.mjs';

const PUBLIC_BASE = 'https://apidocs.shiprocket.in/api/v1';
const ROOT = new URL('..', import.meta.url).pathname;

const args = process.argv.slice(2);
const opt = (name) => {
  const i = args.indexOf(name);
  return i >= 0 ? args[i + 1] : undefined;
};
const from = opt('--from') ?? PUBLIC_BASE;
const sourceNote = opt('--source') ?? `${PUBLIC_BASE}/openapi.json`;
const date = opt('--date') ?? new Date().toISOString().slice(0, 10);

async function load(name) {
  if (/^https:\/\//.test(from)) {
    const res = await fetch(`${from}/${name}`, { redirect: 'error' });
    if (!res.ok) throw new Error(`GET ${from}/${name} -> ${res.status}`);
    return await res.text();
  }
  return await readFile(join(from, name), 'utf8');
}

const sha256 = (s) => createHash('sha256').update(s).digest('hex');

const rawSpec = await load('openapi.json');
const rawOverlay = await load('overlay.safety.yaml');

const spec = dropInternalKeys(JSON.parse(scrubText(rawSpec)));
const specOut = JSON.stringify(spec, null, 2) + '\n';
const overlayOut = scrubText(rawOverlay).replace(/\s*$/, '\n');

// Self-check: the scrubbed output must pass the same gate CI runs.
const leaks = [...findLeaks(specOut, { thirdParty: false }), ...findLeaks(overlayOut, { thirdParty: false })];
if (leaks.length) {
  console.error('scrubbed snapshot still has leaks:', leaks.slice(0, 20));
  process.exit(1);
}
const ops = Object.values(spec.paths).flatMap((p) =>
  Object.entries(p).filter(([m]) => ['get', 'post', 'put', 'patch', 'delete'].includes(m)).map(([, o]) => o.operationId),
);
if (new Set(ops).size !== ops.length || ops.some((o) => !o)) throw new Error('operationIds must be present and unique');

await writeFile(join(ROOT, 'spec/openapi.json'), specOut);
await writeFile(join(ROOT, 'spec/overlay.safety.yaml'), overlayOut);
await writeFile(
  join(ROOT, 'spec/VERSION'),
  [
    `source: ${sourceNote}`,
    `public_url: ${PUBLIC_BASE}/openapi.json`,
    `synced: ${date}`,
    `operations: ${ops.length}`,
    `upstream_openapi_sha256: ${sha256(rawSpec)}`,
    `upstream_overlay_sha256: ${sha256(rawOverlay)}`,
    `snapshot_openapi_sha256: ${sha256(specOut)}`,
    `snapshot_overlay_sha256: ${sha256(overlayOut)}`,
    'scrub: scripts/lib/scrub.mjs (rules in spec/README.md)',
    '',
  ].join('\n'),
);
console.log(`spec/ updated: ${ops.length} operations, snapshot sha256 ${sha256(specOut)}`);
