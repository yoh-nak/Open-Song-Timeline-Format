import { insertValidatedNestedString, parseJson, removeValidatedNestedString, replaceValidatedNestedString } from "./json.js";
import { ByteSequence, SdkError } from "./index.js";
import type { ArtifactIdentity } from "./index.js";
import { inspectDraftCoreReferences } from "./core-references.js";

const rootFields = new Set([
  "format", "version", "ppq", "song", "timeline", "harmony", "tracks", "soundSlots",
  "lyrics", "resources", "extensions", "drumKits", "contributors", "document",
  "relativePhrases", "generation", "presentation", "phraseLibrary", "clipChoices",
  "localization", "provenance", "midi", "ensembleInteractions", "performancePlans",
  "takeGroups", "musicalModel", "notation", "interchange", "specialTracks",
]);

export type CoreReadVersion = "5.4.0" | "6.0.0-draft.1" | "6.0.0";

export interface CoreInspection<Version extends CoreReadVersion = "5.4.0"> {
  readonly original: ByteSequence;
  readonly format: "OSTF";
  readonly version: Version;
  readonly title: string;
  readonly ppq: number;
}

/** Inspect Core metadata and retain exact bytes. Throws on failure of the bounded checks. */
export function inspectCore(source: Uint8Array, maxByteLength: number): CoreInspection {
  const original = ByteSequence.capture(source, maxByteLength);
  const root = parseJson(original.copyBytes());
  return inspectCoreValue(original, root);
}

export function inspectCoreValue(original: ByteSequence, root: unknown): CoreInspection {
  return inspectCoreVersion(original, root, "5.4.0");
}

export function inspectCoreVersion<Version extends CoreReadVersion>(
  original: ByteSequence, root: unknown, version: Version,
): CoreInspection<Version> {
  if (!isObject(root) || typeof root.format !== "string" || typeof root.version !== "string") {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected Core format and version fields.");
  }
  if (root.format !== "OSTF" || root.version !== version) {
    const pointer = root.format !== "OSTF" ? "/format" : "/version";
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", `Expected OSTF Core ${version}.`, pointer);
  }
  if (Object.keys(root).some((key) => !rootFields.has(key))) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Core contains an undeclared root field.");
  }
  const { song, ppq } = root;
  if (typeof ppq !== "number" || !Number.isInteger(ppq) || ppq < 1 || ppq > 960000 ||
      !isObject(song) || typeof song.title !== "string") {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected song.title and integer ppq in [1, 960000].");
  }
  requireArrays(root, ["tracks", "soundSlots", "resources"]);
  requireArrays(root.timeline, ["sections", "tempoChanges", "meterChanges"]);
  requireArrays(root.harmony, ["chords", "scales"]);
  requireArrays(root.lyrics, ["documents", "phrases", "units", "alignments"]);
  if (version === "6.0.0-draft.1") {
    inspectDraftTimeline(root.timeline as Record<string, unknown>);
    inspectDraftTracks(root.tracks as unknown[], root.soundSlots as unknown[]);
    inspectDraftCoreReferences(root);
  }
  return Object.freeze({ original, format: "OSTF", version, title: song.title, ppq });
}

const trackFields = new Set("id name role instrument enabled clips trackType preferredView soundSource localizedNames drumKitId midi directions performanceRequirements".split(" "));
const clipFields = new Set("id name start duration enabled notes localizedNames midiEvents vocalPerformances".split(" "));
const noteFields = new Set("id start duration pitch soundSlotId velocity enabled releaseVelocity probability velocityDeviation pitchRole channel".split(" "));

function inspectDraftTracks(tracks: unknown[], soundSlots: unknown[]): void {
  const invalid = (path: string) => new SdkError("SDK.INVALID_STRUCTURE", `Invalid draft Score structure at ${path}.`);
  const id = (value: unknown): value is string => typeof value === "string" && /^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$(?![\s\S])/u.test(value);
  const integer = (value: unknown, min: number, max = Number.MAX_SAFE_INTEGER): value is number =>
    typeof value === "number" && Number.isSafeInteger(value) && min <= value && value <= max;
  const shape = (value: unknown, fields: ReadonlySet<string>): value is Record<string, unknown> =>
    isObject(value) && Object.keys(value).every(key => fields.has(key));
  const slots = new Set<string>();
  for (const [index, slot] of soundSlots.entries()) {
    if (!isObject(slot) || !id(slot.id) || slots.has(slot.id)) throw invalid(`/soundSlots/${index}/id`);
    slots.add(slot.id);
  }
  for (const [ti, track] of tracks.entries()) {
    const trackPath = `/tracks/${ti}`;
    if (!shape(track, trackFields) ||
        !id(track.id) || typeof track.name !== "string" || !Array.isArray(track.clips) ||
        (track.enabled !== undefined && typeof track.enabled !== "boolean") ||
        (track.trackType !== undefined && !["melodic", "drum", "mixed"].includes(track.trackType as string)) ||
        (track.drumKitId !== undefined && (!id(track.drumKitId) || track.trackType === "melodic"))) throw invalid(trackPath);
    for (const [ci, clip] of track.clips.entries()) {
      const clipPath = `${trackPath}/clips/${ci}`;
      if (!shape(clip, clipFields) || !id(clip.id) ||
          !integer(clip.start, 0) || !integer(clip.duration, 1) || !Array.isArray(clip.notes) ||
          (clip.enabled !== undefined && typeof clip.enabled !== "boolean") ||
          (clip.midiEvents !== undefined && !Array.isArray(clip.midiEvents)) ||
          (clip.vocalPerformances !== undefined && (!Array.isArray(clip.vocalPerformances) || !clip.vocalPerformances.length))) throw invalid(clipPath);
      for (const [ni, note] of clip.notes.entries()) {
        const notePath = `${clipPath}/notes/${ni}`;
        if (!shape(note, noteFields) ||
            !id(note.id) || !integer(note.start, -clip.start) || !integer(clip.start + note.start, 0) || !integer(note.duration, 1) ||
            (note.pitch === undefined) === (note.soundSlotId === undefined) ||
            (note.pitch !== undefined && !integer(note.pitch, 0, 127)) ||
            (note.soundSlotId !== undefined && (!id(note.soundSlotId) || note.pitchRole !== undefined)) ||
            (note.pitchRole !== undefined && !["musical", "fixedTrigger"].includes(note.pitchRole as string)) ||
            (note.enabled !== undefined && typeof note.enabled !== "boolean") ||
            (note.velocity !== undefined && !integer(note.velocity, 1, 127)) ||
            (note.releaseVelocity !== undefined && !integer(note.releaseVelocity, 0, 127)) ||
            (note.channel !== undefined && !integer(note.channel, 1, 16)) ||
            (note.probability !== undefined && (typeof note.probability !== "number" || !(note.probability >= 0 && note.probability <= 1))) ||
            (note.velocityDeviation !== undefined && (!integer(note.velocityDeviation, -126, 126) ||
              typeof note.velocity !== "number" || !integer(note.velocity + note.velocityDeviation, 1, 127)))) throw invalid(notePath);
        if (typeof note.soundSlotId === "string" && !slots.has(note.soundSlotId)) {
          throw new SdkError("SDK.UNRESOLVED_RESOURCE", `Undeclared Sound Slot at ${notePath}/soundSlotId.`);
        }
      }
    }
  }
}

function inspectDraftTimeline(timeline: Record<string, unknown>): void {
  const invalid = () => new SdkError("SDK.INVALID_STRUCTURE", "Invalid draft Score Timeline entry.");
  const tick = (value: unknown, min = 0, max = Number.MAX_SAFE_INTEGER): value is number =>
    typeof value === "number" && Number.isSafeInteger(value) && value >= min && value <= max;
  const shape = (value: unknown, required: readonly string[], optional: readonly string[] = []): value is Record<string, unknown> =>
    isObject(value) && required.every(key => Object.hasOwn(value, key)) &&
    Object.keys(value).every(key => required.includes(key) || optional.includes(key));
  if (!shape(timeline, ["sections", "tempoChanges", "meterChanges"], ["keyChanges", "duration", "barOrigin"]) ||
      (timeline.duration !== undefined && !tick(timeline.duration)) || (timeline.barOrigin !== undefined && !tick(timeline.barOrigin)) ||
      (timeline.keyChanges !== undefined && !Array.isArray(timeline.keyChanges))) throw invalid();
  const tempos = timeline.tempoChanges as unknown[], meters = timeline.meterChanges as unknown[];
  if (!tempos.length || !meters.length) throw invalid();
  for (const tempo of tempos) {
    if (!shape(tempo, ["at", "bpm"]) || !tick(tempo.at) || typeof tempo.bpm !== "number" || !(tempo.bpm > 0 && tempo.bpm <= 1000)) throw invalid();
  }
  for (const meter of meters) {
    if (!shape(meter, ["at", "numerator", "denominator"], ["beatGroups"]) || !tick(meter.at) ||
        !tick(meter.numerator, 1, 64) || ![1, 2, 4, 8, 16, 32, 64].includes(meter.denominator as number)) throw invalid();
    const groups = meter.beatGroups;
    if (groups !== undefined && (!Array.isArray(groups) || !groups.length || groups.length > 64 ||
        !groups.every(group => tick(group, 1, 64)) || groups.reduce((sum, group) => sum + group, 0) !== meter.numerator)) throw invalid();
  }
  for (const section of timeline.sections as unknown[]) {
    if (!shape(section, ["id", "name", "start", "duration"], ["role", "localizedNames"]) ||
        typeof section.id !== "string" || !section.id || typeof section.name !== "string" || !section.name ||
        !tick(section.start) || !tick(section.duration, 1, Number.MAX_SAFE_INTEGER - section.start) ||
        (section.role !== undefined && typeof section.role !== "string") ||
        (section.localizedNames !== undefined && !isObject(section.localizedNames))) throw invalid();
  }
}

export interface CoreTitleEditPreview {
  readonly originalIdentity: Readonly<ArtifactIdentity>;
  readonly resultIdentity: Readonly<ArtifactIdentity>;
  readonly previousTitle: string;
  readonly nextTitle: string;
  readonly changedPointers: readonly "/song/title"[];
}

/** Preview the exact standalone Core bytes that a title edit would produce. */
export async function previewCoreTitleEdit(
  source: Uint8Array, title: string, maxByteLength: number,
): Promise<Readonly<CoreTitleEditPreview>> {
  requireCoreTitle(title);
  const core = inspectCore(source, maxByteLength);
  const result = titleEditedBytes(core, title, maxByteLength);
  const originalIdentity = await core.original.identify();
  const changed = result !== core.original;
  const resultIdentity = changed ? await result.identify() : originalIdentity;
  const changedPointers: readonly "/song/title"[] = changed ? ["/song/title"] : [];
  return Object.freeze({
    originalIdentity, resultIdentity, previousTitle: core.title, nextTitle: title,
    changedPointers: Object.freeze(changedPointers),
  });
}

function requireCoreTitle(title: string, field: "title" | "subtitle" = "title"): void {
  if (typeof title !== "string" || /[\uD800-\uDFFF]/u.test(title)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a Unicode scalar string for the Core " + field + ".");
  }
}

function titleEditedBytes(core: CoreInspection<CoreReadVersion>, title: string, maxByteLength: number): ByteSequence {
  if (title === core.title) return core.original;
  if (title.length > maxByteLength) throw new SdkError("SDK.RESOURCE_LIMIT", "Core title exceeds the byte limit.");
  return replaceValidatedNestedString(core.original.copyBytes(), "song", "title", title, maxByteLength);
}

/** Produce a standalone Core revision with only the /song/title token changed. */
export async function replaceCoreTitle(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, title: string, maxByteLength: number,
): Promise<ByteSequence> {
  return replaceCoreSongString(source, expected, "title", title, maxByteLength);
}

/** Produce a candidate Core revision with only the /song/title token changed. */
export async function replaceCandidateCoreTitle(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, title: string, maxByteLength: number,
): Promise<ByteSequence> {
  return replaceCoreSongString(source, expected, "title", title, maxByteLength, "replace", "6.0.0");
}

/** Set the subtitle of a standalone candidate Core, or remove it with null. */
export async function setCandidateCoreSubtitle(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, subtitle: string | null, maxByteLength: number,
): Promise<ByteSequence> {
  return replaceCoreSongString(source, expected, "subtitle", subtitle === null ? "" : subtitle, maxByteLength,
    subtitle === null ? "remove" : "set", "6.0.0");
}

export interface CoreSubtitleEditPreview {
  readonly originalIdentity: Readonly<ArtifactIdentity>;
  readonly resultIdentity: Readonly<ArtifactIdentity>;
  readonly previousSubtitle: string;
  readonly nextSubtitle: string;
  readonly changedPointers: readonly "/song/subtitle"[];
}

export interface CoreSubtitlePresenceEditPreview extends Omit<CoreSubtitleEditPreview, "previousSubtitle" | "nextSubtitle"> {
  readonly previousSubtitle: string | null;
  readonly nextSubtitle: string | null;
}

/** Preview replacement of an existing standalone Core subtitle. */
export async function previewCoreSubtitleEdit(
  source: Uint8Array, subtitle: string, maxByteLength: number,
): Promise<Readonly<CoreSubtitleEditPreview>> {
  return previewSubtitleChange(source, subtitle, maxByteLength, "replace");
}

/** Preview insertion of a missing subtitle. */
export async function previewCoreSubtitleAddition(
  source: Uint8Array, subtitle: string, maxByteLength: number,
): Promise<Readonly<CoreSubtitlePresenceEditPreview>> {
  const preview = await previewSubtitleChange(source, subtitle, maxByteLength, "add");
  return Object.freeze({ ...preview, previousSubtitle: null });
}

/** Preview deletion of an existing subtitle. */
export async function previewCoreSubtitleRemoval(
  source: Uint8Array, maxByteLength: number,
): Promise<Readonly<CoreSubtitlePresenceEditPreview>> {
  const preview = await previewSubtitleChange(source, "", maxByteLength, "remove");
  return Object.freeze({ ...preview, nextSubtitle: null });
}

async function previewSubtitleChange(
  source: Uint8Array, subtitle: string, maxByteLength: number, action: "add" | "replace" | "remove",
): Promise<Readonly<CoreSubtitleEditPreview>> {
  requireCoreTitle(subtitle, "subtitle");
  const core = inspectCore(source, maxByteLength);
  const { previousSubtitle, result } = subtitleEditedBytes(core, subtitle, maxByteLength, action);
  const originalIdentity = await core.original.identify();
  const changed = result !== core.original;
  const changedPointers: readonly "/song/subtitle"[] = changed ? ["/song/subtitle"] : [];
  return Object.freeze({
    originalIdentity,
    resultIdentity: changed ? await result.identify() : originalIdentity,
    previousSubtitle,
    nextSubtitle: subtitle,
    changedPointers: Object.freeze(changedPointers),
  });
}

/** Replace an existing original-language subtitle in standalone Core. */
export async function replaceCoreSubtitle(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, subtitle: string, maxByteLength: number,
): Promise<ByteSequence> {
  return replaceCoreSongString(source, expected, "subtitle", subtitle, maxByteLength);
}

/** Insert an original-language subtitle when the field is absent. */
export async function addCoreSubtitle(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, subtitle: string, maxByteLength: number,
): Promise<ByteSequence> {
  return replaceCoreSongString(source, expected, "subtitle", subtitle, maxByteLength, "add");
}

/** Delete an existing original-language subtitle. */
export async function removeCoreSubtitle(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, maxByteLength: number,
): Promise<ByteSequence> {
  return replaceCoreSongString(source, expected, "subtitle", "", maxByteLength, "remove");
}

async function replaceCoreSongString(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, field: "title" | "subtitle",
  value: string, maxByteLength: number, action: "add" | "replace" | "remove" | "set" = "replace",
  version: "5.4.0" | "6.0.0" = "5.4.0",
): Promise<ByteSequence> {
  requireCoreTitle(value, field);
  const original = ByteSequence.capture(source, maxByteLength);
  const core = inspectCoreVersion(original, parseJson(original.copyBytes()), version);
  if (expected === null || typeof expected !== "object") {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected an original Core identity.");
  }
  const { sha256, byteLength } = expected;
  if (typeof sha256 !== "string" || !/^[0-9a-f]{64}$/.test(sha256) || !Number.isSafeInteger(byteLength) || byteLength < 0) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a SHA-256 and byte length for the original Core.");
  }
  const actual = await core.original.identify();
  if (actual.sha256 !== sha256 || actual.byteLength !== byteLength) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Original Core identity does not match the " + field + " edit.");
  }
  const edited = field === "title" ? titleEditedBytes(core, value, maxByteLength)
    : subtitleEditedBytes(core, value, maxByteLength, action).result;
  if (version === "6.0.0" && edited !== core.original) requireCandidateMetadataExtensionReview(original.copyBytes());
  return edited;
}

export function requireCandidateMetadataExtensionReview(bytes: Uint8Array): void {
  const root = parseJson(bytes);
  if (!isObject(root) || !isObject(root.extensions)) return;
  for (const extension of Object.values(root.extensions)) {
    if (isObject(extension) && extension.status === "current" &&
        isObject(extension.dependencies) && extension.dependencies.scope === "document") {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Candidate Score metadata edit requires review of a current document-dependent Core extension.");
    }
  }
}

function subtitleEditedBytes(
  core: CoreInspection<CoreReadVersion>, subtitle: string, maxByteLength: number, action: "add" | "replace" | "remove" | "set" = "replace",
) {
  const bytes = core.original.copyBytes();
  const root = parseJson(bytes);
  const song = isObject(root) ? root.song : undefined;
  const hasSubtitle = isObject(song) && Object.prototype.hasOwnProperty.call(song, "subtitle");
  if (action === "add" || (action === "set" && !hasSubtitle)) {
    if (hasSubtitle) throw new SdkError("SDK.INVALID_ARGUMENT", "Core already has a subtitle.");
    if (subtitle.length > maxByteLength) throw new SdkError("SDK.RESOURCE_LIMIT", "Core subtitle exceeds the byte limit.");
    const result = insertValidatedNestedString(bytes, "song", "title", "subtitle", subtitle, maxByteLength);
    return { previousSubtitle: "", result };
  }
  if (!isObject(song) || !hasSubtitle) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Core subtitle edit requires an existing subtitle.");
  }
  if (typeof song.subtitle !== "string") {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected song.subtitle to be a string.");
  }
  const previousSubtitle = song.subtitle;
  if (action === "remove") {
    return { previousSubtitle, result: removeValidatedNestedString(bytes, "song", "subtitle", maxByteLength) };
  }
  if (subtitle === previousSubtitle) return { previousSubtitle, result: core.original };
  if (subtitle.length > maxByteLength) throw new SdkError("SDK.RESOURCE_LIMIT", "Core subtitle exceeds the byte limit.");
  const result = replaceValidatedNestedString(bytes, "song", "subtitle", subtitle, maxByteLength);
  return { previousSubtitle, result };
}

function isObject(value: unknown): value is Record<string, unknown> {
  return value !== null && typeof value === "object" && !Array.isArray(value);
}

function requireArrays(value: unknown, fields: string[]): void {
  if (!isObject(value) || !fields.every((field) => Array.isArray(value[field]))) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "A required Core collection is missing or is not an array.");
  }
}
