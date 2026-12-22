import { SdkError } from "./errors.js";
import { parseJson } from "./json.js";

export const draftVst3ToolDiscoveryId = "20fda269-4a56-44e5-9749-5ef691965433";

export const draftToolProposalByteLimit = 65536;

export function copyDraftToolProposal(source: Uint8Array): Uint8Array {
  // Keep one extra byte for the parser's size check without copying an oversized input.
  return new Uint8Array(source.subarray(0, draftToolProposalByteLimit + 1));
}

export interface ToolOperation {
  readonly operation: string;
  readonly target: string;
  readonly requiredHostFeatures: readonly string[];
}

export interface ToolCapabilities {
  readonly revisions: readonly number[];
  readonly operations: readonly ToolOperation[];
}

export interface ToolProposalRequest {
  readonly revision: number;
  readonly operation: string;
  readonly target: string;
  readonly input: unknown;
}

/** Validate only the common request envelope. Operation adapters validate input. */
export function parseDraftToolProposalRequest(source: Uint8Array): ToolProposalRequest {
  if (source.byteLength > 65536) throw new SdkError("SDK.RESOURCE_LIMIT", "OSTF Tools request exceeds 65536 bytes.");
  const value = parseJson(source, "round-trip") as Partial<ToolProposalRequest> | null;
  if (!value || typeof value !== "object" || Array.isArray(value) || Object.keys(value).length !== 4 ||
      typeof value.revision !== "number" || !Number.isSafeInteger(value.revision) || value.revision < 1 ||
      typeof value.operation !== "string" || !value.operation || typeof value.target !== "string" || !value.target ||
      !Object.hasOwn(value, "input")) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid OSTF Tools proposal request.");
  }
  return { revision: value.revision, operation: value.operation, target: value.target, input: value.input };
}

/** Encode an agreed operation with the caller's original JSON input bytes. */
export function encodeDraftToolProposalRequest(host: ToolCapabilities, tool: ToolCapabilities, target: string,
  features: ReadonlySet<string>, operation: string, input: Uint8Array): Uint8Array {
  const agreement = negotiateDraftTool(host, tool, target, features);
  if (!agreement?.operations.includes(operation)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "OSTF Tools operation was not negotiated for this target.");
  }
  if (input.byteLength > 65536) throw new SdkError("SDK.RESOURCE_LIMIT", "OSTF Tools request exceeds 65536 bytes.");
  const prefix = new TextEncoder().encode(`{"revision":${agreement.revision},"operation":${JSON.stringify(operation)},"target":${JSON.stringify(target)},"input":`);
  if (prefix.byteLength + input.byteLength + 1 > 65536) {
    throw new SdkError("SDK.RESOURCE_LIMIT", "OSTF Tools request exceeds 65536 bytes.");
  }
  const request = new Uint8Array(prefix.byteLength + input.byteLength + 1);
  request.set(prefix);
  request.set(input, prefix.byteLength);
  request[request.byteLength - 1] = 0x7d;
  parseDraftToolProposalRequest(request);
  return request;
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
  // Index both intersections once. Agreement order follows the first eligible tool row.
  if (typeof target !== "string" || !target) return null;
  const revisions = new Set(tool.revisions);
  let revision = 0;
  for (const candidate of host.revisions) {
    if (Number.isSafeInteger(candidate) && candidate > revision && revisions.has(candidate)) {
      revision = candidate;
    }
  }
  if (!revision) return null;

  const supported = new Set<string>();
  for (const row of host.operations) {
    if (row.target === target && typeof row.operation === "string" && row.operation) {
      supported.add(row.operation);
    }
  }
  const operations = new Set<string>();
  for (const row of tool.operations) {
    if (row.target !== target || !supported.has(row.operation) || operations.has(row.operation)) continue;
    // Iteration also sees holes in a JS array. A missing requirement must not grant access.
    if (!Array.isArray(row.requiredHostFeatures)) continue;
    let eligible = true;
    for (const feature of row.requiredHostFeatures) {
      if (typeof feature !== "string" || !feature || !features.has(feature)) {
        eligible = false;
        break;
      }
    }
    if (eligible) operations.add(row.operation);
  }
  if (!operations.size) return null;
  return Object.freeze({ revision, operations: Object.freeze([...operations]) });
}
