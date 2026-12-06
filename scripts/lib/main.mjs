// Path helpers for scripts/*.mjs that survive spaces, percent-encoding and symlinks in the checkout path.
import { realpathSync } from 'node:fs';
import { fileURLToPath, pathToFileURL } from 'node:url';

/** Repository root as a filesystem path (not URL.pathname, which keeps %20 for spaces). */
export const ROOT = fileURLToPath(new URL('../..', import.meta.url));

/** True when the module with this import.meta.url is the script node was started with (symlinks resolved). */
export function isMain(moduleUrl, argv1 = process.argv[1]) {
  if (!argv1) return false;
  let entry;
  try {
    entry = realpathSync(argv1);
  } catch {
    return false;
  }
  return pathToFileURL(entry).href === pathToFileURL(realpathSync(fileURLToPath(moduleUrl))).href;
}
