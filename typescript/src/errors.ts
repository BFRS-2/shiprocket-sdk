export type ShiprocketErrorKind = 'http' | 'timeout' | 'network' | 'redirect' | 'config';

/**
 * Every failure the SDK surfaces. It never carries request headers or the underlying error (no `cause`), so the
 * token cannot leak through `error.message`, `String(error)`, `JSON.stringify(error)`, `error.cause` or a logged
 * stack.
 */
export class ShiprocketError extends Error {
  readonly kind: ShiprocketErrorKind;
  readonly operationId: string | undefined;
  /** HTTP status for `kind: 'http' | 'redirect'`. */
  readonly status: number | undefined;
  /** Decoded response body (JSON when it parses, else text). */
  readonly body: unknown;

  constructor(init: {
    kind: ShiprocketErrorKind;
    message: string;
    operationId?: string;
    status?: number;
    body?: unknown;
  }) {
    // No `cause`: an underlying fetch error can reference the Request and its Authorization header.
    super(init.message);
    this.name = 'ShiprocketError';
    this.kind = init.kind;
    this.operationId = init.operationId;
    this.status = init.status;
    this.body = init.body;
  }

  toJSON() {
    return { name: this.name, kind: this.kind, operationId: this.operationId, status: this.status, body: this.body, message: this.message };
  }
}

/** Copy of headers with Authorization (and any cookie) replaced, for debug output. */
export function redactHeaders(headers: Headers): Record<string, string> {
  const out: Record<string, string> = {};
  headers.forEach((value, name) => {
    out[name] = /^(authorization|cookie|set-cookie)$/i.test(name) ? '[redacted]' : value;
  });
  return out;
}
