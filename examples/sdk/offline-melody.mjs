import { readFile } from "node:fs/promises";
import { generateMelody, materializeMelodyCandidate, materializeOstfpMelodyCandidate,
  openProject, readCoreNoteWindow } from "ostf-sdk-development";

const request = {id: "motif", trackId: "lead", clipId: "lead-clip", startTick: 3840, rootPitch: 60};
const maxBytes = 65536;
const limits = {maxArchiveBytes: maxBytes, maxExpandedBytes: maxBytes, maxMembers: 8};

async function prepareScore() {
  if (process.argv.includes("--existing-project")) {
    const archive = await readFile(new URL("./melody-routing.ostfp", import.meta.url));
    const project = await openProject(archive, limits);
    const candidate = await generateMelody(project.score.original.copyBytes(), request, maxBytes);
    const output = await materializeOstfpMelodyCandidate(archive, await project.original.identify(), limits, request, candidate);
    const reopened = await openProject(output.copyBytes(), limits);
    console.log("OSTFP", await output.identify());
    return reopened.score.original.copyBytes();
  }
  const source = await readFile(new URL("./melody-clip.ostf", import.meta.url));
  const candidate = await generateMelody(source, request, maxBytes);
  return (await materializeMelodyCandidate(source, request, candidate, maxBytes)).output.copyBytes();
}

const notes = readCoreNoteWindow(await prepareScore(), 3840, 7680, maxBytes, 100, request.trackId, request.clipId);
console.table(notes.map(({startTick, endTick, pitch}) => ({startTick, endTick, pitch})));
