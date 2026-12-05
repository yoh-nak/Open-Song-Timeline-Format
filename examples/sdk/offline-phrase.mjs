import { readFile } from "node:fs/promises";
import { generatePhrase, materializePhraseCandidate, readCoreNoteWindow } from "ostf-sdk-development";

const source = await readFile(new URL("./phrase-clips.ostf", import.meta.url));
const request = {
  id: "one-bar-band",
  melody: {id: "phrase-lead", trackId: "lead", clipId: "lead-clip", startTick: 1920, rootPitch: 60},
  bass: {id: "phrase-bass", trackId: "bass", clipId: "bass-clip", startTick: 1920, rootPitch: 36},
  rhythm: {
    id: "phrase-beat", trackId: "drums", clipId: "drum-clip", startTick: 1920,
    kitId: "band-kit", kickSlotId: "bd", snareSlotId: "sd", hatSlotId: "hh",
  },
};
const maxBytes = 65536;
const candidate = await generatePhrase(source, request, maxBytes);
const output = await materializePhraseCandidate(source, request, candidate, maxBytes);
const core = output.output.copyBytes();
for (const part of [request.melody, request.bass, request.rhythm]) {
  const notes = readCoreNoteWindow(core, 1920, 3840, maxBytes, 100, part.trackId, part.clipId);
  console.log(part.trackId, notes[0].startTick, notes.length);
}
