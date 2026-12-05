import { readFileSync } from "node:fs";
import { encodeDraftToolProposalRequest } from "../../../sdk/typescript/dist/index.js";
import { operation, target } from "./plugin-parameter-host.mjs";

const features = new Set(["parameter-edit"]);
const capabilities = { revisions: [1], operations: [{ operation, target, requiredHostFeatures: [...features] }] };
process.stdout.write(encodeDraftToolProposalRequest(capabilities, capabilities, target, features, operation,
  readFileSync(0)));
