// SPDX-License-Identifier: MIT
import { readFile, writeFile } from "node:fs/promises";
import { parseArgs } from "node:util";
import {
  generateHarmony, generatePhrase, materializeHarmonyCandidate, materializePhraseCandidate,
  materializeOstfpHarmonyCandidate, materializeOstfpPhraseCandidate, openProject,
} from "ostf-sdk-development";

async function readClipMap(path) {
  const clipMap = JSON.parse(await readFile(path, "utf8"));
  if (clipMap === null || typeof clipMap !== "object" || Array.isArray(clipMap)
    || Object.keys(clipMap).some(part => !["lead", "bass", "drums"].includes(part))) {
    throw new Error("Clip map must be a JSON object with lead, bass or drums entries.");
  }
  for (const [part, ids] of Object.entries(clipMap)) {
    if (!Array.isArray(ids) || ids.length !== 4 || ids.some(id => id !== null && (typeof id !== "string" || !id))) {
      throw new Error(`Clip map for ${part} must contain four nonempty Clip IDs or nulls.`);
    }
    const barsById = new Map();
    for (const [index, clipId] of ids.entries()) {
      if (clipId === null) continue;
      const bar = index + 1;
      if (barsById.has(clipId)) {
        throw new Error(`Clip map for ${part} repeats Clip ${clipId} in bars ${barsById.get(clipId)} and ${bar}.`);
      }
      barsById.set(clipId, bar);
    }
  }
  return clipMap;
}

function eligibleClipIds(tracks, trackId, start, end) {
  const clips = tracks.find(track => track.id === trackId)?.clips ?? [];
  return clips.filter(clip => clip.enabled !== false && clip.notes.length === 0
    && clip.start <= start && clip.start + clip.duration >= end).map(clip => clip.id);
}

function findClipId(tracks, trackId, preferredId, start, end, ids, index) {
  const matches = eligibleClipIds(tracks, trackId, start, end);
  const requestedId = ids[index];
  if (requestedId !== undefined && requestedId !== null) {
    if (!matches.includes(requestedId)) {
      throw new Error(`Clip ${requestedId} on ${trackId} must be enabled, empty and span Source Ticks ${start}–${end}.`);
    }
    return requestedId;
  }
  const reserved = ids.slice(index + 1);
  const available = matches.filter(clipId => !reserved.includes(clipId));
  if (matches.length && !available.length) {
    throw new Error(`All eligible Clips on ${trackId} for bar ${index + 1} are reserved for later bars.`);
  }
  if (available.includes(preferredId)) return preferredId;
  if (available.length !== 1) {
    throw new Error(`Expected exactly one enabled empty Clip spanning Source Ticks ${start}–${end} on ${trackId}.`);
  }
  return available[0];
}

function describeClips(tracks, chords, trackIds) {
  return {bars: chords.map((chord, index) => {
    const bar = index + 1;
    const startTick = chord.start;
    const endTick = startTick + chord.duration;
    const parts = Object.fromEntries(Object.entries(trackIds).map(([part, trackId]) => {
      const candidates = eligibleClipIds(tracks, trackId, startTick, endTick);
      const preferred = `${part}-${bar}`;
      return [part, {trackId, eligibleClipIds: candidates,
        preferredClipId: candidates.includes(preferred) ? preferred : null}];
    }));
    return {bar, startTick, endTick, parts};
  })};
}

const {positionals, values} = parseArgs({
  allowPositionals: true,
  options: {
    output: {type: "string"},
    "clip-map": {type: "string"},
    "list-clips": {type: "boolean"},
    seed: {type: "string"}, ending: {type: "string"}, key: {type: "string"}, mode: {type: "string"},
    "start-tick": {type: "string", default: "0"},
    "lead-track": {type: "string", default: "lead"}, "bass-track": {type: "string", default: "bass"},
    "drum-track": {type: "string", default: "drums"}, "kick-slot": {type: "string", default: "bd"},
    "snare-slot": {type: "string", default: "sd"}, "hat-slot": {type: "string", default: "hh"},
  },
});
if (positionals.length > 1) throw new Error("Pass at most one composition template.");
if (values["list-clips"] && (values.output !== undefined || values["clip-map"] !== undefined)) {
  throw new Error("--list-clips cannot be combined with --output or --clip-map.");
}
if (values.seed !== undefined && !/^\d+$/u.test(values.seed)) throw new Error("Seed must be an unsigned integer.");
if (!/^\d+$/u.test(values["start-tick"])) throw new Error("Start Tick must be an unsigned integer.");

const {"lead-track": leadTrack, "bass-track": bassTrack, "drum-track": drumTrack,
  "kick-slot": kickSlotId, "snare-slot": snareSlotId, "hat-slot": hatSlotId} = values;
if (new Set([leadTrack, bassTrack, drumTrack]).size !== 3) {
  throw new Error("Select three distinct Track IDs for lead, bass and drums.");
}
const limit = 65536;
const limits = {maxArchiveBytes: limit, maxExpandedBytes: limit, maxMembers: 32};
const clipMap = values["clip-map"] === undefined ? {} : await readClipMap(values["clip-map"]);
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
if (values["list-clips"]) {
  const {tracks} = JSON.parse(Buffer.from(core).toString("utf8"));
  const list = describeClips(tracks, progression.chords, {lead: leadTrack, bass: bassTrack, drums: drumTrack});
  process.stdout.write(`${JSON.stringify(list, null, 2)}\n`);
} else {
  await compose();
}

async function compose() {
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
    const leadClip = findClipId(tracks, leadTrack, lead, startTick, endTick, clipMap.lead ?? [], index);
    const bassClip = findClipId(tracks, bassTrack, bass, startTick, endTick, clipMap.bass ?? [], index);
    const drumClip = findClipId(tracks, drumTrack, drums, startTick, endTick, clipMap.drums ?? [], index);
    const phrase = {
      id: `phrase-${number}`,
      melody: {id: lead, trackId: leadTrack, clipId: leadClip,
        startTick, rootPitch},
      bass: {id: bass, trackId: bassTrack, clipId: bassClip,
        startTick, rootPitch: rootPitch - 24},
      rhythm: {id: drums, trackId: drumTrack, clipId: drumClip, startTick,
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
}
