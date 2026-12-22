import { ByteSequence, type ArtifactIdentity } from "./index.js";
import { equalJson, prependValidatedNestedArrayJson, scopedDecimalReader } from "./json.js";
import { MusicXmlTempoError, musicXmlCoreLimit as coreLimit, musicXmlSourceLimit as xmlLimit,
  positiveDecimal } from "./musicxml-tempo.js";
import { inspectMusicXmlInitialTempoBytes } from "./musicxml-xml.js";
import { inspectNativeCoreCandidate } from "./validation.js";

const notationId = /^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}(?![\s\S])/u;
const sha256 = /^[0-9a-f]{64}(?![\s\S])/u;
type Ratio = readonly [bigint, bigint];
type Row = Record<string, unknown>;
type Anchor = { measureId?: string; eventId?: string; edge?: string; offsetQuarter?: { numerator: number } };
type Notation = {
  id: string;
  measures: { id: string; order: number }[];
  events: { id: string; measureId: string; offsetQuarter: { numerator: number }; durationQuarter: { numerator: number } }[];
  marks?: (Row & { id: string; kind: string; anchor: Anchor; tempo?: Row })[];
};
/** Notation IDs used to map or insert a printed opening tempo mark. */
export interface MusicXmlTempoOptions {
  readonly measureId?: string;
  readonly markId?: string;
}

/** The reviewed XML and Core identities and the caller's omission policy. */
export interface MusicXmlTempoStageOptions extends MusicXmlTempoOptions {
  readonly expectedSourceSha256: string;
  readonly expectedBaseSha256: string;
  readonly allowOmissions?: boolean;
}

/** Review data and exact identities for the two opening tempo inputs. */
export type MusicXmlInitialTempoPreview = ReturnType<typeof preview> & {
  readonly baseSha256: string;
  readonly sourceSha256: string;
};

type TempoReport = {
  readonly scope: "opening-tempo";
  readonly policy: "strict" | "allow-loss";
  readonly source: ArtifactIdentity & { readonly format: "MusicXML"; readonly version: "4.0" };
  readonly base: CoreIdentity;
  readonly losses: ReturnType<typeof inspectMusicXmlInitialTempoBytes>["diagnostics"];
};
type CoreIdentity = ArtifactIdentity & { readonly format: "OSTF"; readonly version: "6.0.0" };

/** A staged opening tempo candidate or a strict refusal with omission locations. */
export type MusicXmlTempoResult =
  | { readonly status: "complete" | "partial"; readonly candidate: ByteSequence;
      readonly report: TempoReport & { readonly output: CoreIdentity } }
  | { readonly status: "rejected"; readonly candidate?: never; readonly report: TempoReport };

function fail(code: string, message: string): never {
  throw new MusicXmlTempoError(code, message);
}

function inputs(xml: Uint8Array, score: Uint8Array, options: MusicXmlTempoOptions) {
  if (!(xml instanceof Uint8Array) || !(score instanceof Uint8Array)) {
    fail("invalid-input", "Expected MusicXML and Core Uint8Array inputs.");
  }
  const { measureId, markId } = options;
  if ([measureId, markId].some(value => value !== undefined && typeof value !== "string")) {
    fail("invalid-input", "Specify the measure and mark IDs as strings.");
  }
  if (xml.byteLength > xmlLimit || score.byteLength > coreLimit) {
    fail("input-limit", "The MusicXML or Core input exceeds the preview limits.");
  }
  return {
    source: ByteSequence.capture(xml, xmlLimit), base: ByteSequence.capture(score, coreLimit),
    measureId, markId,
  };
}

function exactBpm([numerator, denominator]: Ratio) {
  if (numerator <= 0n || numerator > BigInt(Number.MAX_SAFE_INTEGER) * denominator) {
    fail("tempo-out-of-range", "The tempo is outside the Core reader's numeric range.");
  }
  // The XML reader only produces finite decimals, including dotted-beat fractions.
  let scaled = numerator;
  let places = 0;
  while (scaled % denominator !== 0n) {
    scaled *= 10n;
    places++;
  }
  const digits = (scaled / denominator).toString().padStart(places + 1, "0");
  const decimal = places === 0 ? digits : digits.slice(0, -places) + "." + digits.slice(-places);
  const approximate = Number(decimal);
  if (approximate === 0 || (Number.isInteger(approximate) && BigInt(approximate) * denominator !== numerator)) {
    fail("tempo-out-of-range", "The Core reader would round this tempo to an integer.");
  }
  return decimal;
}

function equalRatio(left: Ratio, right: Ratio): boolean {
  return left[0] * right[1] === right[0] * left[1];
}

function planPlayback(changes: Row[], exact: ReturnType<typeof scopedDecimalReader>, selected: string) {
  const [numerator, denominator = "1"] = selected.split("/");
  const desired = [BigInt(numerator!), BigInt(denominator)] as const;
  const bpmDecimal = exactBpm(desired);
  if (desired[0] > 1000n * desired[1]) {
    fail("tempo-out-of-range", "Core playback tempo cannot exceed 1000 BPM.");
  }
  if (changes.some(row => !row || typeof row !== "object" || !Number.isInteger(row.at) || Number(row.at) < 0)) {
    fail("invalid-tempo-map", "Existing tempo events need nonnegative integer source ticks.");
  }
  if (changes.some(row => typeof row.bpm !== "number" || !(row.bpm > 0 && row.bpm <= 1000))) {
    fail("invalid-tempo-map", "Each saved playback tempo must be above 0 and at most 1000 BPM.");
  }
  const origin = changes.map((row, index) => ({ row, index })).filter(({ row }) => row.at === 0);
  if (origin.length > 1) fail("playback-conflict", "The score already has multiple tempo changes at tick 0.");
  const first = origin[0];
  if (first) {
    if (!equalRatio(exact.ratio(["timeline", "tempoChanges", first.index, "bpm"]), desired)) {
      fail("playback-conflict", "The saved tempo at tick 0 differs from the MusicXML playback value.");
    }
  }
  return { action: first ? "reuse" as const : "insert" as const, at: 0, bpmDecimal };
}

function atMeasureOpening(anchor: Anchor, measureId: string, events: ReadonlyMap<string, Notation["events"][number]>): boolean {
  if (anchor.eventId !== undefined) {
    const event = events.get(anchor.eventId);
    return event?.measureId === measureId && event.offsetQuarter.numerator === 0 &&
      (anchor.edge === "start" || event.durationQuarter.numerator === 0);
  }
  return anchor.measureId === measureId && anchor.offsetQuarter?.numerator === 0;
}

function planNotation(
  notation: Notation | undefined, exact: ReturnType<typeof scopedDecimalReader>,
  printed: ReturnType<typeof inspectMusicXmlInitialTempoBytes>["timing"]["printedMark"],
  measureId: string | undefined, markId: string | undefined,
) {
  if (!printed) return { action: "none" as const };
  if (!notation || !measureId || notation.measures.find(row => row.id === measureId)?.order !== 0) {
    fail("target-measure", "Specify the existing Notation measure ID at order 0 in the mapped part.");
  }
  const value = positiveDecimal(printed.perMinute, "unsupported-metronome");
  const desired = [value.numerator, value.denominator] as const;
  const perMinuteDecimal = exactBpm(desired);
  const anchor = { measureId, offsetQuarter: { numerator: 0, denominator: 1 } };
  const events = new Map(notation.events.map(event => [event.id, event]));
  const matches = (notation.marks ?? []).map((mark, index) => ({ mark, index }))
    .filter(({ mark }) => mark.kind === "tempo" && atMeasureOpening(mark.anchor, measureId, events));
  if (matches.length > 1) fail("notation-conflict", "Multiple existing tempo marks occur at the target opening.");
  const first = matches[0];
  if (first) {
    const { mark, index } = first;
    const { perMinute, ...tempo } = mark.tempo ?? {};
    if (!equalJson(mark.anchor, anchor) || mark.code !== "ostf:metronome" ||
        !equalJson(tempo, { beatType: printed.beatType, dots: printed.dots }) ||
        typeof perMinute !== "number" || !equalRatio(exact.ratio(["notation", "marks", index, "tempo", "perMinute"]), desired) ||
        (Object.hasOwn(mark, "visible") && mark.visible !== true) ||
        ["partId", "staffId", "voiceId"].some(key => Object.hasOwn(mark, key))) {
      fail("notation-conflict", "An existing mark at the target opening is different or differently scoped.");
    }
    return { action: "reuse" as const, markId: mark.id, anchor };
  }
  if (!markId || !notationId.test(markId)) fail("mark-id", "Supply a valid ID for the new Notation mark.");
  if (notation.id === markId || Object.values(notation).some(value => Array.isArray(value) &&
      value.some(row => row && typeof row === "object" && row.id === markId))) {
    fail("mark-id-conflict", "The requested ID is already in use in Notation.");
  }
  return {
    action: "insert" as const, markId, anchor, code: "ostf:metronome", kind: "tempo",
    tempo: { beatType: printed.beatType, dots: printed.dots, perMinuteDecimal },
  };
}

function preview(xml: Uint8Array, score: Uint8Array, measureId: string | undefined, markId: string | undefined) {
  const { timing: source, diagnostics } = inspectMusicXmlInitialTempoBytes(xml);
  inspectNativeCoreCandidate(score, coreLimit);
  const exact = scopedDecimalReader(score);
  const core = exact.value as { timeline: { tempoChanges: Row[] }; notation?: Notation };
  return {
    source, diagnostics, playback: planPlayback(core.timeline.tempoChanges, exact, source.selectedQuarterBpm),
    notation: planNotation(core.notation, exact, source.printedMark, measureId, markId),
  };
}

/** Preview a MusicXML 4.0 opening tempo edit against OSTF Core 6.0.0. */
export async function previewMusicXmlInitialTempo(
  xml: Uint8Array, score: Uint8Array, options: MusicXmlTempoOptions = {},
): Promise<MusicXmlInitialTempoPreview> {
  const { source, base, measureId, markId } = inputs(xml, score, options);
  const plan = preview(source.copyBytes(), base.copyBytes(), measureId, markId);
  const [sourceIdentity, baseIdentity] = await Promise.all([source.identify(), base.identify()]);
  return { baseSha256: baseIdentity.sha256, sourceSha256: sourceIdentity.sha256, ...plan };
}

/** Stage the reviewed opening tempo edit, refusing reported omissions by default. */
export async function stageMusicXmlInitialTempo(
  xml: Uint8Array, score: Uint8Array, options: MusicXmlTempoStageOptions,
): Promise<MusicXmlTempoResult> {
  const { source, base, measureId, markId } = inputs(xml, score, options);
  const { expectedSourceSha256, expectedBaseSha256, allowOmissions = false } = options;
  if ([expectedSourceSha256, expectedBaseSha256].some(value => typeof value !== "string" || !sha256.test(value))) {
    fail("invalid-input", "Use the lowercase SHA-256 values from the preview.");
  }
  if (typeof allowOmissions !== "boolean") fail("invalid-omission-policy", "Specify a boolean for the omission policy.");
  const [sourceIdentity, baseIdentity] = await Promise.all([source.identify(), base.identify()]);
  if (sourceIdentity.sha256 !== expectedSourceSha256) fail("source-changed", "The MusicXML bytes changed after the preview.");
  if (baseIdentity.sha256 !== expectedBaseSha256) fail("base-changed", "The Core bytes changed after the preview.");
  const xmlBytes = source.copyBytes();
  const baseBytes = base.copyBytes();
  const plan = preview(xmlBytes, baseBytes, measureId, markId);
  const report: TempoReport = {
    scope: "opening-tempo", policy: allowOmissions ? "allow-loss" : "strict",
    source: { format: "MusicXML", version: "4.0", ...sourceIdentity },
    base: { format: "OSTF", version: "6.0.0", ...baseIdentity }, losses: plan.diagnostics,
  };
  if (plan.diagnostics.length && !allowOmissions) return { status: "rejected" as const, report };
  let candidate = base;
  if (plan.playback.action === "insert") {
    candidate = prependValidatedNestedArrayJson(baseBytes, "timeline", "tempoChanges",
      '{"at":0,"bpm":' + plan.playback.bpmDecimal + "}", coreLimit);
  }
  const notation = plan.notation;
  if (notation.action === "insert") {
    const before = candidate.copyBytes();
    const core = scopedDecimalReader(before).value as { notation: Notation };
    const { kind, code, anchor, markId: id, tempo } = notation;
    const fields = JSON.stringify({ kind, code, anchor, id }).slice(0, -1);
    const printed = JSON.stringify({ beatType: tempo.beatType, dots: tempo.dots }).slice(0, -1);
    candidate = prependValidatedNestedArrayJson(before, "notation", "marks",
      fields + ',"tempo":' + printed + ',"perMinute":' + tempo.perMinuteDecimal + "}}",
      coreLimit, core.notation.marks !== undefined);
  }
  if (candidate !== base) {
    const reopened = preview(xmlBytes, candidate.copyBytes(), measureId, undefined);
    if (reopened.playback.action !== "reuse" || reopened.notation.action === "insert" ||
        ("markId" in reopened.notation ? reopened.notation.markId : undefined) !==
        ("markId" in notation ? notation.markId : undefined)) {
      fail("candidate-mismatch", "The reopened Core did not retain the staged tempo and mark.");
    }
  }
  return {
    status: plan.diagnostics.length ? "partial" as const : "complete" as const, candidate,
    report: { ...report, output: { format: "OSTF", version: "6.0.0", ...await candidate.identify() } },
  };
}
