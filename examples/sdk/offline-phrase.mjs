import { readFile, writeFile } from "node:fs/promises";
import { parseArgs } from "node:util";
import { openProject, readCoreNoteWindow } from "ostf-sdk-development/core";
import {
  generatePhrase, materializeOstfpPhraseCandidate, materializePhraseCandidate,
} from "ostf-sdk-development/generation";

const { values: options } = parseArgs({ options: {
  waltz: { type: "boolean" },
  "six-eight": { type: "boolean" },
  "mixed-meter": { type: "boolean" },
  "existing-project": { type: "boolean" },
  "output-project": { type: "string" },
} });
const waltz = options.waltz;
const mixedMeter = options["mixed-meter"];
const sixEight = options["six-eight"] || mixedMeter;
const existing = options["existing-project"];
const outputProject = options["output-project"];
if (sixEight && (waltz || existing || (mixedMeter && options["six-eight"]))) {
  throw new Error("Choose one of --six-eight or --mixed-meter for the standalone Core example.");
}
if (outputProject !== undefined && !existing) throw new Error("--output-project requires --existing-project.");
const ticksPerBar = waltz || sixEight ? 1440 : 1920;
const bar = mixedMeter ? 1920 : ticksPerBar;
const end = bar + ticksPerBar;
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
    if (outputProject !== undefined) await writeFile(outputProject, output.copyBytes(), {flag: "wx"});
    console.log("OSTFP", await output.identify());
    return reopened.score.original.copyBytes();
  }
  let source = await readFile(new URL("./phrase-clips.ostf", import.meta.url));
  if (waltz || sixEight) {
    const score = JSON.parse(source);
    const meter = {at: mixedMeter ? bar : 0, numerator: sixEight ? 6 : 3, denominator: sixEight ? 8 : 4};
    score.timeline.meterChanges = mixedMeter
      ? [score.timeline.meterChanges[0], meter, {at: end, numerator: 3, denominator: 4}]
      : [meter];
    Object.assign(score.harmony.chords[0], {start: bar, duration: ticksPerBar});
    score.tracks[0].clips[0].start = bar - 240;
    source = Buffer.from(JSON.stringify(score));
  }
  const candidate = await generatePhrase(source, request, maxBytes);
  return (await materializePhraseCandidate(source, request, candidate, maxBytes)).output.copyBytes();
}

const core = await prepareScore();
for (const part of [request.melody, request.bass, request.rhythm]) {
  const notes = readCoreNoteWindow(core, bar, end, maxBytes, 100, part.trackId, part.clipId);
  console.log(part.trackId, notes[0].startTick, notes.length);
}
