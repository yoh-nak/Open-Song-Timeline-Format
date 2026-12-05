import { readFile } from "node:fs/promises";
import { generateMelody, materializeMelodyCandidate, readCoreNoteWindow } from "ostf-sdk-development";

const source = await readFile(new URL("./melody-clip.ostf", import.meta.url));
const request = {id: "motif", trackId: "lead", clipId: "lead-clip", startTick: 3840, rootPitch: 60};
const maxBytes = 65536;
const candidate = await generateMelody(source, request, maxBytes);
const output = await materializeMelodyCandidate(source, request, candidate, maxBytes);
const notes = readCoreNoteWindow(output.output.copyBytes(), 3840, 7680, maxBytes, 100, request.trackId, request.clipId);
console.table(notes.map(({startTick, endTick, pitch}) => ({startTick, endTick, pitch})));
