import { readFileSync } from "node:fs";
import { sdkModule } from "./reference-sdk.mjs";

const sdk = await import(sdkModule("index.js"));
const { source, cases } = JSON.parse(readFileSync(0, "utf8"));
const results = [];
for (const { proposal, start, end, stale, alternate, stage } of cases) {
  const bytes = Buffer.from(alternate ?? source);
  const request = Buffer.from(proposal);
  const identity = await sdk.ByteSequence.capture(bytes, 100000).identify();
  try {
    if (stage) {
      results.push(sdk.stageDraftScaleAdditions(request, start, end, 4, stale ? 5 : 4, stage.existing));
    } else {
      const expected = stale ? { ...identity, sha256: "0".repeat(64) } : identity;
      const result = await sdk.writeDraftCoreScaleAdditions(bytes, expected, 100000, start, end, request);
      results.push(Buffer.from(result.output.copyBytes()).toString("utf8"));
    }
  } catch (error) {
    if (!(error instanceof sdk.SdkError)) throw error;
    results.push(error.diagnostic.code);
  }
  if (bytes.toString("utf8") !== (alternate ?? source)) throw new Error("Input bytes changed");
}
const selection = sdk.readDraftScaleContext(Buffer.from(source), 100000, 480, 960);
const context = JSON.parse(Buffer.from(sdk.encodeDraftScaleContext(selection)));
const wide = JSON.parse(Buffer.from(sdk.encodeDraftScaleContext(
  sdk.readDraftScaleContext(Buffer.from(source), 100000, 479, 961))));
process.stdout.write(JSON.stringify({ results, context, wide }));
