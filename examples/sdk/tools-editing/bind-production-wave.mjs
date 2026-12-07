import { readFile, writeFile } from "node:fs/promises";
import { bindOstfpProductionWave, inspectEditionOstfp, restoreCandidateHistorySnapshot } from "../../../sdk/typescript/dist/index.js";

const args = process.argv.slice(2);
const limits = { maxArchiveBytes: 1_000_000, maxMembers: 16, maxExpandedBytes: 1_000_000 };

if (args[0] === "--restore-history") {
  const [, input, output, historyId] = args;
  if (args.length !== 4 || !input || !output || !historyId) {
    throw new Error("Usage: bind-production-wave.mjs --restore-history INPUT OUTPUT HISTORY_ID");
  }
  const restored = await restoreCandidateHistorySnapshot(await readFile(input), limits, historyId, limits);
  await writeFile(output, restored.output.copyBytes(), { flag: "wx" });
} else {
  const [input, output, resourceId, assetId, memberPath, waveFile, reviewFile] = args;
  if (args.length < 6 || args.length > 7 || !input || !output || !resourceId || !assetId || !memberPath || !waveFile) {
    throw new Error("Usage: bind-production-wave.mjs INPUT OUTPUT RESOURCE_ID ASSET_ID MEMBER_PATH WAV [REVIEW_JSON]");
  }
  const source = await readFile(input);
  const expected = await (await inspectEditionOstfp(source, limits)).original.identify();
  const review = reviewFile === undefined ? undefined : JSON.parse(await readFile(reviewFile, "utf8"));
  const candidate = await bindOstfpProductionWave(source, expected, limits, resourceId, assetId, memberPath, await readFile(waveFile), review);
  await writeFile(output, candidate.copyBytes(), { flag: "wx" });
}
