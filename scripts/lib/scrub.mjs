// Scrub rules shared by scripts/sync-spec.mjs (rewrite) and scripts/check-leaks.mjs (detect).
// The snapshot in spec/ is ALWAYS the scrubbed output; the raw upstream file is never committed.
// Every rule is deterministic: the same input gives the same output, byte for byte.

/** Hosts that may appear in the snapshot and anywhere in this repo. */
export const PUBLIC_SHIPROCKET_HOSTS = [
  'apiv2.shiprocket.in',
  'serviceability.shiprocket.in',
  'apidocs.shiprocket.in',
  'shiprocket.in',
  'www.shiprocket.in',
];

/** Third-party public hosts allowed in repo files (docs links, registries, schemas). Never in API examples. */
export const PUBLIC_THIRD_PARTY_HOSTS = [
  'example.com',
  'example.org',
  'example.net',
  'jwt.io',
  'github.com',
  'docs.github.com',
  'www.npmjs.com',
  'docs.npmjs.com',
  'registry.npmjs.org',
  'pypi.org',
  'docs.pypi.org',
  'opensource.org',
  'keepachangelog.com',
  'semver.org',
  'json-schema.org',
  'spec.openapis.org',
  'heyapi.dev',
  'docs.astral.sh',
  'swagger.io',
  'developer.mozilla.org',
  'www.python-httpx.org',
  'datatracker.ietf.org',
];

/** Placeholder mobile numbers that are obviously not real and may stay. Anything else 10-digit is rewritten. */
export const MOBILE_ALLOWLIST = new Set([
  '9876543210', '9999999999', '9999999998', '8888888888', '7777777777',
  '9988998899', '9123456780', '9879879879', '9777777779', '9876543236',
]);
export const MOBILE_REPLACEMENT = '9876543210';

/** Emails that may stay: documentation domains plus Shiprocket's public support/no-reply mailboxes. */
const EMAIL_OK = /^(?:[^@\s]+@(?:[a-z0-9-]+\.)*example\.(?:com|org|net)|(?:support|noreply)@shiprocket\.(?:com|in))$/i;
export const EMAIL_REPLACEMENT = 'user@example.com';

/** RFC 5737 documentation ranges. */
const DOC_IP = /^(?:192\.0\.2|198\.51\.100|203\.0\.113)\.\d{1,3}$/;
export const IP_REPLACEMENT = '192.0.2.1';

const URL_RE = /https?:\/\/[^\s"'`<>)\]\\]+/g;
const EMAIL_RE = /[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}/g;
const MOBILE_RE = /(?<![0-9A-Za-z])[6-9]\d{9}(?![0-9A-Za-z])/g;
const IP_RE = /(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d.])/g;
const JWT_RE = /eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}/g;
const REPLICA_RE = /\bslave\d*\b/gi;
const INTERNAL_HOST_RE = /\b[a-z0-9.-]*(?:stage|staging|slave|preview|internal|local)[a-z0-9-]*\.(?:shiprocket\.(?:in|com|co)|amazonaws\.com)\b/gi;
const S3_RE = /\b[a-z0-9.-]*\.?s3[.-][a-z0-9.-]*amazonaws\.com\b/gi;
const PREVIEW_DOCS = /https:\/\/apidocs-preview\.shiprocket\.in/g;
/** Spec keys that carry source-code or collection provenance and never ship. */
export const DROP_KEY_RE = /^x-(?:code-source|postman)/;

function hostOf(url) {
  const m = /^https?:\/\/([^/:?#]+)/i.exec(url);
  return m ? m[1].toLowerCase().replace(/[.\u2026]+$/, '') : '';
}

export function hostAllowed(host, { thirdParty = false } = {}) {
  const ok = (h) => host === h;
  if (PUBLIC_SHIPROCKET_HOSTS.some(ok)) return true;
  if (/^(?:[a-z0-9-]+\.)*example\.(?:com|org|net)$/.test(host)) return true;
  if (host === 'jwt.io') return true;
  return thirdParty && PUBLIC_THIRD_PARTY_HOSTS.some(ok);
}

/** Rewrite one string. Order matters: preview docs host first, then URLs, then the rest. */
export function scrubText(text) {
  let out = text.replace(PREVIEW_DOCS, 'https://apidocs.shiprocket.in');
  out = out.replace(URL_RE, (url) => {
    if (hostAllowed(hostOf(url))) return url;
    const path = url.replace(/^https?:\/\/[^/]+/, '').split(/[?#]/)[0];
    const last = path.split('/').filter(Boolean).pop() ?? '';
    return 'https://example.com/' + last;
  });
  out = out.replace(EMAIL_RE, (e) => (EMAIL_OK.test(e) ? e : EMAIL_REPLACEMENT));
  out = out.replace(MOBILE_RE, (n) => (MOBILE_ALLOWLIST.has(n) ? n : MOBILE_REPLACEMENT));
  out = out.replace(IP_RE, (ip) => (DOC_IP.test(ip) ? ip : IP_REPLACEMENT));
  out = out.replace(JWT_RE, '<token>');
  out = out.replace(REPLICA_RE, 'read replica');
  return out;
}

/** Drop provenance keys from a parsed spec, in place. */
export function dropInternalKeys(node) {
  if (Array.isArray(node)) node.forEach(dropInternalKeys);
  else if (node && typeof node === 'object') {
    for (const k of Object.keys(node)) {
      if (DROP_KEY_RE.test(k)) delete node[k];
      else dropInternalKeys(node[k]);
    }
  }
  return node;
}

/**
 * Detect leaks in a text file. Returns [{rule, match, line}]. `thirdParty` allows the public
 * third-party hosts (README links, registries); the spec snapshot is checked without it.
 */
export function findLeaks(text, { thirdParty = true } = {}) {
  const hits = [];
  const lines = text.split('\n');
  const push = (rule, match, idx) => hits.push({ rule, match, line: idx + 1 });
  lines.forEach((line, i) => {
    for (const m of line.matchAll(URL_RE)) {
      const h = hostOf(m[0]);
      if (h && !hostAllowed(h, { thirdParty })) push('host-not-allowlisted', m[0], i);
    }
    for (const m of line.matchAll(EMAIL_RE)) if (!EMAIL_OK.test(m[0])) push('email', m[0], i);
    for (const m of line.matchAll(MOBILE_RE)) if (!MOBILE_ALLOWLIST.has(m[0])) push('mobile', m[0], i);
    for (const m of line.matchAll(IP_RE)) if (!DOC_IP.test(m[0])) push('ip', m[0], i);
    for (const m of line.matchAll(JWT_RE)) push('jwt', m[0].slice(0, 16) + '...', i);
    for (const m of line.matchAll(REPLICA_RE)) push('replica-word', m[0], i);
    for (const m of line.matchAll(INTERNAL_HOST_RE)) push('internal-host', m[0], i);
    for (const m of line.matchAll(S3_RE)) push('s3-bucket', m[0], i);
    if (/["']?x-(?:code-source|postman)/.test(line)) push('provenance-key', line.trim().slice(0, 60), i);
  });
  return hits;
}
