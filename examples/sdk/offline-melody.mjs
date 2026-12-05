import { readFile } from "node:fs/promises";
import { generateMelody, materializeMelodyCandidate, materializeOstfpMelodyCandidate,
  openProject, readCoreNoteWindow } from "ostf-sdk-development";

const waltz = process.argv.includes("--waltz");
const sixEight = process.argv.includes("--six-eight");
const existing = process.argv.includes("--existing-project");
if ((waltz && sixEight) || (existing && (waltz || sixEight))) {
  throw new Error("Choose one of --waltz, --six-eight or --existing-project.");
}
const bar = waltz || sixEight ? 2880 : 3840;
const request = {id: "motif", trackId: "lead", clipId: "lead-clip", startTick: bar, rootPitch: 60};
const maxBytes = 65536;
const limits = {maxArchiveBytes: maxBytes, maxExpandedBytes: maxBytes, maxMembers: 8};

async function prepareScore() {
  if (existing) {
    const archive = await readFile(new URL("./melody-routing.ostfp", import.meta.url));
    const project = await openProject(archive, limits);
    const candidate = await generateMelody(project.score.original.copyBytes(), request, maxBytes);
    const output = await materializeOstfpMelodyCandidate(archive, await project.original.identify(), limits, request, candidate);
    const reopened = await openProject(output.copyBytes(), limits);
    console.log("OSTFP", await output.identify());
    return reopened.score.original.copyBytes();
  }
  let source = await readFile(new URL("./melody-clip.ostf", import.meta.url));
  if (waltz || sixEight) {
    const score = JSON.parse(source);
    Object.assign(score.timeline.meterChanges[0], {numerator: sixEight ? 6 : 3, denominator: sixEight ? 8 : 4});
    Object.assign(score.harmony.chords[0], {start: bar, duration: bar});
    score.tracks[0].clips[0].start = bar - 480;
    source = Buffer.from(JSON.stringify(score));
  }
  const candidate = await generateMelody(source, request, maxBytes);
  return (await materializeMelodyCandidate(source, request, candidate, maxBytes)).output.copyBytes();
}

const notes = readCoreNoteWindow(await prepareScore(), bar, 2 * bar, maxBytes, 100, request.trackId, request.clipId);
console.table(notes.map(({startTick, endTick, pitch}) => ({startTick, endTick, pitch})));
