import { SdkError } from "./errors.js";
import { parseJson } from "./json.js";

export const draftVst3ToolDiscoveryId = "20fda269-4a56-44e5-9749-5ef691965433";

export interface ToolOperation {
  readonly operation: string;
  readonly target: string;
  readonly requiredHostFeatures: readonly string[];
}

export interface ToolCapabilities {
  readonly revisions: readonly number[];
  readonly operations: readonly ToolOperation[];
}

/** Decode the bounded UTF-8 descriptor before attempting negotiation. */
export function parseDraftToolDescription(source: Uint8Array): ToolCapabilities {
  if (source.byteLength > 65536) throw new SdkError("SDK.RESOURCE_LIMIT", "OSTF Tools descriptor exceeds 65536 bytes.");
  const record = (value: unknown): value is Record<string, unknown> =>
    typeof value === "object" && value !== null && !Array.isArray(value);
  const text = (value: unknown): value is string => typeof value === "string" && value.length > 0;
  const value = parseJson(source, "round-trip");
  if (!record(value) || !Array.isArray(value.revisions) || !Array.isArray(value.operations) ||
      !value.revisions.every(revision => Number.isSafeInteger(revision) && revision > 0)) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid OSTF Tools capability declaration.");
  }
  const operations = value.operations.map(row => {
    if (!record(row) || !text(row.operation) || !text(row.target) ||
        !Array.isArray(row.requiredHostFeatures) || !row.requiredHostFeatures.every(text)) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid OSTF Tools operation declaration.");
    }
    return Object.freeze({ operation: row.operation, target: row.target,
      requiredHostFeatures: Object.freeze([...row.requiredHostFeatures]) });
  });
  return Object.freeze({ revisions: Object.freeze([...value.revisions]), operations: Object.freeze(operations) });
}

/** Select the shared contract and operations for the current host target. */
export function negotiateDraftTool(
  host: ToolCapabilities, tool: ToolCapabilities, target: string, features: ReadonlySet<string>,
) {
  const common = host.revisions.filter(revision =>
    Number.isSafeInteger(revision) && revision > 0 && tool.revisions.includes(revision));
  if (!common.length) return null;
  const operations = tool.operations.filter(operation =>
    operation.target === target &&
    host.operations.some(supported => supported.target === target && supported.operation === operation.operation) &&
    operation.requiredHostFeatures.every(feature => features.has(feature)));
  if (!operations.length) return null;
  return Object.freeze({
    revision: common.reduce((highest, revision) => Math.max(highest, revision), 0),
    operations: Object.freeze([...new Set(operations.map(operation => operation.operation))]),
  });
}
