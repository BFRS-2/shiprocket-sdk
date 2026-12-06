#!/usr/bin/env node
// Word-bounded internal-name check against a PRIVATE list that is never copied into this repo.
//
//   node scripts/check-internal-names.mjs <path/to/strip-internals.txt>
//
// List format: one literal per line, `#` comments. A pattern gets word boundaries only where it starts/ends with a
// word character, so a pattern "fooBar" does not match "fooBars". Run from a private CI or locally; exit 1 on hits.
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { join } from 'node:path';

const list = process.argv[2];
if (!list) {
  console.error('usage: check-internal-names.mjs <list-file>');
  process.exit(2);
}
const ROOT = new URL('..', import.meta.url).pathname;
const escape = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const patterns = readFileSync(list, 'utf8')
  .split('\n')
  .map((l) => l.trim())
  .filter((l) => l && !l.startsWith('#'))
  // The list is written BRE-style (`\$name`); unescape, then escape for a JS literal match.
  .map((p) => p.replace(/\\(.)/g, '$1'))
  .map((p) => {
    const lead = /^[A-Za-z0-9_]/.test(p) ? '(?<![A-Za-z0-9_])' : '';
    const trail = /[A-Za-z0-9_]$/.test(p) ? '(?![A-Za-z0-9_])' : '';
    return { p, re: new RegExp(lead + escape(p) + trail) };
  });

const SKIP = [/(^|\/)package-lock\.json$/, /(^|\/)uv\.lock$/];
const files = execFileSync('git', ['ls-files', '-co', '--exclude-standard'], { cwd: ROOT, encoding: 'utf8' })
  .split('\n')
  .filter((f) => f && !SKIP.some((re) => re.test(f)));
let hits = 0;
for (const f of files) {
  let lines;
  try {
    const buf = readFileSync(join(ROOT, f));
    if (buf.includes(0)) continue;
    lines = buf.toString('utf8').split('\n');
  } catch {
    continue;
  }
  lines.forEach((line, i) => {
    for (const { p, re } of patterns) {
      if (re.test(line)) {
        hits++;
        console.log(`${f}:${i + 1}: "${p}": ${line.trim().slice(0, 140)}`);
      }
    }
  });
}
console.log(`check-internal-names: ${patterns.length} patterns, ${files.length} files, ${hits} hit(s)`);
process.exit(hits ? 1 : 0);
