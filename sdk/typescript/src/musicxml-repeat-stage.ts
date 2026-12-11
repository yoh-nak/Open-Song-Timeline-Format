import { ByteSequence, type ArtifactIdentity } from "./index.js";
import { appendValidatedRootArrayMember, equalJson, parseJson } from "./json.js";
import { readMusicXmlRepeatTiming } from "./musicxml-repeat-navigation.js";
import { MusicXmlTempoError, musicXmlCoreLimit as coreLimit, musicXmlSourceLimit as xmlLimit } from "./musicxml-tempo.js";
import { inspectNativeCoreCandidate, readCoreVisitNoteWindow } from "./validation.js";

const notationId = /^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}(?![\s\S])/u;
type Row = Record<string, unknown>;
type MappedMeasure = { musicXmlMeasure: string; notationMeasureId: string; coreSectionId: string };
type Timing = ReturnType<typeof readMusicXmlRepeatTiming>;

/** Identify the finite Performance Plan in the existing Core score. */
export interface MusicXmlRepeatOptions {
  readonly planId: string;
}

/** Supply the exact preview and explicitly decide whether to omit unsupported formatting. */
export interface MusicXmlRepeatStageOptions extends MusicXmlRepeatOptions {
  readonly accepted: MusicXmlRepeatPreview;
  readonly allowOmissions?: boolean;
}

/** Review the finite Visits and the exact identities of the XML, Core and measure map. */
export type MusicXmlRepeatPreview = ReturnType<typeof planRepeat> & {
  readonly sourceSha256: string;
  readonly baseSha256: string;
  readonly mappingSha256: string;
};

type CoreIdentity = ArtifactIdentity & { readonly format: "OSTF"; readonly version: "6.0.0" };
type RepeatReport = {
  readonly scope: "repeat-plan";
  readonly source: ArtifactIdentity & { readonly format: "MusicXML"; readonly version: "4.0" };
  readonly base: CoreIdentity;
  readonly mapping: ArtifactIdentity;
  readonly losses: Timing["diagnostics"];
};

/** A staged repeat candidate or a strict refusal with the formatting omissions. */
export type MusicXmlRepeatResult =
  | { readonly status: "complete" | "partial"; readonly candidate: ByteSequence;
      readonly report: RepeatReport & { readonly output: CoreIdentity } }
  | { readonly status: "rejected"; readonly candidate?: never; readonly report: RepeatReport };

function require(condition: unknown, code: string, message: string): asserts condition {
  if (!condition) throw new MusicXmlTempoError(code, message);
}

function isRow(value: unknown): value is Row {
  return Boolean(value && typeof value === "object" && !Array.isArray(value));
}

function hasId(value: unknown): value is string {
  return typeof value === "string" && notationId.test(value);
}

function readMapping(source: Uint8Array, labels: readonly string[]) {
  let mapping: unknown;
  try {
    mapping = parseJson(source);
  } catch {
    throw new MusicXmlTempoError("invalid-repeat-mapping", "Expected bounded UTF-8 JSON.");
  }
  require(isRow(mapping) && Object.keys(mapping).length === 2 && hasId(mapping.notationPartId) &&
      Array.isArray(mapping.measures), "invalid-repeat-mapping",
  "Supply a Notation part ID and an ordered list of measure mappings.");
  const rows: unknown[] = mapping.measures;
  require(rows.length === labels.length, "invalid-repeat-mapping", "Map every MusicXML measure once, in written order.");
  const measures = labels.map((label, index): MappedMeasure => {
    const row = rows[index];
    require(isRow(row) && Object.keys(row).length === 3 && row.musicXmlMeasure === label &&
        hasId(row.notationMeasureId) && hasId(row.coreSectionId), "invalid-repeat-mapping",
    `MusicXML measure ${label} needs explicit Notation and Core section IDs.`);
    return { musicXmlMeasure: label, notationMeasureId: row.notationMeasureId, coreSectionId: row.coreSectionId };
  });
  for (const key of ["notationMeasureId", "coreSectionId"] as const) {
    require(new Set(measures.map(row => row[key])).size === measures.length,
      "invalid-repeat-mapping", `Each ${key} can be used only once.`);
  }
  return { notationPartId: mapping.notationPartId, measures };
}

function isInteger(value: unknown): value is number {
  return typeof value === "number" && Number.isSafeInteger(value);
}

function mapRanges(core: { timeline: Row; notation?: Row }, timing: Timing,
  mapping: ReturnType<typeof readMapping>, ppq: number) {
  const notation = Array.isArray(core.notation?.measures) ? core.notation.measures.filter(isRow) : [];
  const measures = new Map(notation.filter(row => row.partId === mapping.notationPartId).map(row => [row.id, row]));
  const rows: Row[] = Array.isArray(core.timeline.sections) ? core.timeline.sections : [];
  const sections = new Map(rows.map(row => [row.id, row]));
  require(sections.size === rows.length, "repeat-target-measure", "Core section IDs must be unique.");
  const total = core.timeline.duration;
  require(isInteger(total) && total > 0, "repeat-target-clock", "Core needs a positive timeline duration.");
  let previousOrder: number | undefined;
  let origin: number | undefined;
  return mapping.measures.map(row => {
    const label = row.musicXmlMeasure;
    const measure = measures.get(row.notationMeasureId);
    const section = sections.get(row.coreSectionId);
    require(measure && (measure.nonControlling ?? false) === false && section,
      "repeat-target-measure", `Measure ${label}: select a controlling Notation measure and an existing Core section.`);
    const order = measure.order;
    require(isInteger(order) && order >= 0 && (previousOrder === undefined || order === previousOrder + 1),
      "repeat-target-order", `Measure ${label}: mapped Notation measures must be contiguous in written order.`);
    previousOrder = order;
    const span = measure.durationQuarter;
    require(isRow(span) && isInteger(span.numerator) && isInteger(span.denominator) &&
        span.numerator > 0 && span.denominator > 0, "repeat-target-clock",
    `Measure ${label}: Notation needs a positive rational duration.`);
    const { start, duration } = section;
    require(isInteger(start) && isInteger(duration) && start >= 0 && duration <= total - start,
      "repeat-target-clock", `Measure ${label}: the mapped Core section must fit the declared timeline.`);
    origin ??= start;
    const authored = timing.ranges.get(label)!;
    require(BigInt(span.numerator) * BigInt(ppq) === BigInt(duration) * BigInt(span.denominator) &&
        duration === authored.duration && start - origin === authored.start,
    "repeat-target-clock", `Measure ${label}: MusicXML, Notation and Core section ranges disagree.`);
    return { ...row, sourceRange: { start, duration } };
  });
}

function inputs(xml: Uint8Array, score: Uint8Array, mapping: Uint8Array, planId: string) {
  require([xml, score, mapping].every(value => value instanceof Uint8Array), "invalid-input",
    "Expected MusicXML, Core and measure mapping Uint8Array inputs.");
  require(xml.byteLength <= xmlLimit && score.byteLength <= coreLimit && mapping.byteLength <= xmlLimit,
    "input-limit", "The MusicXML, Core or mapping input exceeds the preview limits.");
  require(hasId(planId), "invalid-repeat-plan-id", "Supply a valid Performance Plan ID.");
  return {
    source: ByteSequence.capture(xml, xmlLimit), base: ByteSequence.capture(score, coreLimit),
    map: ByteSequence.capture(mapping, xmlLimit),
  };
}

function planRepeat(xml: Uint8Array, score: Uint8Array, mappingSource: Uint8Array, planId: string) {
  const { ppq } = inspectNativeCoreCandidate(score, coreLimit);
  const core = parseJson(score) as { timeline: Row; notation?: Row; performancePlans?: Row[] };
  const timing = readMusicXmlRepeatTiming(xml, ppq);
  const mapping = readMapping(mappingSource, timing.labels);
  const measureRanges = mapRanges(core, timing, mapping, ppq);
  const coreRanges = new Map(measureRanges.map(row => [row.musicXmlMeasure, row.sourceRange]));
  const plan = {
    id: planId, mode: "orderedFinite" as const, defaultRealization: "fixed" as const,
    visits: timing.order.map((label, ordinal) => ({
      id: `visit-${ordinal}`, ordinal, sourceRange: { ...coreRanges.get(label)! }, parts: [],
    })),
  };
  const existing = (core.performancePlans ?? []).filter(row => row.id === planId);
  require(!existing.length || equalJson([plan], existing), "repeat-plan-conflict",
    "A different Performance Plan already uses this ID.");
  return {
    kind: "MusicXMLRepeatImportPreview" as const, notationPartId: mapping.notationPartId,
    action: existing.length ? "reuse" as const : "insert" as const, ppq,
    performanceDurationTicks: timing.performanceDurationTicks, measureRanges, plan,
    ...(timing.diagnostics.length ? { diagnostics: timing.diagnostics } : {}),
  };
}

/** Preview a finite MusicXML repeat against explicitly mapped measures of a Core 6.0.0 score. */
export async function previewMusicXmlRepeat(
  xml: Uint8Array, score: Uint8Array, mapping: Uint8Array, { planId }: MusicXmlRepeatOptions,
): Promise<MusicXmlRepeatPreview> {
  const { source, base, map } = inputs(xml, score, mapping, planId);
  const preview = planRepeat(source.copyBytes(), base.copyBytes(), map.copyBytes(), planId);
  const [sourceId, baseId, mapId] = await Promise.all([source.identify(), base.identify(), map.identify()]);
  return { ...preview, sourceSha256: sourceId.sha256, baseSha256: baseId.sha256, mappingSha256: mapId.sha256 };
}

function insertPlan(score: Uint8Array, plan: MusicXmlRepeatPreview["plan"]): ByteSequence {
  if (Object.hasOwn(parseJson(score) as Row, "performancePlans")) {
    return appendValidatedRootArrayMember(score, "performancePlans", plan, coreLimit);
  }
  // The Core was validated before this edit. Keep all existing bytes including whitespace.
  const offset = score.indexOf(0x7b) + 1;
  const field = new TextEncoder().encode('"performancePlans":[' + JSON.stringify(plan) + "],");
  require(score.byteLength + field.byteLength <= coreLimit, "input-limit", "The candidate exceeds the Core input limit.");
  const candidate = new Uint8Array(score.byteLength + field.byteLength);
  candidate.set(score.subarray(0, offset));
  candidate.set(field, offset);
  candidate.set(score.subarray(offset), offset + field.byteLength);
  return ByteSequence.capture(candidate, coreLimit);
}

/** Stage the accepted repeat plan, checking all three inputs and any proposed formatting omissions. */
export async function stageMusicXmlRepeat(
  xml: Uint8Array, score: Uint8Array, mapping: Uint8Array, { planId, accepted, allowOmissions = false }: MusicXmlRepeatStageOptions,
): Promise<MusicXmlRepeatResult> {
  require(typeof allowOmissions === "boolean", "invalid-input", "Expected a boolean omission policy.");
  require(isRow(accepted), "repeat-preview-mismatch", "Supply the accepted repeat preview object.");
  const { source, base, map } = inputs(xml, score, mapping, planId);
  const [sourceId, baseId, mapId] = await Promise.all([source.identify(), base.identify(), map.identify()]);
  require(accepted.sourceSha256 === sourceId.sha256, "source-changed", "The MusicXML bytes changed after preview.");
  require(accepted.baseSha256 === baseId.sha256, "base-changed", "The Core bytes changed after preview.");
  require(accepted.mappingSha256 === mapId.sha256, "mapping-changed", "The mapping bytes changed after preview.");
  const xmlBytes = source.copyBytes(), scoreBytes = base.copyBytes(), mapBytes = map.copyBytes();
  const preview = planRepeat(xmlBytes, scoreBytes, mapBytes, planId);
  require(equalJson({ ...preview, sourceSha256: sourceId.sha256, baseSha256: baseId.sha256, mappingSha256: mapId.sha256 },
    accepted), "repeat-preview-mismatch", "The accepted preview does not match the recomputed plan.");
  const losses = preview.diagnostics ?? [];
  const report: RepeatReport = {
    scope: "repeat-plan", losses, source: { format: "MusicXML", version: "4.0", ...sourceId },
    base: { format: "OSTF", version: "6.0.0", ...baseId }, mapping: mapId,
  };
  if (losses.length && !allowOmissions) return { status: "rejected", report };
  const candidate = preview.action === "insert" ? insertPlan(scoreBytes, preview.plan) : base;
  const reopened = candidate.copyBytes();
  require(planRepeat(xmlBytes, reopened, mapBytes, planId).action === "reuse", "repeat-candidate-mismatch",
    "The reopened Core did not retain the planned Visits.");
  readCoreVisitNoteWindow(reopened, planId, 0, preview.performanceDurationTicks, coreLimit, 100000);
  return {
    status: losses.length ? "partial" : "complete", candidate,
    report: { ...report, output: { format: "OSTF", version: "6.0.0", ...await candidate.identify() } },
  };
}
