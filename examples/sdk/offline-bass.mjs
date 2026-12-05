import { readFile } from "node:fs/promises";
import { generateBass, materializeBassCandidate, readCoreNoteWindow } from "ostf-sdk-development";

let source = await readFile(new URL("./bass-clip.ostf", import.meta.url));
const waltz = process.argv.includes("--waltz");
const bar = waltz ? 1440 : 1920;
if (waltz) {
  const score = JSON.parse(source);
  score.timeline.meterChanges[0].numerator = 3;
  Object.assign(score.harmony.chords[0], {start: bar, duration: bar});
  score.tracks[1].clips[0].start = bar - 240;
  source = Buffer.from(JSON.stringify(score));
}
const request = {id: "pulse", trackId: "bass", clipId: "bass-clip", startTick: bar, rootPitch: 36};
const maxBytes = 65536;
const candidate = await generateBass(source, request, maxBytes);
const output = await materializeBassCandidate(source, request, candidate, maxBytes);
const notes = readCoreNoteWindow(output.output.copyBytes(), bar, 2 * bar, maxBytes, 100, request.trackId, request.clipId);
console.table(notes.map(({startTick, endTick, pitch}) => ({startTick, endTick, pitch})));
