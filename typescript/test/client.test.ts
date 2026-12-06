// No network: every test injects a fake fetch. Nothing here can reach a Shiprocket host.
import { readFileSync } from 'node:fs';
import { describe, expect, it, vi } from 'vitest';
import * as generated from '../src/generated/sdk.gen';
import { OPERATIONS, Shiprocket, ShiprocketError, VERSION, type OperationId } from '../src/index';

const TOKEN = 'test-token-not-real-0123456789';
const spec = JSON.parse(readFileSync(new URL('../../spec/openapi.json', import.meta.url), 'utf8'));
const METHODS = ['get', 'post', 'put', 'patch', 'delete'];
const specOps: { id: string; method: string; path: string; servers?: { url: string }[] }[] = Object.entries(
  spec.paths as Record<string, Record<string, any>>,
).flatMap(([path, item]) =>
  METHODS.filter((m) => item[m]).map((m) => ({ id: item[m].operationId, method: m.toUpperCase(), path, servers: item[m].servers })),
);

type Call = { url: string; method: string; headers: Headers; body: string };

function fakeFetch(responses: (() => Response | Promise<Response>)[]) {
  const calls: Call[] = [];
  let i = 0;
  const fetch = async (input: RequestInfo | URL, init?: RequestInit) => {
    const req = new Request(input as Request, init);
    calls.push({ url: req.url, method: req.method, headers: req.headers, body: await req.text() });
    const next = responses[Math.min(i++, responses.length - 1)];
    return next();
  };
  return { fetch: fetch as typeof globalThis.fetch, calls };
}

const json = (status: number, body: unknown) => () =>
  new Response(JSON.stringify(body), { status, headers: { 'Content-Type': 'application/json' } });

const client = (fetch: typeof globalThis.fetch, extra = {}) =>
  new Shiprocket({ token: TOKEN, fetch, retryBaseDelayMs: 1, ...extra });

describe('operation coverage', () => {
  it('spec has 75 operations, all in the table, the generated SDK and the client', () => {
    const ids = specOps.map((o) => o.id).sort();
    expect(ids).toHaveLength(75);
    expect(Object.keys(OPERATIONS).sort()).toEqual(ids);
    const sr = new Shiprocket({ token: TOKEN });
    for (const id of ids) {
      expect(typeof (generated as Record<string, unknown>)[id], `generated ${id}`).toBe('function');
      expect(typeof (sr as unknown as Record<string, unknown>)[id], `client ${id}`).toBe('function');
    }
  });

  it('table method/path/server match the spec', () => {
    for (const o of specOps) {
      const t = OPERATIONS[o.id as OperationId];
      expect(t.method).toBe(o.method);
      expect(t.path).toBe(o.path);
      expect(t.server).toBe(o.servers?.[0]?.url ?? null);
    }
  });

  it('package version matches VERSION', () => {
    const pkg = JSON.parse(readFileSync(new URL('../package.json', import.meta.url), 'utf8'));
    expect(VERSION).toBe(pkg.version);
  });
});

describe('routing and auth', () => {
  it('serviceability operations go to serviceability.shiprocket.in, the rest to apiv2', async () => {
    const { fetch, calls } = fakeFetch([json(200, {})]);
    const sr = client(fetch);
    await sr.listBlockedPincodes();
    await sr.listCountries();
    expect(new URL(calls[0].url).host).toBe('serviceability.shiprocket.in');
    expect(calls[0].url).toBe('https://serviceability.shiprocket.in/v1/external/block-pincodes/get');
    expect(calls[1].url).toBe('https://apiv2.shiprocket.in/v1/external/countries');
    const serviceabilityOps = Object.entries(OPERATIONS).filter(([, o]) => o.server !== null).map(([k]) => k).sort();
    expect(serviceabilityOps).toEqual(['listBlockedPincodes', 'updateBlockedPincodes']);
  });

  it('sends Bearer token, User-Agent; sign-in sends no Authorization', async () => {
    const { fetch, calls } = fakeFetch([json(200, { token: 'x' })]);
    const sr = client(fetch);
    await sr.listCountries();
    expect(calls[0].headers.get('authorization')).toBe(`Bearer ${TOKEN}`);
    expect(calls[0].headers.get('user-agent')).toBe(`shiprocket-sdk-typescript/${VERSION}`);
    await sr.generateAuthToken({ body: { email: 'api-user@example.com', password: 'p' } });
    expect(calls[1].url).toBe('https://apiv2.shiprocket.in/v1/external/auth/login');
    expect(calls[1].headers.has('authorization')).toBe(false);
  });

  it('never exposes the token in errors, JSON or debug events', async () => {
    const events: unknown[] = [];
    const { fetch } = fakeFetch([json(401, { message: 'Unauthenticated.' })]);
    const sr = client(fetch, { debug: (e: unknown) => events.push(e) });
    const err = await sr.listCountries().catch((e) => e);
    expect(err).toBeInstanceOf(ShiprocketError);
    expect(err.status).toBe(401);
    expect(err.body).toEqual({ message: 'Unauthenticated.' });
    const dump = [String(err), err.stack, JSON.stringify(err), JSON.stringify(events), JSON.stringify(sr)].join('\n');
    expect(dump).not.toContain(TOKEN);
    expect(JSON.stringify(events)).toContain('[redacted]');
  });

  it('a network error does not carry the Request (or its Authorization header) as cause', async () => {
    const leaky: typeof globalThis.fetch = async (input) => {
      const req = input as Request;
      throw Object.assign(new TypeError(`fetch failed ${req.headers.get('authorization')}`), { request: req, cause: req });
    };
    const err: any = await client(leaky, { maxRetries: 0 }).listCountries().catch((e) => e);
    expect(err).toBeInstanceOf(ShiprocketError);
    expect(err.kind).toBe('network');
    expect(err.cause).toBeUndefined();
    expect(Object.values(err).some((v) => v instanceof Request || v instanceof Error)).toBe(false);
    expect(err.message).toContain('TypeError');
    expect(err.message).toContain('Bearer [redacted]');
    const dump = [String(err), err.stack, JSON.stringify(err), JSON.stringify(Object.getOwnPropertyDescriptors(err))].join('\n');
    expect(dump).not.toContain(TOKEN);
  });

  it('does not follow redirects', async () => {
    const { fetch, calls } = fakeFetch([() => new Response(null, { status: 302, headers: { Location: 'https://example.com/x' } })]);
    const err = await client(fetch).listCountries().catch((e) => e);
    expect(err).toBeInstanceOf(ShiprocketError);
    expect(err.kind).toBe('redirect');
    expect(calls).toHaveLength(1);
  });
});

describe('mocked calls', () => {
  it('GET returns decoded JSON', async () => {
    const { fetch, calls } = fakeFetch([json(200, { data: [{ id: 99, name: 'India', iso_code_2: 'IN' }] })]);
    const res = await client(fetch).listCountries();
    expect(calls[0].method).toBe('GET');
    expect(res).toEqual({ data: [{ id: 99, name: 'India', iso_code_2: 'IN' }] });
  });

  it('GET with a path parameter and query', async () => {
    const { fetch, calls } = fakeFetch([json(200, { data: {} })]);
    await client(fetch).getOrder({ path: { id: 123 } });
    expect(calls[0].url).toBe('https://apiv2.shiprocket.in/v1/external/orders/show/123');
  });

  it('write sends a JSON body', async () => {
    const { fetch, calls } = fakeFetch([json(200, { order_id: 1, shipment_id: 2 })]);
    const res = await client(fetch).cancelOrders({ body: { ids: [111, 222] } });
    expect(calls[0].method).toBe('POST');
    expect(calls[0].url).toBe('https://apiv2.shiprocket.in/v1/external/orders/cancel');
    expect(calls[0].headers.get('content-type')).toBe('application/json');
    expect(JSON.parse(calls[0].body)).toEqual({ ids: [111, 222] });
    expect(res).toEqual({ order_id: 1, shipment_id: 2 });
  });

  it('text/plain response is returned as text', async () => {
    const { fetch } = fakeFetch([() => new Response('logged out', { status: 200, headers: { 'Content-Type': 'text/plain' } })]);
    expect(await client(fetch).revokeAuthToken()).toBe('logged out');
  });
});

describe('retries', () => {
  const rateLimited = (retryAfter?: string) => () =>
    new Response('{}', { status: 429, headers: { 'Content-Type': 'application/json', ...(retryAfter === undefined ? {} : { 'Retry-After': retryAfter }) } });

  it('GET is retried on 503 and on 429 with Retry-After, then succeeds', async () => {
    const { fetch, calls } = fakeFetch([json(503, {}), rateLimited('0'), json(200, { ok: 1 })]);
    expect(await client(fetch).listCountries()).toEqual({ ok: 1 });
    expect(calls).toHaveLength(3);
  });

  it('429 without Retry-After is not retried and says to wait 60 s', async () => {
    const { fetch, calls } = fakeFetch([rateLimited(), json(200, { ok: 1 })]);
    const err = await client(fetch).listCountries().catch((e) => e);
    expect(err).toBeInstanceOf(ShiprocketError);
    expect(err.status).toBe(429);
    expect(err.message).toContain('wait 60 s');
    expect(calls).toHaveLength(1);
  });

  it('429 with Retry-After over 60 s is not retried', async () => {
    const { fetch, calls } = fakeFetch([rateLimited('61'), json(200, { ok: 1 })]);
    const err = await client(fetch).listCountries().catch((e) => e);
    expect(err.status).toBe(429);
    expect(err.message).toContain('Retry-After: 61 s');
    expect(calls).toHaveLength(1);
  });

  it('429 with Retry-After is not retried once the retry budget is spent', async () => {
    const { fetch, calls } = fakeFetch([rateLimited('0'), json(200, { ok: 1 })]);
    const err = await client(fetch, { maxRetries: 0 }).listCountries().catch((e) => e);
    expect(err.status).toBe(429);
    expect(calls).toHaveLength(1);
  });

  it('429 with Retry-After: 60 waits the full 60 s, then retries', async () => {
    vi.useFakeTimers();
    try {
      const { fetch, calls } = fakeFetch([rateLimited('60'), json(200, { ok: 1 })]);
      const p = client(fetch).listCountries();
      await vi.advanceTimersByTimeAsync(59_000);
      expect(calls).toHaveLength(1);
      await vi.advanceTimersByTimeAsync(1_000);
      expect(await p).toEqual({ ok: 1 });
      expect(calls).toHaveLength(2);
    } finally {
      vi.useRealTimers();
    }
  });

  it('a write is not retried on 429 even with Retry-After', async () => {
    const { fetch, calls } = fakeFetch([rateLimited('0'), json(200, {})]);
    const err = await client(fetch).cancelShipments({ body: { awbs: ['1'] } }).catch((e) => e);
    expect(err.status).toBe(429);
    expect(calls).toHaveLength(1);
  });

  it('GET is retried after a network error', async () => {
    const { fetch, calls } = fakeFetch([() => Promise.reject(new TypeError('fetch failed')), json(200, { ok: 1 })]);
    expect(await client(fetch).listCountries()).toEqual({ ok: 1 });
    expect(calls).toHaveLength(2);
  });

  const writes = Object.entries(OPERATIONS).filter(([, o]) => o.method !== 'GET').map(([k]) => k as OperationId);

  it('there are 43 non-GET operations', () => expect(writes).toHaveLength(43));

  it.each(writes)('%s is never retried automatically on 5xx', async (id) => {
    const { fetch, calls } = fakeFetch([json(503, { message: 'unavailable' })]);
    const sr = client(fetch) as unknown as Record<string, (a?: unknown) => Promise<unknown>>;
    const err: any = await sr[id]({ path: { id: 1, awb: 'X', order_id: 1, shipment_id: 1 } }).catch((e: any) => e);
    expect(err).toBeInstanceOf(ShiprocketError);
    expect(err.status).toBe(503);
    expect(calls).toHaveLength(1);
  });

  it('a non-idempotent write is not retried on network error or timeout', async () => {
    expect(OPERATIONS.cancelShipments.idempotent).toBe(false);
    const net = fakeFetch([() => Promise.reject(new TypeError('fetch failed')), json(200, {})]);
    const e1 = await client(net.fetch).cancelShipments({ body: { awbs: ['1'] } }).catch((e) => e);
    expect(e1.kind).toBe('network');
    expect(net.calls).toHaveLength(1);

    let n = 0;
    const hang: typeof globalThis.fetch = (input, init) => {
      n++;
      const signal = (input as Request).signal ?? init?.signal;
      return new Promise((_, reject) => signal?.addEventListener('abort', () => reject(signal.reason)));
    };
    const e2 = await new Shiprocket({ token: TOKEN, fetch: hang, timeoutMs: 20 })
      .cancelShipments({ body: { awbs: ['1'] } })
      .catch((e) => e);
    expect(e2.kind).toBe('timeout');
    expect(n).toBe(1);
  });

  it('a write may opt in to retries per call', async () => {
    const { fetch, calls } = fakeFetch([json(503, {}), json(200, { order_id: 1 })]);
    const res = await client(fetch).createOrder({ body: { order_id: 'A-1' } as never, retries: 1 });
    expect(res).toEqual({ order_id: 1 });
    expect(calls).toHaveLength(2);
    expect(calls[0].body).toBe(calls[1].body);
  });
});
