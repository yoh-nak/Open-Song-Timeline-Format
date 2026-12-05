import { readFile } from "node:fs/promises";
import { generatePhrase, materializeOstfpPhraseCandidate, materializePhraseCandidate,
  openProject, readCoreNoteWindow } from "ostf-sdk-development";

const waltz = process.argv.includes("--waltz");
const sixEight = process.argv.includes("--six-eight");
const existing = process.argv.includes("--existing-project");
if (sixEight && (waltz || existing)) throw new Error("--six-eight selects the standalone Core example.");
const bar = waltz || sixEight ? 1440 : 1920;
const request = {
  id: "one-bar-band",
  melody: {id: "phrase-lead", trackId: "lead", clipId: "lead-clip", startTick: bar, rootPitch: 60},
  bass: {id: "phrase-bass", trackId: "bass", clipId: "bass-clip", startTick: bar, rootPitch: 36},
  rhythm: {
    id: "phrase-beat", trackId: "drums", clipId: "drum-clip", startTick: bar,
    kitId: "band-kit", kickSlotId: "bd", snareSlotId: "sd", hatSlotId: "hh",
  },
};
const maxBytes = 65536;

async function prepareScore() {
  if (existing) {
    const limits = {maxArchiveBytes: maxBytes, maxExpandedBytes: maxBytes, maxMembers: 8};
    const archive = await readFile(new URL(waltz ? "./phrase-routing-waltz.ostfp" : "./phrase-routing.ostfp", import.meta.url));
    const project = await openProject(archive, limits);
    const candidate = await generatePhrase(project.score.original.copyBytes(), request, maxBytes);
    const output = await materializeOstfpPhraseCandidate(archive, await project.original.identify(), limits, request, candidate);
    const reopened = await openProject(output.copyBytes(), limits);
    console.log("OSTFP", await output.identify());
    return reopened.score.original.copyBytes();
  }
  let source = await readFile(new URL("./phrase-clips.ostf", import.meta.url));
  if (waltz || sixEight) {
    const score = JSON.parse(source);
    Object.assign(score.timeline.meterChanges[0], {numerator: sixEight ? 6 : 3, denominator: sixEight ? 8 : 4});
    Object.assign(score.harmony.chords[0], {start: bar, duration: bar});
    score.tracks[0].clips[0].start = bar - 240;
    source = Buffer.from(JSON.stringify(score));
  }
  const candidate = await generatePhrase(source, request, maxBytes);
  return (await materializePhraseCandidate(source, request, candidate, maxBytes)).output.copyBytes();
}

const core = await prepareScore();
for (const part of [request.melody, request.bass, request.rhythm]) {
  const notes = readCoreNoteWindow(core, bar, 2 * bar, maxBytes, 100, part.trackId, part.clipId);
  console.log(part.trackId, notes[0].startTick, notes.length);
}
