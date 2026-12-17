// Compile sdk/typescript first. Optional output paths must be new.
import assert from "node:assert/strict";
import { readFileSync, writeFileSync } from "node:fs";
import { stageNotationGraceNotes, readCoreNoteWindow,
  packageScore, openProject } from "../../../sdk/typescript/dist/core-entry.js";

const base = readFileSync(new URL("./phrasing.ostf", import.meta.url));
const graces = [["lead","n0","before",62,"eighth",false], ["run1","n3","before",64,"16th",true],
  ["run2","n3","before",66,"16th",true], ["tail","n6","after",59,"32nd",false]];
const part = stageNotationGraceNotes(base, graces).copyBytes();
const legacy = readFileSync(new URL("./grace.ostf", import.meta.url));
assert.deepEqual(stageNotationGraceNotes(legacy, graces).copyBytes(), part);
assert.equal(JSON.parse(Buffer.from(part)).notation.events.at(-2).accidental.code, "sharp");
const play = b => readCoreNoteWindow(b, 0, 3840, 200000, 10000);
assert.deepEqual(play(part), play(base));
assert.deepEqual(Buffer.from(stageNotationGraceNotes(part, []).copyBytes()), base);
const limits = { maxArchiveBytes: 200000, maxExpandedBytes: 200000, maxMembers: 3 };
const archive = (await packageScore(part, limits, "grace", "Grace notes")).original.copyBytes();
assert.deepEqual((await openProject(archive, limits)).score.original.copyBytes(), part);
if (process.argv[2]) writeFileSync(process.argv[2], part, { flag: "wx" });
if (process.argv[3]) writeFileSync(process.argv[3], archive, { flag: "wx" });
console.log("Four grace notes, seven unchanged notes");
