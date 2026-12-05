import { readFile } from "node:fs/promises";
import { generatePhrase, materializeOstfpPhraseCandidate, materializePhraseCandidate,
  openProject, readCoreNoteWindow } from "ostf-sdk-development";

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

async function prepareScore() {
  if (process.argv.includes("--existing-project")) {
    const limits = {maxArchiveBytes: maxBytes, maxExpandedBytes: maxBytes, maxMembers: 8};
    const archive = await readFile(new URL("./phrase-routing.ostfp", import.meta.url));
    const project = await openProject(archive, limits);
    const candidate = await generatePhrase(project.score.original.copyBytes(), request, maxBytes);
    const output = await materializeOstfpPhraseCandidate(archive, await project.original.identify(), limits, request, candidate);
    const reopened = await openProject(output.copyBytes(), limits);
    console.log("OSTFP", await output.identify());
    return reopened.score.original.copyBytes();
  }
  const source = await readFile(new URL("./phrase-clips.ostf", import.meta.url));
  const candidate = await generatePhrase(source, request, maxBytes);
  return (await materializePhraseCandidate(source, request, candidate, maxBytes)).output.copyBytes();
}

const core = await prepareScore();
for (const part of [request.melody, request.bass, request.rhythm]) {
  const notes = readCoreNoteWindow(core, 1920, 3840, maxBytes, 100, part.trackId, part.clipId);
  console.log(part.trackId, notes[0].startTick, notes.length);
}
