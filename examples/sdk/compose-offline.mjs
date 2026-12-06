// SPDX-License-Identifier: MIT
import { readFile } from "node:fs/promises";
import { parseArgs } from "node:util";
import {
  generateHarmony, generatePhrase, materializeHarmonyCandidate, materializePhraseCandidate,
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
    seed: {type: "string"}, ending: {type: "string"}, key: {type: "string"}, mode: {type: "string"},
    "start-tick": {type: "string", default: "0"},
  },
});
if (positionals.length > 1) throw new Error("Pass at most one composition template.");
if (values.seed !== undefined && !/^\d+$/u.test(values.seed)) throw new Error("Seed must be an unsigned integer.");
if (!/^\d+$/u.test(values["start-tick"])) throw new Error("Start Tick must be an unsigned integer.");

const limit = 65536;
const source = await readFile(positionals[0] ?? new URL("./composition-four-bars.ostf", import.meta.url));
const minor = values.mode === "minor" || values.mode === "harmonic-minor";
const harmony = {
  id: "composition", key: values.key ?? (minor ? "A" : "C"), startTick: Number(values["start-tick"]),
  ...(values.mode === undefined ? {} : {mode: values.mode}),
  ...(values.seed === undefined ? {} : {seed: Number(values.seed)}),
  ...(values.ending === undefined ? {} : {ending: values.ending}),
};
const progression = await generateHarmony(source, harmony, limit);
let core = (await materializeHarmonyCandidate(source, harmony, progression, limit)).output.copyBytes();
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
    melody: {id: lead, trackId: "lead", clipId: findClipId(tracks, "lead", lead, startTick, endTick), startTick, rootPitch},
    bass: {id: bass, trackId: "bass", clipId: findClipId(tracks, "bass", bass, startTick, endTick),
      startTick, rootPitch: rootPitch - 24},
    rhythm: {id: drums, trackId: "drums", clipId: findClipId(tracks, "drums", drums, startTick, endTick), startTick,
      kitId: "band-kit", kickSlotId: "bd", snareSlotId: "sd", hatSlotId: "hh"},
  };
  const candidate = await generatePhrase(core, phrase, limit);
  core = (await materializePhraseCandidate(core, phrase, candidate, limit)).output.copyBytes();
}
process.stdout.write(core);
