// SPDX-License-Identifier: MIT
import { readFile, writeFile } from "node:fs/promises";
import { parseArgs } from "node:util";
import {
  generateHarmony, generatePhrase, materializeHarmonyCandidate, materializePhraseCandidate,
  materializeOstfpHarmonyCandidate, materializeOstfpPhraseCandidate, openProject,
} from "ostf-sdk-development";

function findClipId(tracks, trackId, preferredId, start, end) {
  const clips = tracks.find(track => track.id === trackId)?.clips ?? [];
  const spanning = clips.filter(clip => clip.start <= start && clip.start + clip.duration >= end);
  if (spanning.some(clip => clip.id === preferredId)) return preferredId;
  const matches = spanning.filter(clip => clip.enabled !== false && clip.notes.length === 0);
  if (matches.length !== 1) {
    throw new Error(`Expected exactly one enabled empty Clip spanning Source Ticks ${start}–${end} on ${trackId}.`);
  }
  return matches[0].id;
}

const {positionals, values} = parseArgs({
  allowPositionals: true,
  options: {
    output: {type: "string"},
    seed: {type: "string"}, ending: {type: "string"}, key: {type: "string"}, mode: {type: "string"},
    "start-tick": {type: "string", default: "0"},
    "lead-track": {type: "string", default: "lead"}, "bass-track": {type: "string", default: "bass"},
    "drum-track": {type: "string", default: "drums"}, "kick-slot": {type: "string", default: "bd"},
    "snare-slot": {type: "string", default: "sd"}, "hat-slot": {type: "string", default: "hh"},
  },
});
if (positionals.length > 1) throw new Error("Pass at most one composition template.");
if (values.seed !== undefined && !/^\d+$/u.test(values.seed)) throw new Error("Seed must be an unsigned integer.");
if (!/^\d+$/u.test(values["start-tick"])) throw new Error("Start Tick must be an unsigned integer.");

const {"lead-track": leadTrack, "bass-track": bassTrack, "drum-track": drumTrack,
  "kick-slot": kickSlotId, "snare-slot": snareSlotId, "hat-slot": hatSlotId} = values;
if (new Set([leadTrack, bassTrack, drumTrack]).size !== 3) {
  throw new Error("Select three distinct Track IDs for lead, bass and drums.");
}
const limit = 65536;
const limits = {maxArchiveBytes: limit, maxExpandedBytes: limit, maxMembers: 32};
const input = positionals[0] ?? new URL("./composition-four-bars.ostf", import.meta.url);
const projectArchive = typeof input === "string" && input.toLowerCase().endsWith(".ostfp");
let source = await readFile(input);
let project = projectArchive ? await openProject(source, limits) : null;
let core = project ? project.score.original.copyBytes() : source;
const minor = values.mode === "minor" || values.mode === "harmonic-minor";
const harmony = {
  id: "composition", key: values.key ?? (minor ? "A" : "C"), startTick: Number(values["start-tick"]),
  ...(values.mode === undefined ? {} : {mode: values.mode}),
  ...(values.seed === undefined ? {} : {seed: Number(values.seed)}),
  ...(values.ending === undefined ? {} : {ending: values.ending}),
};
const progression = await generateHarmony(core, harmony, limit);
if (project) {
  const reviewed = await materializeOstfpHarmonyCandidate(
    source, await project.original.identify(), limits, harmony, progression,
  );
  source = reviewed.copyBytes();
  project = await openProject(source, limits);
  core = project.score.original.copyBytes();
} else {
  core = (await materializeHarmonyCandidate(core, harmony, progression, limit)).output.copyBytes();
}
const drumKitId = JSON.parse(Buffer.from(core).toString("utf8")).tracks.find(track => track.id === drumTrack)?.drumKitId;
if (!drumKitId) throw new Error("The selected drum Track must declare a drumKitId.");
const midiRoots = {C: 60, D: 62, E: 64, F: 65, G: 67, A: 69, B: 71};
for (const [index, chord] of progression.chords.entries()) {
  const number = index + 1;
  const startTick = chord.start;
  const endTick = startTick + chord.duration;
  const rootPitch = midiRoots[chord.root.step] + chord.root.alter;
  const lead = `lead-${number}`;
  const bass = `bass-${number}`;
  const drums = `drums-${number}`;
  const {tracks} = JSON.parse(Buffer.from(core).toString("utf8"));
  const phrase = {
    id: `phrase-${number}`,
    melody: {id: lead, trackId: leadTrack, clipId: findClipId(tracks, leadTrack, lead, startTick, endTick),
      startTick, rootPitch},
    bass: {id: bass, trackId: bassTrack, clipId: findClipId(tracks, bassTrack, bass, startTick, endTick),
      startTick, rootPitch: rootPitch - 24},
    rhythm: {id: drums, trackId: drumTrack, clipId: findClipId(tracks, drumTrack, drums, startTick, endTick), startTick,
      kitId: drumKitId, kickSlotId, snareSlotId, hatSlotId},
  };
  const candidate = await generatePhrase(core, phrase, limit);
  if (project) {
    const reviewed = await materializeOstfpPhraseCandidate(
      source, await project.original.identify(), limits, phrase, candidate,
    );
    source = reviewed.copyBytes();
    project = await openProject(source, limits);
    core = project.score.original.copyBytes();
  } else {
    core = (await materializePhraseCandidate(core, phrase, candidate, limit)).output.copyBytes();
  }
}
const composed = projectArchive ? source : core;
if (values.output === undefined) {
  process.stdout.write(composed);
} else {
  await writeFile(values.output, composed, {flag: "wx"});
}
