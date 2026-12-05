import { readFile } from "node:fs/promises";
import { generateRhythm, materializeRhythmCandidate, readCoreNoteWindow } from "ostf-sdk-development";

let source = await readFile(new URL("./rhythm-clip.ostf", import.meta.url));
const waltz = process.argv.includes("--waltz");
const compound = process.argv.includes("--six-eight");
if (waltz && compound) throw new Error("Choose one meter for the example.");
const bar = waltz || compound ? 1440 : 1920;
if (waltz || compound) {
  const score = JSON.parse(source);
  const meter = score.timeline.meterChanges[0];
  meter.numerator = compound ? 6 : 3;
  meter.denominator = compound ? 8 : 4;
  score.tracks[0].clips[0].start = bar - 240;
  source = Buffer.from(JSON.stringify(score));
}
const request = {
  id: "backbeat", trackId: "drums", clipId: "beat-clip", startTick: bar,
  kitId: "studio-kit", kickSlotId: "bd", snareSlotId: "sd", hatSlotId: "hh",
};
const maxBytes = 65536;
const candidate = await generateRhythm(source, request, maxBytes);
const output = await materializeRhythmCandidate(source, request, candidate, maxBytes);
const notes = readCoreNoteWindow(output.output.copyBytes(), bar, 2 * bar, maxBytes, 100, request.trackId, request.clipId);
console.table(notes.map(({startTick, endTick, soundSlotId}) => ({startTick, endTick, soundSlotId})));
