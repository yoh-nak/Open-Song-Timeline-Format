import { readFileSync } from "node:fs";
import { encodeDraftToolProposalRequest, parseDraftToolParameterCatalog } from "../../../sdk/typescript/dist/index.js";
import { operation, target } from "./plugin-parameter-host.mjs";

const features = new Set(["parameter-edit"]);
const selectedOperation = process.argv[2] === "--typed" ? "set-typed-plugin-parameter" : operation;
const capabilities = {
  revisions: [1], operations: [{ operation: selectedOperation, target, requiredHostFeatures: [...features] }],
};
const input = readFileSync(0);
if (process.argv[2] === "--catalog") {
  process.stdout.write(JSON.stringify(parseDraftToolParameterCatalog(input)));
} else {
  process.stdout.write(
    encodeDraftToolProposalRequest(capabilities, capabilities, target, features, selectedOperation, input),
  );
}
