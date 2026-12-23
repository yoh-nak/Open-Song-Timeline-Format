import { readFileSync } from "node:fs";
import { sdkModule } from "./reference-sdk.mjs";
const { encodeDraftToolProposalRequest } = await import(sdkModule("index.js"));

const inserting = process.argv.includes("--insert");
const removing = process.argv.includes("--remove");
if (inserting && removing) throw new Error("Choose either insertion or removal.");
const action = inserting ? "insert" : removing ? "remove" : "edit";
const operation = `${action}-saved-device-automation-point`;
const target = "saved-device-automation-point";
const requiredHostFeatures = ["edit-transaction", `saved-automation-${action}`];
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
