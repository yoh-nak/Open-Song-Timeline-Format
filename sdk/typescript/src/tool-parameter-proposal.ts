import type { ToolProposalRequest } from "./tool-negotiation.js";
import type { DraftToolParameter, DraftToolParameterCatalog } from "./tool-parameter-catalog.js";

/** An automation block issued by the host, with a positive uint32 frame count. */
export interface DraftToolParameterBlock {
  readonly id: string;
  readonly frameCount: number;
  readonly linearParameterIds?: readonly string[];
}

/** The decision for a typed proposal before confirmation and native dispatch. */
export type DraftToolParameterDecision =
  "checked" | "unchanged" | "invalid-proposal" | "wrong-target" | "denied" |
  "stale" | "catalog-changed" | "invalid-value" | "stale-block" | "invalid-point";

const commonFields = ["projectId", "instanceId", "projectRevision", "catalogRevision", "parameterId", "before"];
const immediateFields = [...commonFields, "after"];
const automationFields = [...commonFields, "blockId", "points"];

function record(value: unknown): value is Record<string, unknown> {
  return !!value && typeof value === "object" && !Array.isArray(value);
}

function positiveSafeInteger(value: unknown): value is number {
  return typeof value === "number" && Number.isSafeInteger(value) && value > 0;
}

function validValue(parameter: DraftToolParameter, value: unknown): boolean {
  switch (parameter.type) {
    case "number":
      return typeof value === "number" && Number.isFinite(value) &&
        parameter.minimum <= value && value <= parameter.maximum;
    case "boolean":
      return typeof value === "boolean";
    case "choice":
      return parameter.choices.some(choice => choice.id === value);
  }
}

/** Check an immediate or block-scoped proposal against the host's current authorized catalog. */
export function checkDraftToolParameterProposal(
  catalog: DraftToolParameterCatalog,
  request: ToolProposalRequest,
  block?: DraftToolParameterBlock,
): DraftToolParameterDecision {
  const { revision, operation, target, input } = request;
  const linear = operation === "ramp-typed-plugin-parameter";
  const automation = linear || operation === "automate-typed-plugin-parameter";
  const required = automation ? automationFields : immediateFields;
  if (revision !== 1 || (!automation && operation !== "set-typed-plugin-parameter") || target !== "plugin-parameter" ||
      !record(input) || !required.every(key => Object.hasOwn(input, key)) ||
      Object.keys(input).length !== required.length + Number(Object.hasOwn(input, "unit")) ||
      ![input.projectId, input.instanceId, input.parameterId].every(value => typeof value === "string" && value) ||
      ![input.projectRevision, input.catalogRevision].every(positiveSafeInteger) ||
      (automation && (typeof input.blockId !== "string" || !input.blockId ||
        !Array.isArray(input.points) || !input.points.length))) {
    return "invalid-proposal";
  }
  if (input.projectId !== catalog.projectId || input.instanceId !== catalog.instanceId) return "wrong-target";
  const parameter = catalog.parameters.find(row => row.id === input.parameterId);
  if (!parameter?.access.read || !parameter.access[automation ? "automate" : "write"]) return "denied";
  if (input.projectRevision !== catalog.projectRevision) return "stale";
  if (input.catalogRevision !== catalog.catalogRevision) return "catalog-changed";
  if ((parameter.type === "number" ? input.unit !== parameter.unit : Object.hasOwn(input, "unit")) ||
      !validValue(parameter, input.before)) return "invalid-value";
  if (automation) {
    if (!block || block.id !== input.blockId || !positiveSafeInteger(block.frameCount) ||
        block.frameCount > 0xffff_ffff) return "stale-block";
    if (linear && (parameter.type !== "number" || !Array.isArray(block.linearParameterIds) ||
        !block.linearParameterIds.includes(parameter.id))) return "denied";
    let previous = -1;
    let end = 0;
    for (const point of input.points as unknown[]) {
      if (!record(point) || Object.keys(point).length !== (linear ? 3 : 2) || !Object.hasOwn(point, "value") ||
          !Object.hasOwn(point, "frameOffset") || typeof point.frameOffset !== "number" ||
          !Number.isSafeInteger(point.frameOffset) || point.frameOffset <= previous ||
          point.frameOffset >= block.frameCount) return "invalid-point";
      if (linear) {
        if (!Object.hasOwn(point, "durationFrames") || !positiveSafeInteger(point.durationFrames) ||
            point.durationFrames > block.frameCount || point.frameOffset < end) return "invalid-point";
        end = point.frameOffset + point.durationFrames;
      }
      if (!validValue(parameter, point.value)) return "invalid-value";
      previous = point.frameOffset;
    }
    return input.before === parameter.value ? "checked" : "stale";
  }
  if (!validValue(parameter, input.after)) return "invalid-value";
  if (input.before !== parameter.value) return "stale";
  return input.before === input.after ? "unchanged" : "checked";
}
