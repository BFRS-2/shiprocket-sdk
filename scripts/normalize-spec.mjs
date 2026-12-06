#!/usr/bin/env node
// Derive a generator input from the committed snapshot. spec/openapi.json is never modified.
//
//   node scripts/normalize-spec.mjs --target typescript   -> build/typescript.openapi.json
//   node scripts/normalize-spec.mjs --target python       -> build/python.openapi.json
//
// Each rule exists because a pinned generator cannot handle the construct; see CONTRIBUTING.md.
import { mkdir, readFile, writeFile } from 'node:fs/promises';
import { join } from 'node:path';

const ROOT = new URL('..', import.meta.url).pathname;
const i = process.argv.indexOf('--target');
const target = i >= 0 ? process.argv[i + 1] : undefined;
if (!['typescript', 'python'].includes(target)) {
  console.error('usage: normalize-spec.mjs --target typescript|python');
  process.exit(2);
}

const spec = JSON.parse(await readFile(join(ROOT, 'spec/openapi.json'), 'utf8'));
const stats = {};
const count = (rule) => (stats[rule] = (stats[rule] ?? 0) + 1);

function walk(node, fn) {
  if (Array.isArray(node)) node.forEach((n) => walk(n, fn));
  else if (node && typeof node === 'object') {
    fn(node);
    Object.values(node).forEach((n) => walk(n, fn));
  }
}

if (target === 'python') {
  // openapi-python-client drops the whole endpoint when an enum mixes JSON types (createInternationalOrder:
  // order_type enum [0, 1, "ESSENTIALS", "NON ESSENTIALS"]). Keep the type, move the values into the description.
  const mixedEnum = (s) => {
    if (!Array.isArray(s.enum) || new Set(s.enum.map((v) => (v === null ? 'null' : typeof v))).size < 2) return;
    const values = s.enum.map((v) => JSON.stringify(v)).join(', ');
    s.description = (s.description ? s.description + '\n\n' : '') + `Allowed values: ${values}.`;
    delete s.enum;
    count('mixed-type-enum');
  };
  // `type: [object, array]` with object properties and an untyped `items: {}` is the PHP "empty object comes back
  // as []" quirk. openapi-python-client generates two models with the same name and drops one. Collapse to object;
  // the SDK returns decoded JSON, not generated response models, so `[]` still reaches the caller unchanged.
  const objectOrEmptyArray = (s) => {
    if (!Array.isArray(s.type) || !s.type.includes('object') || !s.type.includes('array')) return;
    if (!s.properties || (s.items && Object.keys(s.items).length)) return;
    s.type = s.type.filter((t) => t !== 'array');
    if (s.type.length === 1) s.type = s.type[0];
    delete s.items;
    count('object-or-empty-array');
  };
  for (const part of [spec.paths, spec.components]) walk(part, (s) => (mixedEnum(s), objectOrEmptyArray(s)));
}

await mkdir(join(ROOT, 'build'), { recursive: true });
const out = join(ROOT, 'build', `${target}.openapi.json`);
await writeFile(out, JSON.stringify(spec, null, 2) + '\n');
console.log(`${out}: ${JSON.stringify(stats)}`);
