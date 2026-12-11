import { readFile, writeFile } from "node:fs/promises";
import { sdkModule } from "./reference-sdk.mjs";

const { bindOstfpProductionWave, clearOstfpAudioVisitCompSelection, inspectEditionOstfp, restoreCandidateHistorySnapshot,
  stageOstfpAudioVisitCompSelection, stageOstfpNativeAudioRegionCrop, stageOstfpNativeAudioRegionMove } = await import(sdkModule("index.js"));

const args = process.argv.slice(2);
const limits = { maxArchiveBytes: 1_000_000, maxMembers: 16, maxExpandedBytes: 1_000_000 };

if (args[0] === "--restore-history") {
  const [, input, output, historyId] = args;
  if (args.length !== 4 || !input || !output || !historyId) {
    throw new Error("Usage: bind-production-wave.mjs --restore-history INPUT OUTPUT HISTORY_ID");
  }
  const restored = await restoreCandidateHistorySnapshot(await readFile(input), limits, historyId, limits);
  await writeFile(output, restored.output.copyBytes(), { flag: "wx" });
} else if (args[0] === "--crop") {
  const [, input, output, regionId, start, count, reviewFile] = args;
  if (args.length < 6 || args.length > 7 || !input || !output || !regionId || !/^\d+$/.test(start) || !/^\d+$/.test(count)) {
    throw new Error("Usage: bind-production-wave.mjs --crop INPUT OUTPUT REGION_ID SOURCE_START_FRAME SOURCE_FRAME_COUNT [REVIEW_JSON]");
  }
  const source = await readFile(input);
  const expected = await (await inspectEditionOstfp(source, limits)).original.identify();
  const review = reviewFile === undefined ? undefined : JSON.parse(await readFile(reviewFile, "utf8"));
  const candidate = await stageOstfpNativeAudioRegionCrop(source, expected, limits, regionId, Number(start), Number(count), 1024, review);
  await writeFile(output, candidate.copyBytes(), { flag: "wx" });
} else if (args[0] === "--move") {
  const [, input, output, regionId, startTick, reviewFile] = args;
  if (args.length < 5 || args.length > 6 || !input || !output || !regionId || !/^\d+$/.test(startTick)) {
    throw new Error("Usage: bind-production-wave.mjs --move INPUT OUTPUT REGION_ID START_TICK [REVIEW_JSON]");
  }
  const source = await readFile(input);
  const expected = await (await inspectEditionOstfp(source, limits)).original.identify();
  const review = reviewFile === undefined ? undefined : JSON.parse(await readFile(reviewFile, "utf8"));
  const candidate = await stageOstfpNativeAudioRegionMove(source, expected, limits, regionId, Number(startTick), 1024, review);
  await writeFile(output, candidate.copyBytes(), { flag: "wx" });
} else if (["--visit-comp", "--visit-silence", "--clear-visit-comp"].includes(args[0])) {
  const [command, input, output, groupId, planId, visitId] = args;
  const requiresComp = command === "--visit-comp";
  const requiredCount = requiresComp ? 7 : 6;
  const compId = requiresComp ? args[6] : null;
  const reviewFile = args[requiredCount];
  if (args.length < requiredCount || args.length > requiredCount + 1 || !input || !output || !groupId || !planId || !visitId) {
    throw new Error("Usage: bind-production-wave.mjs MODE INPUT OUTPUT GROUP_ID PLAN_ID VISIT_ID [COMP_ID] [REVIEW_JSON]");
  }
  const source = await readFile(input);
  const expected = await (await inspectEditionOstfp(source, limits)).original.identify();
  const review = reviewFile === undefined ? undefined : JSON.parse(await readFile(reviewFile, "utf8"));
  const candidate = command === "--clear-visit-comp"
    ? await clearOstfpAudioVisitCompSelection(source, expected, limits, groupId, planId, visitId, 1024, review)
    : await stageOstfpAudioVisitCompSelection(source, expected, limits, groupId, planId, visitId, compId, 1024, review);
  await writeFile(output, candidate.copyBytes(), { flag: "wx" });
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
