// The leak gate must actually run when invoked through a path with spaces or a symlink (it used to compare
// import.meta.url to `file://${argv[1]}` and exit 0 without scanning).
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { existsSync, mkdtempSync, rmSync, symlinkSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { test } from 'node:test';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { ROOT, isMain } from '../lib/main.mjs';

const script = fileURLToPath(new URL('../check-leaks.mjs', import.meta.url));

test('ROOT is a real filesystem path to the repo', () => {
  assert.ok(existsSync(join(ROOT, 'package.json')));
  assert.ok(existsSync(join(ROOT, 'scripts', 'check-leaks.mjs')));
});

test('isMain matches direct, symlinked and space-containing paths; rejects others', () => {
  const dir = mkdtempSync(join(tmpdir(), 'sdk leak gate '));
  try {
    const link = join(dir, 'check leaks.mjs');
    symlinkSync(script, link);
    const url = pathToFileURL(script).href;
    assert.equal(isMain(url, script), true);
    assert.equal(isMain(url, link), true);
    assert.equal(isMain(url, join(ROOT, 'package.json')), false);
    assert.equal(isMain(url, join(dir, 'missing.mjs')), false);
    assert.equal(isMain(url, undefined), false);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test('check-leaks scans when started through a symlink in a directory with spaces', () => {
  const dir = mkdtempSync(join(tmpdir(), 'sdk leak gate '));
  try {
    const link = join(dir, 'check leaks.mjs');
    symlinkSync(script, link);
    let out;
    try {
      out = execFileSync(process.execPath, [link], { encoding: 'utf8' });
    } catch (err) {
      out = err.stdout; // findings in the working tree still prove the scan ran
    }
    assert.match(out, /check-leaks: [1-9]\d* files scanned/);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});
