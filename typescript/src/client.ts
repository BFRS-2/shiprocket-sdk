// Hand-written wrapper around the generated SDK (src/generated, src/operations.gen.ts).
// Owns: base URL + per-operation server routing, Bearer auth, timeout, User-Agent, GET-only retries,
// no redirects, typed errors. Everything else comes from the generated code.
import { createClient, createConfig, type Client } from './generated/client';
import * as sdk from './generated/sdk.gen';
import { ShiprocketError, redactHeaders } from './errors';
import { DEFAULT_BASE_URL, OPERATIONS, type OperationId, type OperationInfo } from './operations.gen';
import { VERSION } from './version';

export const SERVICEABILITY_BASE_URL = 'https://serviceability.shiprocket.in/v1/external';

export interface DebugEvent {
  operationId: string;
  attempt: number;
  method: string;
  url: string;
  /** Request headers with Authorization replaced by "[redacted]". */
  headers: Record<string, string>;
  status?: number;
  error?: string;
}

export interface ShiprocketOptions {
  /** API user token from `generateAuthToken` (`POST /auth/login`). Kept in memory, never logged. */
  token?: string;
  /** Default https://apiv2.shiprocket.in/v1/external. */
  baseUrl?: string;
  /** Default https://serviceability.shiprocket.in/v1/external (used by the operations the spec routes there). */
  serviceabilityBaseUrl?: string;
  /** Per-attempt timeout in milliseconds. Default 30000. */
  timeoutMs?: number;
  /**
   * Automatic retries for GET operations on 5xx, network errors and timeouts, and on 429 when the response carries
   * `Retry-After` of at most 60 s (the SDK waits that long). A 429 without `Retry-After`, or asking for more than
   * 60 s, is surfaced at once: wait 60 s (or `Retry-After`) before calling again. Default 2. Writes: never.
   */
  maxRetries?: number;
  /** First 5xx/network retry delay in milliseconds (exponential, jittered, capped at 8 s). Default 500. */
  retryBaseDelayMs?: number;
  /** Custom fetch (tests, proxies). Default globalThis.fetch. */
  fetch?: typeof fetch;
  /** Receives one event per attempt. Headers are already redacted. */
  debug?: (event: DebugEvent) => void;
}

export interface CallOptions {
  /** Override the per-attempt timeout for this call. */
  timeoutMs?: number;
  signal?: AbortSignal;
  /**
   * Opt in to retrying THIS write call (number of retries). Only do this when a duplicate is harmless,
   * e.g. createOrder with the same order_id (see the operation's x-idempotent label). GETs retry by default.
   */
  retries?: number;
}

type SdkFn<K extends OperationId> = (typeof sdk)[K];
type SdkOptions<K extends OperationId> = NonNullable<Parameters<SdkFn<K>>[0]>;
export type OperationArgs<K extends OperationId> = Omit<SdkOptions<K>, 'client' | 'throwOnError' | 'baseUrl' | 'fetch' | 'auth' | 'responseStyle'> & CallOptions;
export type OperationResult<K extends OperationId> = NonNullable<Awaited<ReturnType<SdkFn<K>>>['data']>;
type ArgList<K extends OperationId> = undefined extends Parameters<SdkFn<K>>[0]
  ? [args?: OperationArgs<K>]
  : [args: OperationArgs<K>];

/** One method per operationId in the spec. */
export type Operations = { [K in OperationId]: (...args: ArgList<K>) => Promise<OperationResult<K>> };

const RETRY_STATUS = new Set([429, 500, 502, 503, 504]);
const isNode = typeof process !== 'undefined' && !!process.versions?.node;

export interface Shiprocket extends Operations {}

/**
 * Shiprocket API client. One instance per token; instances share nothing.
 *
 *   const sr = new Shiprocket({ token: process.env.SHIPROCKET_TOKEN });
 *   const countries = await sr.listCountries();
 */
export class Shiprocket {
  readonly #token: string | undefined;
  readonly #baseUrl: string;
  readonly #serviceabilityBaseUrl: string;
  readonly #trustedHosts: Set<string>;
  readonly #timeoutMs: number;
  readonly #maxRetries: number;
  readonly #retryBaseDelayMs: number;
  readonly #fetch: typeof fetch;
  readonly #debug: ((e: DebugEvent) => void) | undefined;
  readonly #client: Client;

  constructor(options: ShiprocketOptions = {}) {
    this.#token = options.token;
    this.#baseUrl = (options.baseUrl ?? DEFAULT_BASE_URL).replace(/\/+$/, '');
    this.#serviceabilityBaseUrl = (options.serviceabilityBaseUrl ?? SERVICEABILITY_BASE_URL).replace(/\/+$/, '');
    // The token is only ever sent to these hosts: the two Shiprocket API hosts, or whatever the caller configured.
    this.#trustedHosts = new Set([new URL(this.#baseUrl).host, new URL(this.#serviceabilityBaseUrl).host]);
    this.#timeoutMs = options.timeoutMs ?? 30_000;
    this.#maxRetries = options.maxRetries ?? 2;
    this.#retryBaseDelayMs = options.retryBaseDelayMs ?? 500;
    this.#fetch = options.fetch ?? ((...a) => globalThis.fetch(...a));
    this.#debug = options.debug;
    this.#client = createClient(
      createConfig({ baseUrl: this.#baseUrl, redirect: 'manual', auth: () => this.#token, throwOnError: false }),
    );
    for (const id of Object.keys(OPERATIONS) as OperationId[]) {
      Object.defineProperty(this, id, {
        value: (args?: CallOptions & Record<string, unknown>) => this.#call(id, args),
        enumerable: false,
      });
    }
  }

  /** Static description of an operation (method, path, server, auth, idempotent). */
  static operation(id: OperationId): OperationInfo {
    return OPERATIONS[id];
  }

  toJSON() {
    return { baseUrl: this.#baseUrl, serviceabilityBaseUrl: this.#serviceabilityBaseUrl, token: this.#token ? '[redacted]' : undefined };
  }

  async #call(id: OperationId, args: (CallOptions & Record<string, unknown>) | undefined): Promise<unknown> {
    const info: OperationInfo = OPERATIONS[id];
    const { timeoutMs, signal, retries, ...rest } = args ?? {};
    const baseUrl = info.server === null ? this.#baseUrl : this.#serviceabilityBaseUrl;
    const retryBudget = info.method === 'GET' ? (retries ?? this.#maxRetries) : (retries ?? 0);
    const fn = sdk[id] as unknown as (o: Record<string, unknown>) => Promise<{ data?: unknown; error?: unknown; response?: Response }>;
    const result = await fn({
      ...rest,
      ...(info.auth ? {} : { security: [] }),
      client: this.#client,
      baseUrl,
      throwOnError: false,
      fetch: (req: Request) => this.#send(id, req, retryBudget, timeoutMs ?? this.#timeoutMs, signal as AbortSignal | undefined),
    });
    if (result.error === undefined) return result.data;
    if (result.error instanceof ShiprocketError) throw result.error;
    if (result.response) {
      throw new ShiprocketError({
        kind: 'http',
        operationId: id,
        status: result.response.status,
        body: result.error,
        message:
          result.response.status === 429
            ? `${id} failed with HTTP 429 (rate limited). ${rateLimitHint(result.response.headers.get('retry-after'))}`
            : `${id} failed with HTTP ${result.response.status}`,
      });
    }
    throw new ShiprocketError({ kind: 'network', operationId: id, message: `${id} failed (${describe(result.error)})` });
  }

  async #send(id: string, input: Request, retries: number, timeoutMs: number, signal?: AbortSignal): Promise<Response> {
    const url = new URL(input.url);
    if (input.headers.has('authorization') && !this.#trustedHosts.has(url.host)) {
      throw new ShiprocketError({ kind: 'config', operationId: id, message: `refusing to send the token to ${url.host}` });
    }
    if (isNode) input.headers.set('User-Agent', `shiprocket-sdk-typescript/${VERSION}`);
    const bodyless = input.method === 'GET' || input.method === 'HEAD';
    const body = bodyless ? undefined : await input.arrayBuffer();
    for (let attempt = 1; ; attempt++) {
      const abort = new AbortController();
      const timer = setTimeout(() => abort.abort(new Error('timeout')), timeoutMs);
      const onCancel = () => abort.abort(signal?.reason);
      signal?.addEventListener('abort', onCancel, { once: true });
      const last = attempt > retries;
      const event: DebugEvent = { operationId: id, attempt, method: input.method, url: input.url, headers: redactHeaders(input.headers) };
      try {
        if (signal?.aborted) throw new ShiprocketError({ kind: 'network', operationId: id, message: `${id} aborted` });
        const res = await this.#fetch(
          new Request(input.url, { method: input.method, headers: input.headers, body, redirect: 'manual', signal: abort.signal }),
        );
        event.status = res.status;
        this.#debug?.(event);
        if (res.type === 'opaqueredirect' || (res.status >= 300 && res.status < 400)) {
          throw new ShiprocketError({
            kind: 'redirect',
            operationId: id,
            status: res.status,
            message: `${id}: redirect not followed (HTTP ${res.status})`,
          });
        }
        if (!last && RETRY_STATUS.has(res.status)) {
          // 429: only when the server says how long to wait, and only up to 60 s. Anything else is surfaced.
          const delay =
            res.status === 429
              ? retryAfterMs(res.headers.get('retry-after'))
              : backoff(attempt, res.headers.get('retry-after'), this.#retryBaseDelayMs);
          if (delay !== null) {
            await res.body?.cancel();
            await sleep(delay);
            continue;
          }
        }
        return res;
      } catch (err) {
        if (err instanceof ShiprocketError) throw err;
        const timedOut = abort.signal.aborted && !signal?.aborted;
        event.error = timedOut ? 'timeout' : 'network';
        this.#debug?.(event);
        if (signal?.aborted) throw new ShiprocketError({ kind: 'network', operationId: id, message: `${id} aborted` });
        if (last) {
          throw new ShiprocketError({
            kind: timedOut ? 'timeout' : 'network',
            operationId: id,
            message: timedOut ? `${id} timed out after ${timeoutMs} ms` : `${id}: network error (${describe(err)})`,
          });
        }
        await sleep(backoff(attempt, null, this.#retryBaseDelayMs));
      } finally {
        clearTimeout(timer);
        signal?.removeEventListener('abort', onCancel);
      }
    }
  }
}

/** Longest Retry-After the SDK waits on a 429 before retrying by itself. */
const MAX_RETRY_AFTER_MS = 60_000;

/** Delay for a 429 retry: Retry-After (seconds or HTTP date) when present and <= 60 s, else null (do not retry). */
function retryAfterMs(retryAfter: string | null): number | null {
  const ms = parseRetryAfter(retryAfter);
  return ms !== null && ms <= MAX_RETRY_AFTER_MS ? ms : null;
}

function parseRetryAfter(retryAfter: string | null): number | null {
  if (retryAfter === null || retryAfter.trim() === '') return null;
  const seconds = Number(retryAfter);
  if (Number.isFinite(seconds)) return seconds >= 0 ? seconds * 1000 : null;
  const date = Date.parse(retryAfter);
  return Number.isNaN(date) ? null : Math.max(0, date - Date.now());
}

function rateLimitHint(retryAfter: string | null): string {
  const ms = parseRetryAfter(retryAfter);
  if (ms === null) return 'No Retry-After header: wait 60 s before calling again; an earlier retry is refused again.';
  return `Retry-After: ${Math.ceil(ms / 1000)} s; wait that long before calling again.`;
}

function backoff(attempt: number, retryAfter: string | null, baseMs: number): number {
  const seconds = retryAfter !== null ? Number(retryAfter) : NaN;
  if (Number.isFinite(seconds) && seconds >= 0) return Math.min(seconds * 1000, 30_000);
  const base = Math.min(baseMs * 2 ** (attempt - 1), 8_000);
  return base / 2 + Math.random() * (base / 2);
}

/**
 * Error name and message only, Bearer credentials removed. Never attach the original error as `cause`: a fetch
 * failure can carry the Request (and its Authorization header).
 */
function describe(err: unknown): string {
  const name = err instanceof Error ? err.name : typeof err;
  const message = err instanceof Error ? err.message : String(err);
  return `${name}: ${message.replace(/bearer\s+[^\s'",;]+/gi, 'Bearer [redacted]')}`;
}

const sleep = (ms: number) => new Promise((r) => setTimeout(r, ms));
