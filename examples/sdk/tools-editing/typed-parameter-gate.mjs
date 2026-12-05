import { readFileSync } from "node:fs";
import { parseDraftToolParameterCatalog, parseDraftToolProposalRequest } from "../../../sdk/typescript/dist/index.js";

const fields = ["projectId", "instanceId", "projectRevision", "catalogRevision", "parameterId", "before"];
const immediateFields = [...fields, "after"];
const automationFields = [...fields, "blockId", "points"];

function validValue(parameter, value) {
  switch (parameter.type) {
    case "number": return typeof value === "number" && Number.isFinite(value) &&
      parameter.minimum <= value && value <= parameter.maximum;
    case "boolean": return typeof value === "boolean";
    case "choice": return parameter.choices.some(choice => choice.id === value);
  }
}

// The caller supplies a freshly validated view, drawn from active host grants.
// A checked result still requires confirmation and an adapter-side compare-and-set.
function checkTypedEdit(catalog, { revision, operation, target, input }, block) {
  const automation = operation === "automate-typed-plugin-parameter";
  const required = automation ? automationFields : immediateFields;
  if (revision !== 1 || (!automation && operation !== "set-typed-plugin-parameter") || target !== "plugin-parameter" ||
      !input || typeof input !== "object" || Array.isArray(input) ||
      !required.every(key => Object.hasOwn(input, key)) ||
      Object.keys(input).length !== required.length + Number(Object.hasOwn(input, "unit")) ||
      ![input.projectId, input.instanceId, input.parameterId].every(value => typeof value === "string" && value) ||
      ![input.projectRevision, input.catalogRevision].every(value => Number.isSafeInteger(value) && value > 0) ||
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
    if (!block || block.id !== input.blockId || !Number.isSafeInteger(block.frameCount) ||
        block.frameCount <= 0 || block.frameCount > 0xffff_ffff) return "stale-block";
    let previous = -1;
    for (const point of input.points) {
      if (!point || typeof point !== "object" || Array.isArray(point) || Object.keys(point).length !== 2 ||
          !Object.hasOwn(point, "value") || !Object.hasOwn(point, "frameOffset") ||
          !Number.isSafeInteger(point.frameOffset) || point.frameOffset <= previous ||
          point.frameOffset >= block.frameCount) return "invalid-point";
      if (!validValue(parameter, point.value)) return "invalid-value";
      previous = point.frameOffset;
    }
    return input.before === parameter.value ? "checked" : "stale";
  }
  if (!validValue(parameter, input.after)) return "invalid-value";
  if (input.before !== parameter.value) return "stale";
  return input.before === input.after ? "unchanged" : "checked";
}

const { cases } = JSON.parse(readFileSync(0, "utf8"));
const encoder = new TextEncoder();
const parse = (reader, value) => reader(encoder.encode(JSON.stringify(value)));
const results = cases.map(({ catalog, request, block }) => checkTypedEdit(
  parse(parseDraftToolParameterCatalog, catalog), parse(parseDraftToolProposalRequest, request), block,
));
process.stdout.write(JSON.stringify(results));
