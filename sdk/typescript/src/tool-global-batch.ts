import type { DraftGlobalMixInventory } from "./tool-global-inventory.js";
import type { ToolProposalRequest } from "./tool-negotiation.js";
import { checkDraftToolParameterProposal, type DraftToolParameterDecision } from "./tool-parameter-proposal.js";

type Row = Record<string, unknown>;
type ParameterValue = number | boolean | string;
interface TargetPreview {
  readonly index: number;
  readonly trackId: string;
  readonly instanceId: string;
  readonly parameterId: string;
  readonly status: DraftToolParameterDecision;
  readonly before?: ParameterValue;
  readonly after?: ParameterValue;
  readonly unit?: string;
}

/** Read-only decision for one mix batch plus the individual target results. */
export type DraftGlobalMixBatchPreview =
  { readonly status: "checked" | "unchanged" | "rejected"; readonly projectRevision: number;
    readonly targets: readonly TargetPreview[] } |
  { readonly status: "invalid-proposal" | "wrong-target" | "stale" };

const required = ["projectId", "projectRevision", "reason", "changes"];
const identity = ["trackId", "instanceId", "format", "pluginId", "parameterId"] as const;
const changeFields = [...identity, "catalogRevision", "before", "after"];
const owns = Object.hasOwn;

function object(value: unknown): value is Row {
  return !!value && typeof value === "object" && !Array.isArray(value);
}

function fields(row: Row, required: readonly string[], optional: string): boolean {
  return required.every(key => owns(row, key)) && Object.keys(row).every(key => key === optional || required.includes(key));
}

function text(value: unknown): value is string {
  return typeof value === "string" && value.length > 0;
}

function revision(value: unknown): value is number {
  return typeof value === "number" && Number.isSafeInteger(value) && value > 0;
}

type Change = Record<typeof identity[number], string> & {
  catalogRevision: number; before: unknown; after: unknown; unit?: unknown;
};

function validChanges(changes: unknown): changes is Change[] {
  if (!Array.isArray(changes) || changes.length === 0 || changes.length > 256) return false;
  const byInstance = new Map<string, Set<string>>();
  for (const row of changes) {
    if (!object(row) || !fields(row, changeFields, "unit") ||
        !identity.every(key => text(row[key])) || !revision(row.catalogRevision)) return false;
    const instanceId = row.instanceId as string, parameterId = row.parameterId as string;
    let ids = byInstance.get(instanceId);
    if (!ids) byInstance.set(instanceId, ids = new Set<string>());
    if (ids.has(parameterId)) return false;
    ids.add(parameterId);
  }
  return true;
}

/** Check all named parameters against current catalog values and grants before batch review. */
export function previewDraftGlobalMixBatch(
  inventory: DraftGlobalMixInventory, request: ToolProposalRequest,
): DraftGlobalMixBatchPreview {
  if (!object(request) || request.revision !== 1 || request.operation !== "set-global-mix-parameters" ||
      request.target !== "global-mix") return { status: "invalid-proposal" };
  const input = request.input;
  if (!object(input) || !fields(input, required, "evidence") || !text(input.projectId) ||
      !revision(input.projectRevision) || !text(input.reason) || /^[\p{White_Space}\u001c-\u001f]*$/u.test(input.reason) ||
      !validChanges(input.changes)) return { status: "invalid-proposal" };
  const evidence = owns(input, "evidence") ? input.evidence : [];
  if (!Array.isArray(evidence) || evidence.length > 32 || ![...evidence].every(text)) return { status: "invalid-proposal" };
  const { projectId, projectRevision } = input;
  if (projectId !== inventory.projectId) return { status: "wrong-target" };
  if (projectRevision !== inventory.projectRevision) return { status: "stale" };

  const byInstance = new Map(inventory.tracks.flatMap(track =>
    track.plugins.map(plugin => [plugin.instanceId, { trackId: track.trackId, plugin }] as const)));
  const targets = input.changes.map((change, index): TargetPreview => {
    const { trackId, instanceId, parameterId, format, pluginId, catalogRevision, before, after } = change;
    const row = { index, trackId, instanceId, parameterId };
    const binding = byInstance.get(instanceId);
    if (!binding) return { ...row, status: "denied" };
    const { plugin } = binding;
    if (trackId !== binding.trackId || format !== plugin.format || pluginId !== plugin.pluginId) {
      return { ...row, status: "wrong-target" };
    }
    if (!plugin.catalog) return { ...row, status: "denied" };
    const unit = owns(change, "unit") ? { unit: change.unit } : {};
    const status = checkDraftToolParameterProposal(plugin.catalog, {
      revision: 1, operation: "set-typed-plugin-parameter", target: "plugin-parameter",
      input: { projectId, projectRevision, instanceId, parameterId, catalogRevision, before, after, ...unit },
    });
    if (status === "checked" || status === "unchanged") {
      return { ...row, status, before: before as ParameterValue, after: after as ParameterValue,
        ...("unit" in unit ? { unit: unit.unit as string } : {}) };
    }
    return { ...row, status };
  });
  const status = targets.some(row => row.status !== "checked" && row.status !== "unchanged") ? "rejected"
    : targets.some(row => row.status === "checked") ? "checked" : "unchanged";
  return { status, projectRevision, targets };
}
