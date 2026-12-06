#!/usr/bin/env node
// In-repo leak gate (runs in both CI jobs). Scans every tracked or new, non-ignored text file for: emails other than
// example domains / Shiprocket support+noreply, 10-digit mobiles not in the placeholder allowlist, non-documentation
// IPs, stage/replica/preview/internal hosts and replica host aliases, S3 bucket URLs, JWT-looking strings,
// source-provenance spec keys, and
// URLs to hosts outside the allowlist (spec/ allows only Shiprocket public hosts + example domains).
// Rules: scripts/lib/scrub.mjs. Exit 1 on any finding.
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { findLeaks } from './lib/scrub.mjs';

const ROOT = new URL('..', import.meta.url).pathname;
// The detector definitions themselves, and lockfiles (registry URLs + integrity hashes), are not scanned.
const SKIP = [/^scripts\/lib\/scrub\.mjs$/, /(^|\/)package-lock\.json$/, /(^|\/)uv\.lock$/, /(^|\/)LICENSE$/];

export function scanRepo() {
  const files = execFileSync('git', ['ls-files', '-co', '--exclude-standard'], { cwd: ROOT, encoding: 'utf8' })
    .split('\n')
    .filter((f) => f && !SKIP.some((re) => re.test(f)));
  const findings = [];
  for (const f of files) {
    let text;
    try {
      const buf = readFileSync(join(ROOT, f));
      if (buf.includes(0)) continue; // binary
      text = buf.toString('utf8');
    } catch {
      continue; // deleted in the working tree
    }
    for (const hit of findLeaks(text, { thirdParty: !f.startsWith('spec/') })) findings.push({ file: f, ...hit });
  }
  return { files: files.length, findings };
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const { files, findings } = scanRepo();
  for (const h of findings) console.log(`${h.file}:${h.line}: ${h.rule}: ${h.match}`);
  console.log(`check-leaks: ${files} files scanned, ${findings.length} finding(s)`);
  process.exit(findings.length ? 1 : 0);
}
