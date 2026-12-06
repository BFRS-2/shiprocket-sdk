// Repo-wide leak gate (scripts/check-leaks.mjs) as a test, so `npm test` fails on a leak.
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { expect, it } from 'vitest';

it('repo has no leaked emails, mobiles, IPs, internal hosts, bucket URLs, tokens or provenance keys', () => {
  const script = fileURLToPath(new URL('../../scripts/check-leaks.mjs', import.meta.url));
  let out = '';
  let code = 0;
  try {
    out = execFileSync(process.execPath, [script], { encoding: 'utf8' });
  } catch (e: any) {
    out = String(e.stdout);
    code = e.status;
  }
  expect(out).toMatch(/0 finding\(s\)/);
  expect(code).toBe(0);
});
