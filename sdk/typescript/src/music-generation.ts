import { ByteSequence, type ArtifactIdentity } from "./index.js";
import { SdkError } from "./errors.js";
import { appendValidatedArrayMembers, parseJson } from "./json.js";
import { inspectEditionCore } from "./validation.js";

type Row = Record<string, unknown>;
type Range = Readonly<{ startTick: number; endTick: number }>;
type Pitch = Readonly<{ step: string; alter: number }>;

export interface HarmonyGenerationRequest {
  readonly id: string;
  readonly startTick: number;
  /** Tonic with explicit spelling, such as "C", "F#" or "Db". */
  readonly key: string;
  /** Defaults to major. Use "minor" for natural minor and "harmonic-minor" for a raised seventh. */
  readonly mode?: "major" | "minor" | "harmonic-minor";
  readonly protectedRanges?: readonly Range[];
  /** Optional ending. Tonic is I, dominant is V, and plagal requires IV to I. */
  readonly ending?: "tonic" | "dominant" | "plagal";
  /** Optional unsigned 32-bit seed for deterministic recipe selection. */
  readonly seed?: number;
}

export interface HarmonyGenerationContext {
  readonly baseIdentity: Readonly<ArtifactIdentity>;
  readonly key: string;
  readonly ppq: number;
  readonly startTick: number;
  readonly ticksPerBar: number;
  /** Meter of the four selected bars. Older candidates may omit this field. */
  readonly meter?: "3/4" | "4/4" | "6/8";
  readonly mode?: HarmonyGenerationRequest["mode"];
  readonly ending?: HarmonyGenerationRequest["ending"];
  readonly seed?: number;
}

export interface HarmonyProviderResult {
  readonly engineId: string;
  readonly engineVersion: string;
  /** Four diatonic triad degrees, in source-bar order. */
  readonly degrees: readonly number[];
}

export type HarmonyProvider = (context: HarmonyGenerationContext) => HarmonyProviderResult | Promise<HarmonyProviderResult>;

export interface HarmonyGeneratedChord {
  readonly id: string;
  readonly start: number;
  readonly duration: number;
  readonly label: string;
  readonly root: Pitch;
  readonly intervals: readonly number[];
}

export interface HarmonyCandidate {
  readonly requestId: string;
  readonly context: HarmonyGenerationContext;
  readonly provider: HarmonyProviderResult;
  readonly chords: readonly HarmonyGeneratedChord[];
}

type HarmonyMode = NonNullable<HarmonyGenerationRequest["mode"]>;
const minorKeys = new Set("Ab Eb Bb F C G D A E B F# C# G# D# A#".split(" "));
const harmonyModes = {
  major: { keys: new Set("Cb Gb Db Ab Eb Bb F C G D A E B F# C#".split(" ")),
    scale: [0, 2, 4, 5, 7, 9, 11] },
  minor: { keys: minorKeys,
    scale: [0, 2, 3, 5, 7, 8, 10] },
  "harmonic-minor": { keys: minorKeys,
    scale: [0, 2, 3, 5, 7, 8, 11] },
} as const;
const harmonyRecipes = {
  tonic: [[1, 4, 5, 1], [1, 2, 5, 1], [1, 6, 5, 1], [1, 6, 4, 1]],
  dominant: [[1, 6, 2, 5], [1, 4, 2, 5], [1, 6, 4, 5], [1, 2, 7, 5]],
  plagal: [[1, 6, 4, 1], [1, 2, 4, 1], [1, 5, 4, 1], [1, 3, 4, 1]],
} as const;
const steps = "CDEFGAB";
const natural = [0, 2, 4, 5, 7, 9, 11] as const;
const idPattern = /^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$(?![\s\S])/u;

function row(value: unknown): Row {
  if (!value || typeof value !== "object" || Array.isArray(value)) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a Score object.");
  }
  return value as Row;
}

function tick(value: unknown): value is number {
  return typeof value === "number" && Number.isSafeInteger(value) && value >= 0;
}

function harmonyBars(values: unknown[], ppq: number, start: number): {
  meter: NonNullable<HarmonyGenerationContext["meter"]>; ticksPerBar: number; endTick: number;
} {
  const spans: { at: number; width: number; numerator: number; denominator: number }[] = [];
  let selected = 0;
  for (const value of values) {
    const { at, numerator, denominator } = row(value);
    if (!tick(at) || !tick(numerator) || numerator < 1 || numerator > 64 || !tick(denominator) ||
        ![1, 2, 4, 8, 16, 32, 64].includes(denominator)) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Harmony meter declaration.");
    }
    const previous = spans.at(-1);
    const width = 4 * ppq * numerator / denominator;
    if ((previous ? at <= previous.at : at !== 0) ||
        (at <= start && (!Number.isInteger(width) || (previous && (at - previous.at) % previous.width !== 0)))) {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Harmony generation needs increasing meter changes on whole-bar boundaries.");
    }
    if (at <= start) selected = spans.length;
    spans.push({ at, width, numerator, denominator });
  }
  const span = spans[selected];
  const meter = span?.denominator === 4 && span.numerator === 3 ? "3/4"
    : span?.denominator === 4 && span.numerator === 4 ? "4/4"
    : span?.denominator === 8 && span.numerator === 6 ? "6/8" : undefined;
  if (!span || !meter) throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Harmony generation requires 3/4, 4/4 or 6/8 in the selection.");
  const endTick = start + 4 * span.width;
  if (!tick(endTick) || (start - span.at) % span.width !== 0) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected four complete bars within the Score timeline.");
  }
  if (spans[selected + 1] && spans[selected + 1]!.at < endTick) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "The four Harmony bars must stay in one meter span.");
  }
  return { meter, ticksPerBar: span.width, endTick };
}

function spelling(pitch: Pitch): string {
  return pitch.step + (pitch.alter < 0 ? "b" : "#").repeat(Math.abs(pitch.alter));
}

function scalePitch(key: string, degree: number, scale: readonly number[]): Pitch {
  const tonic = steps.indexOf(key[0]!);
  const alter = key.endsWith("b") ? -1 : key.endsWith("#") ? 1 : 0;
  const target = tonic + degree - 1;
  const step = target % steps.length;
  return Object.freeze({ step: steps[step]!,
    alter: natural[tonic]! + alter + scale[degree - 1]! - natural[step]! - (target >= steps.length ? 12 : 0) });
}

function validateKeyContext(root: Row, timeline: Row, tonic: Pitch, mode: HarmonyMode, start: number, end: number): void {
  const scale: readonly number[] = harmonyModes[mode].scale;
  const initial = row(root.song).key;
  const changed = timeline.keyChanges === undefined ? [] : timeline.keyChanges;
  if (!Array.isArray(changed) || changed.some(value => {
    const at = row(value).at;
    return !tick(at) || at === 0 || at < end;
  })) throw new SdkError("SDK.UNSUPPORTED_FORMAT", "The generation range and preceding context need a fixed key.");
  if (initial !== undefined && row(initial).state !== "unspecified") {
    const authored = row(initial);
    const keyMode = mode === "harmonic-minor" ? "minor" : mode;
    if (authored.state !== "tonal" || authored.mode !== keyMode ||
        row(authored.tonic).step !== tonic.step || row(authored.tonic).alter !== tonic.alter) {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "The requested key conflicts with the Score key.");
    }
  }
  for (const value of row(root.harmony).scales as unknown[]) {
    const entry = row(value);
    if (!tick(entry.start) || !tick(entry.duration) || entry.duration === 0 ||
        entry.duration > Number.MAX_SAFE_INTEGER - entry.start) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Scale range.");
    }
    if (entry.start >= end || entry.start + entry.duration <= start) continue;
    const intervals = entry.intervals;
    if (entry.targets !== undefined || row(entry.tonic).step !== tonic.step ||
        row(entry.tonic).alter !== tonic.alter || !Array.isArray(intervals) ||
        intervals.length !== scale.length || !scale.every(offset => intervals.includes(offset))) {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "The requested key conflicts with an active Scale or its scope.");
    }
  }
}

async function readContext(source: Uint8Array, request: HarmonyGenerationRequest, maxByteLength: number) {
  if (!request || typeof request.id !== "string" || request.id.length > 120 || !idPattern.test(request.id) ||
      !tick(request.startTick) || typeof request.key !== "string") {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a request ID, start Tick and spelled tonic.");
  }
  if (Object.keys(request).some(field => !["id", "startTick", "key", "protectedRanges", "ending", "mode", "seed"].includes(field))) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Unexpected Harmony request field.");
  }
  const { id, startTick, key, ending, seed, mode: suppliedMode } = request;
  const mode = suppliedMode === undefined ? "major" : suppliedMode;
  if ((mode !== "major" && mode !== "minor" && mode !== "harmonic-minor") || !harmonyModes[mode].keys.has(key)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a supported tonic in major, natural minor or harmonic minor.");
  }
  if (ending !== undefined && ending !== "tonic" && ending !== "dominant" && ending !== "plagal") {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a tonic, dominant or plagal Harmony ending.");
  }
  if (seed !== undefined && (!tick(seed) || seed > 0xffffffff)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Harmony seed must be an unsigned 32-bit integer.");
  }
  const protectedRanges = request.protectedRanges === undefined ? [] : request.protectedRanges;
  if (!Array.isArray(protectedRanges) || protectedRanges.length > 128) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected at most 128 protected Source Tick ranges.");
  }
  const original = ByteSequence.capture(source, maxByteLength);
  const bytes = original.copyBytes();
  const inspection = inspectEditionCore(original);
  if (inspection.version !== "6.0.0") throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected Core 6.0.0.");
  const { ppq } = inspection;
  const root = row(parseJson(bytes));
  const timeline = row(root.timeline);
  const { meter, ticksPerBar, endTick } = harmonyBars(timeline.meterChanges as unknown[], ppq, startTick);
  if (timeline.duration !== undefined && (!tick(timeline.duration) || endTick > timeline.duration)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected four complete bars within the Score timeline.");
  }
  for (const value of protectedRanges) {
    if (!value || !tick(value.startTick) || !tick(value.endTick) || value.endTick <= value.startTick ||
        Object.keys(value).length !== 2) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Invalid protected Source Tick range.");
    }
    if (value.startTick < endTick && startTick < value.endTick) {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "The generation range intersects protected material.");
    }
  }
  validateKeyContext(root, timeline, scalePitch(key, 1, harmonyModes[mode].scale), mode, startTick, endTick);
  const ids = new Set<string>();
  for (const value of row(root.harmony).chords as unknown[]) {
    const chord = row(value);
    if (typeof chord.id !== "string" || !idPattern.test(chord.id) || ids.has(chord.id) ||
        !tick(chord.start) || !tick(chord.duration) || chord.duration === 0 ||
        chord.duration > Number.MAX_SAFE_INTEGER - chord.start) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid or duplicate Chord placement.");
    }
    ids.add(chord.id);
    if (chord.start < endTick && startTick < chord.start + chord.duration) {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "The generation range already contains Harmony Chords.");
    }
  }
  const context = Object.freeze({ baseIdentity: await original.identify(), key, ppq, startTick, ticksPerBar, meter,
    ...(ending === undefined ? {} : { ending }), ...(suppliedMode === undefined ? {} : { mode }),
    ...(seed === undefined ? {} : { seed: seed >>> 0 }) });
  return { id, original, bytes, root, context, ids };
}

function candidateFrom(prepared: Awaited<ReturnType<typeof readContext>>, result: HarmonyProviderResult): HarmonyCandidate {
  if (!result || typeof result.engineId !== "string" || !idPattern.test(result.engineId) ||
      typeof result.engineVersion !== "string" || !idPattern.test(result.engineVersion) ||
      !Array.isArray(result.degrees) || result.degrees.length !== 4) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Harmony provider result.");
  }
  const degrees = [...result.degrees];
  if (!degrees.every(degree => Number.isInteger(degree) && degree >= 1 && degree <= 7)) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected four numbered diatonic degrees.");
  }
  const { context } = prepared;
  const scale = harmonyModes[context.mode ?? "major"].scale;
  if (context.ending !== undefined && degrees[3] !== (context.ending === "dominant" ? 5 : 1)) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "The Harmony candidate does not end on the requested degree.");
  }
  if (context.ending === "plagal" && degrees[2] !== 4) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "A plagal Harmony ending requires degree four before the tonic.");
  }
  const chords = degrees.map((degree, bar) => {
    const id = `${prepared.id}.chord.${bar + 1}`;
    if (prepared.ids.has(id)) throw new SdkError("SDK.INVALID_ARGUMENT", "A generated Chord ID already exists.");
    const root = scalePitch(context.key, degree, scale);
    const interval = (stepsAboveRoot: number) => {
      const index = degree - 1 + stepsAboveRoot;
      return scale[index % 7]! + 12 * Math.floor(index / 7) - scale[degree - 1]!;
    };
    const intervals = Object.freeze([0, interval(2), interval(4)]);
    const suffix = intervals[2] === 8 ? "aug" : intervals[2] === 6 ? "dim" : intervals[1] === 3 ? "m" : "";
    return Object.freeze({ id, start: context.startTick + bar * context.ticksPerBar, duration: context.ticksPerBar,
      label: spelling(root) + suffix, root, intervals });
  });
  return Object.freeze({ requestId: prepared.id, context,
    provider: Object.freeze({ engineId: result.engineId, engineVersion: result.engineVersion, degrees: Object.freeze(degrees) }),
    chords: Object.freeze(chords) });
}

/** Propose four Chords from a standalone Core using the offline recipe or an injected provider. */
export async function generateHarmony(source: Uint8Array, request: HarmonyGenerationRequest, maxByteLength: number,
  provider?: HarmonyProvider): Promise<HarmonyCandidate> {
  const prepared = await readContext(source, request, maxByteLength);
  const { ending, seed } = prepared.context;
  // Fold the seed's upper bits into the lower bits and take the top two bits of a 32-bit product.
  const index = seed === undefined ? 0 : Math.imul(seed ^ (seed >>> 16), 0x9e3779b9) >>> 30;
  const result = provider ? await provider(prepared.context) :
    { engineId: "org.ostf.harmony.diatonic", engineVersion: seed === undefined ? "1" : "2",
      degrees: harmonyRecipes[ending ?? "tonic"][index]! };
  return candidateFrom(prepared, result);
}

/** Revalidate a candidate against the exact authorized Core and return a new Score for review. */
export async function materializeHarmonyCandidate(source: Uint8Array, request: HarmonyGenerationRequest,
  candidate: HarmonyCandidate, maxByteLength: number) {
  const prepared = await readContext(source, request, maxByteLength);
  const identity = prepared.context.baseIdentity;
  const base = candidate?.context?.baseIdentity;
  if (!base || base.sha256 !== identity.sha256 || base.byteLength !== identity.byteLength) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Core bytes changed since Harmony generation.");
  }
  const expected = candidateFrom(prepared, candidate.provider);
  const context = candidate.context;
  if (candidate.requestId !== expected.requestId || context.key !== expected.context.key ||
      context.startTick !== expected.context.startTick || context.ppq !== expected.context.ppq ||
      context.ticksPerBar !== expected.context.ticksPerBar || context.ending !== expected.context.ending ||
      (context.meter !== undefined && context.meter !== expected.context.meter) ||
      context.mode !== expected.context.mode || context.seed !== expected.context.seed ||
      !Array.isArray(candidate.chords) || candidate.chords.length !== expected.chords.length ||
      expected.chords.some((chord, i) => {
        const actual = candidate.chords[i];
        return !actual || Object.keys(actual).length !== 6 || actual.id !== chord.id ||
          actual.start !== chord.start || actual.duration !== chord.duration || actual.label !== chord.label ||
          !actual.root || Object.keys(actual.root).length !== 2 || actual.root.step !== chord.root.step ||
          actual.root.alter !== chord.root.alter || !Array.isArray(actual.intervals) ||
          actual.intervals.length !== 3 || chord.intervals.some((value, index) => actual.intervals[index] !== value);
      })) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Harmony candidate differs from the requested Score change.");
  }
  if (["generation", "extensions"].some(field => Object.hasOwn(prepared.root, field))) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Harmony changes require review of the existing Score dependencies.");
  }
  const output = appendValidatedArrayMembers(prepared.bytes, ["harmony", "chords"], expected.chords, maxByteLength);
  return Object.freeze({ original: prepared.original, output, inspection: inspectEditionCore(output), candidate: expected });
}
