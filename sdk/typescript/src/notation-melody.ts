import { ByteSequence } from "./index.js";
import { SdkError } from "./errors.js";
import { parseJson } from "./json.js";
import { inspectNotation } from "./core-references.js";
import type { CoreNotePlacement } from "./note-staging.js";

const limit = 1024 * 1024;
const bar = 1920;
const values = [[1920, "whole"], [960, "half"], [480, "quarter"], [240, "eighth"], [120, "16th"]] as const;
// [duration, base value, dots, onset alignment] in Source Ticks.
const dottedValues = [[1680, "half", 2, 480], [1440, "half", 1, 480],
  [840, "quarter", 2, 480], [720, "quarter", 1, 480], [360, "eighth", 1, 240]] as const;
const rational = (numerator: number, denominator = 1) => ({ numerator, denominator });
function quarters(ticks: number) {
  let a = ticks, b = 480;
  while (b) [a, b] = [b, a % b];
  return rational(ticks / a, 480 / a);
}

type Tuplets = readonly (readonly [track: "melody" | "lower", startTick: number, actual: 3 | 5])[];

function tupletGrid(count: number, dual: boolean, tuplets: Tuplets) {
  const grids = { melody: new Map<number, number>(), lower: new Map<number, number>() };
  if (!Number.isInteger(count) || !Array.isArray(tuplets) || tuplets.length > 512) throw new SdkError("SDK.INVALID_ARGUMENT", "Expected tuplet beats.");
  for (const row of tuplets) {
    if (!Array.isArray(row) || row.length !== 3) throw new SdkError("SDK.INVALID_ARGUMENT", "Expected track, tick and division.");
    const track: unknown = row[0];
    const [, tick, actual] = row;
    if ((track !== "melody" && !(dual && track === "lower")) || !Number.isSafeInteger(tick) ||
        tick < 0 || tick >= count * bar || tick % 480 || (actual !== 3 && actual !== 5) || grids[track].has(tick)) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected one triplet or quintuplet per selected track beat.");
    }
    grids[track].set(tick, actual);
  }
  return grids;
}

function spelling(pitch: number) {
  const name = "CCDDEFFGGAAB"[pitch % 12]!;
  const sharp = [1, 3, 6, 8, 10].includes(pitch % 12);
  return { step: name, alter: rational(sharp ? 1 : 0), octave: Math.floor(pitch / 12) - 1 };
}

function writeVoice(count: number, notes: readonly CoreNotePlacement[], allowChords: boolean,
  ids: Set<string>, voiceId: string, dotted: boolean, beats: Map<number, number>, stem?: "up" | "down", cross?: ReadonlySet<string>) {
  if (!Number.isInteger(count) || count < 1 || count > 64 || !Array.isArray(notes) || notes.length > 512) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected 1–64 bars and at most 512 notes.");
  }
  const duration = count * bar;
  const grid = dotted ? 120 : 240;
  const aligned = (tick: number) => {
    const actual = beats.get(tick - tick % 480);
    return tick % (actual ? 480 / actual : grid) === 0;
  };
  const starts = [...beats.keys()].sort((a, b) => a - b);
  let index = 0;
  let members: string[] = [];
  const bass = cross !== undefined && voiceId === "lower-voice";
  const prefix = voiceId === "voice" ? "" : voiceId + ":";
  const playback = Array.from(notes, n => {
    if (!n || typeof n.id !== "string" || !/^[A-Za-z0-9][A-Za-z0-9._:-]{0,95}$(?![\s\S])/u.test(n.id) ||
        ids.has(n.id) || !Number.isInteger(n.pitch) || n.pitch < 0 || n.pitch > 127 ||
        !Number.isInteger(n.startTick) || !Number.isInteger(n.endTickExclusive) ||
        n.startTick < 0 || n.endTickExclusive > duration || n.startTick >= n.endTickExclusive ||
        !aligned(n.startTick) || !aligned(n.endTickExclusive)) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected unique IDs and pitched ranges on the selected grid inside the score.");
    }
    ids.add(n.id);
    return { id: n.id, start: n.startTick, duration: n.endTickExclusive - n.startTick, pitch: n.pitch };
  }).sort((a, b) => a.start - b.start || a.pitch - b.pitch);

  const events: object[] = [], spans: object[] = [];
  let cursor = 0;
  // Use the largest aligned value that fits. Never split the playback note.
  function fill(end: number, group: typeof playback = []) {
    let segment = 0;
    while (cursor < end) {
      const beat = cursor - cursor % 480;
      const actual = beats.get(beat);
      const remaining = Math.min(end - cursor, bar - cursor % bar, (starts[index] ?? duration) - cursor);
      const match = dotted && group.length ? dottedValues.find(([size, , , alignment]) =>
        size === remaining && cursor % alignment === 0) : undefined;
      const [length, type, dots = 0] = actual
        ? [480 / actual, actual === 3 ? "eighth" : "16th", 0] as const
        : match ?? values.find(([size]) => cursor % size === 0 && size <= remaining)!;
      const ratio = actual ? { actual, normal: actual - 1 } : undefined;
      for (const note of group.length ? group : [undefined]) {
        const id = note ? "event:" + note.id + ":" + segment : prefix + "rest:" + cursor;
        if (actual) members.push(id);
        const swap = note !== undefined && cross?.has(note.id) === true;
        const staffId = bass !== swap ? "bass" : "staff";
        events.push({ id, kind: note ? "note" : "rest", partId: "part", staffId, voiceId,
          measureId: "bar:" + Math.floor(cursor / bar), offsetQuarter: quarters(cursor % bar),
          durationQuarter: quarters(length), value: { type, dots, ...(ratio ? { timeModification: ratio } : {}) },
          ...(group.length > 1 ? { chordGroup: prefix + "chord:" + cursor } : {}),
          ...(stem && note && length < bar ? { stem } : {}),
          ...(note ? { writtenPitch: spelling(note.pitch) } : length === bar ? { fullMeasureRest: true } : {}) });
        if (note && segment > 0) spans.push({ id: "tie:" + id, kind: "tie", tieRole: "both",
          start: { eventId: "event:" + note.id + ":" + (segment - 1), edge: "end" }, end: { eventId: id, edge: "start" } });
      }
      segment++;
      cursor += length;
      if (ratio && cursor === beat + 480) {
        const track = voiceId === "voice" ? "melody" : "lower";
        spans.push({ id: "tuplet:" + track + ":" + beat, kind: "tuplet",
          start: { eventId: members[0], edge: "start" }, end: { eventId: members.at(-1), edge: "end" },
          eventIds: members, tuplet: { ...ratio, actualType: type, normalType: type, bracket: true, showNumber: "actual" } });
        members = [];
        index++;
      }
    }
  }
  for (let i = 0; i < playback.length;) {
    const first = playback[i]!;
    let next = i + 1;
    while (next < playback.length && playback[next]!.start === first.start) next++;
    const group = playback.slice(i, next);
    if (first.start < cursor || group.length > (allowChords ? 8 : 1) ||
        group.some((n, j) => n.duration !== first.duration || n.pitch === group[j - 1]?.pitch)) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected nonoverlapping groups of distinct pitches with equal releases.");
    }
    fill(first.start);
    fill(first.start + first.duration, group);
    i = next;
  }
  fill(duration);
  return { playback, events, spans };
}

function build(count: number, notes: readonly CoreNotePlacement[], allowChords: boolean,
  lowerVoice?: readonly CoreNotePlacement[], cross?: ReadonlySet<string>, dotted = false, tuplets: Tuplets = []) {
  const piano = cross !== undefined;
  const dual = lowerVoice !== undefined;
  const grids = tupletGrid(count, dual, tuplets);
  const ids = new Set(dual ? ["melody", "clip", "lower", "lower-clip"] : ["melody", "clip"]);
  const upper = writeVoice(count, notes, allowChords, ids, "voice", dotted, grids.melody, dual && !piano ? "up" : undefined, cross);
  const duration = count * bar;
  const voices = [{ id: "voice", partId: "part", defaultStaffId: "staff" }];
  const tracks = [{ id: "melody", name: "Melody", trackType: "melodic",
    clips: [{ id: "clip", start: 0, duration, notes: upper.playback }] }];
  const { events, spans } = upper;
  if (dual) {
    const lower = writeVoice(count, lowerVoice, allowChords, ids, "lower-voice", dotted, grids.lower, piano ? undefined : "down", cross);
    voices.push({ id: "lower-voice", partId: "part", defaultStaffId: piano ? "bass" : "staff" });
    tracks.push({ id: "lower", name: "Lower", trackType: "melodic",
      clips: [{ id: "lower-clip", start: 0, duration, notes: lower.playback }] });
    events.push(...lower.events);
    spans.push(...lower.spans);
  }
  if (cross) {
    const placed = new Set([...notes, ...lowerVoice!].map(n => n.id));
    for (const id of cross) if (!placed.has(id)) throw new SdkError("SDK.INVALID_ARGUMENT", "Unknown cross-staff note ID.");
  }
  const notation = { profileVersion: "1.0.0", id: "notation",
    parts: [{ id: "part", name: piano ? "Piano" : "Melody", order: 0 }],
    staves: [{ id: "staff", partId: "part", number: 1, kind: "standard",
      initialAttributes: { clef: { sign: "G", line: 2 }, meter: { kind: "measured", groups: [{ beats: [4], beatType: 4 }] } } }],
    voices,
    measures: Array.from({ length: count }, (_, order) => ({ id: "bar:" + order, partId: "part", order,
      label: String(order + 1), durationQuarter: rational(4) })), events, spans };
  if (piano) notation.staves.push({ id: "bass", partId: "part", number: 2, kind: "standard",
    initialAttributes: { clef: { sign: "F", line: 4 }, meter: { kind: "measured", groups: [{ beats: [4], beatType: 4 }] } } });
  const score = { format: "OSTF", version: "6.0.0", ppq: 480, song: { title: "Melody" },
    timeline: { sections: [], tempoChanges: [{ at: 0, bpm: 120 }],
      meterChanges: [{ at: 0, numerator: 4, denominator: 4 }], duration, barOrigin: 0 },
    harmony: { chords: [], scales: [] },
    tracks,
    soundSlots: [], lyrics: { documents: [], phrases: [], units: [], alignments: [] }, resources: [], notation };
  inspectNotation(score);
  return new TextEncoder().encode(JSON.stringify(score));
}

function stage(measureCount: number, notes: readonly CoreNotePlacement[], source: Uint8Array | undefined,
  allowChords: boolean, lowerVoice?: readonly CoreNotePlacement[], cross?: ReadonlySet<string>, dotted?: boolean, tuplets?: Tuplets): ByteSequence {
  if (dotted !== undefined && typeof dotted !== "boolean") throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a boolean dotted option.");
  if (typeof allowChords !== "boolean") throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a boolean chord option.");
  if (source !== undefined) {
    const bytes = ByteSequence.capture(source, limit).copyBytes();
    const score = parseJson(bytes) as { tracks: { clips: { notes: { id: string; start: number; duration: number; pitch: number }[] }[] }[]; notation: { measures: unknown[]; staves: unknown[]; spans: { id: string; kind: string; tuplet: { actual: 3 | 5 } }[]; events: { id: string; kind: string; staffId: string; voiceId: string; value: { dots: number; type: string; timeModification?: unknown } }[] } };
    try {
      if (!Array.isArray(score.tracks) || score.tracks.length > (lowerVoice === undefined ? 1 : 2)) throw new Error();
      const prior = score.tracks.map(track => {
        const old = track.clips[0]!.notes;
        if (!Array.isArray(old) || old.length > 512) throw new Error();
        return old.map(n => ({ id: n.id, startTick: n.start, endTickExclusive: n.start + n.duration, pitch: n.pitch }));
      });
      let previousCross: Set<string> | undefined;
      if (cross && score.notation.staves.length === 2) {
        if (prior.length !== 2) throw new Error();
        previousCross = new Set();
        for (const event of score.notation.events) {
          if (event.kind === "note" && event.id.endsWith(":0") &&
              event.staffId !== (event.voiceId === "voice" ? "staff" : "bass")) {
            previousCross.add(event.id.slice("event:".length, -2));
          }
        }
      }
      const priorDots = score.notation.events.some(e => e.value.dots > 0 || (e.value.type === "16th" && !e.value.timeModification));
      const previous: Tuplets = score.notation.spans.filter(s => s.kind === "tuplet").map(s => {
        const [, track, start] = s.id.split(":");
        if (track !== "melody" && track !== "lower") throw new Error();
        return [track, Number(start), s.tuplet.actual] as const;
      });
      const expected = build(score.notation.measures.length, prior[0]!, allowChords, prior[1], previousCross, priorDots, previous);
      tuplets ??= previous;
      dotted ??= priorDots;
      if (expected.length !== bytes.length || !expected.every((b, i) => b === bytes[i])) throw new Error();
    } catch {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Only exact melody outputs can be replaced.");
    }
  }
  return ByteSequence.capture(build(measureCount, notes, allowChords, lowerVoice, cross, dotted, tuplets), limit);
}

/** Create a 4/4 melody or replace its full note list in an exact prior output. PPQ 480, eighth grid or dotted sixteenth grid. Optional chords, a lower voice and beat-local triplets or quintuplets. */
export function stageNotationMelody(measureCount: number, notes: readonly CoreNotePlacement[],
  source?: Uint8Array, allowChords = false, lowerVoice?: readonly CoreNotePlacement[], dotted?: boolean,
  tuplets?: readonly (readonly [track: "melody" | "lower", startTick: number, actual: 3 | 5])[]): ByteSequence {
  return stage(measureCount, notes, source, allowChords, lowerVoice, undefined, dotted, tuplets);
}

/** Write one piano part with treble and bass staves. Crossed note IDs change display staff only. Supports dotted values and beat-local triplets or quintuplets. */
export function stagePianoScore(measureCount: number, right: readonly CoreNotePlacement[],
  left: readonly CoreNotePlacement[], crossStaffNoteIds: readonly string[], source?: Uint8Array, dotted?: boolean,
  tuplets?: readonly (readonly [track: "melody" | "lower", startTick: number, actual: 3 | 5])[]): ByteSequence {
  if (!Array.isArray(left) || !Array.isArray(crossStaffNoteIds) || crossStaffNoteIds.length > 1024 ||
      new Set(crossStaffNoteIds).size !== crossStaffNoteIds.length) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected both hands and a list of unique cross-staff note IDs.");
  }
  return stage(measureCount, right, source, true, left, new Set(crossStaffNoteIds), dotted, tuplets);
}
