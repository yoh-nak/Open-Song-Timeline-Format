import { ByteSequence } from "./index.js";
import { SdkError } from "./errors.js";
import { parseJson } from "./json.js";
import { inspectNotation } from "./core-references.js";
import type { CoreNotePlacement } from "./note-staging.js";

const limit = 1024 * 1024;
const bar = 1920;
const values = [[1920, "whole"], [960, "half"], [480, "quarter"], [240, "eighth"]] as const;
const rational = (numerator: number, denominator = 1) => ({ numerator, denominator });
const quarters = (ticks: number) => ticks % 480 ? rational(ticks / 240, 2) : rational(ticks / 480);

function spelling(pitch: number) {
  const name = "CCDDEFFGGAAB"[pitch % 12]!;
  const sharp = [1, 3, 6, 8, 10].includes(pitch % 12);
  return { step: name, alter: rational(sharp ? 1 : 0), octave: Math.floor(pitch / 12) - 1 };
}

function writeVoice(count: number, notes: readonly CoreNotePlacement[], allowChords: boolean,
  ids: Set<string>, voiceId: string, stem?: "up" | "down") {
  if (!Number.isInteger(count) || count < 1 || count > 64 || !Array.isArray(notes) || notes.length > 512) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected 1–64 bars and at most 512 notes.");
  }
  const duration = count * bar;
  const prefix = voiceId === "voice" ? "" : voiceId + ":";
  const playback = Array.from(notes, n => {
    if (!n || typeof n.id !== "string" || !/^[A-Za-z0-9][A-Za-z0-9._:-]{0,95}$(?![\s\S])/u.test(n.id) ||
        ids.has(n.id) || !Number.isInteger(n.pitch) || n.pitch < 0 || n.pitch > 127 ||
        !Number.isInteger(n.startTick) || !Number.isInteger(n.endTickExclusive) ||
        n.startTick < 0 || n.endTickExclusive > duration || n.startTick >= n.endTickExclusive ||
        n.startTick % 240 || n.endTickExclusive % 240) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected unique IDs and pitched eighth-grid ranges inside the score.");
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
      const [length, type] = values.find(([size]) => cursor % size === 0 && cursor + size <= end)!;
      for (const note of group.length ? group : [undefined]) {
        const id = note ? "event:" + note.id + ":" + segment : prefix + "rest:" + cursor;
        events.push({ id, kind: note ? "note" : "rest", partId: "part", staffId: "staff", voiceId,
          measureId: "bar:" + Math.floor(cursor / bar), offsetQuarter: quarters(cursor % bar),
          durationQuarter: quarters(length), value: { type, dots: 0 },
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
  lowerVoice?: readonly CoreNotePlacement[]) {
  const dual = lowerVoice !== undefined;
  const ids = new Set(dual ? ["melody", "clip", "lower", "lower-clip"] : ["melody", "clip"]);
  const upper = writeVoice(count, notes, allowChords, ids, "voice", dual ? "up" : undefined);
  const duration = count * bar;
  const voices = [{ id: "voice", partId: "part", defaultStaffId: "staff" }];
  const tracks = [{ id: "melody", name: "Melody", trackType: "melodic",
    clips: [{ id: "clip", start: 0, duration, notes: upper.playback }] }];
  const { events, spans } = upper;
  if (dual) {
    const lower = writeVoice(count, lowerVoice, allowChords, ids, "lower-voice", "down");
    voices.push({ id: "lower-voice", partId: "part", defaultStaffId: "staff" });
    tracks.push({ id: "lower", name: "Lower", trackType: "melodic",
      clips: [{ id: "lower-clip", start: 0, duration, notes: lower.playback }] });
    events.push(...lower.events);
    spans.push(...lower.spans);
  }
  const notation = { profileVersion: "1.0.0", id: "notation",
    parts: [{ id: "part", name: "Melody", order: 0 }],
    staves: [{ id: "staff", partId: "part", number: 1, kind: "standard",
      initialAttributes: { clef: { sign: "G", line: 2 }, meter: { kind: "measured", groups: [{ beats: [4], beatType: 4 }] } } }],
    voices,
    measures: Array.from({ length: count }, (_, order) => ({ id: "bar:" + order, partId: "part", order,
      label: String(order + 1), durationQuarter: rational(4) })), events, spans };
  const score = { format: "OSTF", version: "6.0.0", ppq: 480, song: { title: "Melody" },
    timeline: { sections: [], tempoChanges: [{ at: 0, bpm: 120 }],
      meterChanges: [{ at: 0, numerator: 4, denominator: 4 }], duration, barOrigin: 0 },
    harmony: { chords: [], scales: [] },
    tracks,
    soundSlots: [], lyrics: { documents: [], phrases: [], units: [], alignments: [] }, resources: [], notation };
  inspectNotation(score);
  return new TextEncoder().encode(JSON.stringify(score));
}

/** Create a 4/4 melody or replace its full note list in an exact prior output. PPQ 480, eighth grid. Optional chords and a separate lower voice on the same staff. */
export function stageNotationMelody(measureCount: number, notes: readonly CoreNotePlacement[],
  source?: Uint8Array, allowChords = false, lowerVoice?: readonly CoreNotePlacement[]): ByteSequence {
  if (typeof allowChords !== "boolean") throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a boolean chord option.");
  if (source !== undefined) {
    const bytes = ByteSequence.capture(source, limit).copyBytes();
    const score = parseJson(bytes) as { tracks: { clips: { notes: { id: string; start: number; duration: number; pitch: number }[] }[] }[]; notation: { measures: unknown[] } };
    try {
      if (!Array.isArray(score.tracks) || score.tracks.length > (lowerVoice === undefined ? 1 : 2)) throw new Error();
      const prior = score.tracks.map(track => {
        const old = track.clips[0]!.notes;
        if (!Array.isArray(old) || old.length > 512) throw new Error();
        return old.map(n => ({ id: n.id, startTick: n.start, endTickExclusive: n.start + n.duration, pitch: n.pitch }));
      });
      const expected = build(score.notation.measures.length, prior[0]!, allowChords, prior[1]);
      if (expected.length !== bytes.length || !expected.every((b, i) => b === bytes[i])) throw new Error();
    } catch {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Only exact melody outputs can be replaced.");
    }
  }
  return ByteSequence.capture(build(measureCount, notes, allowChords, lowerVoice), limit);
}
