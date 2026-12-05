import { ByteSequence, type ArtifactIdentity } from "./index.js";
import { SdkError } from "./errors.js";
import { appendValidatedArrayMembers, equalJson, parseJson } from "./json.js";
import { inspectEditionCore, readCoreNoteWindow } from "./validation.js";

type Row = Record<string, unknown>;
type ClipPart = "Melody" | "Bass" | "Rhythm";

export interface MelodyGenerationRequest {
  readonly id: string;
  readonly trackId: string;
  readonly clipId: string;
  readonly startTick: number;
  readonly rootPitch: number;
  readonly velocity?: number;
  readonly protectedRanges?: readonly Readonly<{ startTick: number; endTick: number }>[];
}

export type ClipGenerationRequest = Omit<MelodyGenerationRequest, "rootPitch">;

export interface MelodyGenerationContext {
  readonly baseIdentity: Readonly<ArtifactIdentity>;
  readonly trackId: string;
  readonly clipId: string;
  readonly startTick: number;
  readonly clipStartTick: number;
  readonly ppq: number;
  readonly chordPitches: readonly number[];
  /** Two dotted-quarter beats in 6/8, or three quarter beats in 3/4. Omission means four quarter beats. */
  readonly beatsPerBar?: 2 | 3;
  /** Present for fixed compound meter. */
  readonly meter?: "6/8";
  /** Dotted-quarter duration in Source Ticks for 6/8. Otherwise use ppq. */
  readonly beatTicks?: number;
}

export interface MelodyProviderResult {
  readonly engineId: string;
  readonly engineVersion: string;
  /** One index into chordPitches per beat. */
  readonly pitchIndices: readonly number[];
}

export type MelodyProvider = (context: MelodyGenerationContext) => MelodyProviderResult | Promise<MelodyProviderResult>;

export interface MelodyGeneratedNote {
  readonly id: string;
  /** Clip-local Tick. */
  readonly start: number;
  readonly duration: number;
  readonly pitch: number;
  readonly velocity?: number;
}

export interface MelodyCandidate {
  readonly requestId: string;
  readonly context: MelodyGenerationContext;
  readonly provider: MelodyProviderResult;
  readonly notes: readonly MelodyGeneratedNote[];
}

const idPattern = /^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$(?![\s\S])/u;
const requestFields = new Set(["id", "trackId", "clipId", "startTick", "rootPitch", "velocity", "protectedRanges"]);
const naturalPitches = new Map([["C", 0], ["D", 2], ["E", 4], ["F", 5], ["G", 7], ["A", 9], ["B", 11]]);
const triads = new Set(["0,3,6", "0,3,7", "0,4,7", "0,4,8"]);

function row(value: unknown): Row {
  if (!value || typeof value !== "object" || Array.isArray(value)) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected an object in the Clip generation source.");
  }
  return value as Row;
}

function rows(value: unknown): Row[] {
  if (!Array.isArray(value)) throw new SdkError("SDK.INVALID_STRUCTURE", "Expected an array in the Clip generation source.");
  return value.map(row);
}

function tick(value: unknown): value is number {
  return typeof value === "number" && Number.isSafeInteger(value) && value >= 0;
}

function range(value: Row): readonly [number, number] {
  const {start, duration} = value;
  if (!tick(start) || !tick(duration) || duration === 0 || duration > Number.MAX_SAFE_INTEGER - start) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Clip or Chord time range.");
  }
  return [start, start + duration];
}

function resolve(array: Row[], id: string, label: string, part: ClipPart): number {
  const index = array.findIndex(value => value.id === id);
  if (index === -1) throw new SdkError("SDK.UNRESOLVED_RESOURCE", `${part} ${label} does not resolve.`);
  if (array.some((value, otherIndex) => otherIndex !== index && value.id === id)) {
    throw new SdkError("SDK.INVALID_STRUCTURE", `Duplicate ${part} ${label} ID.`);
  }
  return index;
}

function chordPitches(harmony: Row, start: number, end: number, rootPitch: number, part: "Melody" | "Bass"): readonly number[] {
  const active = rows(harmony.chords).filter(chord => {
    const bounds = range(chord);
    return bounds[0] < end && start < bounds[1];
  });
  if (active.length !== 1) throw new SdkError("SDK.UNSUPPORTED_FORMAT", `One Chord must cover the ${part} bar.`);
  const chord = active[0]!;
  const bounds = range(chord);
  const intervals = chord.intervals;
  if (bounds[0] > start || bounds[1] < end || chord.root === undefined ||
      !Array.isArray(intervals) || intervals.length !== 3 || !intervals.every(tick) || !triads.has(intervals.join(","))) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", `${part} requires one structured triad over the complete bar.`);
  }
  const root = row(chord.root);
  const pitchClass = naturalPitches.get(root.step as string);
  const alter = root.alter;
  if (pitchClass === undefined || typeof alter !== "number" || !Number.isInteger(alter) || Math.abs(alter) > 2 ||
      (pitchClass + alter + 12) % 12 !== rootPitch % 12 || rootPitch + intervals[2]! > 127) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "The MIDI root pitch must fit the Chord and leave room for its triad.");
  }
  return Object.freeze(intervals.map(offset => rootPitch + offset));
}

export async function prepareClipGenerationScope(source: Uint8Array, request: ClipGenerationRequest, maxByteLength: number,
  part: ClipPart, notesInBar: (quarterUnits: 3 | 4, compoundMeter: boolean) => number,
  expected?: Readonly<ArtifactIdentity>, allowedFields = requestFields) {
  if (!request || typeof request.id !== "string" || request.id.length > 120 || !idPattern.test(request.id) ||
      typeof request.trackId !== "string" || !request.trackId || typeof request.clipId !== "string" || !request.clipId ||
      !tick(request.startTick) ||
      (request.velocity !== undefined && (!tick(request.velocity) || request.velocity < 1 || request.velocity > 127))) {
    throw new SdkError("SDK.INVALID_ARGUMENT", `Invalid ${part} request ID, target, timing, pitch or velocity.`);
  }
  if (Object.keys(request).some(field => !allowedFields.has(field))) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", `Unexpected ${part} request field.`);
  }
  const {id, trackId, clipId, startTick, velocity} = request;
  const suppliedRanges = request.protectedRanges === undefined ? [] : request.protectedRanges;
  if (!Array.isArray(suppliedRanges) || suppliedRanges.length > 128) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected at most 128 protected Source Tick ranges.");
  }
  const protectedRanges = [...suppliedRanges].map(value => {
    if (!value || !tick(value.startTick) || !tick(value.endTick) || value.endTick <= value.startTick ||
        Object.keys(value).length !== 2) {
      throw new SdkError("SDK.INVALID_ARGUMENT", `Invalid protected ${part} range.`);
    }
    return {startTick: value.startTick, endTick: value.endTick};
  });
  const original = ByteSequence.capture(source, maxByteLength);
  const identity = await original.identify();
  if (expected !== undefined && !equalJson(expected, identity)) {
    throw new SdkError("SDK.STALE_ARTIFACT", `Core bytes changed since ${part} generation.`);
  }
  const input = original.copyBytes();
  const inspection = inspectEditionCore(original);
  if (inspection.version !== "6.0.0") throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected Core 6.0.0.");
  const {ppq} = inspection;
  const root = row(parseJson(input));
  const timeline = row(root.timeline);
  const meters = rows(timeline.meterChanges);
  const meter = meters.length === 1 ? meters[0]! : {};
  const compoundMeter = part !== "Bass" && meter.denominator === 8 && meter.numerator === 6;
  const beats = compoundMeter ? 3 : meter.numerator;
  if (meter.at !== 0 || (!compoundMeter && meter.denominator !== 4) || (beats !== 3 && beats !== 4)) {
    const supported = part === "Bass" ? "3/4 or 4/4" : "3/4, 4/4 or 6/8";
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", `${part} generation requires fixed ${supported}.`);
  }
  if (part === "Melody" && compoundMeter && ppq % 2 !== 0) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "6/8 Melody requires integer dotted-quarter ticks.");
  }
  const ticksPerBar = beats * ppq;
  const end = startTick + ticksPerBar;
  if (!tick(end) || startTick % ticksPerBar !== 0 ||
      (timeline.duration !== undefined && (!tick(timeline.duration) || end > timeline.duration))) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected one complete bar within the Score timeline.");
  }
  if (protectedRanges.some(value => value.startTick < end && startTick < value.endTick)) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", `The ${part} bar intersects protected material.`);
  }
  if (["clipChoices", "takeGroups", "generation", "extensions"].some(field => Object.hasOwn(root, field))) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", `${part} generation requires separate review of Score dependencies.`);
  }
  const tracks = rows(root.tracks);
  const trackIndex = resolve(tracks, trackId, "Track", part);
  const track = tracks[trackIndex]!;
  const clips = rows(track.clips);
  const clipIndex = resolve(clips, clipId, "Clip", part);
  const clip = clips[clipIndex]!;
  const [clipStartTick, clipEnd] = range(clip);
  const trackType = part === "Rhythm" ? "drum" : "melodic";
  if (track.trackType !== trackType || track.enabled === false || clip.enabled === false ||
      clipStartTick > startTick || clipEnd < end || rows(clip.notes).length) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", `Expected an enabled empty Clip in an enabled ${trackType} Track spanning the bar.`);
  }
  // Check all authored note gates, including temporarily disabled Notes.
  readCoreNoteWindow(input, startTick, startTick, maxByteLength, input.byteLength, trackId);
  const noteIds = Array.from({length: notesInBar(beats, compoundMeter)}, (_, index) => `${id}.note.${index + 1}`);
  const authoredIds = new Set<unknown>();
  for (const owner of tracks) {
    for (const existing of rows(owner.clips)) {
      for (const note of rows(existing.notes)) {
        if (noteIds.includes(note.id as string)) throw new SdkError("SDK.INVALID_ARGUMENT", "A generated Note ID already exists.");
        if (part === "Rhythm") authoredIds.add(note.id);
        const noteStart = (existing.start as number) + (note.start as number);
        if (owner === track && noteStart < end && startTick < noteStart + (note.duration as number)) {
          throw new SdkError("SDK.UNSUPPORTED_FORMAT", `The target Track has a Note in the ${part} bar.`);
        }
      }
    }
  }
  const context = Object.freeze({baseIdentity: identity, trackId, clipId, startTick, clipStartTick, ppq});
  return {id, velocity, context, original, input, trackIndex, clipIndex, noteIds, authoredIds, root, track, beats, end,
    compoundMeter};
}

export async function prepareClipNoteGeneration(source: Uint8Array, request: MelodyGenerationRequest, maxByteLength: number,
  part: "Melody" | "Bass", notesInBar: (quarterUnits: 3 | 4, compoundMeter: boolean) => number,
  expected?: Readonly<ArtifactIdentity>) {
  if (!request || !tick(request.rootPitch) || request.rootPitch > 127) {
    throw new SdkError("SDK.INVALID_ARGUMENT", `Invalid ${part} request ID, target, timing, pitch or velocity.`);
  }
  const {rootPitch} = request;
  const scope = await prepareClipGenerationScope(source, request, maxByteLength, part, notesInBar, expected);
  const {context, root} = scope;
  const pitches = chordPitches(row(root.harmony), context.startTick, scope.end, rootPitch, part);
  const beatsPerBar = scope.beats === 3 && !scope.compoundMeter ? {beatsPerBar: 3 as const} : {};
  return {...scope, context: Object.freeze({...context, chordPitches: pitches, ...beatsPerBar})};
}

async function prepareMelody(source: Uint8Array, request: MelodyGenerationRequest, maxByteLength: number,
  expected?: Readonly<ArtifactIdentity>) {
  const scope = await prepareClipNoteGeneration(source, request, maxByteLength, "Melody",
    (quarterUnits, compoundMeter) => compoundMeter ? 2 : quarterUnits, expected);
  const context: MelodyGenerationContext = scope.compoundMeter ? Object.freeze({...scope.context,
    beatsPerBar: 2, meter: "6/8", beatTicks: scope.context.ppq * 3 / 2}) : scope.context;
  return {...scope, context};
}

function candidateFrom(scope: Awaited<ReturnType<typeof prepareMelody>>, value: MelodyProviderResult): MelodyCandidate {
  if (!value || typeof value.engineId !== "string" || !idPattern.test(value.engineId) ||
      typeof value.engineVersion !== "string" || !idPattern.test(value.engineVersion) ||
      !Array.isArray(value.pitchIndices) || value.pitchIndices.length !== scope.noteIds.length) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Melody provider result.");
  }
  const pitchIndices = [...value.pitchIndices];
  if (!pitchIndices.every(index => tick(index) && index < 3)) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected one choice from the authorized Chord pitches per beat.");
  }
  const {context, velocity} = scope;
  const offset = context.startTick - context.clipStartTick;
  const beatTicks = context.beatTicks ?? context.ppq;
  const notes = pitchIndices.map((pitchIndex, beat) => Object.freeze({id: scope.noteIds[beat]!,
    start: offset + beat * beatTicks, duration: beatTicks, pitch: context.chordPitches[pitchIndex]!,
    ...(velocity === undefined ? {} : {velocity})}));
  const provider = Object.freeze({engineId: value.engineId, engineVersion: value.engineVersion,
    pitchIndices: Object.freeze(pitchIndices)});
  return Object.freeze({requestId: scope.id, context, provider, notes: Object.freeze(notes)});
}

/** Propose one Note per beat within one existing empty melodic Clip in fixed 3/4, 4/4 or 6/8. */
export async function generateMelody(source: Uint8Array, request: MelodyGenerationRequest, maxByteLength: number,
  provider?: MelodyProvider): Promise<MelodyCandidate> {
  const scope = await prepareMelody(source, request, maxByteLength);
  const choices = provider ? await provider(scope.context) :
    {engineId: scope.compoundMeter ? "org.ostf.melody.compound" : "org.ostf.melody.triad", engineVersion: "1",
      pitchIndices: scope.compoundMeter ? [0, 2] : [0, 1, 2, 1].slice(0, scope.beats)};
  return candidateFrom(scope, choices);
}

export async function verifyMelodyCandidate(source: Uint8Array, request: MelodyGenerationRequest,
  candidate: MelodyCandidate, maxByteLength: number) {
  const identity = candidate?.context?.baseIdentity;
  if (!identity) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Core bytes changed since Melody generation.");
  }
  const scope = await prepareMelody(source, request, maxByteLength, identity);
  const expected = candidateFrom(scope, candidate.provider);
  if (!equalJson(candidate, expected)) throw new SdkError("SDK.INVALID_STRUCTURE", "Melody candidate exceeds its authorized change.");
  const path = ["tracks", scope.trackIndex, "clips", scope.clipIndex, "notes"];
  return {original: scope.original, input: scope.input, path, candidate: expected};
}

/** Recheck the candidate and return a separate Core with only the scoped Notes inserted. */
export async function materializeMelodyCandidate(source: Uint8Array, request: MelodyGenerationRequest,
  candidate: MelodyCandidate, maxByteLength: number) {
  const edit = await verifyMelodyCandidate(source, request, candidate, maxByteLength);
  const output = appendValidatedArrayMembers(edit.input, edit.path, edit.candidate.notes, maxByteLength);
  return Object.freeze({original: edit.original, output, inspection: inspectEditionCore(output), candidate: edit.candidate});
}
