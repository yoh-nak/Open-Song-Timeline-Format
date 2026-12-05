import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import {
  encodeDraftToolProposalRequest, parseDraftToolParameterCatalog,
} from "../../../sdk/typescript/dist/index.js";

const catalog = parseDraftToolParameterCatalog(readFileSync(0));
assert.equal(catalog.plugin.format, "au");
assert.equal(catalog.plugin.pluginId, "aufx/osgp/OSTF");
const parameterId = "9007199254740993";
const parameter = catalog.parameters.find(({ id }) => id === parameterId);
assert.equal(parameter?.value, 75);
assert.equal(catalog.parameters.find(({ id }) => id === "1")?.value, 50);
assert.equal(parameter.access.write, true);
const { projectId, instanceId, projectRevision, catalogRevision } = catalog;
const target = "plugin-parameter";
const operation = "set-typed-plugin-parameter";
const capabilities = { revisions: [1], operations: [{ operation, target, requiredHostFeatures: [] }] };
const input = {
  projectId, instanceId, projectRevision, catalogRevision, parameterId,
  before: parameter.value, after: 25, unit: parameter.unit,
};
const proposal = encodeDraftToolProposalRequest(
  capabilities, capabilities, target, new Set(), operation, Buffer.from(JSON.stringify(input)),
);
process.stdout.write(proposal);
