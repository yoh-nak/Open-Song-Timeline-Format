import { readFileSync } from "node:fs";
import { parseDraftToolParameterCatalog, parseDraftToolProposalRequest } from "../../../sdk/typescript/dist/index.js";

const fields = ["projectId", "instanceId", "projectRevision", "catalogRevision", "parameterId", "before", "after"];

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
function checkTypedEdit(catalog, { revision, operation, target, input }) {
  if (revision !== 1 || operation !== "set-typed-plugin-parameter" || target !== "plugin-parameter" ||
      !input || typeof input !== "object" || Array.isArray(input) ||
      !fields.every(key => Object.hasOwn(input, key)) ||
      Object.keys(input).length !== fields.length + Number(Object.hasOwn(input, "unit")) ||
      ![input.projectId, input.instanceId, input.parameterId].every(value => typeof value === "string" && value) ||
      ![input.projectRevision, input.catalogRevision].every(value => Number.isSafeInteger(value) && value > 0)) {
    return "invalid-proposal";
  }
  if (input.projectId !== catalog.projectId || input.instanceId !== catalog.instanceId) return "wrong-target";
  const parameter = catalog.parameters.find(row => row.id === input.parameterId);
  if (!parameter?.access.read || !parameter.access.write) return "denied";
  if (input.projectRevision !== catalog.projectRevision) return "stale";
  if (input.catalogRevision !== catalog.catalogRevision) return "catalog-changed";
  if ((parameter.type === "number" ? input.unit !== parameter.unit : Object.hasOwn(input, "unit")) ||
      !validValue(parameter, input.before) || !validValue(parameter, input.after)) return "invalid-value";
  if (input.before !== parameter.value) return "stale";
  return input.before === input.after ? "unchanged" : "checked";
}

const { cases } = JSON.parse(readFileSync(0, "utf8"));
const encoder = new TextEncoder();
const parse = (reader, value) => reader(encoder.encode(JSON.stringify(value)));
const results = cases.map(({ catalog, request }) => checkTypedEdit(
  parse(parseDraftToolParameterCatalog, catalog), parse(parseDraftToolProposalRequest, request),
));
process.stdout.write(JSON.stringify(results));
