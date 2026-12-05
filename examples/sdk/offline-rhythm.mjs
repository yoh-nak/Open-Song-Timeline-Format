import { readFile } from "node:fs/promises";
import { generateRhythm, materializeRhythmCandidate, readCoreNoteWindow } from "ostf-sdk-development";

const source = await readFile(new URL("./rhythm-clip.ostf", import.meta.url));
const request = {
  id: "backbeat", trackId: "drums", clipId: "beat-clip", startTick: 1920,
  kitId: "studio-kit", kickSlotId: "bd", snareSlotId: "sd", hatSlotId: "hh",
};
const maxBytes = 65536;
const candidate = await generateRhythm(source, request, maxBytes);
const output = await materializeRhythmCandidate(source, request, candidate, maxBytes);
const notes = readCoreNoteWindow(output.output.copyBytes(), 1920, 3840, maxBytes, 100, request.trackId, request.clipId);
console.table(notes.map(({startTick, endTick, soundSlotId}) => ({startTick, endTick, soundSlotId})));
