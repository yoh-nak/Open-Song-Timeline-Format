import { ByteSequence, SdkError } from "./index.js";

export interface OstfpPrefixInspection {
  readonly original: ByteSequence;
  readonly scope: "local-header-prefix";
}

const mime = "application/vnd.ostf-project+zip";

/** Recognize the first two local records. Retain the input without extracting any members. */
export function inspectOstfpPrefix(source: Uint8Array, maxByteLength: number): OstfpPrefixInspection {
  const original = ByteSequence.capture(source, maxByteLength);
  const prefix = original.copyRange(0, Math.min(original.byteLength, 65700), 65700);
  const view = new DataView(prefix.buffer);
  const invalid = () => new SdkError("SDK.INVALID_PACKAGE_HEADER", "Invalid or truncated OSTFP local header prefix.");
  const matches = (offset: number, expected: string) =>
    [...expected].every((char, index) => prefix[offset + index] === char.charCodeAt(0));

  if (prefix.length < 38 || view.getUint32(0, true) !== 0x04034b50 ||
      view.getUint16(26, true) !== 8 || !matches(30, "mimetype") ||
      view.getUint16(8, true) !== 0) {
    throw invalid();
  }
  if ((view.getUint16(6, true) & 0x2049) !== 0) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Encrypted or descriptor-based mimetype entries are unsupported.");
  }
  const data = 38 + view.getUint16(28, true);
  const second = data + mime.length;
  if (view.getUint32(18, true) !== mime.length || view.getUint32(22, true) !== mime.length ||
      !matches(data, mime) || prefix.length < second + 43 ||
      view.getUint32(second, true) !== 0x04034b50 ||
      view.getUint16(second + 26, true) !== 13 || !matches(second + 30, "manifest.json") ||
      original.byteLength < second + 43 + view.getUint16(second + 28, true)) {
    throw invalid();
  }
  return Object.freeze({ original, scope: "local-header-prefix" });
}
