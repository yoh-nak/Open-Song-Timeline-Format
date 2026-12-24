import { ByteSequence } from "./index.js";
import { SdkError } from "./errors.js";
import { parseJson } from "./json.js";
import { inspectNotation } from "./core-references.js";
import type { CoreNotePlacement } from "./note-staging.js";

const limit = 1024 * 1024;
type Meters = readonly (readonly [measure: number, numerator: number, denominator: number, groups?: readonly number[]])[];
type Measure = { start: number; end: number; order: number; ends: number[]; simple: boolean; tupletStarts: number[] };

type Ending = { ticks: number; barline: string };

function meterMap(count: number, meters: Meters, pickup: number, ending: Ending) {
  if (!Number.isSafeInteger(ending.ticks) || ending.ticks < 0 || ending.ticks % 240 ||
      !["regular", "light-light", "light-heavy"].includes(ending.barline)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected an eighth-grid ending and a supported right barline.");
  }
  function invalid(): never {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected 1–64 measures, ordered meters from bar zero, valid beat groups and a shorter eighth-grid pickup.");
  }
  if (!Number.isInteger(count) || count < 1 || count > 64 || !Array.isArray(meters) ||
      !meters.length || meters.length > count || !Number.isInteger(pickup) || pickup < 0 || pickup % 240) invalid();
  const bars: Measure[] = [];
  const changes: { order: number; numerator: number; denominator: number; widths: number[] }[] = [];
  let start = 0;
  for (const row of meters) {
    if (!Array.isArray(row) || (row.length !== 3 && row.length !== 4) ||
        !Number.isInteger(row[0]) || !Number.isInteger(row[1]) || !Number.isInteger(row[2])) invalid();
    const [order, numerator, denominator, groups] = row;
    if (order < 0 || order >= count || (changes.length ? order <= changes.at(-1)!.order : order !== 0) ||
        !(denominator === 4 && [3, 4].includes(numerator) || denominator === 8 && [5, 6, 7, 9, 12].includes(numerator))) invalid();
    if (row.length === 4 && (denominator !== 8 || !Array.isArray(groups) || groups.length > 6 ||
        Array.from(groups).some(x => x !== 2 && x !== 3) || groups.reduce((a, b) => a + b, 0) !== numerator)) invalid();
    const widths = groups ?? (denominator === 4 ? Array(numerator).fill(2) :
      numerator === 5 ? [3, 2] : numerator === 7 ? [2, 2, 3] : Array(numerator / 3).fill(3));
    changes.push({ order, numerator, denominator, widths });
  }
  const timeline = [];
  for (const [i, { order, numerator, denominator, widths }] of changes.entries()) {
    timeline.push({ at: start, numerator, denominator });
    for (let j = order; j < (changes[i + 1]?.order ?? count); j++) {
      const full = numerator * 1920 / denominator;
      if (!j && pickup >= full) invalid();
      const closing = j === count - 1 ? ending.ticks : 0;
      if (closing && (closing >= full || (!j && pickup))) {
        throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a final measure shorter than its meter and separate from the pickup.");
      }
      const length = !j && pickup ? pickup : closing || full;
      // Align the short first measure with the final beats of a full bar.
      let offset = closing ? 0 : length - full;
      const tupletStarts: number[] = [];
      const ends = widths.map(w => {
        // Only a complete two-eighth group can host a 480-tick tuplet.
        if (w === 2 && (length === full || (denominator === 4 && closing && offset + 480 <= length))) {
          tupletStarts.push(start + offset);
        }
        return offset += w * 240;
      }).filter(x => x > 0 && x < length);
      ends.push(length);
      bars.push({ start, end: start + length, order: j, ends, tupletStarts, simple: denominator === 4 && (length === full || closing > 0) });
      start += length;
    }
  }
  return { bars, timeline };
}

function printedMeter(numerator: number, denominator: number, groups?: readonly number[]) {
  return { kind: "measured", groups: [{ beats: groups ?? [numerator], beatType: denominator }] };
}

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

function tupletGrid(bars: Measure[], dual: boolean, tuplets: Tuplets) {
  const grids = { melody: new Map<number, number>(), lower: new Map<number, number>() };
  if (!Array.isArray(tuplets) || tuplets.length > 512) throw new SdkError("SDK.INVALID_ARGUMENT", "Expected tuplet beats.");
  for (const row of tuplets) {
    if (!Array.isArray(row) || row.length !== 3) throw new SdkError("SDK.INVALID_ARGUMENT", "Expected track, tick and division.");
    const track: unknown = row[0];
    const [, tick, actual] = row;
    if ((track !== "melody" && !(dual && track === "lower")) || !Number.isSafeInteger(tick) ||
        !bars.some(b => b.tupletStarts.includes(tick)) || (actual !== 3 && actual !== 5) || grids[track].has(tick)) {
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

type SplitRows = readonly (readonly [noteId: string, offsetTicks: number])[];

function invalidSplit(): never {
  throw new SdkError("SDK.INVALID_ARGUMENT", "Expected distinct grid positions inside existing notes.");
}

function splitMap(rows: SplitRows) {
  if (!Array.isArray(rows) || rows.length > 1024) invalidSplit();
  const result = new Map<string, Set<number>>();
  for (const row of rows) {
    if (!Array.isArray(row) || row.length !== 2 || typeof row[0] !== "string" ||
        !Number.isSafeInteger(row[1]) || row[1] <= 0) invalidSplit();
    const offsets = result.get(row[0]) ?? new Set<number>();
    if (offsets.has(row[1])) invalidSplit();
    offsets.add(row[1]);
    result.set(row[0], offsets);
  }
  return result;
}

type RestRows = readonly (readonly [track: "melody" | "lower", measure: number, offsetTicks: number, durationTicks: number])[];
type RestPlan = { start: number; length: number }[];

function invalidRest(): never {
  throw new SdkError("SDK.INVALID_ARGUMENT", "Expected separate rests in silent ranges on the selected meter grid.");
}

function restPlans(rows: RestRows, bars: Measure[], dual: boolean) {
  if (!Array.isArray(rows) || rows.length > 1024) invalidRest();
  const result: { melody: RestPlan; lower: RestPlan } = { melody: [], lower: [] };
  for (const row of rows) {
    if (!Array.isArray(row) || row.length !== 4) invalidRest();
    const [track, index, offset, length] = row;
    const bar = bars[index];
    if ((track !== "melody" && !(dual && track === "lower")) || !Number.isInteger(index) || !bar ||
        !Number.isInteger(offset) || offset < 0 || offset % 120 || !Number.isInteger(length) || length <= 0 ||
        bar.start + offset + length > bar.end) invalidRest();
    const plan = track === "melody" ? result.melody : result.lower;
    plan.push({ start: bar.start + offset, length });
  }
  for (const plan of [result.melody, result.lower]) plan.sort((a, b) => b.start - a.start);
  return result;
}

function writeVoice(bars: Measure[], notes: readonly CoreNotePlacement[], allowChords: boolean,
  ids: Set<string>, voiceId: string, dotted: boolean, beats: Map<number, number>, splits: Map<string, Set<number>>, rests: RestPlan, stem?: "up" | "down", cross?: ReadonlySet<string>) {
  if (!Array.isArray(notes) || notes.length > 512) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected 1–64 bars and at most 512 notes.");
  }
  const duration = bars.at(-1)!.end;
  const grid = dotted ? 120 : 240;
  const aligned = (tick: number, step = grid) => {
    if (tick === duration) return true;
    const bar = bars.find(b => tick < b.end)!;
    const offset = tick - bar.start;
    const beat = bar.start + (bar.ends[bar.ends.findIndex(end => offset < end) - 1] ?? 0);
    const actual = beats.get(beat);
    return actual ? (tick - beat) % (480 / actual) === 0 : offset % step === 0;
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
    // A chord shares a rhythm. Retain which member requested each boundary.
    const cuts = new Map<number, Set<string>>();
    for (const note of group) {
      for (const offset of splits.get(note.id) ?? []) {
        const tick = note.start + offset;
        if (tick >= note.start + note.duration || !aligned(tick, 120)) invalidSplit();
        const owners = cuts.get(tick) ?? new Set<string>();
        owners.add(note.id);
        cuts.set(tick, owners);
      }
      splits.delete(note.id);
    }
    const pending = [...cuts.keys()].sort((a, b) => b - a);
    let segment = 0;
    while (cursor < end) {
      if (pending.at(-1) === cursor) pending.pop();
      const measure = bars.find(b => cursor < b.end)!;
      // Keep the original segment numbers only for pitches that continue.
      if (segment && group.length && cursor === measure.start)
        group = group.filter(n => n.start + n.duration > cursor);
      const offset = cursor - measure.start;
      const indexInBar = measure.ends.findIndex(end => offset < end);
      const beat = measure.start + (measure.ends[indexInBar - 1] ?? 0);
      const actual = beats.get(beat);
      // A requested rest must fit completely in a silent gap outside tuplet beats.
      if (rests.length && rests.at(-1)!.start < cursor) invalidRest();
      const rest = rests.at(-1)?.start === cursor ? rests.pop() : undefined;
      if (rest && (group.length || actual)) invalidRest();
      const nextRest = group.length ? end : rests.at(-1)?.start ?? end;
      const remaining = Math.min(nextRest - cursor, (pending.at(-1) ?? end) - cursor, measure.end - cursor, (starts[index] ?? duration) - cursor);
      const local = measure.simple ? offset : cursor - beat;
      const available = measure.simple ? remaining : Math.min(remaining, measure.ends[indexInBar]! - offset);
      const match = dotted && group.length ? dottedValues.find(([size, , , alignment]) =>
        size === available && local % alignment === 0) : undefined;
      const manual = rest && (values.find(([size]) => size === rest.length) ??
        dottedValues.find(([size]) => size === rest.length));
      if (rest && (!manual || rest.length > available)) invalidRest();
      const fullRest = !rest && !group.length && !offset && remaining === measure.end - measure.start && !actual;
      const [length, type, dots = 0] = manual ?? (fullRest ? [remaining, "whole", 0] as const : actual
        ? [480 / actual, actual === 3 ? "eighth" : "16th", 0] as const
        : match ?? values.find(([size]) => local % size === 0 && size <= available)!);
      const ratio = actual ? { actual, normal: actual - 1 } : undefined;
      for (const note of group.length ? group : [undefined]) {
        const restId = rest ? (dotted ? "rest-groupd:" : "rest-group:") : "rest:";
        const id = note ? "event:" + note.id + ":" + segment : prefix + restId + cursor;
        if (actual) members.push(id);
        const swap = note !== undefined && cross?.has(note.id) === true;
        const staffId = bass !== swap ? "bass" : "staff";
        events.push({ id, kind: note ? "note" : "rest", partId: "part", staffId, voiceId,
          measureId: "bar:" + measure.order, offsetQuarter: quarters(offset),
          durationQuarter: quarters(length), value: { type, dots, ...(ratio ? { timeModification: ratio } : {}) },
          ...(group.length > 1 ? { chordGroup: prefix + "chord:" + cursor } : {}),
          ...(stem && note && type !== "whole" ? { stem } : {}),
          ...(note ? { writtenPitch: spelling(note.pitch) } : fullRest ? { fullMeasureRest: true } : {}) });
        const tie = note && cuts.get(cursor)?.has(note.id) ? (dotted ? "splitd:" : "split:") + (cursor - note.start) + ":" : "tie:";
        if (note && segment > 0) spans.push({ id: tie + id, kind: "tie", tieRole: "both",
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
  const barEnds = new Set(bars.map(bar => bar.end));
  for (let i = 0; i < playback.length;) {
    const first = playback[i]!;
    let next = i + 1;
    while (next < playback.length && playback[next]!.start === first.start) next++;
    const group = playback.slice(i, next);
    const duration = Math.max(...group.map(n => n.duration));
    if (first.start < cursor || group.length > (allowChords ? 8 : 1) ||
        group.some((n, j) => n.pitch === group[j - 1]?.pitch ||
          (n.duration !== duration && !barEnds.has(n.start + n.duration)))) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected nonoverlapping groups of distinct pitches. Early chord releases must fall on barlines.");
    }
    fill(first.start);
    fill(first.start + duration, group);
    i = next;
  }
  fill(duration);
  if (rests.length) invalidRest();
  return { playback, events, spans };
}


type BeamEvent = WrittenEvent & { offsetQuarter: ReturnType<typeof rational>; chordGroup?: string };
type BeamPlan = { breaks: readonly string[] } | { groups: Map<string, string>; capture: Set<string> | undefined }
  | { positions: ReadonlySet<string> };

// Rebuild from primary membership on review. Exact byte comparison also checks hooks and ordering.
function addBeams(events: BeamEvent[], spans: object[], plan: BeamPlan, bars: Measure[]) {
  const cuts = new Set("breaks" in plan ? plan.breaks : []);
  // Segment IDs can be reassigned when a manual tie is inserted or removed.
  const remaining = "positions" in plan ? new Set(plan.positions) : undefined;
  // A newly sustained pitch may replace the first head after a barline.
  // Inherit only an unambiguous group from the surviving members.
  function savedGroup(chord: BeamEvent[], groups: Map<string, string>) {
    const found = new Set(chord.map(e => groups.get(e.id)));
    found.delete(undefined);
    return found.size === 1 ? found.values().next().value : undefined;
  }
  let run: BeamEvent[][] = [];
  function emit(group: BeamEvent[][], level: number, hook?: string) {
    const eventIds = group.flat().map(e => e.id);
    spans.push({ id: "beam:" + level + ":" + spans.length, kind: "beam",
      start: { eventId: eventIds[0], edge: "start" }, end: { eventId: eventIds.at(-1), edge: "end" },
      eventIds, beamLevel: level, ...(hook ? { beamHook: hook } : {}) });
  }
  function flush() {
    if (run.length >= 2) {
      emit(run, 1);
      for (let i = 0; i < run.length;) {
        if (run[i]![0]!.value.type !== "16th") { i++; continue; }
        let j = i + 1;
        while (run[j]?.[0]!.value.type === "16th") j++;
        emit(run.slice(i, j), 2, j > i + 1 ? undefined : i ? "backward" : "forward");
        i = j;
      }
    }
    run = [];
  }
  let lastBeat = "";
  for (let i = 0; i < events.length;) {
    const e = events[i++]!;
    const chord = [e];
    while (e.chordGroup && events[i]?.chordGroup === e.chordGroup) chord.push(events[i++]!);
    if (e.kind !== "note" || !["eighth", "16th"].includes(e.value.type)) { flush(); continue; }
    const q = e.offsetQuarter;
    const bar = bars[Number(e.measureId.slice(4))]!;
    const tick = q.numerator * 480 / q.denominator;
    const beat = e.voiceId + "/" + e.measureId + "/" + bar.ends.findIndex(end => tick < end);
    if (beat !== lastBeat) flush();
    lastBeat = beat;
    if (run.length) {
      const position = e.voiceId + "/" + (bar.start + tick);
      if ("groups" in plan) {
        const id = savedGroup(chord, plan.groups);
        if (!id || id !== savedGroup(run.at(-1)!, plan.groups)) {
          plan.capture?.add(position);
          flush();
        }
      } else if (remaining) {
        if (remaining.delete(position)) flush();
      } else if (chord.some(n => cuts.delete(n.id))) flush();
    }
    run.push(chord);
  }
  flush();
  if (remaining?.size) {
    const [voice, tick] = [...remaining].map(key => key.split("/")).sort((a, b) =>
      Number(a[1]) - Number(b[1]) || (a[0]! < b[0]! ? -1 : 1))[0]!;
    throw new SdkError("SDK.INVALID_ARGUMENT",
      `Cannot retain primary beam break in ${voice} at Source Tick ${tick}.`, "/notation/spans");
  }
  if (cuts.size) throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a break inside a beam group.");
}

type Repeats = readonly (readonly [number, number, number] | readonly [number, number, 2, number, number])[];
type NavigationMark = { kind: string; anchor: { measureId: string }; repeatCount: number; end: { measureId: string } };

type Jump = { after: number; stop: number; segno: number | null; coda: number | null };

function readJump(marks: NavigationMark[]): Jump | undefined {
  const mark = marks.find(m => m.kind === "da-capo" || m.kind === "dal-segno");
  if (!mark) return undefined;
  const position = (m: NavigationMark) => Number(m.anchor.measureId.slice(4));
  const segno = marks.find(m => m.kind === "segno");
  const coda = marks.find(m => m.kind === "coda");
  const stop = marks.find(m => m.kind === "fine" || m.kind === "to-coda");
  return { after: position(mark) + 1, stop: stop ? position(stop) + 1 : 0,
    segno: segno ? position(segno) : null, coda: coda ? position(coda) : null };
}

// Reconstruct only the inputs. Exact re-encoding also checks targets, pass selectors and the entire plan.
function readRepeats(marks: NavigationMark[] = []): Repeats {
  if (!Array.isArray(marks) || marks.length > 256) throw new Error();
  const rows: Array<Repeats[number]> = [];
  for (let i = 0; i < marks.length;) {
    const start = Number(marks[i++]!.anchor.measureId.slice(4));
    const back = marks[i++]!;
    const stop = Number(back.anchor.measureId.slice(4)) + 1;
    if (marks[i]?.kind === "ending") {
      const first = Number(marks[i++]!.anchor.measureId.slice(4));
      const after = Number(marks[i++]!.end.measureId.slice(4)) + 1;
      rows.push([start, stop, 2, first, after]);
    } else rows.push([start, stop, back.repeatCount]);
  }
  return rows;
}

function applyRepeats(score: { notation: object }, bars: Measure[], repeats: Repeats, jump?: Jump) {
  function invalid(): never {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected ordered disjoint repeat ranges, 2–8 passes and optional paired endings.");
  }
  if (!Array.isArray(repeats) || repeats.length > bars.length) invalid();
  if (!repeats.length && !jump) return;
  const navigation: object[] = [], visits: object[] = [];
  const anchor = (m: number, end = false) => ({ measureId: "bar:" + m,
    offsetQuarter: quarters(end ? bars[m]!.end - bars[m]!.start : 0) });
  // Start a new Visit only at a jump. Ordinary barlines must not cut sustained notes.
  function visit(from: number, to: number) {
    const start = bars[from]!.start;
    visits.push({ id: "visit:" + visits.length, ordinal: visits.length,
      sourceRange: { start, duration: bars[to - 1]!.end - start }, parts: [] });
  }
  let cursor = 0, occupied = 0;
  for (const row of repeats) {
    if (!Array.isArray(row) || (row.length !== 3 && row.length !== 5) || !Array.from(row).every(Number.isSafeInteger)) invalid();
    const [start, stop, count, first, after] = row;
    if (start < occupied || start >= stop || stop > bars.length || count < 2 || count > 8 ||
        (row.length === 5 && (count !== 2 || first <= start || first >= stop || after <= stop || after > bars.length))) invalid();
    const id = "repeat:" + start;
    navigation.push({ id, kind: "repeat-start", anchor: anchor(start), status: "resolved" },
      { id: id + ":back", kind: "repeat-end", anchor: anchor(stop - 1, true), targetId: id,
        repeatCount: count, status: "resolved" });
    visit(cursor, stop);
    for (let pass = 2; pass < count; pass++) visit(start, stop);
    cursor = start;
    occupied = stop;
    if (row.length === 5) {
      for (const pass of [1, 2]) {
        navigation.push({ id: id + ":ending:" + pass, kind: "ending", anchor: anchor(pass === 1 ? first : stop),
          end: anchor((pass === 1 ? stop : after) - 1, true), passes: [pass], text: pass + ".",
          endingType: pass === 1 ? "closed" : "open", status: "resolved" });
      }
      visit(start, first);
      cursor = stop;
      occupied = after;
    }
  }
  if (!jump) visit(cursor, bars.length);
  else {
    const { after, stop, segno, coda } = jump;
    const from = segno ?? 0;
    const until = stop || bars.length;
    if (![after, stop, from].every(Number.isSafeInteger) || after < 1 || after > bars.length ||
        occupied > after || from < 0 || from >= after || from >= until ||
        (stop !== 0 && stop >= after) || (coda !== null &&
        (!Number.isSafeInteger(coda) || !stop || coda < after || coda >= bars.length))) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Invalid jump, Segno, Fine or Coda position.");
    }
    if (segno !== null) navigation.push({ id: "jump:segno", kind: "segno", anchor: anchor(segno), status: "resolved" });
    navigation.push({ id: "jump:back", kind: segno === null ? "da-capo" : "dal-segno",
      anchor: anchor(after - 1, true), ...(segno === null ? {} : { targetId: "jump:segno" }),
      text: (segno === null ? "D.C." : "D.S.") + (coda !== null ? " al Coda" : stop ? " al Fine" : ""), status: "resolved" });
    if (coda !== null) {
      navigation.push({ id: "jump:to", kind: "to-coda", anchor: anchor(stop - 1, true),
        targetId: "jump:coda", text: "To Coda", status: "resolved" },
      { id: "jump:coda", kind: "coda", anchor: anchor(coda), status: "resolved" });
    } else if (stop) navigation.push({ id: "jump:fine", kind: "fine", anchor: anchor(stop - 1, true),
      text: "Fine", status: "resolved" });
    visit(cursor, after);
    // The return takes the second ending without repeating any section again.
    let resume = from;
    for (const row of repeats) {
      if (row.length !== 5) continue;
      const [, second, , first] = row;
      if (second <= from || first >= until) continue;
      if (from >= first || until <= second) {
        throw new SdkError("SDK.INVALID_ARGUMENT", "The return cannot start or stop inside a skipped first ending.");
      }
      visit(resume, first);
      resume = second;
    }
    visit(resume, until);
    if (coda !== null) visit(coda, bars.length);
  }
  Object.assign(score.notation, { navigation, performancePlanRefs: [{ domain: "core", type: "performancePlan", id: "notation-repeat" }] });
  Object.assign(score, { performancePlans: [{ id: "notation-repeat", mode: "orderedFinite", defaultRealization: "fixed", visits }] });
}

type GraceRows = readonly (readonly [string, string, string, number, string, boolean])[];

function readGraceNotes(events: WrittenEvent[]): GraceRows {
  return events.filter(e => e.grace).map(e => {
    const g = e.grace!;
    const p = (e.soundingPitch ?? e.writtenPitch)!;
    const midi = (p.octave + 1) * 12 + natural[letters.indexOf(p.step)]! + p.alter.numerator;
    return [e.id.slice(6), g.anchorEventId.slice(6, g.anchorEventId.lastIndexOf(":")), g.placement,
      midi, e.value.type, g.slash] as const;
  });
}

function appendGraceNotes(events: object[], rows: GraceRows, attacks: Map<string, WrittenEvent>,
  releases: Map<string, WrittenEvent>, plan?: SpellingPlan) {
  const ids = new Set<string>(), orders = new Map<string, number>();
  const interval = plan?.interval;
  const displacement = interval ? interval.chromatic.numerator + 12 * interval.octaveChange : 0;
  for (const row of rows) {
    if (!Array.isArray(row) || row.length !== 6) invalidGrace();
    const [id, principal, placement, midi, type, slash] = row;
    const anchor = (placement === "before" ? attacks : releases).get(principal);
    if (typeof id !== "string" || !/^[A-Za-z0-9][A-Za-z0-9._:-]{0,95}$(?![\s\S])/u.test(id) || ids.has(id) ||
        !anchor || !["before", "after"].includes(placement) || !Number.isInteger(midi) || midi < 0 || midi > 127 ||
        !["quarter", "eighth", "16th", "32nd"].includes(type) || typeof slash !== "boolean") invalidGrace();
    ids.add(id);
    const key = anchor.id + "/" + placement;
    const order = orders.get(key) ?? 0;
    orders.set(key, order + 1);
    const measure = Number(anchor.measureId.slice(4));
    let fifths = 0;
    for (const [m, f] of plan?.keys ?? []) if (m <= measure) fifths = f;
    const writtenPitch = choosePitch(midi - displacement, fifths);
    events.push({ id: "grace:" + id, kind: "note", partId: "part", staffId: anchor.staffId, voiceId: anchor.voiceId,
      measureId: anchor.measureId, offsetQuarter: anchor.offsetQuarter, durationQuarter: rational(0), value: { type, dots: 0 },
      writtenPitch, ...(interval ? { soundingPitch: sounding(writtenPitch, midi, interval) } : {}),
      grace: { anchorEventId: anchor.id, placement, order, slash } });
  }
}

function invalidGrace(): never {
  throw new SdkError("SDK.INVALID_ARGUMENT", "Expected unique grace IDs, existing principal notes, placement, MIDI pitch, value and slash.");
}

type CourtesyRows = readonly (
  readonly [target: "note" | "grace", id: string, enclosure: "plain" | "parentheses" | "bracket"] |
  readonly [target: "tie", id: string, enclosure: "plain" | "parentheses" | "bracket", measure: number] |
  readonly [target: "tie", id: string, enclosure: "plain" | "parentheses" | "bracket", measure: number, offsetTicks: number])[];
const accidentalCodes = ["flat-flat", "flat", "natural", "sharp", "double-sharp"];

function readCourtesy(events: WrittenEvent[]): CourtesyRows {
  return events.filter(e => e.accidental?.cautionary).map((e): CourtesyRows[number] => {
    const sign = e.accidental!;
    const enclosure = sign.parentheses ? "parentheses" : sign.bracket ? "bracket" : "plain";
    if (e.grace) return ["grace", e.id.slice(6), enclosure];
    const id = e.id.slice(6, e.id.lastIndexOf(":"));
    if (e.id.endsWith(":0")) return ["note", id, enclosure];
    const q = e.offsetQuarter;
    return ["tie", id, enclosure, Number(e.measureId.slice(4)), q.numerator * 480 / q.denominator];
  });
}

function rebarCourtesy(rows: CourtesyRows, before: Measure[], after: Measure[]): CourtesyRows {
  // Reusing the old bar index could attach a sign to a different continuation.
  return rows.map((row): CourtesyRows[number] => {
    if (row[0] !== "tie") return row;
    const [, id, enclosure, measure, offset = 0] = row;
    const tick = before[measure]!.start + offset;
    const bar = after.find(b => tick < b.end);
    if (!bar) throw new SdkError("SDK.INVALID_ARGUMENT",
      `Courtesy accidental for ${id} at Source Tick ${tick} falls outside the score.`, "/notation/events");
    return ["tie", id, enclosure, bar.order, tick - bar.start];
  });
}

function applyCourtesy(events: WrittenEvent[], rows: CourtesyRows) {
  function invalid(): never {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected distinct existing notes, grace notes or tied continuations and valid courtesy enclosures.");
  }
  if (!Array.isArray(rows) || rows.length > 1536) invalid();
  if (!rows.length) return;
  // Segment numbers change when durations are regrouped. Bind to the bar, offset and Core ID.
  const targets = new Map<string, WrittenEvent>();
  for (const e of events) {
    if (e.kind !== "note") continue;
    if (e.grace || e.id.endsWith(":0")) targets.set(e.id, e);
    else {
      const q = e.offsetQuarter;
      const tick = q.numerator * 480 / q.denominator;
      targets.set(e.measureId + "/" + tick + "/" + e.id.slice(6, e.id.lastIndexOf(":")), e);
    }
  }
  for (const row of rows) {
    if (!Array.isArray(row)) invalid();
    const [kind, id, enclosure, measure, offset] = row;
    if ((kind !== "note" && kind !== "grace" && kind !== "tie") || typeof id !== "string" ||
        !["plain", "parentheses", "bracket"].includes(enclosure)) invalid();
    if (kind === "tie") {
      if ((row.length !== 4 && row.length !== 5) || !Number.isInteger(measure) || measure < 0 || measure >= 64 ||
          (row.length === 5 && (!Number.isSafeInteger(row[4]) || row[4] < 0))) invalid();
    } else if (row.length !== 3) invalid();
    const key = kind === "tie" ? "bar:" + measure + "/" + (offset ?? 0) + "/" + id :
      kind === "note" ? "event:" + id + ":0" : "grace:" + id;
    const event = targets.get(key);
    if (!event && kind === "tie" && /^[A-Za-z0-9][A-Za-z0-9._:-]{0,95}$/.test(id)) {
      throw new SdkError("SDK.INVALID_ARGUMENT",
        `Missing courtesy accidental target for ${id} at bar:${measure}, offset ${offset ?? 0} ticks.`, "/notation/events");
    }
    if (!event || event.accidental?.cautionary) invalid();
    const code = accidentalCodes[event.writtenPitch!.alter.numerator + 2]!;
    event.accidental = { code, cautionary: true, ...(enclosure === "plain" ? {} : { [enclosure]: true }) };
  }
}

const multiRestCode = "ostf:multi-measure-rest";
const multiRestKey = "io.github.yoh-nak.ostf.multimeasure-rests";
type MultiRestRows = readonly (readonly [startMeasure: number, endMeasureExclusive: number])[];
type MultiRestExtension = { version: string; data: { groups: string[][] } };
type RestDisplaySource = {
  measures: { durationQuarter: ReturnType<typeof rational> }[];
  spans: object[];
  events: { measureId: string; fullMeasureRest?: boolean }[];
  attributeChanges?: { measureId: string }[];
  navigation?: { anchor: RestBoundary; end?: RestBoundary }[];
};
type RestBoundary = { measureId: string; offsetQuarter: ReturnType<typeof rational> };

function multiRestLimits(n: RestDisplaySource) {
  // Full-measure rests must cover every voice. Never hide a manual rest, note or tuplet.
  const blocked = new Set(n.events.filter(e => !e.fullMeasureRest).map(e => e.measureId));
  const boundaries = new Set((n.attributeChanges ?? []).map(c => Number(c.measureId.slice(4))));
  for (const mark of n.navigation ?? []) {
    for (const point of [mark.anchor, mark.end]) {
      if (point) boundaries.add(Number(point.measureId.slice(4)) + (point.offsetQuarter.numerator ? 1 : 0));
    }
  }
  return { blocked, boundaries };
}

function applyMultiRests(n: RestDisplaySource, ranges: MultiRestRows, count: number, pickup: number, closing: number, legacyEncoding: boolean) {
  function invalid(): never {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected ordered disjoint ranges of complete silent measures without internal changes or navigation.");
  }
  if (!Array.isArray(ranges) || ranges.length > 32) invalid();
  if (!ranges.length) return;
  const { blocked, boundaries } = multiRestLimits(n);
  const groups: string[][] = [];
  let previous = 0;
  for (const range of ranges) {
    if (!Array.isArray(range) || range.length !== 2 || !Array.from(range).every(Number.isSafeInteger)) invalid();
    const [start, stop] = range;
    if (start < previous || stop > count || stop - start < 2 || (pickup && !start) || (closing && stop === count)) invalid();
    const ids: string[] = [];
    for (let m = start; m < stop; m++) {
      if (blocked.has("bar:" + m) || (m > start && boundaries.has(m))) invalid();
      ids.push("bar:" + m);
    }
    if (legacyEncoding) groups.push(ids);
    else n.spans.push({
      id: "multi-rest:" + start, kind: "other", code: multiRestCode,
      start: { measureId: ids[0], offsetQuarter: quarters(0) },
      end: { measureId: ids.at(-1), offsetQuarter: n.measures[stop - 1]!.durationQuarter }
    });
    previous = stop;
  }
  // Preserve existing legacy groups until explicit migration.
  if (legacyEncoding) Object.assign(n, { extensions: { [multiRestKey]: { version: "1.0.0", data: { groups } } } });
}

type Directions = {
  legacyRests: boolean;
  multiRests: MultiRestRows;
  rests: RestRows;
  splits: SplitRows;
  courtesy: CourtesyRows;
  graces: GraceRows;
  symbols: readonly (readonly [string, string])[];
  slurs: readonly (readonly [string, string, string, string])[];
  marks: readonly (readonly [string, string])[];
  hairpins: readonly (readonly [string, string, string])[];
};
type MarkSource = { extensions?: Record<string, MultiRestExtension>; marks?: { kind: string; anchor: { eventId: string }; code: string }[];
  spans: { id: string; placement: string; kind: string; code?: string; start: { eventId: string; measureId: string }; end: { eventId: string; measureId: string }; hairpinType: string }[] };

function readDirections(n: MarkSource, graces: GraceRows, courtesy: CourtesyRows, rests: RestRows): Directions {
  const noteId = (event: string) => event.slice(6, event.lastIndexOf(":"));
  return {
    graces, courtesy, rests,
    legacyRests: !!n.extensions?.[multiRestKey],
    multiRests: n.extensions?.[multiRestKey] ? n.extensions[multiRestKey].data.groups.map(ids => {
      const start = Number(ids[0]!.slice(4));
      return [start, start + ids.length] as const;
    }) : n.spans.filter(s => s.kind === "other" && s.code === multiRestCode).map(s =>
      [Number(s.start.measureId.slice(4)), Number(s.end.measureId.slice(4)) + 1] as const),
    splits: n.spans.filter(s => s.kind === "tie" && /^splitd?:/.test(s.id))
      .map(s => [noteId(s.end.eventId), Number(s.id.split(":")[1])]),
    marks: (n.marks ?? []).filter(m => ["dynamic", "articulation"].includes(m.kind))
      .map(m => [noteId(m.anchor.eventId), m.code.slice(5)]),
    symbols: (n.marks ?? []).filter(m => ["ornament", "fermata", "breath", "caesura"].includes(m.kind))
      .map(m => [noteId(m.anchor.eventId), m.code.slice(5)]),
    slurs: n.spans.filter(s => s.kind === "slur").map(s =>
      [s.id.slice(5), noteId(s.start.eventId), noteId(s.end.eventId), s.placement]),
    hairpins: n.spans.filter(s => s.kind === "hairpin").map(s =>
      [noteId(s.start.eventId), noteId(s.end.eventId), s.hairpinType])
  };
}

const dynamics = new Set(["pppp", "ppp", "pp", "p", "mp", "mf", "f", "ff", "fff", "ffff", "sfz", "fp"]);
const ornaments = new Set(["trill", "turn", "inverted-turn", "mordent", "inverted-mordent", "shake"]);
const articulations = new Set(["staccato", "staccatissimo", "tenuto", "accent", "strong-accent", "detached-legato"]);

function applyDirections(n: { events: object[]; spans: object[] }, notes: readonly CoreNotePlacement[], directions: Directions, plan?: SpellingPlan) {
  function invalid(): never {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected distinct marks and nonoverlapping hairpins on existing notes in one voice per span.");
  }
  const { marks, hairpins, symbols, slurs } = directions;
  function invalidPhrase(): never {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected unique symbols and named forward slurs between notes in the same voice.");
  }
  if (!Array.isArray(symbols) || symbols.length > 2048 || !Array.isArray(slurs) || slurs.length > 1024) invalidPhrase();
  if (!Array.isArray(marks) || marks.length > 2048 || !Array.isArray(hairpins) || hairpins.length > 1024) invalid();
  if (!Array.isArray(directions.graces) || directions.graces.length > 512) invalidGrace();
  if (!marks.length && !hairpins.length && !symbols.length && !slurs.length && !directions.graces.length) return;
  const byNote = new Map(notes.map(note => [note.id, note]));
  const attacks = new Map<string, WrittenEvent>(), releases = new Map<string, WrittenEvent>();
  for (const event of n.events as WrittenEvent[]) {
    if (event.kind !== "note") continue;
    const id = event.id.slice(6, event.id.lastIndexOf(":"));
    if (event.id.endsWith(":0")) attacks.set(id, event);
    releases.set(id, event);
  }
  appendGraceNotes(n.events, directions.graces, attacks, releases, plan);
  const used = new Set<string>();
  const points = [];
  for (const row of marks) {
    if (!Array.isArray(row) || row.length !== 2) invalid();
    const [id, token] = row;
    const e = attacks.get(id);
    const dynamic = dynamics.has(token);
    if (!e || (!dynamic && !articulations.has(token))) invalid();
    const key = dynamic ? e.voiceId + "/" + byNote.get(id)!.startTick : token + "/" + id;
    if (used.has(key)) invalid();
    used.add(key);
    points.push({ id: "mark:" + token + ":" + id, kind: dynamic ? "dynamic" : "articulation",
      anchor: { eventId: e.id, edge: "start" }, partId: "part", staffId: e.staffId, voiceId: e.voiceId,
      code: "ostf:" + token, ...(dynamic ? { text: token } : {}) });
  }
  for (const row of symbols) {
    if (!Array.isArray(row) || row.length !== 2) invalidPhrase();
    const [id, token] = row;
    if (typeof id !== "string" || typeof token !== "string") invalidPhrase();
    const ornament = ornaments.has(token);
    const e = (ornament ? attacks : releases).get(id);
    const key = token + "/" + id;
    if (!e || (!ornament && !["fermata", "breath", "caesura"].includes(token)) || used.has(key)) invalidPhrase();
    used.add(key);
    points.push({ id: "mark:" + token + ":" + id, kind: ornament ? "ornament" : token,
      anchor: { eventId: e.id, edge: ornament ? "start" : "end" }, partId: "part", staffId: e.staffId,
      voiceId: e.voiceId, code: "ostf:" + token });
  }
  if (points.length) Object.assign(n, { marks: points });
  const ranges: { voice: string; start: number; end: number }[] = [];
  for (const row of hairpins) {
    if (!Array.isArray(row) || row.length !== 3) invalid();
    const [from, to, direction] = row;
    const a = attacks.get(from), b = (from === to ? releases : attacks).get(to);
    if (!a || !b || a.voiceId !== b.voiceId || (direction !== "crescendo" && direction !== "diminuendo")) invalid();
    const start = byNote.get(from)!.startTick;
    const end = from === to ? byNote.get(to)!.endTickExclusive : byNote.get(to)!.startTick;
    if (start >= end || ranges.some(r => r.voice === a.voiceId && start < r.end && r.start < end)) invalid();
    ranges.push({ voice: a.voiceId, start, end });
    n.spans.push({ id: "hairpin:" + from, kind: "hairpin", start: { eventId: a.id, edge: "start" },
      end: { eventId: b.id, edge: from === to ? "end" : "start" }, hairpinType: direction });
  }
  const slurIds = new Set<string>(), pairs = new Set<string>();
  for (const row of slurs) {
    if (!Array.isArray(row) || row.length !== 4 || !Array.from(row).every(v => typeof v === "string")) invalidPhrase();
    const [id, from, to, placement] = row;
    const a = attacks.get(from), b = releases.get(to);
    const pair = from + "/" + to;
    if (!/^[A-Za-z0-9][A-Za-z0-9._:-]{0,95}$(?![\s\S])/u.test(id) || slurIds.has(id) || pairs.has(pair) ||
        !["auto", "above", "below"].includes(placement) || !a || !b || a.voiceId !== b.voiceId ||
        byNote.get(from)!.startTick >= byNote.get(to)!.startTick) invalidPhrase();
    slurIds.add(id);
    pairs.add(pair);
    n.spans.push({ id: "slur:" + id, kind: "slur", start: { eventId: a.id, edge: "start" },
      end: { eventId: b.id, edge: "end" }, placement });
  }
}

function build(count: number, notes: readonly CoreNotePlacement[], allowChords: boolean,
  lowerVoice?: readonly CoreNotePlacement[], cross?: ReadonlySet<string>, dotted = false, tuplets: Tuplets = [], plan?: SpellingPlan, beams?: BeamPlan, meters: Meters = [[0, 4, 4]], pickupTicks = 0, ending: Ending = { ticks: 0, barline: "regular" }, repeats: Repeats = [], jump?: Jump, directions?: Directions, legacy = false) {
  const piano = cross !== undefined;
  const dual = lowerVoice !== undefined;
  const { bars, timeline } = meterMap(count, meters, pickupTicks, ending);
  const grids = tupletGrid(bars, dual, tuplets);
  const ids = new Set(dual ? ["melody", "clip", "lower", "lower-clip"] : ["melody", "clip"]);
  const splits = splitMap(directions ? directions.splits : []);
  const rests = restPlans(directions ? directions.rests : [], bars, dual);
  const upper = writeVoice(bars, notes, allowChords, ids, "voice", dotted, grids.melody, splits, rests.melody, dual && !piano ? "up" : undefined, cross);
  const duration = bars.at(-1)!.end;
  const voices = [{ id: "voice", partId: "part", defaultStaffId: "staff" }];
  const tracks = [{ id: "melody", name: "Melody", trackType: "melodic",
    clips: [{ id: "clip", start: 0, duration, notes: upper.playback }] }];
  const { events, spans } = upper;
  if (dual) {
    const lower = writeVoice(bars, lowerVoice, allowChords, ids, "lower-voice", dotted, grids.lower, splits, rests.lower, piano ? undefined : "down", cross);
    voices.push({ id: "lower-voice", partId: "part", defaultStaffId: piano ? "bass" : "staff" });
    tracks.push({ id: "lower", name: "Lower", trackType: "melodic",
      clips: [{ id: "lower-clip", start: 0, duration, notes: lower.playback }] });
    events.push(...lower.events);
    spans.push(...lower.spans);
  }
  if (splits.size) invalidSplit();
  if (cross) {
    const placed = new Set([...notes, ...lowerVoice!].map(n => n.id));
    for (const id of cross) if (!placed.has(id)) throw new SdkError("SDK.INVALID_ARGUMENT", "Unknown cross-staff note ID.");
  }
  const notation = { profileVersion: "1.0.0", id: "notation",
    parts: [{ id: "part", name: piano ? "Piano" : "Melody", order: 0 }],
    staves: [{ id: "staff", partId: "part", number: 1, kind: "standard",
      initialAttributes: { clef: { sign: "G", line: 2 }, meter: printedMeter(meters[0]![1], meters[0]![2], meters[0]![3]) } }],
    voices,
    measures: Array.from({ length: count }, (_, order) => ({ id: "bar:" + order, partId: "part", order,
      label: String(pickupTicks ? order : order + 1), ...(pickupTicks && !order ? { implicit: true } : {}), durationQuarter: quarters(bars[order]!.end - bars[order]!.start),
      ...(order === count - 1 && ending.barline !== "regular" ? { rightBarline: ending.barline } : {}) })), events, spans };
  if (piano) notation.staves.push({ id: "bass", partId: "part", number: 2, kind: "standard",
    initialAttributes: { clef: { sign: "F", line: 4 }, meter: printedMeter(meters[0]![1], meters[0]![2], meters[0]![3]) } });
  const score = { format: "OSTF", version: "6.0.0", ppq: 480, song: { title: "Melody" },
    timeline: { sections: [], tempoChanges: [{ at: 0, bpm: 120 }],
      meterChanges: timeline, duration, barOrigin: pickupTicks },
    harmony: { chords: [], scales: [] },
    tracks,
    soundSlots: [], lyrics: { documents: [], phrases: [], units: [], alignments: [] }, resources: [], notation };
  const allNotes = [...notes, ...(lowerVoice ?? [])];
  const fifths = plan && applySpelling(notation as unknown as WrittenScore, count, allNotes, plan);
  if (meters.length > 1) {
    const target = notation as typeof notation & { attributeChanges?: object[] };
    target.attributeChanges ??= [];
    for (const [m, n, d, groups] of meters.slice(1)) target.attributeChanges.push({ id: "meter:" + m,
      partId: "part", measureId: "bar:" + m, offsetQuarter: rational(0), attributes: { meter: printedMeter(n, d, groups) } });
  }
  if (beams) addBeams(events as BeamEvent[], spans, beams, bars);
  applyRepeats(score, bars, repeats, jump);
  if (directions) applyDirections(notation, allNotes, directions, plan);
  if (fifths || (!legacy && directions?.graces.length)) {
    applyAccidentals(events as WrittenEvent[], allNotes, fifths ?? Array<number>(count).fill(0), legacy);
  }
  if (directions) applyCourtesy(events as WrittenEvent[], directions.courtesy);
  if (directions) applyMultiRests(notation as unknown as RestDisplaySource, directions.multiRests, count, pickupTicks, ending.ticks, directions.legacyRests);
  inspectNotation(score);
  return new TextEncoder().encode(JSON.stringify(score));
}


type KeyPlan = readonly (readonly [measure: number, fifths: number])[];
type Names = readonly (readonly [noteId: string, step: string])[];
type Interval = { diatonic: number; chromatic: ReturnType<typeof rational>; octaveChange: number };
type SpellingPlan = { keys: KeyPlan; names: Names; interval?: Interval | undefined };
const letters = "CDEFGAB";
const natural = [0, 2, 4, 5, 7, 9, 11];

function fifthShift(t?: Interval) {
  if (!t) return 0;
  const { diatonic: d, chromatic: { numerator: c, denominator }, octaveChange: o } = t;
  const shift = 7 * c - 12 * d;
  if (![d, c, o].every(Number.isInteger) || denominator !== 1 || Math.abs(d) > 6 ||
      Math.abs(c) > 11 || Math.abs(o) > 2 || Math.abs(shift) > 7) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Unsupported written-to-sounding interval.");
  }
  return shift;
}

function sounding(w: ReturnType<typeof spelling>, midi: number, interval: Interval) {
  const index = letters.indexOf(w.step) + interval.diatonic;
  const step = (index + 7) % 7;
  const octave = w.octave + Math.floor(index / 7) + interval.octaveChange;
  const alter = midi - (octave + 1) * 12 - natural[step]!;
  if (Math.abs(alter) > 2) invalidSpelling();
  return { step: letters[step]!, alter: rational(alter), octave };
}
type WrittenEvent = { durationQuarter: ReturnType<typeof rational>; offsetQuarter: ReturnType<typeof rational>;
  grace?: { order: number; anchorEventId: string; placement: string; slash: boolean }; id: string; kind: string; staffId: string; measureId: string;
  voiceId: string; value: { dots: number; type: string; timeModification?: unknown };
  writtenPitch?: ReturnType<typeof spelling>; soundingPitch?: ReturnType<typeof spelling>; accidental?: { code: string; cautionary?: boolean; parentheses?: boolean; bracket?: boolean } };
type WrittenScore = { staves: { initialAttributes: { meter: ReturnType<typeof printedMeter>; key?: { fifths: number }; transpose?: Interval } }[];
  attributeChanges?: { measureId: string; attributes: { key: { fifths: number }; meter?: ReturnType<typeof printedMeter> } }[];
  events: WrittenEvent[] };

function invalidSpelling(): never {
  throw new SdkError("SDK.INVALID_ARGUMENT", "Expected ordered keys from bar zero and unique, playable note spellings.");
}

function readSpelling(n: WrittenScore): SpellingPlan | undefined {
  const key = n.staves[0]?.initialAttributes.key;
  const t = n.staves[0]?.initialAttributes.transpose;
  if (!key && !t) return undefined;
  if (t) fifthShift(t);
  return {
    interval: t && { diatonic: t.diatonic, chromatic: rational(t.chromatic.numerator), octaveChange: t.octaveChange },
    keys: key ? [[0, key.fifths], ...(n.attributeChanges ?? []).filter(c => c.attributes.key).map(c =>
      [Number(c.measureId.slice(4)), c.attributes.key.fifths] as const)] : [],
    names: n.events.filter(e => e.kind === "note" && e.id.endsWith(":0"))
      .map(e => [e.id.slice(6, -2), e.writtenPitch!.step] as const)
  };
}

const keyAlter = (step: string, f: number) =>
    (f < 0 ? "BEADGCF" : "FCGDAEB").slice(0, Math.abs(f)).includes(step) ? Math.sign(f) : 0;

function choosePitch(midi: number, f: number, wanted?: string): ReturnType<typeof spelling> {
  let result: ReturnType<typeof spelling> | undefined;
  let best = Infinity;
  for (const [i, step] of [..."CDEFGAB"].entries()) {
    if (wanted && step !== wanted) continue;
    const distance = midi - natural[i]!;
    const alter = ((distance + 2) % 12 + 12) % 12 - 2;
    if (Math.abs(alter) > (wanted ? 2 : 1)) continue;
    const rank = alter === keyAlter(step, f) ? 0 : alter === 0 ? 1 : (alter < 0) === (f < 0) ? 2 : 3;
    if (rank < best) {
      best = rank;
      result = { step, alter: rational(alter), octave: (distance - alter) / 12 - 1 };
    }
  }
  if (!result) invalidSpelling();
  return result;
}

function applySpelling(n: WrittenScore, count: number, notes: readonly CoreNotePlacement[], plan: SpellingPlan) {
  const { keys, names, interval } = plan;
  if (!Array.isArray(keys) || !Array.isArray(names) || keys.length > count || names.length > notes.length) invalidSpelling();
  if (!keys.length && !names.length && !interval) return;
  fifthShift(interval);
  if (interval) for (const staff of n.staves) staff.initialAttributes.transpose = interval;
  const displacement = interval ? interval.chromatic.numerator + 12 * interval.octaveChange : 0;
  const fifths = Array<number>(count).fill(0);
  let last = -1;
  const changes = [];
  for (const row of keys) {
    if (!Array.isArray(row) || row.length !== 2) invalidSpelling();
    const [measure, value] = row;
    if (!Number.isInteger(measure) || measure <= last || measure >= count || (last < 0 && measure !== 0) ||
        !Number.isInteger(value) || Math.abs(value) > 7) invalidSpelling();
    last = measure;
    for (let i = measure; i < count; i++) fifths[i] = value;
    const key = { kind: "traditional", fifths: value };
    if (!measure) for (const staff of n.staves) staff.initialAttributes.key = key;
    else changes.push({ id: "key:" + measure, partId: "part", measureId: "bar:" + measure,
      offsetQuarter: rational(0), attributes: { key } });
  }
  if (!keys.length && !interval) invalidSpelling();
  if (changes.length) n.attributeChanges = changes;
  const selected = new Map<string, string>();
  for (const row of names) {
    if (!Array.isArray(row) || row.length !== 2 || typeof row[0] !== "string" || typeof row[1] !== "string" ||
        !/^[A-G]$/.test(row[1]) || selected.has(row[0])) invalidSpelling();
    selected.set(row[0], row[1]);
  }
  const byId = new Map(notes.map(note => [note.id, note]));
  const written = new Map<string, ReturnType<typeof spelling>>();
  for (const event of n.events) {
    if (event.kind !== "note") continue;
    const id = event.id.slice(6, event.id.lastIndexOf(":"));
    const note = byId.get(id)!;
    if (!event.id.endsWith(":0")) {
      event.writtenPitch = written.get(id)!;
      if (interval) event.soundingPitch = sounding(event.writtenPitch, note.pitch, interval);
      continue;
    }
    const f = fifths[Number(event.measureId.slice(4))]!;
    const wanted = selected.get(id);
    selected.delete(id);
    const pitch = choosePitch(note.pitch - displacement, f, wanted);
    event.writtenPitch = pitch;
    written.set(id, pitch);
    if (interval) event.soundingPitch = sounding(pitch, note.pitch, interval);
  }
  if (selected.size) invalidSpelling();
  return fifths;
}

// At a shared tick, a departing note's after-graces precede the next before-graces and attack.
function applyAccidentals(events: WrittenEvent[], notes: readonly CoreNotePlacement[], fifths: number[], legacy: boolean) {
  const byId = new Map(notes.map(note => [note.id, note]));
  type Group = { tick: number; phase: number; order: number; events: WrittenEvent[] };
  const positions = new Map<string, Map<string, Group>>();
  for (const event of events) {
    const g = event.grace;
    if (event.kind !== "note" || (g ? legacy : !event.id.endsWith(":0"))) continue;
    const anchor = g?.anchorEventId ?? event.id;
    const note = byId.get(anchor.slice(6, anchor.lastIndexOf(":")))!;
    const phase = !g ? 2 : g.placement === "after" ? 0 : 1;
    const tick = phase === 0 ? note.endTickExclusive : note.startTick;
    const order = g?.order ?? 0;
    const pitch = event.writtenPitch!;
    const key = [event.measureId, event.staffId, pitch.step, pitch.octave].join("/");
    const times = positions.get(key) ?? new Map<string, Group>();
    const slot = [tick, phase, order].join("/");
    const group = times.get(slot) ?? { tick, phase, order, events: [] };
    group.events.push(event);
    times.set(slot, group);
    positions.set(key, times);
  }
  for (const times of positions.values()) {
    let active: number | undefined;
    const ordered = [...times.values()].sort((a, b) => a.tick - b.tick || a.phase - b.phase || a.order - b.order);
    for (const { events: group } of ordered) {
      const pitch = group[0]!.writtenPitch!;
      active ??= keyAlter(pitch.step, fifths[Number(group[0]!.measureId.slice(4))]!);
      const conflict = group.some(e => e.writtenPitch!.alter.numerator !== pitch.alter.numerator);
      for (const event of group) {
        const alter = event.writtenPitch!.alter.numerator;
        if (conflict || active !== alter) event.accidental = { code: accidentalCodes[alter + 2]! };
      }
      active = conflict ? NaN : pitch.alter.numerator;
    }
  }
}

function review(source: Uint8Array, dual: boolean, piano: boolean, allowChords: boolean, capture?: Set<string>) {
  const bytes = ByteSequence.capture(source, limit).copyBytes();
  const score = parseJson(bytes) as { timeline: { barOrigin: number; meterChanges: { numerator: number; denominator: number }[] }; tracks: { clips: { notes: { id: string; start: number; duration: number; pitch: number }[] }[] }[]; notation: WrittenScore & { navigation?: NavigationMark[]; measures: { durationQuarter: ReturnType<typeof rational>; rightBarline?: string }[]; staves: unknown[]; spans: { id: string; kind: string; beamLevel?: number; eventIds: string[]; tuplet: { actual: 3 | 5 } }[] } };
  try {
    if (!Array.isArray(score.tracks) || score.tracks.length > (dual ? 2 : 1)) throw new Error();
    const prior = score.tracks.map(track => {
      const old = track.clips[0]!.notes;
      if (!Array.isArray(old) || old.length > 512) throw new Error();
      return old.map(n => ({ id: n.id, startTick: n.start, endTickExclusive: n.start + n.duration, pitch: n.pitch }));
    });
    const courtesy = readCourtesy(score.notation.events);
    const graces = readGraceNotes(score.notation.events);
    score.notation.events = score.notation.events.filter(e => !e.grace);
    let previousCross: Set<string> | undefined;
    if (piano && score.notation.staves.length === 2) {
      if (prior.length !== 2) throw new Error();
      previousCross = new Set();
      for (const event of score.notation.events) {
        if (event.kind === "note" && event.id.endsWith(":0") &&
            event.staffId !== (event.voiceId === "voice" ? "staff" : "bass")) {
          previousCross.add(event.id.slice("event:".length, -2));
        }
      }
    }
    const manual = score.notation.spans.find(s => s.kind === "tie" && /^splitd?:/.test(s.id));
    const grouped = score.notation.events.filter(e => e.kind === "rest" && /^(lower-voice:)?rest-groupd?:/.test(e.id));
    const rests: RestRows = grouped.map(e => [e.voiceId === "voice" ? "melody" : "lower", Number(e.measureId.slice(4)),
      e.offsetQuarter.numerator * 480 / e.offsetQuarter.denominator, e.durationQuarter.numerator * 480 / e.durationQuarter.denominator]);
    const priorDots = manual ? manual.id.startsWith("splitd:") : grouped.length ? grouped[0]!.id.includes("rest-groupd:") :
      score.notation.events.some(e => e.value.dots > 0 || (e.value.type === "16th" && !e.value.timeModification));
    const previous: Tuplets = score.notation.spans.filter(s => s.kind === "tuplet").map(s => {
      const [, track, start] = s.id.split(":");
      if (track !== "melody" && track !== "lower") throw new Error();
      return [track, Number(start), s.tuplet.actual] as const;
    });
    const plan = readSpelling(score.notation);
    const groups = new Map<string, string>();
    for (const s of score.notation.spans) if (s.kind === "beam" && s.beamLevel === 1) {
      for (const id of s.eventIds) groups.set(id, s.id);
    }
    const beams = { groups, capture };
    const changes = (score.notation.attributeChanges ?? []).filter(c => c.attributes.meter);
    const pickupTicks = score.timeline.barOrigin;
    const meters: Meters = score.timeline.meterChanges.map((c, i) => {
      const order = i ? Number(changes[i - 1]!.measureId.slice(4)) : 0;
      const meter = i ? changes[i - 1]!.attributes.meter! : score.notation.staves[0]!.initialAttributes.meter;
      const beats = meter.groups[0]!.beats;
      return beats.length > 1 ? [order, c.numerator, c.denominator, beats] : [order, c.numerator, c.denominator];
    });
    const last = score.notation.measures.at(-1)!;
    const q = last.durationQuarter;
    const ticks = q.numerator * 480 / q.denominator;
    const [, n, d] = meters.at(-1)!;
    const ending = { ticks: ticks === n * 1920 / d || (pickupTicks && score.notation.measures.length === 1) ? 0 : ticks,
      barline: last.rightBarline ?? "regular" };
    const marks = score.notation.navigation ?? [];
    if (!Array.isArray(marks) || marks.length > 260) throw new Error();
    const jump = readJump(marks);
    const repeats = readRepeats(marks.filter(m => ["repeat-start", "repeat-end", "ending"].includes(m.kind)));
    const sourceMarks = score.notation as unknown as MarkSource;
    const directions = readDirections(sourceMarks, graces, courtesy, rests);
    const matches = (legacy: boolean) => {
      const expected = build(score.notation.measures.length, prior[0]!, allowChords, prior[1], previousCross, priorDots, previous, plan, beams, meters, pickupTicks, ending, repeats, jump, directions, legacy);
      return expected.length === bytes.length && expected.every((b, i) => b === bytes[i]);
    };
    // Earlier grace scores omitted grace accidentals. Accept only an exact reconstruction.
    if (!matches(false) && !(graces.length && !courtesy.length && matches(true))) throw new Error();
    return { notation: score.notation, count: score.notation.measures.length, prior, previousCross, priorDots, previous, plan, beams, meters, pickupTicks, ending, repeats, jump, directions };
  } catch {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Only exact melody outputs can be replaced.");
  }

}

function stage(measureCount: number, notes: readonly CoreNotePlacement[], source: Uint8Array | undefined,
  allowChords: boolean, lowerVoice?: readonly CoreNotePlacement[], cross?: ReadonlySet<string>, dotted?: boolean, tuplets?: Tuplets, meters?: Meters, pickupTicks?: number): ByteSequence {
  if (dotted !== undefined && typeof dotted !== "boolean") throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a boolean dotted option.");
  if (typeof allowChords !== "boolean") throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a boolean chord option.");
  let plan: SpellingPlan | undefined;
  let beams: BeamPlan | undefined;
  let ending: Ending | undefined;
  let repeats: Repeats | undefined;
  let jump: Jump | undefined;
  let directions: Directions | undefined;
  if (source !== undefined) {
    const positions = new Set<string>();
    const old = review(source, lowerVoice !== undefined, cross !== undefined, allowChords, positions);
    beams = old.beams;
    ending = old.ending;
    repeats = old.repeats;
    jump = old.jump;
    directions = old.directions;
    tuplets ??= old.previous;
    if (pickupTicks === undefined) pickupTicks = old.pickupTicks;
    if (meters === undefined) meters = old.meters.filter(([m]) => m < measureCount);
    if (directions.splits.length || old.beams.groups.size || directions.courtesy.some(row => row[0] === "tie")) {
      const before = meterMap(old.count, old.meters, old.pickupTicks, old.ending).bars;
      const after = meterMap(measureCount, meters, pickupTicks, ending).bars;
      // Regroup existing beams within fixed bars. Old beat boundaries are not manual breaks.
      const fixedBars = before.length === after.length && before.every((bar, i) => bar.end === after[i]!.end);
      if ((directions.splits.length || (old.beams.groups.size && fixedBars)) && before.some((bar, i) => {
        const next = after[i];
        return next && (bar.simple !== next.simple || bar.ends.length !== next.ends.length ||
          bar.ends.some((end, j) => end !== next.ends[j]));
      })) beams = { positions };
      directions = { ...directions, courtesy: rebarCourtesy(directions.courtesy, before, after) };
    }
    dotted ??= old.priorDots;
    if (old.plan && Number.isInteger(measureCount) && Array.isArray(notes) && notes.length <= 512 &&
        (lowerVoice === undefined || (Array.isArray(lowerVoice) && lowerVoice.length <= 512))) {
      const pitches = new Map(old.prior.flat().map(n => [n.id, n.pitch]));
      const keep = new Set([...notes, ...(lowerVoice ?? [])].filter(n => n && pitches.get(n.id) === n.pitch).map(n => n.id));
      plan = { interval: old.plan.interval, keys: old.plan.keys.filter(([m]) => m < measureCount), names: old.plan.names.filter(([id]) => keep.has(id)) };
    }
  }
  return ByteSequence.capture(build(measureCount, notes, allowChords, lowerVoice, cross, dotted, tuplets, plan, beams, meters, pickupTicks, ending, repeats, jump, directions), limit);
}

/** Create a melody with optional measure-indexed meters or replace its full note list in an exact prior output. PPQ 480, eighth grid or dotted sixteenth grid. Optional chords, a lower voice and beat-local triplets or quintuplets. */
export function stageNotationMelody(measureCount: number, notes: readonly CoreNotePlacement[],
  source?: Uint8Array, allowChords = false, lowerVoice?: readonly CoreNotePlacement[], dotted?: boolean,
  tuplets?: readonly (readonly [track: "melody" | "lower", startTick: number, actual: 3 | 5])[],
  meters?: readonly (readonly [measure: number, numerator: number, denominator: number, groups?: readonly number[]])[],
  pickupTicks?: number): ByteSequence {
  return stage(measureCount, notes, source, allowChords, lowerVoice, undefined, dotted, tuplets, meters, pickupTicks);
}

/** Write one piano part with treble and bass staves. Crossed note IDs change display staff only. Supports dotted values and beat-local triplets or quintuplets. */
export function stagePianoScore(measureCount: number, right: readonly CoreNotePlacement[],
  left: readonly CoreNotePlacement[], crossStaffNoteIds: readonly string[], source?: Uint8Array, dotted?: boolean,
  tuplets?: readonly (readonly [track: "melody" | "lower", startTick: number, actual: 3 | 5])[],
  meters?: readonly (readonly [measure: number, numerator: number, denominator: number, groups?: readonly number[]])[],
  pickupTicks?: number): ByteSequence {
  if (!Array.isArray(left) || !Array.isArray(crossStaffNoteIds) || crossStaffNoteIds.length > 1024 ||
      new Set(crossStaffNoteIds).size !== crossStaffNoteIds.length) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected both hands and a list of unique cross-staff note IDs.");
  }
  return stage(measureCount, right, source, true, left, new Set(crossStaffNoteIds), dotted, tuplets, meters, pickupTicks);
}

/** Replace printed key signatures and pitch spellings without changing any playback note. */
export function stageNotationSpelling(source: Uint8Array,
  keys: readonly (readonly [measure: number, fifths: number])[],
  names: readonly (readonly [noteId: string, step: string])[]): ByteSequence {
  const old = review(source, true, true, true);
  return ByteSequence.capture(build(old.count, old.prior[0]!, true, old.prior[1], old.previousCross,
    old.priorDots, old.previous, { keys, names, interval: old.plan?.interval }, old.beams, old.meters, old.pickupTicks, old.ending, old.repeats, old.jump, old.directions), limit);
}

/** Set the absolute written-to-sounding interval. Core pitches and note timing remain unchanged. */
export function stageNotationTransposition(source: Uint8Array, diatonic: number, chromatic: number,
  octaveChange = 0): ByteSequence {
  const old = review(source, true, true, true);
  const interval = { diatonic, chromatic: rational(chromatic), octaveChange };
  const shift = fifthShift(old.plan?.interval) - fifthShift(interval);
  const keys: KeyPlan = (old.plan?.keys ?? []).map(([m, f]) => [m, f + shift]);
  const delta = (old.plan?.interval?.diatonic ?? 0) - diatonic;
  const priorNames: Names = old.plan?.names ?? old.prior.flat().map(n => [n.id, spelling(n.pitch).step]);
  const names: Names = priorNames.map(([id, step]) => [id, letters[(letters.indexOf(step) + delta + 14) % 7]!]);
  const transposed = diatonic !== 0 || chromatic !== 0 || octaveChange !== 0;
  const plan = transposed ? { keys, names, interval } : keys.length ? { keys, names } : undefined;
  return ByteSequence.capture(build(old.count, old.prior[0]!, true, old.prior[1], old.previousCross,
    old.priorDots, old.previous, plan, old.beams, old.meters, old.pickupTicks, old.ending, old.repeats, old.jump, old.directions), limit);
}

/** Regroup by quarter or dotted-quarter beat, optionally breaking before the specified notation events. */
export function stageNotationBeams(source: Uint8Array, breakBefore: readonly string[] = []): ByteSequence {
  if (!Array.isArray(breakBefore) || breakBefore.length > 4096 || new Set(breakBefore).size !== breakBefore.length) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected unique notation event IDs.");
  }
  const old = review(source, true, true, true);
  return ByteSequence.capture(build(old.count, old.prior[0]!, true, old.prior[1], old.previousCross,
    old.priorDots, old.previous, old.plan, { breaks: breakBefore }, old.meters, old.pickupTicks, old.ending, old.repeats, old.jump, old.directions), limit);
}

/** Set the final measure length and right barline. Zero restores the active meter length. */
export function stageNotationEnding(source: Uint8Array, finalBarTicks: number,
  rightBarline: "regular" | "light-light" | "light-heavy" = "light-heavy"): ByteSequence {
  const old = review(source, true, true, true);
  return ByteSequence.capture(build(old.count, old.prior[0]!, true, old.prior[1], old.previousCross,
    old.priorDots, old.previous, old.plan, old.beams, old.meters, old.pickupTicks,
    { ticks: finalBarTicks, barline: rightBarline }, old.repeats, old.jump, old.directions), limit);
}

/** Replace written repeats and their finite playback plan. An empty list removes repeats and retains any jump. */
export function stageNotationRepeats(source: Uint8Array,
  repeats: readonly (readonly [start: number, stop: number, passes: number] |
    readonly [start: number, stop: number, passes: 2, first: number, after: number])[]): ByteSequence {
  if (!Array.isArray(repeats)) throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a repeat list.");
  const old = review(source, true, true, true);
  return ByteSequence.capture(build(old.count, old.prior[0]!, true, old.prior[1], old.previousCross,
    old.priorDots, old.previous, old.plan, old.beams, old.meters, old.pickupTicks, old.ending, repeats, old.jump, old.directions), limit);
}

/** Set one D.C. or D.S. return with optional Fine or Coda. Zero clears the jump. */
export function stageNotationJump(source: Uint8Array, jumpAfter: number, returnStop = 0,
  segno: number | null = null, coda: number | null = null): ByteSequence {
  const old = review(source, true, true, true);
  const jump = jumpAfter === 0 && returnStop === 0 && segno === null && coda === null
    ? undefined : { after: jumpAfter, stop: returnStop, segno, coda };
  return ByteSequence.capture(build(old.count, old.prior[0]!, true, old.prior[1], old.previousCross,
    old.priorDots, old.previous, old.plan, old.beams, old.meters, old.pickupTicks, old.ending, old.repeats, jump, old.directions), limit);
}

/** Replace dynamics, articulations and hairpins by note ID without changing playback notes. */
export function stageNotationMarks(source: Uint8Array, marks: readonly (readonly [noteId: string, code: string])[],
  hairpins: readonly (readonly [from: string, to: string, direction: "crescendo" | "diminuendo"])[]): ByteSequence {
  const old = review(source, true, true, true);
  return ByteSequence.capture(build(old.count, old.prior[0]!, true, old.prior[1], old.previousCross,
    old.priorDots, old.previous, old.plan, old.beams, old.meters, old.pickupTicks, old.ending, old.repeats, old.jump,
    { ...old.directions, marks, hairpins }), limit);
}

/** Replace slurs, ornaments, fermatas, breaths and caesuras while retaining dynamics and playback notes. */
export function stageNotationPhrasing(source: Uint8Array, symbols: readonly (readonly [noteId: string, code: string])[],
  slurs: readonly (readonly [id: string, from: string, to: string, placement: "auto" | "above" | "below"])[]): ByteSequence {
  const old = review(source, true, true, true);
  return ByteSequence.capture(build(old.count, old.prior[0]!, true, old.prior[1], old.previousCross,
    old.priorDots, old.previous, old.plan, old.beams, old.meters, old.pickupTicks, old.ending, old.repeats, old.jump,
    { ...old.directions, symbols, slurs }), limit);
}

/** Replace ordered grace notes without moving or shortening the principal notes. */
export function stageNotationGraceNotes(source: Uint8Array, graces: readonly (readonly [id: string, principal: string,
  placement: "before" | "after", pitch: number, value: "quarter" | "eighth" | "16th" | "32nd", slash: boolean])[]): ByteSequence {
  const old = review(source, true, true, true);
  return ByteSequence.capture(build(old.count, old.prior[0]!, true, old.prior[1], old.previousCross,
    old.priorDots, old.previous, old.plan, old.beams, old.meters, old.pickupTicks, old.ending, old.repeats, old.jump,
    { ...old.directions, graces }), limit);
}

/** Replace courtesy accidentals on principal and grace notes without changing pitch. */
export function stageNotationCourtesyAccidentals(source: Uint8Array, courtesy: readonly (
  readonly [target: "note" | "grace", id: string, enclosure: "plain" | "parentheses" | "bracket"] |
  readonly [target: "tie", id: string, enclosure: "plain" | "parentheses" | "bracket", measure: number] |
  readonly [target: "tie", id: string, enclosure: "plain" | "parentheses" | "bracket", measure: number, offsetTicks: number])[]): ByteSequence {
  const old = review(source, true, true, true);
  return ByteSequence.capture(build(old.count, old.prior[0]!, true, old.prior[1], old.previousCross,
    old.priorDots, old.previous, old.plan, old.beams, old.meters, old.pickupTicks, old.ending, old.repeats, old.jump,
    { ...old.directions, courtesy }), limit);
}

/** Replace manual notation splits while keeping each playback note intact. */
export function stageNotationSplits(source: Uint8Array, splits: readonly (readonly [noteId: string, offsetTicks: number])[]): ByteSequence {
  const positions = new Set<string>();
  const old = review(source, true, true, true, positions);
  return ByteSequence.capture(build(old.count, old.prior[0]!, true, old.prior[1], old.previousCross,
    old.priorDots, old.previous, old.plan, { positions }, old.meters, old.pickupTicks, old.ending, old.repeats, old.jump,
    { ...old.directions, splits }), limit);
}

/** Replace written rest groups without changing playback notes. */
export function stageNotationRests(source: Uint8Array, rests: readonly (readonly [track: "melody" | "lower", measure: number, offsetTicks: number, durationTicks: number])[]): ByteSequence {
  const old = review(source, true, true, true);
  return ByteSequence.capture(build(old.count, old.prior[0]!, true, old.prior[1], old.previousCross,
    old.priorDots, old.previous, old.plan, old.beams, old.meters, old.pickupTicks, old.ending, old.repeats, old.jump,
    { ...old.directions, rests }), limit);
}

/** Replace multi-measure rest display ranges without removing measures or changing playback. */
export function stageNotationMultiMeasureRests(source: Uint8Array, ranges: readonly (readonly [startMeasure: number, endMeasureExclusive: number])[]): ByteSequence {
  const old = review(source, true, true, true);
  return ByteSequence.capture(build(old.count, old.prior[0]!, true, old.prior[1], old.previousCross,
    old.priorDots, old.previous, old.plan, old.beams, old.meters, old.pickupTicks, old.ending, old.repeats, old.jump,
    { ...old.directions, multiRests: ranges }), limit);
}

/** Read the validated multi-measure rest ranges for display in written order. */
export function readNotationMultiMeasureRests(source: Uint8Array, includeSuggestions = false): readonly (readonly [startMeasure: number, endMeasureExclusive: number])[] {
  if (typeof includeSuggestions !== "boolean") throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a boolean suggestion option.");
  const old = review(source, true, true, true);
  const saved = old.directions.multiRests;
  if (!includeSuggestions) return saved;
  const { blocked, boundaries } = multiRestLimits(old.notation as unknown as RestDisplaySource);
  const result = [...saved];
  for (const [a, b] of saved) for (let m = a; m < b; m++) blocked.add("bar:" + m);
  const stop = old.count - (old.ending.ticks ? 1 : 0);
  let start = old.pickupTicks ? 1 : 0;
  for (let m = start; m <= stop; m++) {
    const skip = blocked.has("bar:" + m);
    if (skip || boundaries.has(m) || m === stop) {
      if (m - start >= 2) result.push([start, m]);
      start = skip ? m + 1 : m;
    }
  }
  return result.sort((a, b) => a[0] - b[0]);
}

/** Export multi-measure rests for a selected edition and report display loss. */
export function exportNotationMultiMeasureRests(source: Uint8Array, target: "d6-113" | "ostf-6.0.0",
  allowDisplayLoss = false): readonly [ByteSequence | null, readonly string[]] {
  if ((target !== "d6-113" && target !== "ostf-6.0.0") || typeof allowDisplayLoss !== "boolean")
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a rest display target and boolean loss consent.");
  const old = review(source, true, true, true);
  if (!old.directions.multiRests.length || (target === "d6-113" && !old.directions.legacyRests))
    return [ByteSequence.capture(source, limit), []];
  if (target === "ostf-6.0.0")
    return [allowDisplayLoss ? stageNotationMultiMeasureRests(source, []) : null, ["OSTF.MULTI_MEASURE_REST_DISPLAY_LOSS"]];
  return [ByteSequence.capture(build(old.count, old.prior[0]!, true, old.prior[1], old.previousCross,
    old.priorDots, old.previous, old.plan, old.beams, old.meters, old.pickupTicks, old.ending, old.repeats, old.jump,
    { ...old.directions, legacyRests: false }), limit), []];
}
