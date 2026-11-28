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
