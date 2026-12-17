// Compile sdk/typescript first. Optional output paths must be new.
import assert from "node:assert/strict";
import { readFileSync, writeFileSync } from "node:fs";
import { stageNotationCourtesyAccidentals, readCoreNoteWindow,
  packageScore, openProject } from "../../../sdk/typescript/dist/core-entry.js";

const base = readFileSync(new URL("./grace-accidentals.ostf", import.meta.url));
const courtesy = [["note","n0","plain"], ["grace","run2","parentheses"], ["note","n4","bracket"]];
const part = stageNotationCourtesyAccidentals(base, courtesy).copyBytes();
const play = b => readCoreNoteWindow(b, 0, 3840, 200000, 10000);
assert.deepEqual(play(part), play(base));
assert.deepEqual(Buffer.from(stageNotationCourtesyAccidentals(part, []).copyBytes()), base);
const limits = { maxArchiveBytes: 200000, maxExpandedBytes: 200000, maxMembers: 3 };
const archive = (await packageScore(part, limits, "courtesy", "Courtesy accidentals")).original.copyBytes();
assert.deepEqual((await openProject(archive, limits)).score.original.copyBytes(), part);
if (process.argv[2]) writeFileSync(process.argv[2], part, { flag: "wx" });
if (process.argv[3]) writeFileSync(process.argv[3], archive, { flag: "wx" });
console.log("Three courtesy signs, seven unchanged notes");
