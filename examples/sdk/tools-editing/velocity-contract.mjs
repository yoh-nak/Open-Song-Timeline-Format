import { readFileSync } from "node:fs";
import { sdkModule } from "./reference-sdk.mjs";

const sdk = await import(sdkModule("index.js"));
const { source, target, cases } = JSON.parse(readFileSync(0, "utf8"));
const results = cases.map(({ ids, proposal }) => {
  const bytes = Buffer.from(source);
  try {
    const changes = sdk.parseDraftVelocityChanges(Buffer.from(proposal));
    const result = sdk.writeDraftCoreNoteVelocities(bytes, 100000, target, ids, changes);
    return Buffer.from(result.output.copyBytes()).toString("utf8");
  } catch (error) {
    if (!(error instanceof sdk.SdkError)) throw error;
    return error.diagnostic.code;
  } finally {
    if (bytes.toString("utf8") !== source) throw new Error("Input bytes changed");
  }
});
process.stdout.write(JSON.stringify(results));
