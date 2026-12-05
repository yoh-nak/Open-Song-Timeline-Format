import { readFile } from "node:fs/promises";
import { generateBass, materializeBassCandidate, readCoreNoteWindow } from "ostf-sdk-development";

const source = await readFile(new URL("./bass-clip.ostf", import.meta.url));
const request = {id: "pulse", trackId: "bass", clipId: "bass-clip", startTick: 1920, rootPitch: 36};
const maxBytes = 65536;
const candidate = await generateBass(source, request, maxBytes);
const output = await materializeBassCandidate(source, request, candidate, maxBytes);
const notes = readCoreNoteWindow(output.output.copyBytes(), 1920, 3840, maxBytes, 100, request.trackId, request.clipId);
console.table(notes.map(({startTick, endTick, pitch}) => ({startTick, endTick, pitch})));
