export { Shiprocket, SERVICEABILITY_BASE_URL } from './client';
export type { CallOptions, DebugEvent, OperationArgs, OperationResult, Operations, ShiprocketOptions } from './client';
export { ShiprocketError, redactHeaders } from './errors';
export type { ShiprocketErrorKind } from './errors';
export { DEFAULT_BASE_URL, OPERATIONS } from './operations.gen';
export type { OperationId, OperationInfo } from './operations.gen';
export { VERSION } from './version';
// Request/response types for every operation. The generated module-level client is intentionally NOT exported.
export type * from './generated/types.gen';
