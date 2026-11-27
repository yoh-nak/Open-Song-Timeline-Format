/** Local development diagnostics; these are not exchange-protocol wire codes. */
export type DiagnosticCode =
  | "SDK.INVALID_ARGUMENT"
  | "SDK.RESOURCE_LIMIT"
  | "SDK.OUT_OF_BOUNDS"
  | "SDK.UNSUPPORTED_BUFFER"
  | "SDK.CRYPTO_UNAVAILABLE"
  | "SDK.INVALID_JSON"
  | "SDK.DUPLICATE_KEY"
  | "SDK.NUMBER_RANGE"
  | "SDK.INVALID_STRUCTURE"
  | "SDK.UNSUPPORTED_FORMAT"
  | "SDK.INVALID_PACKAGE_HEADER"
  | "SDK.INVALID_MANIFEST"
  | "SDK.UNRESOLVED_RESOURCE"
  | "SDK.STALE_ARTIFACT"
  | "SDK.IDEMPOTENCY_CONFLICT";

export interface Diagnostic {
  readonly code: DiagnosticCode;
  readonly message: string;
}

export class SdkError extends Error {
  readonly diagnostic: Readonly<Diagnostic>;

  constructor(code: DiagnosticCode, message: string, readonly pointer?: string) {
    super(message);
    this.name = "SdkError";
    this.diagnostic = Object.freeze({ code, message });
  }
}
