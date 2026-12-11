import { ByteSequence, type ArtifactIdentity } from "./index.js";
import { SdkError } from "./errors.js";
import { parseJson } from "./json.js";
import { inspectOstfp } from "./package.js";
import type { OstfpLimits } from "./zip.js";

/** Expand bounded Lite UTF-8 bytes while retaining the exact original artifact. */
export function expandLiteBytes(source: Uint8Array, maxByteLength: number, maxEvents: number) {
  const original = ByteSequence.capture(source, maxByteLength);
  const core = expandLite(parseJson(original.copyBytes(), "round-trip"), maxEvents);
  return { original, core };
}

export interface LiteConversionLocations {
  readonly sourceUri: string;
  readonly outputUri: string;
}

// Hosts may reuse a locations object when selection moves to another file.
function snapshotLocations(locations: LiteConversionLocations): LiteConversionLocations;
function snapshotLocations(locations?: LiteConversionLocations): LiteConversionLocations | undefined;
function snapshotLocations(locations?: LiteConversionLocations) {
  return locations && { sourceUri: locations.sourceUri, outputUri: locations.outputUri };
}

/** Serialize a Lite expansion and identify both exact artifacts. */
export async function convertLiteToCore(
  source: Uint8Array, maxInputBytes: number, maxOutputBytes: number, maxEvents: number,
  locations?: LiteConversionLocations,
) {
  locations = snapshotLocations(locations);
  requireOutputLimit(maxOutputBytes);
  const { original, core } = expandLiteBytes(source, maxInputBytes, maxEvents);
  return identifyConversion(original, encodeConversionJson(core, maxOutputBytes), "expand", "application/json", locations);
}

/** Convert standalone Core bytes to Lite only after exact logical round-trip validation. */
export async function convertCoreToLite(
  source: Uint8Array, maxInputBytes: number, maxOutputBytes: number, maxEvents: number,
  locations?: LiteConversionLocations,
) {
  locations = snapshotLocations(locations);
  requireOutputLimit(maxOutputBytes);
  const original = ByteSequence.capture(source, maxInputBytes);
  const lite = await collapseArtifact(original, original, maxEvents, "application/json", locations);
  return identifyConversion(original, encodeConversionJson(lite, maxOutputBytes), "collapse", "application/json", locations);
}

export type LiteOmittedSongField = "subtitle" | "description" | "languages";

interface LiteProjectionLoss {
  readonly code: "unsupported-field";
  readonly documentPath: string;
  readonly pointer: string;
  readonly severity: "information-loss";
  readonly description: string;
}

/** Project standalone Core to Lite with explicitly authorized Song metadata omissions. */
export async function projectCoreToLite(
  source: Uint8Array, maxInputBytes: number, maxOutputBytes: number, maxEvents: number,
  omitSongFields: readonly LiteOmittedSongField[], locations: LiteConversionLocations,
) {
  locations = snapshotLocations(locations);
  requireOutputLimit(maxOutputBytes);
  requireEventLimit(maxEvents);
  requireProjectionOptions(omitSongFields, locations);
  const original = ByteSequence.capture(source, maxInputBytes);
  try {
    const { lite, losses } = projectSongMetadata(original, maxEvents, omitSongFields, locations.sourceUri);
    return identifyConversion(original, encodeConversionJson(lite, maxOutputBytes), "collapse", "application/json", locations, losses);
  } catch (error) {
    if (!(error instanceof LiteCollapseError)) throw error;
    await attachRefusal(error, original, "application/json", locations, omitSongFields);
    throw error;
  }
}

function requireProjectionOptions(omitSongFields: readonly LiteOmittedSongField[], locations: LiteConversionLocations): void {
  if (!Array.isArray(omitSongFields) || omitSongFields.length === 0 || omitSongFields.length > 3 ||
      new Set(omitSongFields).size !== omitSongFields.length ||
      [...omitSongFields].some((key) => key !== "subtitle" && key !== "description" && key !== "languages")) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Specify distinct Song subtitle, description, or languages fields to omit.");
  }
  if (typeof locations?.sourceUri !== "string" || !locations.sourceUri ||
      typeof locations?.outputUri !== "string" || !locations.outputUri) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected nonempty source and output artifact URI strings.");
  }
}

function projectSongMetadata(score: ByteSequence, maxEvents: number,
  omitSongFields: readonly LiteOmittedSongField[], documentPath: string) {
  const parsed = parseJson(score.copyBytes(), "round-trip");
  if (parsed === null || typeof parsed !== "object" || Array.isArray(parsed)) {
    throw new LiteCollapseError("", "outside-subset");
  }
  const root = parsed as Record<string, unknown>;
  if (root.song === null || typeof root.song !== "object" || Array.isArray(root.song)) {
    throw new LiteCollapseError(Object.prototype.hasOwnProperty.call(root, "song") ? "/song" : "", "outside-subset");
  }
  const song = { ...root.song } as Record<string, unknown>;
  const losses: LiteProjectionLoss[] = [];
  for (const key of omitSongFields) {
    const value = song[key];
    const valid = key === "languages" ?
      Array.isArray(value) && value.every((tag) => typeof tag === "string" && tag.length > 0) &&
        new Set(value.map((tag: string) => tag.toLowerCase())).size === value.length :
      typeof value === "string";
    if (!Object.prototype.hasOwnProperty.call(song, key) || !valid) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Requested omission requires a valid existing Song field: " + key + ".");
    }
    delete song[key];
    losses.push(Object.freeze({
      code: "unsupported-field", documentPath, pointer: "/song/" + key,
      severity: "information-loss", description: "Explicitly omitted Song " + key + " for Lite projection.",
    }));
  }
  const lite = collapseToLite({ ...root, song }, maxEvents);
  return { lite, losses };
}

const projectMediaType = "application/vnd.ostf-project+zip";

/** Pass null to retain the project identity, or explicitly identify a dispensable wrapper. */
export async function convertOstfpToLite(
  source: Uint8Array, limits: OstfpLimits, wrapperProjectId: string | null, maxOutputBytes: number, maxEvents: number,
  locations?: LiteConversionLocations,
) {
  locations = snapshotLocations(locations);
  const { original, output } = await collapsePackage(source, limits, wrapperProjectId, maxOutputBytes, maxEvents, locations);
  return identifyConversion(original, output, "collapse", projectMediaType, locations);
}

/** Export a dispensable score-only project as Lite, recording every authorized Song omission at its archive member. */
export async function projectOstfpToLite(
  source: Uint8Array, limits: OstfpLimits, wrapperProjectId: string, maxOutputBytes: number, maxEvents: number,
  omitSongFields: readonly LiteOmittedSongField[], locations: LiteConversionLocations,
) {
  locations = snapshotLocations(locations);
  requireProjectionOptions(omitSongFields, locations);
  if (typeof wrapperProjectId !== "string" || !wrapperProjectId) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Specify the dispensable wrapper project ID.");
  }
  const { original, output, losses } = await collapsePackage(source, limits, wrapperProjectId, maxOutputBytes, maxEvents,
    locations, [...omitSongFields]);
  return identifyConversion(original, output, "collapse", projectMediaType, locations, losses);
}

async function collapsePackage(
  source: Uint8Array, limits: OstfpLimits, wrapperProjectId: string | null, maxOutputBytes: number, maxEvents: number,
  locations?: LiteConversionLocations, omitSongFields?: readonly LiteOmittedSongField[],
) {
  requireOutputLimit(maxOutputBytes);
  if (wrapperProjectId !== null && (typeof wrapperProjectId !== "string" || wrapperProjectId.length === 0)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected null or a nonempty wrapper-only project ID.");
  }
  requireEventLimit(maxEvents);
  const pack = await inspectOstfp(source, limits);
  const issues: LiteCollapseIssue[] = [];
  const manifest = parseJson(pack.readMember("manifest.json").copyBytes()) as Record<string, unknown> & {
    documents: readonly { path: string }[];
  };
  if (manifest.projectId !== wrapperProjectId) issues.push({ pointer: "/projectId", reason: "outside-subset" });
  if (manifest.title !== pack.score.title) issues.push({ pointer: "/title", reason: "different-value" });
  for (const key of ["documents", "assets", "bindings", "externalAssets"] as const) {
    const entries = manifest[key];
    if (Array.isArray(entries) && entries.length > 0) {
      issues.push({ pointer: "/" + key, reason: "source-member" });
    }
  }
  for (const key of ["metadata", "extensions"] as const) {
    if (Object.prototype.hasOwnProperty.call(manifest, key)) {
      issues.push({ pointer: "/" + key, reason: "source-member" });
    }
  }
  if (pack.memberPaths.length !== 3 && issues.length === 0) issues.push({ pointer: "", reason: "outside-subset" });
  let lite: Record<string, unknown> | undefined;
  let losses: LiteProjectionLoss[] = [];
  let truncated = false;
  const findings = issues.map((issue) => ({ ...issue, documentPath: "manifest.json" }));
  try {
    if (omitSongFields) {
      ({ lite, losses } = projectSongMetadata(pack.score.original, maxEvents, omitSongFields, pack.scorePath));
    } else {
      lite = collapseToLite(parseJson(pack.score.original.copyBytes(), "round-trip"), maxEvents);
    }
  } catch (error) {
    if (error instanceof LiteCollapseError) {
      findings.push(...error.issues.map((issue) => ({ ...issue, documentPath: pack.scorePath })));
      truncated = error.truncated;
    } else if (findings.length === 0 || !(error instanceof SdkError)) {
      throw error;
    }
  }
  for (const descriptor of manifest.documents) {
    if (findings.length >= maxCollapseIssues) {
      truncated = true;
      break;
    }
    findings.push({ documentPath: descriptor.path, pointer: "", reason: "source-member" });
  }
  if (findings.length) {
    const first = findings[0]!;
    const refusal = new LiteCollapseError(first.pointer, first.reason, first.documentPath,
      findings.slice(0, maxCollapseIssues), truncated || findings.length > maxCollapseIssues);
    await attachRefusal(refusal, pack.original, projectMediaType, locations, omitSongFields);
    throw refusal;
  }
  if (lite === undefined) throw new SdkError("SDK.INVALID_STRUCTURE", "Missing Lite conversion candidate.");
  return { original: pack.original, output: encodeConversionJson(lite, maxOutputBytes), losses };
}

async function collapseArtifact(
  original: ByteSequence, score: ByteSequence, maxEvents: number, mediaType: string,
  locations?: LiteConversionLocations,
) {
  try {
    return collapseToLite(parseJson(score.copyBytes(), "round-trip"), maxEvents);
  } catch (error) {
    if (!(error instanceof LiteCollapseError)) throw error;
    await attachRefusal(error, original, mediaType, locations);
    throw error;
  }
}

async function attachRefusal(
  error: LiteCollapseError, original: ByteSequence, mediaType: string, locations?: LiteConversionLocations,
  omitSongFields?: readonly LiteOmittedSongField[],
): Promise<void> {
  const uri = locations?.sourceUri;
  if (typeof uri !== "string" || !uri) return;
  const requested = omitSongFields ? "Requested Song omissions: " + omitSongFields.join(", ") + ". " : "";
  error.report = Object.freeze({
    format: "OSTF-Lite-Conversion-Report", version: "1.0.0", direction: "collapse",
    policy: requested ? "allow-loss" : "strict", basis: "implementation-report", status: "rejected",
    source: Object.freeze({ uri, ...(await original.identify()), mediaType }),
    losses: Object.freeze(error.issues.map(({ pointer, reason, documentPath }) => Object.freeze({
      code: refusalLossCode(pointer, reason, documentPath ?? error.documentPath),
      documentPath: documentPath ?? error.documentPath ?? uri,
      pointer, severity: "not-representable", description: (requested ? "Lite projection: " : "Strict Lite collapse: ") + reason + ".",
    } as const))),
    identityMappings: Object.freeze([]),
    details: requested + (error.truncated ? "Evidence is bounded: additional issues were detected." :
      "Includes observed structural refusal evidence; unexamined conditions may exist."),
  } as const);
}

function refusalLossCode(pointer: string, reason: LiteCollapseReason, path?: string): string {
  if (reason === "source-member" && path !== undefined && pointer === "") return "unsupported-companion";
  if (path === "manifest.json" && pointer === "/documents") return "unsupported-companion";
  if (path === "manifest.json" && pointer === "/projectId") return "identity-change";
  if (path === "manifest.json" && pointer === "/title" && reason === "different-value") return "unsupported-field";
  if (reason === "source-member" && pointer === "/notation") return "notation-data";
  if (reason === "source-member" && /^\/tracks\/\d+\/clips\/\d+\/midiEvents$/.test(pointer)) return "midi-expression";
  if (pointer === "/ppq") return "timebase-change";
  if (pointer.endsWith("/id") && reason === "different-value") return "identity-change";
  if (reason === "array-length" && /^\/lyrics\/(documents|phrases|units|alignments)$/.test(pointer)) return "lyrics-structure";
  if (/^\/timeline\/(tempoChanges|meterChanges)(\/|$)/.test(pointer)) return "meter-or-tempo-change";
  if (reason === "outside-subset") {
    if (pointer === "/tracks") return "multiple-tracks";
    if (/^\/timeline\/sections(\/|$)/.test(pointer)) return "section-structure";
    if (/^\/harmony\/chords(\/|$)/.test(pointer)) return "chord-structure";
    if (/\/notes\/\d+\/(start|duration)$/.test(pointer)) return "timing-not-representable";
    if (/\/notes\/\d+\/(pitch|velocity)$/.test(pointer)) return "note-properties";
  }
  return reason === "source-member" ? "unsupported-field" : "unknown-required-semantics";
}

function requireOutputLimit(maxOutputBytes: number): void {
  if (!Number.isSafeInteger(maxOutputBytes) || maxOutputBytes < 0) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative safe integer output byte limit.");
  }
}

interface IdentifiedConversion {
  readonly original: ByteSequence;
  readonly output: ByteSequence;
  readonly sourceIdentity: Readonly<ArtifactIdentity>;
  readonly outputIdentity: Readonly<ArtifactIdentity>;
}

function completedReport(
  sourceIdentity: Readonly<ArtifactIdentity>, outputIdentity: Readonly<ArtifactIdentity>,
  direction: "expand" | "collapse", sourceMediaType: string, locations: LiteConversionLocations,
  losses: readonly LiteProjectionLoss[],
) {
  const sourceUri = locations?.sourceUri;
  const outputUri = locations?.outputUri;
  if (typeof sourceUri !== "string" || !sourceUri || typeof outputUri !== "string" || !outputUri) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected nonempty source and output artifact URI strings.");
  }
  return Object.freeze({
    format: "OSTF-Lite-Conversion-Report", version: "1.0.0", direction,
    policy: losses.length > 0 ? "allow-loss" : "strict", basis: "implementation-report", status: "completed",
    source: Object.freeze({ uri: sourceUri, ...sourceIdentity, mediaType: sourceMediaType }),
    output: Object.freeze({ uri: outputUri, ...outputIdentity, mediaType: "application/json" }),
    losses: Object.freeze([...losses]), identityMappings: Object.freeze([]),
    ...(losses.length > 0 ? { details: "Omit only the specified Song metadata, then require strict logical round-trip." } : {}),
  } as const);
}

function identifyConversion(
  original: ByteSequence, output: ByteSequence, direction: "expand" | "collapse", sourceMediaType: string,
  locations: LiteConversionLocations, losses?: readonly LiteProjectionLoss[],
): Promise<IdentifiedConversion & { readonly report: ReturnType<typeof completedReport> }>;
function identifyConversion(
  original: ByteSequence, output: ByteSequence, direction: "expand" | "collapse", sourceMediaType: string,
  locations?: LiteConversionLocations, losses?: readonly LiteProjectionLoss[],
): Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport> }>;
async function identifyConversion(
  original: ByteSequence, output: ByteSequence, direction: "expand" | "collapse",
  sourceMediaType: string, locations?: LiteConversionLocations, losses: readonly LiteProjectionLoss[] = [],
) {
  const [sourceIdentity, outputIdentity] = await Promise.all([original.identify(), output.identify()]);
  const result = { original, output, sourceIdentity, outputIdentity };
  if (locations === undefined) return Object.freeze(result);
  const report = completedReport(sourceIdentity, outputIdentity, direction, sourceMediaType, locations, losses);
  return Object.freeze({ ...result, report });
}

function encodeConversionJson(document: object, maxOutputBytes: number): ByteSequence {
  const encoder = new TextEncoder();
  const chunks: Uint8Array[] = [];
  let length = 0;
  let pending = "";
  function flush(): void {
    const chunk = encoder.encode(pending);
    if (chunk.byteLength > maxOutputBytes - length) {
      throw new SdkError("SDK.RESOURCE_LIMIT", "Conversion exceeds the output byte limit.");
    }
    chunks.push(chunk);
    length += chunk.byteLength;
    pending = "";
  }
  function append(token: string): void {
    if (token.length > maxOutputBytes - length - pending.length) {
      throw new SdkError("SDK.RESOURCE_LIMIT", "Conversion exceeds the output byte limit.");
    }
    pending += token;
    if (pending.length >= 4096) flush();
  }
  function write(value: unknown): void {
    if (Array.isArray(value)) {
      append("[");
      for (const [index, item] of value.entries()) {
        if (index > 0) append(",");
        write(item);
      }
      append("]");
    } else if (value !== null && typeof value === "object") {
      append("{");
      for (const [index, [key, item]] of Object.entries(value).entries()) {
        if (index > 0) append(",");
        append(JSON.stringify(key) + ":");
        write(item);
      }
      append("}");
    } else {
      append(JSON.stringify(value));
    }
  }
  write(document);
  if (pending.length > 0) flush();
  const bytes = new Uint8Array(length);
  let offset = 0;
  for (const chunk of chunks) {
    bytes.set(chunk, offset);
    offset += chunk.byteLength;
  }
  return ByteSequence.capture(bytes, maxOutputBytes);
}

const ppq = 960;

function invalid(path: string): never {
  throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Lite value at " + path + ".");
}

function object(value: unknown, fields: string[], path: string): Record<string, unknown> {
  if (value === null || typeof value !== "object" || Array.isArray(value) ||
      ![Object.prototype, null].includes(Object.getPrototypeOf(value)) ||
      Object.keys(value).some((key) => !fields.includes(key))) invalid(path);
  return value as Record<string, unknown>;
}

function string(value: unknown, path: string, requiredLength = 0): string {
  if (typeof value !== "string" || value.length < requiredLength) invalid(path);
  return value;
}

function integer(value: unknown, min: number, max: number, path: string): number {
  if (typeof value !== "number" || !Number.isSafeInteger(value) || value < min || value > max) invalid(path);
  return value;
}

function list(value: unknown, path: string): readonly unknown[] {
  if (!Array.isArray(value) || Object.keys(value).some((key, i) => key !== String(i)) ||
      Object.keys(value).length !== value.length) invalid(path);
  return value;
}

function ticks(value: unknown, minimum: number, path: string): number {
  if (typeof value === "number" && Number.isSafeInteger(value * 4)) {
    return integer(value * ppq, minimum, Number.MAX_SAFE_INTEGER, path);
  }
  const pair = list(value, path);
  if (pair.length !== 2) invalid(path);
  const numerator = integer(pair[0], minimum, Number.MAX_SAFE_INTEGER, path);
  const denominator = integer(pair[1], 1, ppq, path);
  if (ppq % denominator !== 0) invalid(path);
  return integer(numerator * (ppq / denominator), minimum, Number.MAX_SAFE_INTEGER, path);
}

/** Expand a JSON logical value to fresh Core 5.4.0 under a caller-selected output event limit. */
export function expandLite(value: unknown, maxEvents: number) {
  if (!Number.isSafeInteger(maxEvents) || maxEvents < 0) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative safe integer Lite event limit.");
  }
  const root = object(value, ["format", "version", "title", "tempo", "meter", "key", "sections",
    "melodyName", "lyrics", "lyricLanguage"], "/");
  if (root.format !== "OSTF-Lite" || root.version !== "1.0.0") {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected OSTF Lite 1.0.0.");
  }
  const song: Record<string, unknown> = { title: string(root.title, "/title") };
  const bpm = "tempo" in root ? root.tempo : 120;
  if (typeof bpm !== "number" || !Number.isFinite(bpm) || bpm <= 0 || bpm > 1000) invalid("/tempo");
  const meter = "meter" in root ? string(root.meter, "/meter") : "4/4";
  if (!/^(?:[1-9]|[1-5][0-9]|6[0-4])\/(?:1|2|4|8|16|32|64)(?![\s\S])/.test(meter)) invalid("/meter");
  const [numerator = 4, denominator = 4] = meter.split("/").map(Number);
  const barTicks = ppq * 4 * numerator / denominator;
  if ("key" in root) {
    const label = string(root.key, "/key");
    if (!/^[A-G][#b]?m?(?![\s\S])/.test(label)) invalid("/key");
    song.key = { state: "tonal", tonic: { step: label[0], alter: label[1] === "#" ? 1 : label[1] === "b" ? -1 : 0 },
      mode: label.endsWith("m") ? "minor" : "major", label };
  }

  const sections = [];
  const chords = [];
  const clips = [];
  let total = 0;
  let hasMelody = "melodyName" in root;
  const melodyName = hasMelody ? string(root.melodyName, "/melodyName") : "Melody";
  const inputSections = list(root.sections, "/sections");
  if (inputSections.length === 0) invalid("/sections");
  let events = 0;
  function account(count: number): void {
    if (count > maxEvents - events) throw new SdkError("SDK.RESOURCE_LIMIT", "Lite expansion exceeds the output event limit.");
    events += count;
  }
  account(inputSections.length);
  for (const [i, input] of inputSections.entries()) {
    const path = "/sections/" + i;
    const section = object(input, ["name", "bars", "chords", "notes"], path);
    const suffix = i + 1;
    const name = string(section.name, path + "/name", 1);
    const bars = integer(section.bars, 1, 65536, path + "/bars");
    const duration = bars * barTicks;
    const start = total;
    total = integer(start + duration, 0, Number.MAX_SAFE_INTEGER, path + "/bars");
    sections.push({ id: "lite.section." + suffix, name, start, duration });
    const pattern = "chords" in section ? list(section.chords, path + "/chords") : [];
    if (pattern.length && bars % pattern.length !== 0) invalid(path + "/chords");
    const labeled = pattern.flatMap((label, j) =>
      label === null ? [] : [{ offset: j, label: string(label, path + "/chords/" + j, 1) }]);
    if (labeled.length) {
      account(bars / pattern.length * labeled.length);
      for (let base = 0; base < bars; base += pattern.length) {
        for (const { offset, label } of labeled) {
          const bar = base + offset;
          chords.push({ id: "lite.chord." + suffix + "." + (bar + 1), start: start + bar * barTicks,
            duration: barTicks, label });
        }
      }
    }
    const inputNotes = "notes" in section ? list(section.notes, path + "/notes") : [];
    account(inputNotes.length);
    const notes = inputNotes.map((inputNote, j) => {
      const notePath = path + "/notes/" + j;
      const note = object(inputNote, ["at", "duration", "pitch", "velocity"], notePath);
      const noteStart = ticks(note.at, 0, notePath + "/at");
      const gate = ticks(note.duration, 1, notePath + "/duration");
      if (noteStart > duration - gate) invalid(notePath + "/duration");
      return { id: "lite.note." + suffix + "." + (j + 1), start: noteStart, duration: gate,
        pitch: integer(note.pitch, 0, 127, notePath + "/pitch"),
        ...("velocity" in note ? { velocity: integer(note.velocity, 1, 127, notePath + "/velocity") } : {}) };
    });
    hasMelody ||= notes.length > 0;
    clips.push({ id: "lite.clip." + suffix, start, duration, notes });
  }
  const tracks = [];
  if (hasMelody) {
    song.primaryMelodyTrackId = "lite.melody";
    song.melodyTrackIds = ["lite.melody"];
    tracks.push({ id: "lite.melody", name: melodyName, trackType: "melodic", clips });
  }
  const lyrics = { documents: [] as { id: string; language?: string }[],
    phrases: [] as { id: string; documentId: string; text: string }[], units: [], alignments: [] };
  if ("lyrics" in root) {
    const text = string(root.lyrics, "/lyrics");
    song.primaryLyricDocumentId = "lite.lyrics";
    lyrics.documents.push({ id: "lite.lyrics",
      ...("lyricLanguage" in root ? { language: string(root.lyricLanguage, "/lyricLanguage", 1) } : {}) });
    lyrics.phrases.push({ id: "lite.lyric.phrase", documentId: "lite.lyrics", text });
  } else if ("lyricLanguage" in root) invalid("/lyricLanguage");
  return { format: "OSTF", version: "5.4.0", ppq, song,
    timeline: { sections, tempoChanges: [{ at: 0, bpm }], meterChanges: [{ at: 0, numerator, denominator }],
      duration: total, barOrigin: 0 },
    harmony: { chords, scales: [] }, tracks, soundSlots: [], lyrics, resources: [] };
}

export type LiteCollapseReason = "outside-subset" | "source-member" | "missing-member" | "array-length" | "different-value";

export interface LiteCollapseIssue {
  readonly pointer: string;
  readonly reason: LiteCollapseReason;
  readonly documentPath?: string;
}

const maxCollapseIssues = 64;

export class LiteCollapseError extends SdkError {
  readonly issues: readonly LiteCollapseIssue[];
  report?: Readonly<Record<string, unknown>>;

  constructor(
    readonly pointer: string, readonly reason: LiteCollapseReason, readonly documentPath?: string,
    issues: readonly LiteCollapseIssue[] = [{ pointer, reason }], readonly truncated = false,
  ) {
    super("SDK.UNSUPPORTED_FORMAT", "Core is outside the exact Lite expansion subset.");
    this.name = "LiteCollapseError";
    this.issues = Object.freeze(issues.map((issue) => Object.freeze({ ...issue })));
  }
}

function rejectIssues(issues: readonly LiteCollapseIssue[], documentPath?: string, truncated = false): void {
  const first = issues[0];
  if (first) throw new LiteCollapseError(first.pointer, first.reason, documentPath, issues, truncated);
}

/** Collapse a standalone Core JSON value only if re-expansion reproduces it completely. */
function requireEventLimit(maxEvents: number): void {
  if (!Number.isSafeInteger(maxEvents) || maxEvents < 0) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative safe integer Lite event limit.");
  }
}

export function collapseToLite(value: unknown, maxEvents: number): Record<string, unknown> {
  requireEventLimit(maxEvents);
  function reject(pointer = ""): never {
    throw new LiteCollapseError(pointer, "outside-subset");
  }
  function row(value: unknown): Record<string, unknown> {
    if (value === null || typeof value !== "object" || Array.isArray(value)) reject();
    return value as Record<string, unknown>;
  }
  function rows(value: unknown): Record<string, unknown>[] {
    return list(value, "/").map(row);
  }
  function safe(value: unknown, pointer: string): number {
    if (typeof value !== "number" || !Number.isSafeInteger(value) || value < 0) reject(pointer);
    return value;
  }
  function fieldPath(row: Record<string, unknown>, parent: string, key: string): string {
    return Object.prototype.hasOwnProperty.call(row, key) ? parent + "/" + key : parent;
  }
  function quarter(tick: number): number | number[] {
    if (tick % 240 === 0) return tick / ppq;
    let a = ppq;
    let b = tick % a;
    while (b !== 0) [a, b] = [b, a % b];
    return [tick / a, ppq / a];
  }

  const root = row(value);
  if (root.format !== "OSTF" || root.version !== "5.4.0") reject();
  if (root.ppq !== ppq) reject(Object.prototype.hasOwnProperty.call(root, "ppq") ? "/ppq" : "");
  const song = row(root.song);
  const timeline = row(root.timeline);
  const sections = rows(timeline.sections);
  const chords = rows(row(root.harmony).chords);
  const tracks = rows(root.tracks);
  const [meter] = rows(timeline.meterChanges);
  const [tempo] = rows(timeline.tempoChanges);
  if (!meter || !tempo) reject("/timeline");
  if (tracks.length > 1) reject("/tracks");
  const meterPath = "/timeline/meterChanges/0";
  const numerator = safe(meter.numerator, fieldPath(meter, meterPath, "numerator"));
  const denominator = safe(meter.denominator, fieldPath(meter, meterPath, "denominator"));
  if (numerator < 1 || numerator > 64) reject(meterPath + "/numerator");
  if (![1, 2, 4, 8, 16, 32, 64].includes(denominator)) reject(meterPath + "/denominator");
  if (typeof tempo.bpm !== "number" || !Number.isFinite(tempo.bpm) || tempo.bpm <= 0 || tempo.bpm > 1000) {
    reject(fieldPath(tempo, "/timeline/tempoChanges/0", "bpm"));
  }
  const barTicks = ppq * 4 * numerator / denominator;
  const track = tracks[0];
  const clips = track ? rows(track.clips) : [];
  const output: Record<string, unknown> = { format: "OSTF-Lite", version: "1.0.0", title: song.title };
  if (tempo.bpm !== 120) output.tempo = tempo.bpm;
  if (numerator !== 4 || denominator !== 4) output.meter = numerator + "/" + denominator;
  if ("key" in song) output.key = row(song.key).label;
  if (track) output.melodyName = track.name;
  const lyrics = row(root.lyrics);
  const [phrase] = rows(lyrics.phrases);
  const [document] = rows(lyrics.documents);
  if (phrase && document) {
    output.lyrics = phrase.text;
    if ("language" in document) output.lyricLanguage = document.language;
  }

  let chordIndex = 0;
  let events = sections.length + chords.length;
  function checkEvents(): void {
    if (events > maxEvents) throw new SdkError("SDK.RESOURCE_LIMIT", "Lite collapse exceeds the event limit.");
  }
  checkEvents();
  output.sections = sections.map((section, index) => {
    const sectionPath = "/timeline/sections/" + index;
    const start = safe(section.start, fieldPath(section, sectionPath, "start"));
    const duration = safe(section.duration, fieldPath(section, sectionPath, "duration"));
    const bars = duration / barTicks;
    if (!Number.isInteger(bars) || bars < 1 || bars > 65536 || !Number.isSafeInteger(start + duration)) reject(sectionPath + "/duration");
    const result: Record<string, unknown> = { name: section.name, bars };
    const labels = new Map<number, string>();
    while (chordIndex < chords.length) {
      const chord = chords[chordIndex]!;
      const chordPath = "/harmony/chords/" + chordIndex;
      const position = safe(chord.start, fieldPath(chord, chordPath, "start"));
      if (position >= start + duration) break;
      const bar = (position - start) / barTicks;
      if (bar < 0 || !Number.isInteger(bar) || labels.has(bar)) reject(chordPath + "/start");
      if (typeof chord.label !== "string" || !chord.label) reject(fieldPath(chord, chordPath, "label"));
      labels.set(bar, chord.label);
      chordIndex++;
    }
    if (labels.size) {
      for (let period = 1; period <= bars; period++) {
        if (bars % period || labels.size % (bars / period)) continue;
        let matches = true;
        // Rotation preserves every occupied bar exactly when the rests repeat too.
        for (const [bar, label] of labels) {
          if (labels.get((bar + period) % bars) !== label) { matches = false; break; }
        }
        if (matches) {
          result.chords = Array.from({ length: period }, (_, bar) => labels.get(bar) ?? null);
          break;
        }
      }
    }
    const clip = clips[index];
    if (clip) {
      const notes = rows(clip.notes);
      events += notes.length;
      checkEvents();
      if (notes.length) result.notes = notes.map((note, j) => {
        const path = "/tracks/0/clips/" + index + "/notes/" + j;
        const onset = safe(note.start, fieldPath(note, path, "start"));
        const gate = safe(note.duration, fieldPath(note, path, "duration"));
        const pitch = safe(note.pitch, fieldPath(note, path, "pitch"));
        if (onset >= duration) reject(path + "/start");
        if (gate < 1 || gate > duration - onset) reject(path + "/duration");
        if (pitch > 127) reject(path + "/pitch");
        const resultNote: Record<string, unknown> = { at: quarter(onset), duration: quarter(gate), pitch };
        if ("velocity" in note) {
          const velocity = safe(note.velocity, path + "/velocity");
          if (velocity < 1 || velocity > 127) reject(path + "/velocity");
          resultNote.velocity = velocity;
        }
        return resultNote;
      });
    }
    return result;
  });
  let expanded: ReturnType<typeof expandLite>;
  try {
    expanded = expandLite(output, maxEvents);
  } catch (error) {
    if (error instanceof SdkError && error.diagnostic.code === "SDK.INVALID_STRUCTURE") reject();
    throw error;
  }
  const issues: LiteCollapseIssue[] = [];
  compareCore(value, expanded, "", issues);
  rejectIssues(issues.slice(0, maxCollapseIssues), undefined, issues.length > maxCollapseIssues);
  return output;
}

function compareCore(source: unknown, expanded: unknown, pointer: string, issues: LiteCollapseIssue[]): void {
  if (source === expanded || issues.length > maxCollapseIssues) return;
  if (Array.isArray(source) && Array.isArray(expanded)) {
    if (source.length !== expanded.length || Object.keys(source).length !== source.length) {
      issues.push({ pointer, reason: "array-length" });
      return;
    }
    for (const [index, value] of expanded.entries()) {
      if (issues.length > maxCollapseIssues) break;
      if (!Object.prototype.hasOwnProperty.call(source, index)) {
        issues.push({ pointer, reason: "missing-member" });
      } else {
        compareCore(source[index], value, pointer + "/" + index, issues);
      }
    }
    return;
  }
  if (source !== null && expanded !== null && typeof source === "object" && typeof expanded === "object" &&
      !Array.isArray(source) && !Array.isArray(expanded)) {
    const expected = expanded as Record<string, unknown>;
    for (const [key, value] of Object.entries(source)) {
      if (issues.length > maxCollapseIssues) return;
      const child = pointer + "/" + key.replace(/~/g, "~0").replace(/\//g, "~1");
      if (!Object.prototype.hasOwnProperty.call(expected, key)) {
        issues.push({ pointer: child, reason: "source-member" });
      } else {
        compareCore(value, expected[key], child, issues);
      }
    }
    if (issues.length <= maxCollapseIssues &&
        Object.keys(expected).some((key) => !Object.prototype.hasOwnProperty.call(source, key))) {
      issues.push({ pointer, reason: "missing-member" });
    }
    return;
  }
  issues.push({ pointer, reason: "different-value" });
}

/** Outcome of a Lite conversion and its existing conversion report. */
export type ConversionResult =
  | { readonly status: "complete" | "partial"; readonly candidate: ByteSequence;
      readonly report: ReturnType<typeof completedReport> }
  | { readonly status: "rejected"; readonly candidate?: never; readonly report: Readonly<Record<string, unknown>> };

/** Return the Lite candidate or the structural refusal report for a Core score. */
export async function convertCoreToLiteResult(
  source: Uint8Array, maxInputBytes: number, maxOutputBytes: number, maxEvents: number,
  locations: LiteConversionLocations, omitSongFields?: readonly LiteOmittedSongField[],
): Promise<ConversionResult> {
  return liteConversionResult(locations, (capturedLocations) => omitSongFields === undefined
    ? convertCoreToLite(source, maxInputBytes, maxOutputBytes, maxEvents, capturedLocations)
    : projectCoreToLite(source, maxInputBytes, maxOutputBytes, maxEvents, omitSongFields, capturedLocations));
}

/** Return a Lite candidate or the structural refusal report for a project archive. */
export async function convertOstfpToLiteResult(
  source: Uint8Array, limits: OstfpLimits, wrapperProjectId: string | null, maxOutputBytes: number, maxEvents: number,
  locations: LiteConversionLocations, omitSongFields?: readonly LiteOmittedSongField[],
): Promise<ConversionResult> {
  return liteConversionResult(locations, (capturedLocations) => {
    if (omitSongFields === undefined) {
      return convertOstfpToLite(source, limits, wrapperProjectId, maxOutputBytes, maxEvents, capturedLocations);
    }
    if (wrapperProjectId === null) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Specify the dispensable wrapper project ID.");
    }
    return projectOstfpToLite(source, limits, wrapperProjectId, maxOutputBytes, maxEvents,
      omitSongFields, capturedLocations);
  });
}

async function liteConversionResult(
  locations: LiteConversionLocations, convert: (locations: LiteConversionLocations) => ReturnType<typeof convertCoreToLite>,
): Promise<ConversionResult> {
  locations = snapshotLocations(locations);
  if (typeof locations?.sourceUri !== "string" || !locations.sourceUri ||
      typeof locations?.outputUri !== "string" || !locations.outputUri) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected nonempty source and output artifact URI strings.");
  }
  try {
    const converted = await convert(locations);
    const { report } = converted;
    if (report === undefined) throw new SdkError("SDK.INVALID_STRUCTURE", "Missing Lite conversion report.");
    return Object.freeze({
      status: report.losses.length ? "partial" : "complete",
      candidate: converted.output, report,
    });
  } catch (error) {
    if (!(error instanceof LiteCollapseError) || error.report === undefined) throw error;
    return Object.freeze({ status: "rejected", report: error.report });
  }
}
