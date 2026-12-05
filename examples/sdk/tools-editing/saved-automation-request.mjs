import { readFileSync } from "node:fs";
import { encodeDraftToolProposalRequest } from "../../../sdk/typescript/dist/index.js";

const inserting = process.argv.includes("--insert");
const operation = inserting ? "insert-saved-device-automation-point" : "edit-saved-device-automation-point";
const target = "saved-device-automation-point";
const requiredHostFeatures = ["edit-transaction", inserting ? "saved-automation-insert" : "saved-automation-edit"];
const capabilities = { revisions: [1], operations: [{ operation, target, requiredHostFeatures }] };
const available = new Set(requiredHostFeatures);
if (process.argv.includes("--playback-only")) {
  available.delete(requiredHostFeatures[1]);
  available.add("automate-typed-plugin-parameter");
} else if (process.argv.includes("--replace-only")) {
  available.delete(requiredHostFeatures[1]);
  available.add("saved-automation-edit");
}
process.stdout.write(encodeDraftToolProposalRequest(capabilities, capabilities, target,
  available, operation, readFileSync(0)));
