import { readFileSync } from "node:fs";
import { sdkModule } from "./reference-sdk.mjs";

const sdk = await import(sdkModule("index.js"));
const { source, target, cases } = JSON.parse(readFileSync(0, "utf8"));
const bytes = Buffer.from(source);
const identity = await sdk.ByteSequence.capture(bytes, 100000).identify();
const results = [];
for (const { ids, proposal, fresh, stale } of cases) {
  try {
    const expected = stale ? { ...identity, sha256: "0".repeat(64) } : identity;
    const result = await sdk.writeDraftCoreNoteSplits(bytes, expected, 100000, target.trackId, target.clipId,
      ids, Buffer.from(proposal), fresh);
    results.push(Buffer.from(result.output.copyBytes()).toString("utf8"));
  } catch (error) {
    if (!(error instanceof sdk.SdkError)) throw error;
    results.push(error.diagnostic.code);
  }
  if (bytes.toString("utf8") !== source) throw new Error("Input bytes changed");
}
process.stdout.write(JSON.stringify(results));
