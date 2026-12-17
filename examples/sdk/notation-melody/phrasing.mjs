// Compile sdk/typescript first. Optional output paths must be new.
import assert from "node:assert/strict";
import { readFileSync, writeFileSync } from "node:fs";
import { stageNotationPhrasing, readCoreNoteWindow,
  packageScore, openProject } from "../../../sdk/typescript/dist/core-entry.js";

const base = readFileSync(new URL("./marks.ostf", import.meta.url));
const symbols = [["n2","trill"], ["n3","breath"], ["n5","turn"], ["n6","fermata"]];
const slurs = [["rise","n0","n3","above"], ["fall","n4","n6","auto"]];
const part = stageNotationPhrasing(base, symbols, slurs).copyBytes();
const play = b => readCoreNoteWindow(b, 0, 3840, 200000, 10000);
assert.deepEqual(play(part), play(base));
assert.deepEqual(Buffer.from(stageNotationPhrasing(part, [], []).copyBytes()), base);
const limits = { maxArchiveBytes: 200000, maxExpandedBytes: 200000, maxMembers: 3 };
const archive = (await packageScore(part, limits, "phrasing", "Two phrases")).original.copyBytes();
assert.deepEqual((await openProject(archive, limits)).score.original.copyBytes(), part);
if (process.argv[2]) writeFileSync(process.argv[2], part, { flag: "wx" });
if (process.argv[3]) writeFileSync(process.argv[3], archive, { flag: "wx" });
console.log("Two slurs, four symbols, seven unchanged notes");
