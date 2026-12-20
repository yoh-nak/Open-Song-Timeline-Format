// Compile sdk/typescript first. Optional output paths must be new.
import assert from "node:assert/strict";
import { readFileSync, writeFileSync } from "node:fs";
import { exportNotationMultiMeasureRests, stageNotationMelody, stageNotationMultiMeasureRests, readNotationMultiMeasureRests, readCoreNoteWindow,
  packageScore, openProject } from "../../../sdk/typescript/dist/core-entry.js";

const base = stageNotationMelody(6, [
  {id:"opening", startTick:0, endTickExclusive:480, pitch:60},
  {id:"return", startTick:9600, endTickExclusive:10080, pitch:67}
]).copyBytes();
const proposal = readNotationMultiMeasureRests(base, true);
assert.deepEqual(proposal, [[1,5]]);
assert.deepEqual(readNotationMultiMeasureRests(base), []);
const part = stageNotationMultiMeasureRests(base, proposal).copyBytes();
assert.deepEqual(readNotationMultiMeasureRests(part), [[1,5]]);
const legacy = readFileSync(new URL("./multi-rests.ostf", import.meta.url));
assert.deepEqual(stageNotationMultiMeasureRests(legacy, readNotationMultiMeasureRests(legacy)).copyBytes(), new Uint8Array(legacy));
assert.deepEqual(exportNotationMultiMeasureRests(legacy, "d6-113")[0].copyBytes(), part);
const notation = JSON.parse(Buffer.from(part)).notation;
assert.equal(notation.spans[0].code, "ostf:multi-measure-rest");
assert.equal(notation.extensions, undefined);
const play = b => readCoreNoteWindow(b, 0, 11520, 200000, 10000);
assert.deepEqual(play(part), play(base));
assert.deepEqual(stageNotationMultiMeasureRests(part, []).copyBytes(), base);
const limits = { maxArchiveBytes: 200000, maxExpandedBytes: 200000, maxMembers: 3 };
const archive = (await packageScore(part, limits, "multi-rests", "Four silent bars")).original.copyBytes();
assert.deepEqual((await openProject(archive, limits)).score.original.copyBytes(), part);
if (process.argv[2]) writeFileSync(process.argv[2], part, { flag: "wx" });
if (process.argv[3]) writeFileSync(process.argv[3], archive, { flag: "wx" });
console.log("Six measures, four-bar rest, two playback notes");
