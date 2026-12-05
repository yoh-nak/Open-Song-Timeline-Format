import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import {
  checkDraftToolParameterProposal, encodeDraftToolProposalRequest, parseDraftToolParameterCatalog,
  parseDraftToolProposalRequest,
} from "../../../sdk/typescript/dist/index.js";

const inputBytes = readFileSync(0);
const linear = process.argv[2] === "--ramp";
const timed = (linear || process.argv[2] === "--timed") ? JSON.parse(inputBytes) : undefined;
const catalog = parseDraftToolParameterCatalog(timed ? Buffer.from(JSON.stringify(timed.catalog)) : inputBytes);
assert.equal(catalog.plugin.format, "au");
assert.equal(catalog.plugin.pluginId, "aufx/osgp/OSTF");
const parameterId = "9007199254740993";
const parameter = catalog.parameters.find(({ id }) => id === parameterId);
assert.ok(Number.isFinite(parameter?.value));
if (!timed) assert.equal(parameter.value, 75);
assert.equal(catalog.parameters.find(({ id }) => id === "1")?.value, 50);
assert.equal(timed ? parameter.access.automate : parameter.access.write, true);
const { projectId, instanceId, projectRevision, catalogRevision } = catalog;
const target = "plugin-parameter";
const operation = linear ? "ramp-typed-plugin-parameter" : timed ? "automate-typed-plugin-parameter" : "set-typed-plugin-parameter";
const features = new Set(linear ? ["offline-linear-render"] : timed ? ["offline-step-render"] : []);
const capabilities = { revisions: [1], operations: [{ operation, target, requiredHostFeatures: [...features] }] };
const input = {
  projectId, instanceId, projectRevision, catalogRevision, parameterId,
  before: parameter.value, unit: parameter.unit,
  ...(timed ? { blockId: timed.block.id, points: timed.points } : { after: 25 }),
};
const proposal = encodeDraftToolProposalRequest(
  timed?.capabilities ?? capabilities, capabilities, target, features, operation, Buffer.from(JSON.stringify(input)),
);
assert.equal(checkDraftToolParameterProposal(catalog, parseDraftToolProposalRequest(proposal), timed?.block), "checked");
process.stdout.write(proposal);
