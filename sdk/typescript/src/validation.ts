import { SdkError } from "./errors.js";
import { indexPlanTracks, inspectPlanParts } from "./native-session.js";
import { inspectCore, inspectCoreValue, inspectCoreVersion } from "./core.js";
import type { CoreInspection, CoreReadVersion } from "./core.js";
import { ByteSequence } from "./index.js";
import { parseJson } from "./json.js";
import { inspectCoreVocalReferences, inspectDraftEntityRefs, inspectInterchange, inspectInterchangeTargets, inspectNotation } from "./core-references.js";

/** Validate Interchange references and declared digests without opening source URIs. */
export function validateCoreInterchange(source: Uint8Array, maxByteLength: number) {
  const original = ByteSequence.capture(source, maxByteLength);
  const root = object(parseJson(original.copyBytes()));
  const core = inspectCoreValue(original, root);
  return Object.freeze({ core, requiredResourceIds: Object.freeze([...inspectInterchange(root)].sort()),
    deferredTargets: inspectInterchangeTargets(root) });
}

function object(value: unknown): Record<string, unknown> {
  if (value === null || typeof value !== "object" || Array.isArray(value)) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a Core reference owner or target object.");
  }
  return value as Record<string, unknown>;
}

function index(values: unknown, spend?: () => void): Set<string> {
  if (!Array.isArray(values)) throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a Core target array.");
  const ids = new Set<string>();
  for (const value of values) {
    spend?.();
    const id = object(value).id;
    if (typeof id !== "string" || id.length === 0 || ids.has(id)) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Missing or ambiguous Core target ID.");
    }
    ids.add(id);
  }
  return ids;
}

function resolve(id: unknown, targets: Set<string>): string {
  if (typeof id !== "string" || !targets.has(id)) {
    throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Song reference does not point to a declared Core target.");
  }
  return id;
}

/** Validate Core song-to-melody and song-to-lyric-document references. */
export function validateCoreSongReferences(source: Uint8Array, maxByteLength: number) {
  const core = inspectCore(source, maxByteLength);
  const root = object(parseJson(core.original.copyBytes()));
  validateSongReferenceValue(root);
  return Object.freeze({ scope: "core-song-references" as const, core });
}

/** Validate Core lyric and voice references independently of Special Tracks. */
export function validateCoreVocalReferences(source: Uint8Array, maxByteLength: number) {
  const original = ByteSequence.capture(source, maxByteLength);
  const root = object(parseJson(original.copyBytes()));
  const version = root.version;
  if (version !== "5.4.0" && version !== "6.0.0-draft.1" && version !== "6.0.0") {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected Core 5.4.0, 6.0.0-draft.1 or 6.0.0.");
  }
  const core = inspectCoreVersion(original, root, version);
  const { documents, voices } = inspectCoreVocalReferences(root);
  return Object.freeze({ scope: "core-vocal-references" as const, core,
    documentIds: Object.freeze([...documents.keys()]), voiceIds: Object.freeze([...voices.keys()]) });
}

/** Validate the local targets of Special Tracks declarations in a baseline Core. */
export function validateCoreSpecialTrackReferences(source: Uint8Array, maxByteLength: number) {
  const core = inspectCore(source, maxByteLength);
  const root = object(parseJson(core.original.copyBytes()));
  inspectCoreSpecialTrackReferences(root);
  return Object.freeze({ scope: "core-special-track-references" as const, core });
}

export function inspectCoreSpecialTrackReferences(root: Record<string, unknown>): void {
  if (root.specialTracks !== undefined) {
    const profile = object(root.specialTracks);
    if (profile.profileVersion !== "1.0.0" || !Array.isArray(profile.tracks)) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Expected Special Tracks 1.0.0 declarations.");
    }
    const specialIds = index([profile, ...profile.tracks]);
    const declarations = profile.tracks.map(object);
    const { documents, voices } = inspectCoreVocalReferences(root);
    const checkIds = (value: unknown, path: string) => {
      const items = value === undefined ? [] : value;
      if (!Array.isArray(items)) throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a Core declaration array.");
      const owners = items.map(object);
      const collision = owners.findIndex(row => typeof row.id === "string" && specialIds.has(row.id));
      if (collision !== -1) {
        throw new SdkError("SDK.INVALID_STRUCTURE", `Special Tracks ID collides with ${path}/${collision}/id.`);
      }
      return owners;
    };
    for (const key of ["soundSlots", "resources", "drumKits", "contributors", "takeGroups", "ensembleInteractions"]) checkIds(root[key], `/${key}`);
    for (const [key, fields] of [["timeline", ["sections", "keyChanges"]], ["harmony", ["chords", "scales"]],
      ["lyrics", ["documents", "voices", "phrases", "units", "alignments"]], ["midi", ["buses"]],
      ["song", ["alternateTitles", "credits", "genres", "moods"]], ["provenance", ["records"]],
      ["presentation", ["roleDefinitions"]], ["phraseLibrary", ["templates", "instances"]],
      ["generation", ["processes"]]] as const) {
      if (root[key] !== undefined) for (const field of fields) checkIds(object(root[key])[field], `/${key}/${field}`);
    }
    const scale = object(root.song).scale;
    if (scale !== undefined && specialIds.has(object(scale).id as string)) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Special Tracks ID collides with /song/scale/id.");
    }
    if (root.clipChoices !== undefined) {
      for (const [i, group] of checkIds(object(root.clipChoices).groups, "/clipChoices/groups").entries()) {
        checkIds(group.candidates, `/clipChoices/groups/${i}/candidates`);
      }
    }
    for (const [ti, track] of checkIds(root.tracks, "/tracks").entries()) {
      const trackPath = `/tracks/${ti}`;
      checkIds(track.directions, `${trackPath}/directions`);
      for (const [ci, clip] of checkIds(track.clips, `${trackPath}/clips`).entries()) {
        const clipPath = `${trackPath}/clips/${ci}`;
        checkIds(clip.notes, `${clipPath}/notes`);
        checkIds(clip.midiEvents, `${clipPath}/midiEvents`);
        for (const [pi, performance] of checkIds(clip.vocalPerformances, `${clipPath}/vocalPerformances`).entries()) {
          for (const field of ["phonemeEvents", "pitchCurves", "expressionCurves", "techniques", "breathEvents"]) {
            checkIds(performance[field], `${clipPath}/vocalPerformances/${pi}/${field}`);
          }
        }
      }
    }
    for (const [i, plan] of checkIds(root.performancePlans, "/performancePlans").entries()) {
      checkIds(plan.visits, `/performancePlans/${i}/visits`);
    }
    const vocalTracks = new Set(declarations.filter(row => row.kind === "vocal").map(row => row.id));
    const declaredVoices = new Set<unknown>();
    const requireTargets = (values: unknown, accepts: (id: unknown) => boolean, field: string) => {
      if (!Array.isArray(values) || !values.length || new Set(values).size !== values.length ||
          values.some(id => typeof id !== "string" || !id)) {
        throw new SdkError("SDK.INVALID_STRUCTURE", `Invalid Special Tracks ${field} list.`);
      }
      if (!values.every(accepts)) throw new SdkError("SDK.UNRESOLVED_RESOURCE", `Unresolved Special Tracks ${field} target.`);
    };
    for (const row of declarations) {
      if (row.kind === "lyrics") {
        if (typeof row.documentId !== "string" || !documents.has(row.documentId)) {
          throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Special Tracks lyric document does not resolve.");
        }
        if (row.voiceIds !== undefined) requireTargets(row.voiceIds,
          id => typeof id === "string" && voices.get(id)?.documentId === row.documentId, "voiceIds");
      } else if (row.kind === "vocal") {
        if (typeof row.voiceId !== "string" || !voices.has(row.voiceId)) {
          throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Special Tracks vocal Voice does not resolve.");
        }
        if (declaredVoices.has(row.voiceId)) throw new SdkError("SDK.INVALID_STRUCTURE", "Voice has multiple Vocal declarations.");
        declaredVoices.add(row.voiceId);
      } else if (row.kind === "chorus") {
        requireTargets(row.memberTrackIds, id => vocalTracks.has(id), "memberTrackIds");
      } else throw new SdkError("SDK.INVALID_STRUCTURE", "Unknown Special Tracks declaration kind.");
    }
  }
}

/** Inspect draft Core metadata and Song references, retaining the exact input bytes. */
export function inspectNativeCoreDraft(source: Uint8Array, maxByteLength: number) {
  return inspectNativeCoreVersion(source, maxByteLength, "6.0.0-draft.1");
}

export function inspectNativeCoreCandidate(source: Uint8Array, maxByteLength: number) {
  return inspectNativeCoreVersion(source, maxByteLength, "6.0.0");
}

function inspectNativeCoreVersion<Version extends CoreReadVersion>(source: Uint8Array, maxByteLength: number, version: Version) {
  const original = ByteSequence.capture(source, maxByteLength);
  const root = object(parseJson(original.copyBytes()));
  return inspectNativeCoreValue(original, root, version);
}

export function inspectEditionCore(original: ByteSequence) {
  const root = object(parseJson(original.copyBytes()));
  if (root.version === "6.0.0") return inspectNativeCoreValue(original, root, "6.0.0");
  if (root.version === "5.4.0") return inspectCoreVersion(original, root, "5.4.0");
  if (typeof root.version !== "string") throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a Core version string.");
  throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected OSTF Core 5.4.0 or 6.0.0.");
}

function inspectNativeCoreValue<Version extends CoreReadVersion>(original: ByteSequence, root: Record<string, unknown>, version: Version) {
  const inspection = inspectCoreVersion(original, root, version);
  validateSongReferenceValue(root);
  if (version === "6.0.0") {
    if (root.specialTracks === undefined) inspectCoreVocalReferences(root);
    else inspectCoreSpecialTrackReferences(root);
    inspectInterchange(root);
    inspectDraftEntityRefs(root);
    if (root.notation !== undefined) inspectNotation(root);
  }
  return inspection;
}

type CoreResourceRow = { id: string; kind: string; uri: string; name?: string; sha256?: string };

export function coreResourceDeclarations(rows: unknown[]) {
  const [problem] = inspectResourceRows(rows, "core");
  if (problem) throw new SdkError("SDK.INVALID_STRUCTURE", `Invalid Core resource at ${problem.pointer}: ${problem.keyword}.`);
  const byId = new Map<string, CoreResourceRow>();
  for (const row of rows as CoreResourceRow[]) {
    if (byId.has(row.id)) throw new SdkError("SDK.INVALID_STRUCTURE", "Ambiguous Core resource ID.");
    byId.set(row.id, row);
  }
  return byId;
}

/** Match host-supplied bytes to one standalone Core resource without opening its URI. */
export async function inspectSuppliedCoreResource(
  source: Uint8Array, resourceId: string, supplied: Uint8Array, maxScoreBytes: number, maxResourceBytes: number,
) {
  const score = ByteSequence.capture(source, maxScoreBytes);
  const root = object(parseJson(score.copyBytes()));
  if (root.version !== "5.4.0" && root.version !== "6.0.0") {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected standalone OSTF Core 5.4.0 or 6.0.0.");
  }
  inspectCoreVersion(score, root, root.version);
  const declaration = coreResourceDeclarations(root.resources as unknown[]).get(resourceId);
  if (!declaration) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Expected a declared Core resource ID.");
  const declaredSha256 = declaration.sha256 ?? null;
  const bytes = ByteSequence.capture(supplied, maxResourceBytes);
  const identity = await bytes.identify();
  if (declaredSha256 !== null && identity.sha256 !== declaredSha256) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Supplied bytes differ from the declared Core resource SHA-256.");
  }
  return Object.freeze({ resourceId, uri: declaration.uri, kind: declaration.kind, declaredSha256,
    scoreIdentity: await score.identify(), identity, bytes });
}

/** Report structural findings for the pinned Core 5.4 resource rows. */
export function validateCoreResourceStructure(source: Uint8Array, maxByteLength: number) {
  const original = ByteSequence.capture(source, maxByteLength);
  const root = object(parseJson(original.copyBytes()));
  const core = inspectCoreValue(original, root);
  return inspectCoreResourceStructure(core, root.resources as unknown[]);
}

export function inspectCoreResourceStructure(
  core: CoreInspection, resources = object(parseJson(core.original.copyBytes())).resources as unknown[],
) {
  return Object.freeze({ scope: "core-resource-structure" as const, core,
    diagnostics: inspectResourceRows(resources, "core") });
}

const resourceRowKinds = {
  core: ["audio", "midi", "text", "other"],
  dsp: ["coefficients", "state", "evidence", "other"],
  expression: ["vocabulary", "calibration", "mapping", "evidence", "other"],
  reproducibility: ["source", "reference", "output", "recipe", "state", "environment", "evidence", "document", "other"],
  generation: ["snapshot-project", "engine-state", "parameters", "evidence", "other"],
};

type ReportStructure = (pointer: string, keyword: string) => void;

function isStructureObject(value: unknown): value is Record<string, unknown> {
  return value !== null && typeof value === "object" && !Array.isArray(value);
}

function pointerField(key: string): string {
  return key.replaceAll("~", "~0").replaceAll("/", "~1");
}

function reportClosedFields(row: Record<string, unknown>, fields: readonly string[], path: string, report: ReportStructure) {
  for (const key of Object.keys(row).sort()) {
    if (!fields.includes(key)) report(`${path}/${pointerField(key)}`, "additionalProperties");
  }
  for (const key of fields) {
    if (!Object.hasOwn(row, key)) report(`${path}/${key}`, "required");
  }
}

const manifestAssetFields = {
  assets: { required: ["id", "path", "purpose", "sha256", "mediaType", "sizeBytes"], optional: ["license", "copyright"] },
  bindings: { required: ["documentPath", "resourceId", "assetId", "resourceKind"], optional: [] },
  externalAssets: { required: ["id", "uri", "purpose", "onMissing", "authorizationRequired"], optional: ["sha256"] },
};

export function inspectManifestAssetStructure(manifest: Record<string, unknown>) {
  const diagnostics: Readonly<{ pointer: string; keyword: string; memberPath: string }>[] = [];
  const report: ReportStructure = (pointer, keyword) => {
    diagnostics.push(Object.freeze({ pointer, keyword, memberPath: "manifest.json" }));
  };
  for (const [section, { required, optional }] of Object.entries(manifestAssetFields)) {
    if (section === "externalAssets" && !Object.hasOwn(manifest, section)) continue;
    const rows = manifest[section];
    const path = `/${section}`;
    if (!Array.isArray(rows)) {
      report(path, Object.hasOwn(manifest, section) ? "type" : "required");
      continue;
    }
    for (const [index, row] of rows.entries()) {
      const base = `${path}/${index}`;
      if (!isStructureObject(row)) {
        report(base, "type");
        continue;
      }
      const fields = [...required, ...optional];
      for (const key of Object.keys(row).sort()) {
        if (!fields.includes(key)) report(`${base}/${pointerField(key)}`, "additionalProperties");
      }
      for (const key of fields) {
        const pointer = `${base}/${key}`;
        if (!Object.hasOwn(row, key)) {
          if (required.includes(key)) report(pointer, "required");
          continue;
        }
        const value = row[key];
        if (key === "authorizationRequired") {
          if (value !== true) report(pointer, "const");
        } else if (key === "sizeBytes") {
          if (typeof value !== "number" || !Number.isInteger(value)) report(pointer, "type");
          else if (value < 0) report(pointer, "minimum");
        } else if (typeof value !== "string") report(pointer, "type");
        else if (key === "path" || key === "documentPath") {
          if (!value) report(pointer, "minLength");
          else if ([...value].length > 1024) report(pointer, "maxLength");
          else if (!/^(?!\/)(?!.*(?:^|\/)\.\.?\/)(?!.*\\)(?!.*:\/\/)[^\x00-\x1F\x7F]+$/u.test(value)) report(pointer, "pattern");
        } else if (["id", "resourceId", "assetId"].includes(key) && !/^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$/u.test(value)) report(pointer, "pattern");
        else if (key === "sha256" && !/^[a-f0-9]{64}$/u.test(value)) report(pointer, "pattern");
        else if (key === "uri" && !value.startsWith("https://")) report(pointer, "pattern");
        else if (key === "mediaType" && [...value].length < 3) report(pointer, "minLength");
        else if (key === "purpose" && section === "externalAssets" && !value) report(pointer, "minLength");
        else if (key === "purpose" && section === "assets" && !["audioSource", "pluginState", "midi", "preset", "scoreAttachment", "other"].includes(value)) report(pointer, "enum");
        else if (key === "onMissing" && value !== "warn" && value !== "fail") report(pointer, "enum");
        else if (key === "resourceKind" && !["coreResource", "productionAsset", "generationResource", "expressionResource", "dspResource", "reproducibilityResource"].includes(value)) report(pointer, "enum");
      }
    }
  }
  return Object.freeze(diagnostics);
}

const manifestScoreVersions = ["4.3.0", "5.0.0", "5.1.0", "5.2.0", "5.3.0", "5.4.0"];
const manifestDocumentRoles = ["productionSession", "distributedSession", "supplement", "metadata",
  "generation", "expression", "dsp", "reproducibility"];
const manifestCompanions = [
  { role: "generation", family: "OSTF-Generative-Music", binding: "generationResource", scores: ["5.3.0", "5.4.0"] },
  { role: "expression", family: "OSTF-Musical-Expression", binding: "expressionResource", scores: ["5.4.0"] },
  { role: "dsp", family: "OSTF-Portable-DSP", binding: "dspResource", scores: ["5.4.0"] },
  { role: "reproducibility", family: "OSTF-Reproducibility", binding: "reproducibilityResource", scores: ["5.4.0"] },
];

function inspectManifestCompanions(manifest: Record<string, unknown>, scoreVersion: unknown, report: ReportStructure) {
  const documents = Array.isArray(manifest.documents) ? manifest.documents : [];
  const bindings = Array.isArray(manifest.bindings) ? manifest.bindings : [];
  const counts = new Map<string, number>();
  for (const [i, row] of documents.entries()) {
    if (!isStructureObject(row)) continue;
    const path = `/documents/${i}`;
    const byRole = manifestCompanions.find(rule => rule.role === row.role);
    const byFamily = manifestCompanions.find(rule => rule.family === row.family);
    if (byRole) {
      const count = (counts.get(byRole.role) ?? 0) + 1;
      counts.set(byRole.role, count);
      if (count > 1) report(`${path}/role`, "maxContains");
      if (!byRole.scores.some(version => version === scoreVersion)) report(`${path}/role`, "not");
      if (Object.hasOwn(row, "family") && row.family !== byRole.family) report(`${path}/family`, "const");
    }
    const expected = byRole ?? byFamily;
    if (expected && Object.hasOwn(row, "version")) {
      const versions = expected.role === "generation" ? ["1.0.0", "1.1.0"] : ["1.0.0"];
      const selected = expected.role === "generation" && byRole?.scores.some(version => version === scoreVersion)
        ? scoreVersion === "5.4.0" ? "1.1.0" : "1.0.0" : undefined;
      if (selected !== undefined ? row.version !== selected : !versions.some(version => version === row.version)) {
        report(`${path}/version`, selected === undefined && versions.length > 1 ? "enum" : "const");
      }
    }
    const family = row.family;
    const exchange = family === "OSTF-Generation-Exchange";
    const supplement = exchange || family === "OSTF-Implementation-Profile" || family === "OSTF-Lite" || family === "OSTF-Efficient-Exchange";
    const role = byFamily?.role ?? (supplement ? "supplement" : family === "OSTF-Production-Session" ? "productionSession"
      : typeof family === "string" && /^OSTF-Distributed-Session-0\.[2-7]$/u.test(family) ? "distributedSession" : undefined);
    if (role !== undefined && Object.hasOwn(row, "role") && row.role !== role) report(`${path}/role`, "const");
    if (supplement && Object.hasOwn(row, "version") && row.version !== "1.0.0" && (!exchange || row.version !== "1.1.0")) {
      report(`${path}/version`, exchange ? "enum" : "const");
    }
  }
  for (const [i, row] of bindings.entries()) {
    if (!isStructureObject(row)) continue;
    const rule = manifestCompanions.find(item => item.binding === row.resourceKind);
    if (!rule) continue;
    const path = `/bindings/${i}/resourceKind`;
    if (!rule.scores.some(version => version === scoreVersion)) report(path, "not");
    if (Array.isArray(manifest.documents) && !counts.has(rule.role)) report(path, "contains");
  }
}

export function inspectManifestStructure(manifest: Record<string, unknown>) {
  const diagnostics: Readonly<{ pointer: string; keyword: string; memberPath: string }>[] = [];
  const report: ReportStructure = (pointer, keyword) => {
    diagnostics.push(Object.freeze({ pointer, keyword, memberPath: "manifest.json" }));
  };
  const required = ["packageFormat", "packageVersion", "projectId", "title", "score", "documents", "assets", "bindings"];
  const optional = ["externalAssets", "metadata", "extensions"];
  for (const key of Object.keys(manifest).sort()) {
    if (!required.includes(key) && !optional.includes(key)) report(`/${pointerField(key)}`, "additionalProperties");
  }
  // Asset and binding presence is checked by the existing section validator.
  for (const key of required.slice(0, 6)) {
    if (!Object.hasOwn(manifest, key)) report(`/${key}`, "required");
  }
  for (const key of ["metadata", "extensions"]) {
    if (Object.hasOwn(manifest, key) && !isStructureObject(manifest[key])) report(`/${key}`, "type");
  }
  for (const key of ["projectId", "title"]) {
    if (!Object.hasOwn(manifest, key)) continue;
    const value = manifest[key];
    if (typeof value !== "string") report(`/${key}`, "type");
    else if (key === "title" && !value) report("/title", "minLength");
    else if (key === "projectId" && !/^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$/u.test(value)) report("/projectId", "pattern");
  }
  const score = manifest.score;
  if (Object.hasOwn(manifest, "score")) {
    if (!isStructureObject(score)) report("/score", "type");
    else {
      inspectManifestDescriptor(score, "/score", ["path", "format", "version", "sha256"], [], report);
      if (Object.hasOwn(score, "format") && score.format !== "OSTF") report("/score/format", "const");
      if (Object.hasOwn(score, "version") && !manifestScoreVersions.includes(score.version as string)) report("/score/version", "enum");
    }
  }
  if (Object.hasOwn(manifest, "documents")) {
    if (!Array.isArray(manifest.documents)) report("/documents", "type");
    else for (const [i, descriptor] of manifest.documents.entries()) {
      const path = `/documents/${i}`;
      if (!isStructureObject(descriptor)) {
        report(path, "type");
        continue;
      }
      inspectManifestDescriptor(descriptor, path, ["id", "role", "path", "family", "version", "sha256"], ["required"], report);
      if (Object.hasOwn(descriptor, "role") && !manifestDocumentRoles.includes(descriptor.role as string)) report(`${path}/role`, "enum");
      const scoreIndex = isStructureObject(score) ? manifestScoreVersions.indexOf(score.version as string) : -1;
      if (scoreIndex < 0 || (descriptor.role !== "productionSession" && descriptor.role !== "distributedSession")) continue;
      const production = descriptor.role === "productionSession";
      const revision = `0.${scoreIndex + 2}`;
      const family = production ? "OSTF-Production-Session" : `OSTF-Distributed-Session-${revision}`;
      if (Object.hasOwn(descriptor, "family") && descriptor.family !== family) report(`${path}/family`, "const");
      if (Object.hasOwn(descriptor, "version") && descriptor.version !== (production ? `${revision}.0` : revision)) report(`${path}/version`, "const");
    }
  }
  inspectManifestCompanions(manifest, isStructureObject(score) ? score.version : undefined, report);
  return Object.freeze([...diagnostics, ...inspectManifestAssetStructure(manifest)]);
}

function inspectManifestDescriptor(row: Record<string, unknown>, path: string, required: string[], optional: string[], report: ReportStructure) {
  for (const key of Object.keys(row).sort()) {
    if (!required.includes(key) && !optional.includes(key)) report(`${path}/${pointerField(key)}`, "additionalProperties");
  }
  for (const key of required) {
    if (!Object.hasOwn(row, key)) {
      report(`${path}/${key}`, "required");
      continue;
    }
    if (key === "format" || key === "role" || (key === "version" && path === "/score")) continue;
    const value = row[key];
    const pointer = `${path}/${key}`;
    if (typeof value !== "string") report(pointer, "type");
    else if ((key === "family" || key === "version" || key === "path") && !value) report(pointer, "minLength");
    else if (key === "path" && [...value].length > 1024) report(pointer, "maxLength");
    else if (key === "path" && !/^(?!\/)(?!.*(?:^|\/)\.\.?\/)(?!.*\\)(?!.*:\/\/)[^\x00-\x1F\x7F]+$/u.test(value)) report(pointer, "pattern");
    else if (key === "id" && !/^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$/u.test(value)) report(pointer, "pattern");
    else if (key === "sha256" && !/^[a-f0-9]{64}$/u.test(value)) report(pointer, "pattern");
  }
  if (Object.hasOwn(row, "required") && optional.includes("required") && typeof row.required !== "boolean") report(`${path}/required`, "type");
}

function inspectDecodedAudio(value: Record<string, unknown>, path: string, report: ReportStructure) {
  reportClosedFields(value, ["sampleRateHz", "audioChannels", "frameCount", "sampleConvention", "decoderDescription"], path, report);
  for (const [key, maximum] of [["sampleRateHz", 768000], ["frameCount", Number.MAX_SAFE_INTEGER]] as const) {
    if (!Object.hasOwn(value, key)) continue;
    const item = value[key];
    if (typeof item !== "number" || !Number.isInteger(item)) report(`${path}/${key}`, "type");
    else if (item < 1) report(`${path}/${key}`, "minimum");
    else if (item > maximum) report(`${path}/${key}`, "maximum");
  }
  if (Object.hasOwn(value, "audioChannels") && value.audioChannels !== 1 && value.audioChannels !== 2) {
    report(`${path}/audioChannels`, "enum");
  }
  if (Object.hasOwn(value, "sampleConvention") && value.sampleConvention !== "normalized-linear-amplitude") {
    report(`${path}/sampleConvention`, "const");
  }
  if (Object.hasOwn(value, "decoderDescription")) {
    if (typeof value.decoderDescription !== "string") report(`${path}/decoderDescription`, "type");
    else if (!value.decoderDescription) report(`${path}/decoderDescription`, "minLength");
  }
}

function inspectExtensions(value: Record<string, unknown>, path: string, report: ReportStructure) {
  for (const name of Object.keys(value).sort()) {
    const entryPath = `${path}/${pointerField(name)}`;
    if (!/^[a-z][a-z0-9-]*(?:\.[a-z0-9-]+)+$/u.test(name)) report(entryPath, "propertyNames");
    const entry = value[name];
    if (!isStructureObject(entry)) {
      report(entryPath, "type");
      continue;
    }
    reportClosedFields(entry, ["version", "data"], entryPath, report);
    if (Object.hasOwn(entry, "version")) {
      if (typeof entry.version !== "string") report(`${entryPath}/version`, "type");
      else if (!entry.version) report(`${entryPath}/version`, "minLength");
    }
    if (Object.hasOwn(entry, "data") && !isStructureObject(entry.data)) report(`${entryPath}/data`, "type");
  }
}

export function inspectProductionAssetRows(assets: unknown[]) {
  const diagnostics: Readonly<{ pointer: string; keyword: string }>[] = [];
  const report: ReportStructure = (pointer, keyword) => { diagnostics.push(Object.freeze({ pointer, keyword })); };
  const required = ["id", "purpose", "uri", "sha256"];
  const audioFields = ["sampleRateHz", "frameCount", "audioChannels"];
  const allowed = [...required, "mediaType", "byteLength", ...audioFields];
  for (const [index, row] of assets.entries()) {
    const path = `/assets/${index}`;
    if (!isStructureObject(row)) {
      report(path, "type");
      continue;
    }
    for (const key of Object.keys(row).sort()) {
      if (!allowed.includes(key)) report(`${path}/${pointerField(key)}`, "additionalProperties");
    }
    const audio = row.purpose === "audioSource";
    for (const key of audio ? [...required, ...audioFields, "mediaType"] : required) {
      if (!Object.hasOwn(row, key)) report(`${path}/${key}`, "required");
    }
    for (const key of allowed) {
      if (!Object.hasOwn(row, key)) continue;
      const pointer = `${path}/${key}`;
      const value = row[key];
      if (audioFields.includes(key) && !audio) report(pointer, "not");
      if (key === "byteLength" || audioFields.includes(key)) {
        if (typeof value !== "number" || !Number.isInteger(value)) report(pointer, "type");
        else if (key === "audioChannels") {
          if (value !== 1 && value !== 2) report(pointer, "enum");
        } else if (value < (key === "byteLength" ? 0 : 1)) report(pointer, "minimum");
        else if ((key === "sampleRateHz" && value > 768000) ||
                 (key === "frameCount" && value > Number.MAX_SAFE_INTEGER)) report(pointer, "maximum");
      } else if (typeof value !== "string") report(pointer, "type");
      else if (key === "purpose" && !["pluginState", "renderedAudio", "other", "audioSource"].includes(value)) report(pointer, "enum");
      else if ((key === "id" || key === "uri" || key === "mediaType") && !value) report(pointer, "minLength");
      else if (key === "id" && !/^\S+$/u.test(value)) report(pointer, "pattern");
      else if (key === "sha256" && !/^[0-9a-f]{64}$/u.test(value)) report(pointer, "pattern");
    }
  }
  return Object.freeze(diagnostics);
}

export function inspectResourceRows(resources: unknown[], family: keyof typeof resourceRowKinds) {
  const diagnostics: Readonly<{ pointer: string; keyword: string }>[] = [];
  const report = (pointer: string, keyword: string) => diagnostics.push(Object.freeze({ pointer, keyword }));
  const required = family === "core" ? ["id", "kind", "uri"] : ["id", "kind", "uri", "sha256", "byteLength", "mediaType"];
  const fields = [...required, ...(family === "core" ? ["name", "sha256"] : ["description"])];
  if (family === "generation" || family === "reproducibility") fields.push("extensions");
  if (family === "reproducibility") fields.push("dependencies", "decodedAudio");
  const kinds = resourceRowKinds[family];
  for (const [index, value] of resources.entries()) {
    const pointer = `/resources/${index}`;
    if (value === null || typeof value !== "object" || Array.isArray(value)) {
      report(pointer, "type");
      continue;
    }
    const row = value as Record<string, unknown>;
    for (const field of Object.keys(row).sort()) {
      if (!fields.includes(field)) {
        report(`${pointer}/${field.replaceAll("~", "~0").replaceAll("/", "~1")}`, "additionalProperties");
      }
    }
    for (const field of fields) {
      const path = `${pointer}/${field}`;
      if (!Object.hasOwn(row, field)) {
        if (required.includes(field)) report(path, "required");
        continue;
      }
      const item = row[field];
      if (field === "byteLength") {
        if (!Number.isInteger(item)) report(path, "type");
        else if ((item as number) < 0) report(path, "minimum");
        else if (!Number.isSafeInteger(item)) report(path, "maximum");
      } else if (field === "decodedAudio" || field === "extensions") {
        if (!isStructureObject(item)) report(path, "type");
        else if (field === "decodedAudio") inspectDecodedAudio(item, path, report);
        else inspectExtensions(item, path, report);
      } else if (field === "dependencies") {
        if (!Array.isArray(item)) report(path, "type");
        else {
          const ids = item.filter((entry): entry is string => typeof entry === "string");
          if (new Set(ids).size !== ids.length) report(path, "uniqueItems");
          for (const [i, id] of item.entries()) {
            if (typeof id !== "string") report(`${path}/${i}`, "type");
            else if (!/^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$/u.test(id)) report(`${path}/${i}`, "pattern");
          }
        }
      } else if (typeof item !== "string") report(path, "type");
      else if (field === "id" && !/^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$/u.test(item)) report(path, "pattern");
      else if (field === "kind" && !kinds.includes(item)) report(path, "enum");
      else if ((field === "uri" || field === "mediaType") && item.length === 0) report(path, "minLength");
      else if (field === "description" && (family === "generation" || family === "reproducibility") && !item) report(path, "minLength");
      if (field === "mediaType" && family === "generation" && row.kind === "snapshot-project" &&
          item !== "application/vnd.ostf-project+zip") report(path, "const");
      else if (field === "sha256" && typeof item === "string" && !/^[0-9a-f]{64}$/u.test(item)) report(path, "pattern");
    }
  }
  return Object.freeze(diagnostics);
}

function validateSongReferenceValue(root: Record<string, unknown>) {
  const song = object(root.song);
  const tracks = index(root.tracks);
  const documents = index(object(root.lyrics).documents);
  const primary = song.primaryMelodyTrackId === undefined ? undefined : resolve(song.primaryMelodyTrackId, tracks);
  if (song.melodyTrackIds !== undefined) {
    if (!Array.isArray(song.melodyTrackIds)) throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a melody track ID array.");
    const ids = song.melodyTrackIds.map((id) => resolve(id, tracks));
    if (new Set(ids).size !== ids.length || (primary !== undefined && !ids.includes(primary))) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Duplicate melody track ID or primary track absent from the melody list.");
    }
  }
  if (song.primaryLyricDocumentId !== undefined) resolve(song.primaryLyricDocumentId, documents);
}

/** Preserve standalone Core bytes and inspect version, resources and supported references. */
export async function inspectCoreMigrationSource(source: Uint8Array, maxByteLength: number) {
  const original = ByteSequence.capture(source, maxByteLength);
  const root = object(parseJson(original.copyBytes()));
  if (root.format !== "OSTF" || typeof root.version !== "string" || !root.version) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a standalone OSTF version declaration.");
  }
  const inspection = root.version === "5.4.0" ? inspectCoreValue(original, root) : null;
  const blockers: Readonly<{ code: string; pointer?: string }>[] = [];
  const resources = (Array.isArray(root.resources) ? root.resources : []).map((value, i) => {
    const entry = object(value);
    const pointer = `/resources/${i}`;
    blockers.push(Object.freeze({ code: "standalone-resource-unverified", pointer }));
    return Object.freeze({
      pointer, id: typeof entry.id === "string" ? entry.id : null, kind: typeof entry.kind === "string" ? entry.kind : null,
      uri: typeof entry.uri === "string" ? entry.uri : null, sha256: typeof entry.sha256 === "string" ? entry.sha256 : null,
    });
  });
  let songReferenceDiagnostic = null;
  let specialTrackDiagnostic = null;
  if (inspection) {
    for (const finding of coreTakeMigrationBlockers(root)) blockers.push(finding);
    try {
      validateSongReferenceValue(root);
    } catch (error) {
      if (!(error instanceof SdkError)) throw error;
      songReferenceDiagnostic = error.diagnostic;
      blockers.push(Object.freeze({ code: "song-references-unverified", pointer: "/song" }));
    }
    try {
      if (root.specialTracks === undefined) inspectCoreVocalReferences(root);
      else inspectCoreSpecialTrackReferences(root);
    } catch (error) {
      if (!(error instanceof SdkError)) throw error;
      if (root.specialTracks === undefined) {
        blockers.push(Object.freeze({ code: "vocal-references-unverified", pointer: error.pointer ?? "" }));
      } else {
        specialTrackDiagnostic = error.diagnostic;
        blockers.push(Object.freeze({ code: "special-track-references-unverified", pointer: "/specialTracks" }));
      }
    }
  } else blockers.push(Object.freeze({ code: "source-version-unsupported", pointer: "/version" }));
  blockers.push(Object.freeze({ code: "target-format-not-finalized" }));
  return Object.freeze({
    original, identity: await original.identify(), format: "OSTF" as const, version: root.version,
    inventoryStatus: inspection ? "core-metadata" : "declared-only", inspection, songReferenceDiagnostic, specialTrackDiagnostic,
    resources: Object.freeze(resources), blockers: Object.freeze(blockers),
  });
}

export type TakeSelectionDiagnosticCode =
  "invalid-history-sequence" | "invalid-history-comp-id" | "invalid-live-policy" |
  "duplicate-live-comp" | "unresolved-live-comp" | "invalid-live-weight" | "zero-live-weight";

export function inspectSavedTakeSelection(
  group: Record<string, unknown>, hasComp: (id: string) => boolean, spend?: () => void,
  audit?: (code: TakeSelectionDiagnosticCode, pointer: string) => void,
) {
  function issue(code: TakeSelectionDiagnosticCode, pointer: string): void {
    if (audit === undefined) throw new SdkError("SDK.INVALID_STRUCTURE", `Take selection ${code} at ${pointer}.`);
    audit(code, pointer);
  }
  const history = group.takeSelectionHistory === undefined ? [] : group.takeSelectionHistory;
  if (!Array.isArray(history)) throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a Take selection history array.");
  let previous = -1;
  for (const [i, value] of history.entries()) {
    spend?.();
    const entry = object(value);
    const { sequence, compId } = entry;
    if (typeof sequence !== "number" || !Number.isSafeInteger(sequence) || sequence < 0 || sequence <= previous) {
      issue("invalid-history-sequence", `/takeSelectionHistory/${i}/sequence`);
    } else previous = sequence;
    if (compId !== null && (typeof compId !== "string" || compId.length === 0)) {
      issue("invalid-history-comp-id", `/takeSelectionHistory/${i}/compId`);
    }
  }
  const policy = group.liveSelection === undefined ? { mode: "fixed" } : object(group.liveSelection);
  const mode = policy.mode;
  const candidates: { id: string; weight: number }[] = [];
  if (mode === "fixed" || mode === "manual") {
    if ("candidates" in policy) issue("invalid-live-policy", "/liveSelection/candidates");
    return { mode, candidates };
  }
  if (mode !== "cycle" && mode !== "random" && mode !== "weighted") {
    issue("invalid-live-policy", "/liveSelection/mode");
    return { mode: "fixed", candidates };
  }
  if (!Array.isArray(policy.candidates) || policy.candidates.length === 0) {
    issue("invalid-live-policy", "/liveSelection/candidates");
    return { mode, candidates };
  }
  const seen = new Set<string>();
  for (const [i, value] of policy.candidates.entries()) {
    spend?.();
    const entry = object(value);
    const path = `/liveSelection/candidates/${i}`;
    const id = entry.compId;
    if (typeof id !== "string" || !hasComp(id)) {
      issue("unresolved-live-comp", path + "/compId");
      continue;
    }
    if (seen.has(id)) {
      issue("duplicate-live-comp", path + "/compId");
      continue;
    }
    seen.add(id);
    const weight = mode === "weighted" ? entry.weight : 1;
    if (typeof weight !== "number" || !Number.isFinite(weight) || weight < 0 ||
        (mode !== "weighted" && "weight" in entry)) {
      issue("invalid-live-weight", path + "/weight");
      continue;
    }
    candidates.push({ id, weight });
  }
  if (mode === "weighted" && candidates.length === policy.candidates.length && !candidates.some(({ weight }) => weight > 0)) {
    issue("zero-live-weight", "/liveSelection/candidates");
  }
  return { mode, candidates };
}

export type TakeGroupReferenceCode =
  "duplicate-section-id" | "unresolved-section-anchor" | "section-anchor-outside-group" |
  "invalid-section-anchor-range" | "duplicate-take-id" | "unresolved-parent-take" | "cyclic-parent-take";

type ReferenceAudit = (code: TakeGroupReferenceCode, pointer: string) => void;

function referenceIssue(audit: ReferenceAudit | undefined, code: TakeGroupReferenceCode, pointer: string): void {
  if (audit === undefined) throw new SdkError("SDK.INVALID_STRUCTURE", `Take Group ${code} at ${pointer}.`);
  audit(code, pointer);
}

type TakeRange = readonly [number, number];

function takeRange(start: unknown, duration: unknown): TakeRange | null {
  if (typeof start !== "number" || !Number.isSafeInteger(start) || start < 0 ||
      typeof duration !== "number" || !Number.isSafeInteger(duration) || duration < 1 ||
      duration > Number.MAX_SAFE_INTEGER - start) return null;
  return [start, start + duration];
}

export function takeGroupAnchorCheck(score: Record<string, unknown>, spend: () => void) {
  let sections: Map<string, Record<string, unknown> | null> | undefined;
  return (group: Record<string, unknown>, bounds?: TakeRange, audit?: ReferenceAudit): void => {
    if (group.sectionId === undefined) return;
    if (sections === undefined) {
      sections = new Map();
      const values = object(score.timeline).sections;
      if (!Array.isArray(values)) throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a Section array.");
      for (const value of values) {
        spend();
        const section = object(value);
        const id = section.id;
        if (typeof id !== "string" || !id) throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Section ID.");
        sections.set(id, sections.has(id) ? null : section);
      }
    }
    const pointer = "/sectionId";
    const section = typeof group.sectionId === "string" ? sections.get(group.sectionId) : undefined;
    if (section === null) return referenceIssue(audit, "duplicate-section-id", pointer);
    if (section === undefined) return referenceIssue(audit, "unresolved-section-anchor", pointer);
    const sectionRange = takeRange(section.start, section.duration);
    const groupRange = bounds ?? takeRange(group.startTick, group.durationTicks);
    if (sectionRange === null || groupRange === null) return referenceIssue(audit, "invalid-section-anchor-range", pointer);
    if (sectionRange[0] >= groupRange[1] || sectionRange[1] <= groupRange[0]) {
      referenceIssue(audit, "section-anchor-outside-group", pointer);
    }
  };
}

export function indexTakes(group: Record<string, unknown>, spend: () => void, audit?: ReferenceAudit) {
  const takes = new Map<string, Record<string, unknown>>();
  const parents = new Map<string, { id: unknown; pointer: string }>();
  if (!Array.isArray(group.takes)) throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a Take array.");
  for (const [i, value] of group.takes.entries()) {
    spend();
    const take = object(value);
    const id = take.id;
    if (typeof id !== "string" || !id) throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Take ID.");
    if (takes.has(id)) {
      referenceIssue(audit, "duplicate-take-id", `/takes/${i}/id`);
      continue;
    }
    takes.set(id, take);
    if (take.parentTakeId !== undefined) parents.set(id, { id: take.parentTakeId, pointer: `/takes/${i}/parentTakeId` });
  }
  for (const id of takes.keys()) {
    const chain = new Set<string>();
    let current = id;
    while (parents.has(current)) {
      spend();
      chain.add(current);
      const parent = parents.get(current)!;
      parents.delete(current);
      if (typeof parent.id !== "string" || !takes.has(parent.id)) {
        referenceIssue(audit, "unresolved-parent-take", parent.pointer);
        break;
      }
      if (chain.has(parent.id)) {
        referenceIssue(audit, "cyclic-parent-take", parent.pointer);
        break;
      }
      current = parent.id;
    }
  }
  return takes;
}

export type TakeIntervalCode =
  "invalid-group-interval" | "overlapping-take-groups" | "unresolved-candidate" |
  "candidate-outside-group" | "overlapping-take-candidates" | "unmanaged-material-overlap" |
  "invalid-comp-region-interval" | "comp-map-gap" | "comp-map-overlap" | "comp-map-outside-group" |
  "unresolved-comp-source" | "comp-source-outside-candidate" | "invalid-comp-region-kind" | "comp-silence-source" |
  "comp-output-presence" | "comp-silent-metadata" | "unresolved-comp-output" | "comp-output-outside-group" |
  "duplicate-managed-material" | "saved-material-flag" | "overlapping-comp-outputs" | "comp-output-note-id-conflict" | "unresolved-comp-note-link" |
  "duplicate-comp-note-link" | "comp-note-in-silence" | "invalid-comp-output-note-interval";

type LocatedRange = { range: TakeRange; pointer: string };
type LocatedMaterial = { range: TakeRange | null; pointer: string; savedFlag: unknown; item: Record<string, unknown> };

export function auditTakeIntervals(
  root: Record<string, unknown>, audio: boolean, spend: () => void,
  report: (code: TakeIntervalCode, pointer: string) => void,
): void {
  const groupKey = audio ? "audioTakeGroups" : "takeGroups";
  const memberKey = audio ? "audioRegionIds" : "clipIds";
  const outputKey = audio ? "outputAudioRegionIds" : "outputClipIds";
  const sourceKey = audio ? "audioRegionId" : "clipId";
  function array(value: unknown): unknown[] {
    if (!Array.isArray(value)) throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a Take interval array.");
    return value;
  }
  const groups = array(root[groupKey] === undefined ? [] : root[groupKey]);
  if (groups.length === 0) return;
  const owners = new Map<string, { groups: LocatedRange[]; material: Map<string, LocatedMaterial | null>; managed: Set<string> }>();
  for (const value of groups) {
    spend();
    const id = object(value)[audio ? "channelId" : "trackId"];
    if (typeof id === "string" && !owners.has(id)) owners.set(id, { groups: [], material: new Map(), managed: new Set() });
  }
  function add(value: unknown, ownerId: unknown, pointer: string): void {
    if (typeof ownerId !== "string") return;
    const owner = owners.get(ownerId);
    if (owner === undefined) return;
    const item = object(value);
    if (typeof item.id !== "string") return;
    const range = audio ? takeRange(item.startTick, item.durationTicks) : takeRange(item.start, item.duration);
    owner.material.set(item.id, owner.material.has(item.id) ? null : { range, pointer, savedFlag: audio ? item.mute : item.enabled, item });
  }
  if (audio) {
    for (const [i, value] of array(root.audioRegions === undefined ? [] : root.audioRegions).entries()) {
      spend();
      add(value, object(value).channelId, `/audioRegions/${i}`);
    }
  } else {
    for (const [i, value] of array(root.tracks).entries()) {
      spend();
      const track = object(value);
      if (typeof track.id !== "string" || !owners.has(track.id)) continue;
      for (const [j, clip] of array(track.clips).entries()) {
        spend();
        add(clip, track.id, `/tracks/${i}/clips/${j}`);
      }
    }
  }
  function sortRanges(entries: LocatedRange[]): LocatedRange[] {
    return entries.sort((a, b) => a.range[0] - b.range[0]);
  }
  function checkOverlap(entries: LocatedRange[], code: TakeIntervalCode): void {
    let end = 0;
    for (const entry of sortRanges(entries)) {
      spend();
      if (entry.range[0] < end) report(code, entry.pointer);
      end = Math.max(end, entry.range[1]);
    }
  }
  for (const [i, value] of groups.entries()) {
    spend();
    const group = object(value);
    const path = `/${groupKey}/${i}`;
    const ownerId = group[audio ? "channelId" : "trackId"];
    const owner = typeof ownerId === "string" ? owners.get(ownerId) : undefined;
    const bounds = takeRange(group.startTick, group.durationTicks);
    if (bounds === null) report("invalid-group-interval", path);
    if (owner === undefined) continue;
    if (bounds !== null) owner.groups.push({ range: bounds, pointer: path });
    const membersByTake = new Map<string, Set<string> | null>();
    const sourceNotes = new Set<string>();
    const scannedCandidates = new Set<LocatedMaterial>();
    for (const [j, value] of array(group.takes).entries()) {
      spend();
      const take = object(value);
      const members = new Set<string>();
      if (typeof take.id === "string") membersByTake.set(take.id, membersByTake.has(take.id) ? null : members);
      const intervals: LocatedRange[] = [];
      for (const [k, id] of array(take[memberKey]).entries()) {
        spend();
        const pointer = `${path}/takes/${j}/${memberKey}/${k}`;
        if (typeof id === "string") {
          members.add(id);
          if (owner.managed.has(id)) report("duplicate-managed-material", pointer);
          owner.managed.add(id);
        }
        const item = typeof id === "string" ? owner.material.get(id) : undefined;
        if (item != null && item.savedFlag !== audio) report("saved-material-flag", pointer);
        if (!audio && item != null && !scannedCandidates.has(item)) {
          scannedCandidates.add(item);
          for (const value of array(item.item.notes)) {
            spend();
            const id = object(value).id;
            if (typeof id === "string") sourceNotes.add(id);
          }
        }
        if (item == null || item.range === null) {
          report("unresolved-candidate", pointer);
          continue;
        }
        if (bounds !== null && (item.range[0] < bounds[0] || item.range[1] > bounds[1])) {
          report("candidate-outside-group", pointer);
        }
        intervals.push({ range: item.range, pointer });
      }
      checkOverlap(intervals, "overlapping-take-candidates");
    }
    for (const [j, value] of array(group.comps).entries()) {
      spend();
      const comp = object(value);
      const compPointer = `${path}/comps/${j}`;
      const outputPointer = compPointer + "/" + outputKey;
      const outputs = array(comp[outputKey]);
      const outputIntervals: LocatedRange[] = [];
      const noteClips: LocatedMaterial[] = [];
      const active = group.activeCompId;
      const expectedFlag = typeof active === "string" || active === null
        ? (audio ? active === null || active !== comp.id : active !== null && active === comp.id) : undefined;
      for (const [k, id] of outputs.entries()) {
        spend();
        const pointer = `${outputPointer}/${k}`;
        if (typeof id === "string") {
          if (owner.managed.has(id)) report("duplicate-managed-material", pointer);
          owner.managed.add(id);
        }
        const item = typeof id === "string" ? owner.material.get(id) : undefined;
        if (item != null && expectedFlag !== undefined && item.savedFlag !== expectedFlag) {
          report("saved-material-flag", pointer);
        }
        if (item == null || item.range === null) {
          report("unresolved-comp-output", pointer);
          continue;
        }
        if (bounds !== null && (item.range[0] < bounds[0] || item.range[1] > bounds[1])) {
          report("comp-output-outside-group", pointer);
        }
        if (!audio) {
          outputIntervals.push({ range: item.range, pointer });
          noteClips.push(item);
        }
      }
      if (!audio) checkOverlap(outputIntervals, "overlapping-comp-outputs");
      const mapPointer = compPointer + "/compRegions";
      let hasSource = false;
      const silence: TakeRange[] = [];
      let cursor = bounds?.[0];
      for (const [k, value] of array(comp.compRegions).entries()) {
        spend();
        const entry = object(value);
        const pointer = `${mapPointer}/${k}`;
        const range = takeRange(entry.startTick, entry.durationTicks);
        if (range === null) report("invalid-comp-region-interval", pointer);
        else if (bounds !== null && cursor !== undefined) {
          if (range[0] < bounds[0] || range[1] > bounds[1]) report("comp-map-outside-group", pointer);
          if (range[0] > cursor) report("comp-map-gap", pointer + "/startTick");
          if (range[0] < cursor) report("comp-map-overlap", pointer + "/startTick");
          cursor = Math.max(cursor, range[1]);
        }
        if (entry.kind === "source") {
          hasSource = true;
          const members = typeof entry.takeId === "string" ? membersByTake.get(entry.takeId) : undefined;
          const id = entry[sourceKey];
          const candidate = typeof id === "string" && members?.has(id) ? owner.material.get(id) : undefined;
          if (members == null) report("unresolved-comp-source", pointer + "/takeId");
          else if (candidate == null || candidate.range === null) report("unresolved-comp-source", pointer + "/" + sourceKey);
          else if (range !== null && (range[0] < candidate.range[0] || range[1] > candidate.range[1])) {
            report("comp-source-outside-candidate", pointer);
          }
        } else if (entry.kind === "silence") {
          if (!audio && range !== null) silence.push(range);
          if ("takeId" in entry) report("comp-silence-source", pointer + "/takeId");
          if (sourceKey in entry) report("comp-silence-source", pointer + "/" + sourceKey);
        } else report("invalid-comp-region-kind", pointer + "/kind");
      }
      if (bounds !== null && cursor !== undefined && cursor < bounds[1]) report("comp-map-gap", mapPointer);
      if ((outputs.length > 0) !== hasSource) report("comp-output-presence", outputPointer);
      const metadataKey = audio ? "transitions" : "noteLinks";
      if (!hasSource && comp[metadataKey] !== undefined && array(comp[metadataKey]).length !== 0) {
        report("comp-silent-metadata", compPointer + "/" + metadataKey);
      }
      if (!audio) {
        const outputNotes = new Set<string>();
        silence.sort((a, b) => a[0] - b[0]);
        for (const clip of noteClips) {
          const clipStart = clip.range![0];
          for (const [k, value] of array(clip.item.notes).entries()) {
            spend();
            const note = object(value);
            const pointer = `${clip.pointer}/notes/${k}`;
            if (typeof note.id === "string") {
              if (sourceNotes.has(note.id) || outputNotes.has(note.id)) {
                report("comp-output-note-id-conflict", pointer + "/id");
              }
              outputNotes.add(note.id);
            }
            if (silence.length === 0 || note.enabled === false || note.probability === 0) continue;
            const local = note.start;
            const gate = typeof local === "number" && Number.isSafeInteger(local)
              ? takeRange(clipStart + local, note.duration) : null;
            if (gate === null) {
              report("invalid-comp-output-note-interval", pointer);
              continue;
            }
            for (const [start, end] of silence) {
              spend();
              if (gate[1] <= start) break;
              if (gate[0] < end) {
                report("comp-note-in-silence", pointer);
                break;
              }
            }
          }
        }
        const pairs = new Set<string>();
        for (const [k, value] of array(comp.noteLinks === undefined ? [] : comp.noteLinks).entries()) {
          spend();
          const link = object(value);
          const pointer = `${compPointer}/noteLinks/${k}`;
          const { sourceNoteId, outputNoteId } = link;
          if (typeof sourceNoteId !== "string" || !sourceNotes.has(sourceNoteId)) {
            report("unresolved-comp-note-link", pointer + "/sourceNoteId");
          }
          if (typeof outputNoteId !== "string" || !outputNotes.has(outputNoteId)) {
            report("unresolved-comp-note-link", pointer + "/outputNoteId");
          }
          if (typeof sourceNoteId === "string" && typeof outputNoteId === "string") {
            const key = JSON.stringify([sourceNoteId, outputNoteId]);
            if (pairs.has(key)) report("duplicate-comp-note-link", pointer);
            pairs.add(key);
          }
        }
      }
    }
  }
  for (const owner of owners.values()) {
    checkOverlap(owner.groups, "overlapping-take-groups");
    const unmanaged: LocatedRange[] = [];
    for (const [id, item] of owner.material) {
      spend();
      if (!owner.managed.has(id) && item != null && item.range !== null) {
        unmanaged.push({ range: item.range, pointer: item.pointer });
      }
    }
    let index = 0;
    for (const { range: [start, end], pointer } of sortRanges(unmanaged)) {
      spend();
      while (index < owner.groups.length && owner.groups[index]!.range[1] <= start) {
        spend();
        index++;
      }
      const group = owner.groups[index];
      if (group !== undefined && group.range[0] < end) report("unmanaged-material-overlap", pointer);
    }
  }
}

type ClipChoiceDiagnosticCode =
  "invalid-clip-choice-status" | "invalid-clip-choice-id" | "duplicate-clip-choice-id" |
  "empty-clip-choice-group" | "unresolved-clip-choice-selection" | "duplicate-clip-choice-clip" |
  "unresolved-clip-choice-clip" | "ambiguous-clip-choice-clip" |
  "clip-choice-take-conflict" | "clip-choice-shared-across-groups" |
  "invalid-clip-choice-dependencies" | "invalid-clip-choice-dependency-ref" | "duplicate-clip-choice-dependency-ref" |
  "unresolved-clip-choice-dependency" | "ambiguous-clip-choice-dependency";

const clipDependencyTypes = new Set([
  "section", "track", "clip", "note", "chord", "scale", "soundSlot", "drumKit", "lyricDocument",
  "lyricPhrase", "lyricUnit", "lyricAlignment", "resource", "genre", "contributor", "credit",
  "alternateTitle", "mood", "keyChange", "phraseTemplate", "phraseInstance", "clipChoiceGroup",
  "clipCandidate", "roleDefinition", "generationProcess", "provenanceRecord", "midiBus", "midiEvent",
  "lyricVoice", "trackDirection", "ensembleInteraction", "performancePlan", "performanceVisit",
]);

export function auditClipChoiceDependencies(
  root: Record<string, unknown>, choices: Record<string, unknown>, spend: () => void,
  report: (item: CoreTakeGroupDiagnostic) => void,
): void {
  const base = "/clipChoices/dependencies";
  const raw = choices.dependencies;
  if (raw === null || typeof raw !== "object" || Array.isArray(raw)) {
    report({ code: "invalid-clip-choice-dependencies", pointer: base });
    return;
  }
  const { scope, refs } = object(raw);
  if (scope === "document" || scope === "none") {
    if ("refs" in raw) report({ code: "invalid-clip-choice-dependencies", pointer: base + "/refs" });
    return;
  }
  if (scope !== "objects" || !Array.isArray(refs) || refs.length === 0) {
    report({ code: "invalid-clip-choice-dependencies", pointer: base + (scope === "objects" ? "/refs" : "/scope") });
    return;
  }
  const current = choices.status === "current";
  const map = new Map<string, { pointer: string; count: number }>();
  const kinds = new Set<string>();
  for (const [i, value] of refs.entries()) {
    spend();
    const pointer = `${base}/refs/${i}`;
    if (value === null || typeof value !== "object" || Array.isArray(value)) {
      report({ code: "invalid-clip-choice-dependency-ref", pointer });
      continue;
    }
    const { type, id } = object(value);
    if (typeof type !== "string" || !clipDependencyTypes.has(type) || typeof id !== "string" || !id) {
      report({ code: "invalid-clip-choice-dependency-ref", pointer });
      continue;
    }
    const key = JSON.stringify([type, id]);
    if (map.has(key)) {
      report({ code: "duplicate-clip-choice-dependency-ref", pointer });
      continue;
    }
    map.set(key, { pointer, count: 0 });
    if (current) kinds.add(type);
  }
  if (!current || map.size === 0) return;
  function scan(owner: Record<string, unknown>, field: string, type: string, descend?: (row: Record<string, unknown>) => void): void {
    if (owner[field] === undefined || (!kinds.has(type) && descend === undefined)) return;
    for (const row of recordArray(owner[field])) {
      spend();
      const match = map.get(JSON.stringify([type, row.id]));
      if (match !== undefined) match.count++;
      descend?.(row);
    }
  }
  if ((kinds.has("section") || kinds.has("keyChange")) && root.timeline !== undefined) {
    const timeline = object(root.timeline);
    scan(timeline, "sections", "section");
    scan(timeline, "keyChanges", "keyChange");
  }
  if ((kinds.has("chord") || kinds.has("scale")) && root.harmony !== undefined) {
    const harmony = object(root.harmony);
    scan(harmony, "chords", "chord");
    scan(harmony, "scales", "scale");
  }
  const lyricFields = [
    ["documents", "lyricDocument"], ["phrases", "lyricPhrase"], ["units", "lyricUnit"],
    ["alignments", "lyricAlignment"], ["voices", "lyricVoice"],
  ] as const;
  if (lyricFields.some(([, type]) => kinds.has(type)) && root.lyrics !== undefined) {
    const lyrics = object(root.lyrics);
    for (const [field, type] of lyricFields) scan(lyrics, field, type);
  }
  const metadataFields = [
    ["resources", "resource"], ["soundSlots", "soundSlot"], ["drumKits", "drumKit"],
    ["contributors", "contributor"], ["ensembleInteractions", "ensembleInteraction"],
  ] as const;
  for (const [field, type] of metadataFields) scan(root, field, type);

  const nestedFields = [
    ["song", "genres", "genre"], ["song", "moods", "mood"], ["song", "credits", "credit"],
    ["song", "alternateTitles", "alternateTitle"], ["presentation", "roleDefinitions", "roleDefinition"],
    ["phraseLibrary", "templates", "phraseTemplate"], ["phraseLibrary", "instances", "phraseInstance"],
    ["generation", "processes", "generationProcess"], ["provenance", "records", "provenanceRecord"],
    ["midi", "buses", "midiBus"],
  ] as const;
  for (const [container, field, type] of nestedFields) {
    if (kinds.has(type) && root[container] !== undefined) scan(object(root[container]), field, type);
  }
  const clips = kinds.has("clip") || kinds.has("note") || kinds.has("midiEvent");
  scan(root, "tracks", "track", clips || kinds.has("trackDirection") ? (track) => {
    scan(track, "directions", "trackDirection");
    if (clips) scan(track, "clips", "clip", (clip) => {
      scan(clip, "notes", "note");
      scan(clip, "midiEvents", "midiEvent");
    });
  } : undefined);
  scan(root, "performancePlans", "performancePlan",
    kinds.has("performanceVisit") ? (plan) => scan(plan, "visits", "performanceVisit") : undefined);
  scan(choices, "groups", "clipChoiceGroup",
    kinds.has("clipCandidate") ? (group) => scan(group, "candidates", "clipCandidate") : undefined);
  for (const { pointer, count } of map.values()) {
    spend();
    if (count === 0) report({ code: "unresolved-clip-choice-dependency", pointer: pointer + "/id" });
    else if (count > 1) report({ code: "ambiguous-clip-choice-dependency", pointer: pointer + "/id" });
  }
}

/** Check current extension dependencies before changing direct Notes and their owners. */
export function requireCoreNoteEditExtensionReview(
  root: Record<string, unknown>, byteLength: number, trackId: string, clipId: string, changedNotes: ReadonlySet<string>,
): void {
  const extensions = root.extensions as Record<string, { status?: unknown; dependencies?: { scope?: unknown; refs?: unknown } } | null> | undefined;
  if (changedNotes.size) {
    const changed = new Map([["note", changedNotes], ["clip", new Set([clipId])], ["track", new Set([trackId])]]);
    let checks = byteLength;
    const spend = () => {
      if (--checks < 0) throw new SdkError("SDK.RESOURCE_LIMIT", "Core extension dependency check limit exceeded.");
    };
    for (const [namespace, extension] of Object.entries(extensions ?? {})) {
      if (extension?.status !== "current" || extension.dependencies?.scope === "none") continue;
      const pointer = `/extensions/${namespace.replaceAll("~", "~0").replaceAll("/", "~1")}`;
      const review = () => {
        throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Note edit requires review of a current Core extension dependency.", pointer);
      };
      if (extension.dependencies?.scope !== "objects") review();
      auditClipChoiceDependencies(root, extension, spend, review);
      const refs = extension.dependencies!.refs as { type: string; id: string }[];
      for (const { type, id } of refs) {
        // The dependency audit resolved these objects, and direct Note edits preserve them.
        if (type === "section" || type === "chord") continue;
        if (changed.get(type)?.has(id) !== false) review();
      }
    }
  }
}

function auditClipChoices(root: Record<string, unknown>, spend: () => void, report: (item: CoreTakeGroupDiagnostic) => void): void {
  if (root.clipChoices === undefined) return;
  const choices = object(root.clipChoices);
  const current = choices.status === "current";
  if (!current && choices.status !== "stale" && choices.status !== "unverified") {
    report({ code: "invalid-clip-choice-status", pointer: "/clipChoices/status" });
  }
  auditClipChoiceDependencies(root, choices, spend, report);
  const groups = recordArray(choices.groups);
  if (groups.length === 0) return;
  const clipCounts = new Map<string, number>();
  for (const track of recordArray(root.tracks)) {
    spend();
    for (const clip of recordArray(track.clips)) {
      spend();
      if (typeof clip.id === "string") clipCounts.set(clip.id, (clipCounts.get(clip.id) ?? 0) + 1);
    }
  }
  const managed = new Set<string>();
  function addManaged(values: unknown): void {
    if (!Array.isArray(values)) throw new SdkError("SDK.INVALID_STRUCTURE", "Expected managed Clip IDs.");
    for (const id of values) {
      spend();
      if (typeof id === "string") managed.add(id);
    }
  }
  for (const group of recordArray(root.takeGroups === undefined ? [] : root.takeGroups)) {
    spend();
    for (const take of recordArray(group.takes)) {
      spend();
      addManaged(take.clipIds);
    }
    for (const comp of recordArray(group.comps)) {
      spend();
      addManaged(comp.outputClipIds);
    }
  }
  function register(id: unknown, ids: Set<string>, pointer: string): void {
    if (typeof id !== "string" || id.length === 0) report({ code: "invalid-clip-choice-id", pointer });
    else if (ids.has(id)) report({ code: "duplicate-clip-choice-id", pointer });
    else ids.add(id);
  }
  const groupIds = new Set<string>();
  const memberships = new Map<string, number>();
  for (const [i, group] of groups.entries()) {
    spend();
    const path = `/clipChoices/groups/${i}`;
    register(group.id, groupIds, path + "/id");
    const candidates = recordArray(group.candidates);
    if (candidates.length === 0) report({ code: "empty-clip-choice-group", pointer: path + "/candidates" });
    const candidateIds = new Set<string>();
    const members = new Set<string>();
    for (const [j, candidate] of candidates.entries()) {
      spend();
      const candidatePath = `${path}/candidates/${j}`;
      register(candidate.id, candidateIds, candidatePath + "/id");
      if (!Array.isArray(candidate.clipIds)) throw new SdkError("SDK.INVALID_STRUCTURE", "Expected Clip Choice Clip IDs.");
      const seen = new Set<string>();
      for (const [k, id] of candidate.clipIds.entries()) {
        spend();
        const pointer = `${candidatePath}/clipIds/${k}`;
        if (typeof id !== "string" || !id) {
          report({ code: "invalid-clip-choice-id", pointer });
          continue;
        }
        if (seen.has(id)) report({ code: "duplicate-clip-choice-clip", pointer });
        seen.add(id);
        const count = clipCounts.get(id);
        if (count === undefined && current) report({ code: "unresolved-clip-choice-clip", pointer });
        if (count !== undefined && count > 1) report({ code: "ambiguous-clip-choice-clip", pointer });
        if (managed.has(id)) report({ code: "clip-choice-take-conflict", pointer });
        const owner = memberships.get(id);
        if (!members.has(id) && owner !== undefined && owner !== i) {
          report({ code: "clip-choice-shared-across-groups", pointer });
        }
        members.add(id);
        memberships.set(id, owner ?? i);
      }
    }
    const selected = group.selectedCandidateId;
    if (selected !== null && (typeof selected !== "string" || !selected || (current && !candidateIds.has(selected)))) {
      report({ code: "unresolved-clip-choice-selection", pointer: path + "/selectedCandidateId" });
    }
  }
}

export interface CoreTakeGroupDiagnostic {
  readonly code: "invalid-id" | "duplicate-id" | "unresolved-track" | "unresolved-active-comp" | TakeSelectionDiagnosticCode | TakeGroupReferenceCode | TakeIntervalCode | VisitOverrideCode | ClipChoiceDiagnosticCode;
  readonly pointer: string;
}

type CoreTakeGroupIdentity = {
  group: Record<string, unknown>;
  trackId: string;
  comps: Map<string, Record<string, unknown>>;
  saved: string | null;
};

export function inspectCoreTakeGroupIdentities(
  root: Record<string, unknown>, trackIds: ReadonlySet<string>,
  report: (diagnostic: CoreTakeGroupDiagnostic) => void, spend?: () => void, auditSelection = false,
): CoreTakeGroupIdentity[] {
  const raw = root.takeGroups === undefined ? [] : root.takeGroups;
  if (!Array.isArray(raw)) throw new SdkError("SDK.INVALID_STRUCTURE", "Expected /takeGroups to be an array.");
  const groupIds = new Set<string>();
  const charge = spend ?? (() => {});
  const checkAnchor = takeGroupAnchorCheck(root, charge);
  const overrideRanges = new Map<string, readonly (readonly [number, number])[]>();
  const result: CoreTakeGroupIdentity[] = [];
  for (const [i, value] of raw.entries()) {
    spend?.();
    const path = `/takeGroups/${i}`;
    const group = object(value);
    const { id, trackId, activeCompId: saved } = group;
    if (typeof id !== "string" || id.length === 0) report({ code: "invalid-id", pointer: path + "/id" });
    else if (groupIds.has(id)) report({ code: "duplicate-id", pointer: path + "/id" });
    else groupIds.add(id);
    if (typeof trackId !== "string" || !trackIds.has(trackId)) {
      report({ code: "unresolved-track", pointer: path + "/trackId" });
    }
    if (!Array.isArray(group.comps)) throw new SdkError("SDK.INVALID_STRUCTURE", `Expected ${path}/comps to be an array.`);
    const comps = new Map<string, Record<string, unknown>>();
    for (const [j, value] of group.comps.entries()) {
      spend?.();
      const comp = object(value);
      const pointer = `${path}/comps/${j}/id`;
      if (typeof comp.id !== "string" || comp.id.length === 0) report({ code: "invalid-id", pointer });
      else if (comps.has(comp.id)) report({ code: "duplicate-id", pointer });
      else comps.set(comp.id, comp);
    }
    if (saved !== null && (typeof saved !== "string" || !comps.has(saved))) {
      report({ code: "unresolved-active-comp", pointer: path + "/activeCompId" });
    }
    if (auditSelection) {
      const audit: ReferenceAudit = (code, pointer) => report({ code, pointer: path + pointer });
      checkAnchor(group, undefined, audit);
      indexTakes(group, charge, audit);
      const bounds = takeRange(group.startTick, group.durationTicks);
      if (group.visitSelections !== undefined && bounds !== null) {
        savedVisitCompOverrides(root, group, bounds, overrideRanges, charge, {
          compIds: new Set(comps.keys()),
          code(code, index, field) {
            report({ code, pointer: `${path}/visitSelections/${index}${field}` });
          },
        });
      }
      inspectSavedTakeSelection(group, (id) => comps.has(id), spend,
        (code, pointer) => report({ code, pointer: path + pointer }));
    }
    if (typeof trackId === "string" && (saved === null || typeof saved === "string")) {
      result.push({ group, trackId, comps, saved });
    }
  }
  return result;
}

/** Validate group IDs, owner references, local Comp IDs and saved selections in an OSTF 5.4 Score. */
export function validateCoreTakeGroups(source: Uint8Array, maxByteLength: number, maxChecks: number) {
  const core = inspectCore(source, maxByteLength);
  return inspectCoreTakeGroups(core, maxChecks);
}

/** Validate inherited Take Group and Clip Choice semantics in a candidate Core Score. */
export function validateCandidateCoreTakeGroups(source: Uint8Array, maxByteLength: number, maxChecks: number) {
  return inspectCoreTakeGroups(inspectNativeCoreCandidate(source, maxByteLength), maxChecks);
}

export function inspectCoreTakeGroups<Version extends CoreReadVersion>(core: CoreInspection<Version>, maxChecks: number) {
  const root = object(parseJson(core.original.copyBytes()));
  return Object.freeze({ scope: "core-take-group-identities" as const, core, diagnostics: auditCoreTakeGroups(root, maxChecks) });
}

export function auditCoreTakeGroups(root: Record<string, unknown>, maxChecks: number) {
  return collectTakeDiagnostics(root, takeGroupBudget(maxChecks));
}

function takeGroupBudget(maxChecks: number) {
  if (!Number.isSafeInteger(maxChecks) || maxChecks < 0) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative safe Take Group check limit.");
  }
  let checks = 0;
  function spend(): void {
    if (checks >= maxChecks) throw new SdkError("SDK.RESOURCE_LIMIT", "Take Group validation limit exceeded.");
    checks++;
  }
  return spend;
}

function collectTakeDiagnostics(root: Record<string, unknown>, spend: () => void) {
  const diagnostics: CoreTakeGroupDiagnostic[] = [];
  inspectCoreTakeGroupIdentities(root, index(root.tracks, spend), (item) => diagnostics.push(Object.freeze(item)), spend, true);
  auditTakeIntervals(root, false, spend, (code, pointer) => diagnostics.push(Object.freeze({ code, pointer })));
  auditClipChoices(root, spend, (item) => diagnostics.push(Object.freeze(item)));
  return Object.freeze(diagnostics);
}

export function coreTakeMigrationBlockers(root: Record<string, unknown>): readonly Readonly<{ code: string; pointer: string }>[] {
  if (root.takeGroups === undefined && root.clipChoices === undefined) return [];
  try {
    return auditCoreTakeGroups(root, 100000);
  } catch (error) {
    if (!(error instanceof SdkError)) throw error;
    return [Object.freeze({ code: error.diagnostic.code, pointer: error.pointer ?? "" })];
  }
}

export type VisitOverrideCode =
  "duplicate-visit-override" | "unresolved-finite-visit" | "invalid-visit-source" |
  "visit-override-outside-group" | "unresolved-visit-comp";

function invalidVisit(message: string): never {
  throw new SdkError("SDK.INVALID_STRUCTURE", message);
}

function recordArray(value: unknown): Record<string, unknown>[] {
  if (!Array.isArray(value)) invalidVisit("Expected a record array.");
  return value.map(object);
}

function visitIdString(value: unknown): string {
  if (typeof value !== "string" || value.length === 0) invalidVisit("Expected a Visit reference ID.");
  return value;
}

function visitIntegerIn(value: unknown, min: number, max: number): value is number {
  return typeof value === "number" && Number.isSafeInteger(value) && value >= min && value <= max;
}

export function uniqueVisitRecord(values: unknown, id: string, spend?: () => void): Record<string, unknown> {
  const matches = recordArray(values).filter((value) => {
    spend?.();
    return value.id === id;
  });
  if (matches.length !== 1) invalidVisit("Missing or ambiguous finite Visit source reference.");
  return matches[0]!;
}

class FiniteVisitReferenceError extends SdkError {
  constructor(readonly field: "/performancePlanId" | "/visitId", message: string) {
    super("SDK.INVALID_STRUCTURE", message);
  }
}

export function finiteVisit(score: Record<string, unknown>, planId: string, visitId: string, spend?: () => void) {
  function resolve(values: unknown, id: string, field: "/performancePlanId" | "/visitId") {
    try {
      return uniqueVisitRecord(values, id, spend);
    } catch (error) {
      if (!(error instanceof SdkError) || error.diagnostic.code !== "SDK.INVALID_STRUCTURE") throw error;
      throw new FiniteVisitReferenceError(field, error.message);
    }
  }
  const plan = resolve(score.performancePlans === undefined ? [] : score.performancePlans, planId, "/performancePlanId");
  if (plan.mode !== "orderedFinite") throw new FiniteVisitReferenceError("/performancePlanId", "Expected a finite Performance Plan.");
  return { plan, visit: resolve(plan.visits, visitId, "/visitId") };
}

export function orderedFiniteVisits(plan: Record<string, unknown>, spend?: () => void): Record<string, unknown>[] {
  const visits = Array.isArray(plan.visits) ? plan.visits as Record<string, unknown>[] : [];
  const ordered: Record<string, unknown>[] = [];
  for (const visit of visits) {
    spend?.();
    const ordinal = visit?.ordinal;
    if (typeof ordinal !== "number" || !Number.isSafeInteger(ordinal) ||
        ordinal < 0 || ordinal >= visits.length || ordered[ordinal] !== undefined) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Visit ordinals must be unique and contiguous from zero.");
    }
    ordered[ordinal] = visit;
  }
  return ordered;
}

export function visitTickRange(start: unknown, length: unknown): readonly [number, number] {
  if (!visitIntegerIn(start, 0, Number.MAX_SAFE_INTEGER) || !visitIntegerIn(length, 1, Number.MAX_SAFE_INTEGER) ||
      length > Number.MAX_SAFE_INTEGER - start) invalidVisit("Invalid source Tick interval.");
  return [start, start + length];
}

export function visitSourceRanges(score: Record<string, unknown>, visit: Record<string, unknown>, spend?: () => void): (readonly [number, number])[] {
  const segments: (readonly [number, number])[] = [];
  if (visit.sourceRange !== undefined && visit.sourceSectionIds === undefined) {
    const source = object(visit.sourceRange);
    segments.push(visitTickRange(source.start, source.duration));
  } else if (visit.sourceRange === undefined && Array.isArray(visit.sourceSectionIds) && visit.sourceSectionIds.length) {
    const byId = new Map<string, Record<string, unknown>>();
    for (const section of recordArray(object(score.timeline).sections)) {
      spend?.();
      const id = visitIdString(section.id);
      if (byId.has(id)) invalidVisit("Ambiguous source Section ID.");
      byId.set(id, section);
    }
    for (const id of visit.sourceSectionIds) {
      spend?.();
      const section = byId.get(visitIdString(id));
      if (section === undefined) invalidVisit("Visit source Section does not exist.");
      segments.push(visitTickRange(section.start, section.duration));
    }
  } else invalidVisit("Expected exactly one source selector for the Visit.");
  const timelineEnd = score.timeline === undefined ? undefined : object(score.timeline).duration;
  if (timelineEnd !== undefined) {
    if (!visitIntegerIn(timelineEnd, 0, Number.MAX_SAFE_INTEGER)) invalidVisit("Invalid source Timeline duration.");
    for (const [, end] of segments) {
      spend?.();
      if (end > timelineEnd) invalidVisit("Visit source segment exceeds the Timeline duration.");
    }
  }
  const sorted = [...segments].sort((a, b) => a[0] - b[0]);
  for (let i = 1; i < sorted.length; i++) {
    spend?.();
    if (sorted[i]![0] < sorted[i - 1]![1]) invalidVisit("Overlapping Visit source segments.");
  }

  return segments;
}

export function savedVisitCompOverrides(
  score: Record<string, unknown>, group: Record<string, unknown>, bounds: readonly [number, number],
  overrideRanges: Map<string, readonly (readonly [number, number])[]>, spend: () => void,
  audit?: { code: (code: VisitOverrideCode, index: number, field: string, id: string) => void;
    compIds: ReadonlySet<string> },
): Map<string, string | null> {
  const overrides = new Map<string, string | null>();
  for (const [index, entry] of recordArray(group.visitSelections === undefined ? [] : group.visitSelections).entries()) {
    spend();
    const entryPlan = visitIdString(entry.performancePlanId);
    const entryVisit = visitIdString(entry.visitId);
    const key = JSON.stringify([entryPlan, entryVisit]);
    const compId = entry.compId === null ? null : visitIdString(entry.compId);
    if (overrides.has(key)) {
      if (audit === undefined) invalidVisit("Duplicate saved Visit Comp override.");
      audit.code("duplicate-visit-override", index, "", entryVisit);
      continue;
    }
    overrides.set(key, compId);
    if (audit !== undefined && compId !== null && !audit.compIds.has(compId)) {
      audit.code("unresolved-visit-comp", index, "/compId", compId);
    }
    let ranges = overrideRanges.get(key);
    if (ranges === undefined) {
      let target: ReturnType<typeof finiteVisit>;
      try {
        target = finiteVisit(score, entryPlan, entryVisit, spend);
      } catch (error) {
        if (audit === undefined || !(error instanceof FiniteVisitReferenceError)) throw error;
        audit.code("unresolved-finite-visit", index, error.field, error.field === "/performancePlanId" ? entryPlan : entryVisit);
        continue;
      }
      try {
        ranges = visitSourceRanges(score, target.visit, spend);
      } catch (error) {
        if (audit === undefined || !(error instanceof SdkError) || error.diagnostic.code !== "SDK.INVALID_STRUCTURE") throw error;
        audit.code("invalid-visit-source", index, "/visitId", entryVisit);
        continue;
      }
      overrideRanges.set(key, ranges);
    }
    if (!ranges.some(([from, to]) => {
      spend();
      return bounds[0] < to && from < bounds[1];
    })) {
      if (audit === undefined) invalidVisit("Saved Visit Comp override does not intersect its Take Group.");
      audit.code("visit-override-outside-group", index, "/visitId", entryVisit);
    }
  }
  return overrides;
}



export interface CoreWindowNote {
  readonly trackId: string;
  readonly clipId: string;
  readonly id: string;
  readonly startTick: number;
  readonly endTick: number;
  readonly pitch?: number;
  readonly soundSlotId?: string;
  readonly velocity?: number;
  readonly probability: number;
}

/** Read eligible saved Score notes on the source clock, in track/clip/note order. */
export function readCoreNoteWindow(source: Uint8Array, startTick: number, endTick: number,
  maxInputBytes: number, maxChecks: number, trackId: string | null = null, clipId: string | null = null): CoreWindowNote[] {
  const max = Number.MAX_SAFE_INTEGER;
  if (!visitIntegerIn(startTick, 0, max) || !visitIntegerIn(endTick, startTick, max) ||
      (trackId !== null && (typeof trackId !== "string" || !trackId.length)) ||
      (clipId !== null && (typeof clipId !== "string" || !clipId.length || trackId === null))) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected an ordered source-tick range and optional track/clip IDs.");
  }
  const spend = takeGroupBudget(maxChecks);
  const root = noteWindowScore(source, maxInputBytes, spend);
  return collectWindowNotes(root, startTick, endTick, trackId, clipId, spend);
}

function noteWindowScore(source: Uint8Array, maxInputBytes: number, spend: () => void) {
  const original = ByteSequence.capture(source, maxInputBytes);
  const root = object(parseJson(original.copyBytes()));
  inspectNativeCoreValue(original, root, "6.0.0");
  if (root.clipChoices !== undefined) throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Clip Choices are outside this query.");
  const [issue] = collectTakeDiagnostics(root, spend);
  if (issue) throw new SdkError("SDK.INVALID_STRUCTURE", issue.code, issue.pointer);
  return root;
}

function collectWindowNotes(root: Record<string, unknown>, startTick: number, endTick: number,
  trackId: string | null, clipId: string | null, spend: () => void, compOutputs?: ReadonlySet<string>): CoreWindowNote[] {
  const max = Number.MAX_SAFE_INTEGER;
  const slots = index(root.soundSlots, spend);
  const seenClips = new Set<string>(), seenNotes = new Set<string>();
  function unique(value: unknown, seen: Set<string>): string {
    if (typeof value !== "string" || !value.length || seen.has(value)) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Missing or duplicate Core Clip or Note ID.");
    }
    seen.add(value);
    return value;
  }
  function enabled(row: Record<string, unknown>) {
    if (row.enabled !== undefined && typeof row.enabled !== "boolean") throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid enabled flag.");
    return row.enabled !== false;
  }
  let foundTrack = trackId === null, foundClip = clipId === null;
  const result: CoreWindowNote[] = [];
  for (const track of recordArray(root.tracks)) {
    spend();
    const owner = visitIdString(track.id);
    const matchTrack = trackId === null || trackId === owner;
    foundTrack ||= matchTrack;
    const trackEnabled = enabled(track);
    for (const clip of recordArray(track.clips)) {
      spend();
      const clipKey = unique(clip.id, seenClips);
      const matchClip = matchTrack && (clipId === null || clipId === clipKey);
      foundClip ||= matchClip;
      const clipEnabled = enabled(clip) || compOutputs?.has(clipKey);
      const range = takeRange(clip.start, clip.duration);
      if (!range) throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Core Clip interval.");
      for (const note of recordArray(clip.notes)) {
        spend();
        const id = unique(note.id, seenNotes);
        const noteEnabled = enabled(note);
        if (!visitIntegerIn(note.start, -range[0], max - range[0])) throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid note onset.");
        const start = range[0] + note.start;
        if (!visitIntegerIn(note.duration, 1, max - start)) throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid note duration.");
        const end = start + note.duration;
        const { pitch, soundSlotId, velocity } = note;
        const probability = note.probability === undefined ? 1 : note.probability;
        if ((pitch === undefined) === (soundSlotId === undefined) ||
            (pitch !== undefined && !visitIntegerIn(pitch, 0, 127)) ||
            (soundSlotId !== undefined && (typeof soundSlotId !== "string" || !slots.has(soundSlotId))) ||
            (velocity !== undefined && !visitIntegerIn(velocity, 1, 127)) ||
            typeof probability !== "number" || !(probability >= 0 && probability <= 1)) {
          throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid note destination, velocity or probability.");
        }
        if (matchClip && trackEnabled && clipEnabled && noteEnabled && probability > 0 &&
            startTick < endTick && start < endTick && end > startTick) {
          result.push({ trackId: owner, clipId: clipKey, id, startTick: start, endTick: end, probability,
            ...(pitch === undefined ? {} : { pitch }), ...(soundSlotId === undefined ? {} : { soundSlotId }),
            ...(velocity === undefined ? {} : { velocity }) });
        }
      }
    }
  }
  if (!foundTrack || !foundClip) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Track or Clip does not resolve in the requested scope.");
  return result;
}

/** An authored note occurrence in one finite Visit. The source note keeps its full gate. */
export interface CoreVisitNote {
  readonly visitId: string;
  readonly note: CoreWindowNote;
  readonly performanceStartTick: number;
  readonly performanceEndTick: number;
}

/** Find gates overlapping a half-open performance window for fixed tracks in a resolved finite plan. */
export function readCoreVisitNoteWindow(source: Uint8Array, planId: string, startTick: number, endTick: number,
  maxInputBytes: number, maxChecks: number): CoreVisitNote[] {
  const max = Number.MAX_SAFE_INTEGER;
  if (typeof planId !== "string" || !planId || !visitIntegerIn(startTick, 0, max) || !visitIntegerIn(endTick, startTick, max)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a plan ID and ordered performance-tick range.");
  }
  const spend = takeGroupBudget(maxChecks);
  const root = noteWindowScore(source, maxInputBytes, spend);
  const plan = uniqueVisitRecord(root.performancePlans ?? [], planId, spend);
  const fallback = plan.defaultRealization;
  if (plan.mode !== "orderedFinite") throw new SdkError("SDK.UNSUPPORTED_FORMAT", "An orderedFinite plan is required.");
  if (fallback !== "fixed" && fallback !== "silent" && fallback !== "unspecified") {
    invalidVisit("Unknown default realization.");
  }
  let tracks: ReturnType<typeof indexPlanTracks> | undefined;
  const visits = orderedFiniteVisits(plan, spend);
  if (!visits.length) invalidVisit("Expected at least one Visit.");
  const outputs = new Map<string, { comp: string; saved: unknown; selections: Map<string, unknown> }>();
  for (const group of recordArray(root.takeGroups ?? [])) {
    const selections = new Map<string, unknown>();
    for (const entry of recordArray(group.visitSelections ?? [])) {
      spend();
      if (entry.performancePlanId === planId) selections.set(visitIdString(entry.visitId), entry.compId);
    }
    for (const comp of recordArray(group.comps)) {
      const rule = { comp: visitIdString(comp.id), saved: group.activeCompId, selections };
      if (!Array.isArray(comp.outputClipIds)) invalidVisit("Expected Comp output Clip IDs.");
      for (const id of comp.outputClipIds) {
        spend();
        outputs.set(visitIdString(id), rule);
      }
    }
  }
  const notes = collectWindowNotes(root, 0, max, null, null, spend, new Set(outputs.keys()));
  const result: CoreVisitNote[] = [];
  const seen = new Set<string>();
  let position = 0;
  for (const visit of visits) {
    const visitId = visitIdString(visit.id);
    if (seen.has(visitId)) invalidVisit("Duplicate Visit ID.");
    seen.add(visitId);
    const ranges = visitSourceRanges(root, visit, spend);
    const overrides = new Map<string, "fixed" | "silent">();
    if (!Array.isArray(visit.parts)) invalidVisit("Expected a Visit Parts array.");
    if (visit.parts.length || fallback === "unspecified") {
      tracks ??= indexPlanTracks(root.tracks, spend);
      const segments = ranges.map(([start, end]) => ({ sourceStartTick: start, durationTicks: end - start }));
      for (const part of inspectPlanParts(visit, segments, tracks, spend)) {
        if (part.realization === "open") throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Open Visit Part requires an external realization.");
        overrides.set(part.trackId, part.realization);
      }
      if (fallback === "unspecified" && overrides.size !== tracks.size) {
        throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Visit leaves a track realization unspecified.");
      }
    }
    for (let i = 0; i < ranges.length; i++) {
      const start = ranges[i]![0];
      let end = ranges[i]![1];
      while (ranges[i + 1]?.[0] === end) end = ranges[++i]![1];
      const next = position + (end - start);
      if (!Number.isSafeInteger(next)) invalidVisit("Performance Tick overflow.");
      if (position < endTick && startTick < next && startTick < endTick) {
        for (const note of notes) {
          spend();
          if ((overrides.get(note.trackId) ?? fallback) !== "fixed" || note.startTick < start || note.startTick >= end) continue;
          const rule = outputs.get(note.clipId);
          if (rule && (rule.selections.has(visitId) ? rule.selections.get(visitId) : rule.saved) !== rule.comp) continue;
          const attack = position + (note.startTick - start);
          const release = position + (Math.min(end, note.endTick) - start);
          if (attack < endTick && release > startTick) {
            result.push({ visitId, note, performanceStartTick: attack, performanceEndTick: release });
          }
        }
      }
      position = next;
    }
  }
  return result.sort((a, b) => a.performanceStartTick - b.performanceStartTick);
}

/** An authored many-to-many lyric link. IDs retain their full stored order even at a window boundary. */
export interface CoreWindowAlignment {
  readonly id: string;
  readonly unitIds: readonly string[];
  readonly noteIds: readonly string[];
  readonly voiceId?: string;
}

/** Selected gates, the full lyric groups touching them and the text of their authored units. */
export interface CoreLyricWindow {
  readonly notes: readonly CoreWindowNote[];
  readonly alignments: readonly CoreWindowAlignment[];
  readonly unitText: Readonly<Record<string, string>>;
}

/** Read saved note gates and lyric groups for one track and a half-open interval on the source clock. */
export function readCoreLyricWindow(source: Uint8Array, trackId: string, startTick: number, endTick: number,
  maxInputBytes: number, maxChecks: number): CoreLyricWindow {
  if (typeof trackId !== "string" || !trackId.length || !visitIntegerIn(startTick, 0, Number.MAX_SAFE_INTEGER) ||
      !visitIntegerIn(endTick, startTick, Number.MAX_SAFE_INTEGER)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a track ID and ordered nonnegative source ticks.");
  }
  const spend = takeGroupBudget(maxChecks);
  const root = noteWindowScore(source, maxInputBytes, spend);
  const notes = collectWindowNotes(root, startTick, endTick, trackId, null, spend);
  const selected = new Set(notes.map(note => note.id));
  const lyrics = object(root.lyrics);
  index(lyrics.alignments, spend);
  const alignments: CoreWindowAlignment[] = [];
  const needed = new Set<string>();
  for (const group of recordArray(lyrics.alignments)) {
    // noteWindowScore has resolved the authored ID lists and optional voice.
    const noteIds = group.noteIds as string[];
    let touches = false;
    for (const id of noteIds) {
      spend();
      if (selected.has(id)) touches = true;
    }
    if (!touches) continue;
    const unitIds = group.unitIds as string[];
    for (const id of unitIds) {
      spend();
      needed.add(id);
    }
    alignments.push({ id: group.id as string, unitIds, noteIds,
      ...(group.voiceId === undefined ? {} : { voiceId: group.voiceId as string }) });
  }
  const text = new Map<string, string>();
  for (const unit of recordArray(lyrics.units)) {
    spend();
    if (!needed.has(unit.id as string)) continue;
    if (typeof unit.text !== "string") throw new SdkError("SDK.INVALID_STRUCTURE", "Expected authored lyric unit text.");
    text.set(unit.id as string, unit.text);
  }
  return { notes, alignments, unitText: Object.fromEntries(text) };
}

/** A written phoneme gate with its original clip offset and complete interval on the score. */
export interface CoreWindowPhoneme {
  readonly id: string;
  readonly unitId: string;
  readonly noteId?: string;
  readonly alphabet: "ipa" | "xsampa" | "arpabet" | "other";
  readonly namespace?: string;
  readonly symbol: string;
  readonly clipOffsetTick: number;
  readonly startTick: number;
  readonly endTick: number;
  readonly order?: number;
}

/** Read explicitly timed phonemes in one voice and clip over a half-open Source Tick window. */
export function readCorePhonemeWindow(source: Uint8Array, voiceId: string, clipId: string, startTick: number,
  endTick: number, maxInputBytes: number, maxChecks: number): CoreWindowPhoneme[] {
  const max = Number.MAX_SAFE_INTEGER;
  if (typeof voiceId !== "string" || !voiceId || typeof clipId !== "string" || !clipId ||
      !visitIntegerIn(startTick, 0, max) || !visitIntegerIn(endTick, startTick, max)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected voice and clip IDs and ordered nonnegative source ticks.");
  }
  const spend = takeGroupBudget(maxChecks);
  const root = noteWindowScore(source, maxInputBytes, spend);
  const voice = selectedWindowRecord(object(root.lyrics).voices ?? [], voiceId, spend);
  const track = selectedWindowRecord(root.tracks, voice.trackId, spend);
  const clip = selectedWindowRecord(track.clips, clipId, spend);
  if (!visitIntegerIn(clip.start, 0, max)) throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid clip start.");
  const results: CoreWindowPhoneme[] = [];
  const orders = new Map<number, Set<number | undefined>>();
  for (const performance of recordArray(clip.vocalPerformances ?? [])) {
    spend();
    if (performance.voiceId !== voiceId) continue;
    for (const event of recordArray(performance.phonemeEvents ?? [])) {
      spend();
      const { start, duration, alphabet, symbol, namespace, order } = event;
      if (!visitIntegerIn(start, -max, max) || !visitIntegerIn(duration, 1, max) ||
          (alphabet !== "ipa" && alphabet !== "xsampa" && alphabet !== "arpabet" && alphabet !== "other") ||
          typeof symbol !== "string" || !symbol ||
          ((alphabet === "other" || namespace !== undefined) && (typeof namespace !== "string" || !namespace)) ||
          (order !== undefined && !visitIntegerIn(order, -max, max))) {
        throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid phoneme timing, alphabet, symbol, namespace or order.");
      }
      const begin = clip.start + start;
      const end = begin + duration;
      if (!visitIntegerIn(begin, 0, max) || !visitIntegerIn(end, 1, max)) {
        throw new SdkError("SDK.INVALID_STRUCTURE", "Phoneme interval exceeds the supported source clock.");
      }
      const seen = orders.get(start) ?? new Set<number | undefined>();
      if (seen.size && (order === undefined ? !seen.has(undefined) : seen.has(undefined) || seen.has(order))) {
        throw new SdkError("SDK.INVALID_STRUCTURE", "Same-tick orders must be all absent or all distinct.");
      }
      seen.add(order);
      orders.set(start, seen);
      if (startTick < endTick && begin < endTick && end > startTick) {
        results.push({ id: event.id as string, unitId: event.unitId as string, alphabet, symbol,
          clipOffsetTick: start, startTick: begin, endTick: end,
          ...(event.noteId === undefined ? {} : { noteId: event.noteId as string }),
          ...(typeof namespace === "string" ? { namespace } : {}), ...(order === undefined ? {} : { order }) });
      }
    }
  }
  return results.sort((a, b) => a.startTick - b.startTick || (a.order ?? 0) - (b.order ?? 0));
}

function selectedWindowRecord(rows: unknown, id: unknown, spend: () => void) {
  const matches = recordArray(rows).filter(row => { spend(); return row.id === id; });
  if (matches.length === 0) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Unknown voice, track or clip in this scope.");
  if (matches.length > 1) throw new SdkError("SDK.INVALID_STRUCTURE", "Ambiguous voice, track or clip ID.");
  return matches[0]!;
}

/** A point on the score and the MIDI data an editor can display at that point. */
export type CoreWindowMidiEvent = {
  readonly id: string;
  readonly clipOffsetTick: number;
  readonly startTick: number;
  readonly order?: number;
  readonly channel?: number;
} & (
  | { readonly type: "controlChange"; readonly controller: number; readonly value: number; readonly targetNoteId?: string }
  | { readonly type: "channelMode"; readonly controller: number; readonly value: number }
  | { readonly type: "programChange"; readonly program: number }
  | { readonly type: "pitchBend"; readonly value14: number; readonly targetNoteId?: string }
  | { readonly type: "channelPressure"; readonly value: number; readonly targetNoteId?: string }
  | { readonly type: "polyPressure"; readonly pitch: number; readonly value: number; readonly targetNoteId?: string }
);

/** Read saved MIDI control messages in one clip at source positions in [startTick, endTick). */
export function readCoreMidiEventWindow(source: Uint8Array, trackId: string, clipId: string, startTick: number,
  endTick: number, maxInputBytes: number, maxChecks: number): CoreWindowMidiEvent[] {
  const max = Number.MAX_SAFE_INTEGER;
  if (typeof trackId !== "string" || !trackId || typeof clipId !== "string" || !clipId ||
      !visitIntegerIn(startTick, 0, max) || !visitIntegerIn(endTick, startTick, max)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected track and clip IDs and ordered nonnegative source ticks.");
  }
  const spend = takeGroupBudget(maxChecks);
  const root = noteWindowScore(source, maxInputBytes, spend);
  const track = selectedWindowRecord(root.tracks, trackId, spend);
  const clip = selectedWindowRecord(track.clips, clipId, spend);
  if (!visitIntegerIn(clip.start, 0, max)) throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid clip start.");
  const events = recordArray(clip.midiEvents === undefined ? [] : clip.midiEvents);
  index(events, spend);
  const result: CoreWindowMidiEvent[] = [];
  let noteIds: Set<string> | undefined;
  for (const event of events) {
    spend();
    const { type, order, channel, targetNoteId } = event;
    const validId = (id: unknown): id is string => typeof id === "string" && /^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$/u.test(id);
    if (!validId(event.id) || (targetNoteId !== undefined && !validId(targetNoteId))) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid MIDI event or target ID.");
    }
    const allowed = new Set(["id", "type"]);
    function numberField(field: string, low: number, high: number) {
      allowed.add(field);
      const value = event[field];
      if (!visitIntegerIn(value, low, high)) throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid MIDI field: " + field);
      return value;
    }
    const offset = numberField("start", -max, max);
    const tick = clip.start + offset;
    if (!visitIntegerIn(tick, 0, max)) throw new SdkError("SDK.INVALID_STRUCTURE", "MIDI event outside the supported source clock.");
    const base = { id: event.id, clipOffsetTick: offset, startTick: tick,
      ...(channel === undefined ? {} : { channel: numberField("channel", 1, 16) }),
      ...(order === undefined ? {} : { order: numberField("order", -max, max) }) };
    const target: { targetNoteId?: string } = {};
    if (targetNoteId !== undefined) {
      if (type === "programChange" || type === "channelMode") throw new SdkError("SDK.INVALID_STRUCTURE", "Unexpected targetNoteId.");
      if (!noteIds) {
        noteIds = new Set();
        for (const owner of recordArray(root.tracks)) {
          spend();
          for (const c of recordArray(owner.clips)) {
            spend();
            for (const id of index(c.notes, spend)) {
              if (noteIds.has(id)) throw new SdkError("SDK.INVALID_STRUCTURE", "Ambiguous MIDI target note ID.");
              noteIds.add(id);
            }
          }
        }
      }
      allowed.add("targetNoteId");
      target.targetNoteId = resolve(targetNoteId, noteIds);
    }
    let row: CoreWindowMidiEvent;
    switch (type) {
      case "controlChange": row = { ...base, ...target, type, controller: numberField("controller", 0, 119), value: numberField("value", 0, 127) }; break;
      case "channelMode": row = { ...base, type, controller: numberField("controller", 120, 127), value: numberField("value", 0, 127) }; break;
      case "programChange": row = { ...base, type, program: numberField("program", 0, 127) }; break;
      case "pitchBend": row = { ...base, ...target, type, value14: numberField("value14", 0, 16383) }; break;
      case "channelPressure": row = { ...base, ...target, type, value: numberField("value", 0, 127) }; break;
      case "polyPressure": row = { ...base, ...target, type, pitch: numberField("pitch", 0, 127), value: numberField("value", 0, 127) }; break;
      default: throw new SdkError("SDK.INVALID_STRUCTURE", "Unknown MIDI event type.");
    }
    for (const key of Object.keys(event)) {
      if (!allowed.has(key)) {
        throw new SdkError("SDK.INVALID_STRUCTURE", "Unexpected MIDI field: " + key);
      }
    }
    if (startTick <= tick && tick < endTick) result.push(row);
  }
  return result.sort((a, b) => a.startTick - b.startTick || (a.order ?? 1) - (b.order ?? 1));
}
