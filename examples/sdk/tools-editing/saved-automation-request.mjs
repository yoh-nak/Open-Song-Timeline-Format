import { readFileSync } from "node:fs";
import { encodeDraftToolProposalRequest } from "../../../sdk/typescript/dist/index.js";

const operation = "edit-saved-device-automation-point";
const target = "saved-device-automation-point";
const requiredHostFeatures = ["edit-transaction", "saved-automation-edit"];
const capabilities = { revisions: [1], operations: [{ operation, target, requiredHostFeatures }] };
const available = process.argv.includes("--playback-only")
  ? new Set(["edit-transaction", "automate-typed-plugin-parameter"]) : new Set(requiredHostFeatures);
process.stdout.write(encodeDraftToolProposalRequest(capabilities, capabilities, target,
  available, operation, readFileSync(0)));
