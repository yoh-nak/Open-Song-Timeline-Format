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
const quarters = (ticks: number) => ticks % 240 ? rational(ticks / 120, 4) : ticks % 480 ? rational(ticks / 240, 2) : rational(ticks / 480);

function spelling(pitch: number) {
  const name = "CCDDEFFGGAAB"[pitch % 12]!;
  const sharp = [1, 3, 6, 8, 10].includes(pitch % 12);
  return { step: name, alter: rational(sharp ? 1 : 0), octave: Math.floor(pitch / 12) - 1 };
}

function writeVoice(count: number, notes: readonly CoreNotePlacement[], allowChords: boolean,
  ids: Set<string>, voiceId: string, dotted: boolean, stem?: "up" | "down", cross?: ReadonlySet<string>) {
  if (!Number.isInteger(count) || count < 1 || count > 64 || !Array.isArray(notes) || notes.length > 512) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected 1–64 bars and at most 512 notes.");
  }
  const duration = count * bar;
  const grid = dotted ? 120 : 240;
  const bass = cross !== undefined && voiceId === "lower-voice";
  const prefix = voiceId === "voice" ? "" : voiceId + ":";
  const playback = Array.from(notes, n => {
    if (!n || typeof n.id !== "string" || !/^[A-Za-z0-9][A-Za-z0-9._:-]{0,95}$(?![\s\S])/u.test(n.id) ||
        ids.has(n.id) || !Number.isInteger(n.pitch) || n.pitch < 0 || n.pitch > 127 ||
        !Number.isInteger(n.startTick) || !Number.isInteger(n.endTickExclusive) ||
        n.startTick < 0 || n.endTickExclusive > duration || n.startTick >= n.endTickExclusive ||
        n.startTick % grid || n.endTickExclusive % grid) {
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
      // Spell an exact remainder within this bar. Do not dot rests or bridge a barline.
      const remaining = Math.min(end - cursor, bar - cursor % bar);
      const match = dotted && group.length ? dottedValues.find(([size, , , alignment]) =>
        size === remaining && cursor % alignment === 0) : undefined;
      const [length, type, dots = 0] = match ?? values.find(([size]) => cursor % size === 0 && size <= remaining)!;
      for (const note of group.length ? group : [undefined]) {
        const id = note ? "event:" + note.id + ":" + segment : prefix + "rest:" + cursor;
        const swap = note !== undefined && cross?.has(note.id) === true;
        const staffId = bass !== swap ? "bass" : "staff";
        events.push({ id, kind: note ? "note" : "rest", partId: "part", staffId, voiceId,
          measureId: "bar:" + Math.floor(cursor / bar), offsetQuarter: quarters(cursor % bar),
          durationQuarter: quarters(length), value: { type, dots },
          ...(group.length > 1 ? { chordGroup: prefix + "chord:" + cursor } : {}),
          ...(stem && note && length < bar ? { stem } : {}),
          ...(note ? { writtenPitch: spelling(note.pitch) } : length === bar ? { fullMeasureRest: true } : {}) });
        if (note && segment > 0) spans.push({ id: "tie:" + id, kind: "tie", tieRole: "both",
          start: { eventId: "event:" + note.id + ":" + (segment - 1), edge: "end" }, end: { eventId: id, edge: "start" } });
      }
      segment++;
      cursor += length;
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
  lowerVoice?: readonly CoreNotePlacement[], cross?: ReadonlySet<string>, dotted = false) {
  const piano = cross !== undefined;
  const dual = lowerVoice !== undefined;
  const ids = new Set(dual ? ["melody", "clip", "lower", "lower-clip"] : ["melody", "clip"]);
  const upper = writeVoice(count, notes, allowChords, ids, "voice", dotted, dual && !piano ? "up" : undefined, cross);
  const duration = count * bar;
  const voices = [{ id: "voice", partId: "part", defaultStaffId: "staff" }];
  const tracks = [{ id: "melody", name: "Melody", trackType: "melodic",
    clips: [{ id: "clip", start: 0, duration, notes: upper.playback }] }];
  const { events, spans } = upper;
  if (dual) {
    const lower = writeVoice(count, lowerVoice, allowChords, ids, "lower-voice", dotted, piano ? undefined : "down", cross);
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
  allowChords: boolean, lowerVoice?: readonly CoreNotePlacement[], cross?: ReadonlySet<string>, dotted?: boolean): ByteSequence {
  if (dotted !== undefined && typeof dotted !== "boolean") throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a boolean dotted option.");
  if (typeof allowChords !== "boolean") throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a boolean chord option.");
  if (source !== undefined) {
    const bytes = ByteSequence.capture(source, limit).copyBytes();
    const score = parseJson(bytes) as { tracks: { clips: { notes: { id: string; start: number; duration: number; pitch: number }[] }[] }[]; notation: { measures: unknown[]; staves: unknown[]; events: { id: string; kind: string; staffId: string; voiceId: string; value: { dots: number; type: string } }[] } };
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
      const priorDots = score.notation.events.some(e => e.value.dots > 0 || e.value.type === "16th");
      const expected = build(score.notation.measures.length, prior[0]!, allowChords, prior[1], previousCross, priorDots);
      dotted ??= priorDots;
      if (expected.length !== bytes.length || !expected.every((b, i) => b === bytes[i])) throw new Error();
    } catch {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Only exact melody outputs can be replaced.");
    }
  }
  return ByteSequence.capture(build(measureCount, notes, allowChords, lowerVoice, cross, dotted), limit);
}

/** Create a 4/4 melody or replace its full note list in an exact prior output. PPQ 480, eighth grid or dotted sixteenth grid. Optional chords and a separate lower voice on the same staff. */
export function stageNotationMelody(measureCount: number, notes: readonly CoreNotePlacement[],
  source?: Uint8Array, allowChords = false, lowerVoice?: readonly CoreNotePlacement[], dotted?: boolean): ByteSequence {
  return stage(measureCount, notes, source, allowChords, lowerVoice, undefined, dotted);
}

/** Write one piano part with treble and bass staves. Crossed note IDs change display staff only. Enable dotted spelling for a sixteenth grid. */
export function stagePianoScore(measureCount: number, right: readonly CoreNotePlacement[],
  left: readonly CoreNotePlacement[], crossStaffNoteIds: readonly string[], source?: Uint8Array, dotted?: boolean): ByteSequence {
  if (!Array.isArray(left) || !Array.isArray(crossStaffNoteIds) || crossStaffNoteIds.length > 1024 ||
      new Set(crossStaffNoteIds).size !== crossStaffNoteIds.length) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected both hands and a list of unique cross-staff note IDs.");
  }
  return stage(measureCount, right, source, true, left, new Set(crossStaffNoteIds), dotted);
}
