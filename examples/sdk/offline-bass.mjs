import { readFile } from "node:fs/promises";
import { generateBass, materializeBassCandidate, readCoreNoteWindow } from "ostf-sdk-development";

let source = await readFile(new URL("./bass-clip.ostf", import.meta.url));
const waltz = process.argv.includes("--waltz");
const sixEight = process.argv.includes("--six-eight");
if (waltz && sixEight) throw new Error("Choose one of --waltz or --six-eight.");
const bar = waltz || sixEight ? 1440 : 1920;
if (waltz || sixEight) {
  const score = JSON.parse(source);
  Object.assign(score.timeline.meterChanges[0], {numerator: sixEight ? 6 : 3, denominator: sixEight ? 8 : 4});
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
