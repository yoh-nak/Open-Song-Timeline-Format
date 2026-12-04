import { ByteSequence } from "./index.js";
import type { ArtifactIdentity } from "./index.js";
import { SdkError } from "./errors.js";
import { appendValidatedRootArrayMember, equalJson, parseJson, resolvePointer, scopedDecimalRatio, scopedDecimalReader } from "./json.js";
import { bpmFraction, closedMusicalSnapshotDocuments, frameFraction, inspectEditionOstfp, inspectNativeOstfpCandidate, inspectOstfp, sourceTempos } from "./package.js";
import type { OstfpInspection } from "./package.js";
import { writeStoredOstfp, type OstfpLimits } from "./zip.js";
import { zipPathKey } from "./zip-path.js";
import { finiteVisit, orderedFiniteVisits, visitSourceRanges } from "./validation.js";
import { saveEfficientCheckpoint } from "./efficient_checkpoint_storage.js";
import type { EfficientCheckpointStorage } from "./efficient_checkpoint_storage.js";

function requireIdentity(actual: Readonly<ArtifactIdentity>, sha256: unknown, byteLength: unknown): void {
  if (typeof sha256 !== "string" || sha256.length !== 64 || /[^0-9a-f]/.test(sha256) ||
      typeof byteLength !== "number" || !Number.isSafeInteger(byteLength) || byteLength < 1) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a positive safe byte length and lowercase SHA-256.");
  }
  if (actual.byteLength !== byteLength || actual.sha256 !== sha256) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Exact bytes do not match the declared artifact identity.");
  }
}

export interface GenerationProjectArtifactInspection {
  readonly archiveIdentity: Readonly<ArtifactIdentity>;
  readonly project: OstfpInspection;
}

/** Inspect the ProjectArtifact descriptor from submit or candidate publication. */
export async function inspectGenerationProjectArtifact(
  descriptor: unknown,
  source: Uint8Array,
  limits: OstfpLimits,
): Promise<GenerationProjectArtifactInspection> {
  if (descriptor === null || typeof descriptor !== "object" || Array.isArray(descriptor)) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a Generation Exchange ProjectArtifact.");
  }
  const fields = descriptor as Record<string, unknown>;
  const keys = Object.keys(fields).sort();
  if (keys.join(",") !== "byteLength,mediaType,sha256,uri" || keys.length !== 4 ||
      typeof fields.uri !== "string" || fields.uri.length === 0 ||
      fields.mediaType !== "application/vnd.ostf-project+zip") {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Generation Exchange ProjectArtifact fields.");
  }
  const { sha256, byteLength } = fields;
  const original = ByteSequence.capture(source, limits.maxArchiveBytes);
  const archiveIdentity = await original.identify();
  requireIdentity(archiveIdentity, sha256, byteLength);
  const project = await inspectOstfp(original.copyBytes(), limits);
  return Object.freeze({ archiveIdentity, project });
}

/** Corroborate the exact Request bytes at a caller-selected package member path. */
export async function verifyGenerationRequestMember(
  artifact: GenerationProjectArtifactInspection,
  path: string,
  requestSha256: unknown,
  requestByteLength: unknown,
): Promise<ByteSequence> {
  const member = artifact.project.readMember(path);
  requireIdentity(await member.identify(), requestSha256, requestByteLength);
  return member;
}

/** Check frozen Submit bytes and the independently obtained request project. */
export async function inspectGenerationSubmitBinding(
  message: Uint8Array,
  maxMessageBytes: number,
  maxRequestBytes: number,
  projectSource: Uint8Array,
  limits: OstfpLimits,
  requestPath: string,
) {
  if (!Number.isSafeInteger(maxRequestBytes) || maxRequestBytes < 0) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "maxRequestBytes must be a non-negative safe integer.");
  }
  const original = ByteSequence.capture(message, maxMessageBytes);
  const root = parseJson(original.copyBytes(), "round-trip") as Record<string, unknown> | null;
  if (root?.protocol !== "OSTF-Generation-Exchange" || root.protocolVersion !== "1.1.0" ||
      root.operation !== "submit" || !root.payload || typeof root.payload !== "object") {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a Generation Exchange 1.1 Submit.");
  }
  const payload = root.payload as Record<string, unknown>;
  const encoded = payload.requestBytesBase64;
  if (typeof encoded !== "string" || encoded.length < 4 || encoded.length % 4 !== 0 ||
      /[^A-Za-z0-9+/=]/.test(encoded)) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected padded standard Base64 request bytes.");
  }
  const padding = encoded.endsWith("==") ? 2 : encoded.endsWith("=") ? 1 : 0;
  if (encoded.indexOf("=") >= 0 && encoded.indexOf("=") !== encoded.length - padding) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Base64 padding.");
  }
  if (encoded.length / 4 * 3 - padding > maxRequestBytes) {
    throw new SdkError("SDK.RESOURCE_LIMIT", "Decoded Request exceeds maxRequestBytes.");
  }
  let binary: string;
  try {
    binary = atob(encoded);
  } catch {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Base64 request bytes.");
  }
  const requestBytes = ByteSequence.capture(Uint8Array.from(binary, char => char.charCodeAt(0)), maxRequestBytes);
  const identity = await requestBytes.identify();
  requireIdentity(identity, payload.requestSha256, payload.requestByteLength);
  const request = parseJson(requestBytes.copyBytes(), "round-trip");
  if (!request || typeof request !== "object" || Array.isArray(request) || !equalJson(request, payload.request)) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Frozen Request must match the inline Request object.");
  }
  const project = await inspectGenerationProjectArtifact(payload.requestProject, projectSource, limits);
  await verifyGenerationRequestMember(project, requestPath, identity.sha256, identity.byteLength);
  const parent = project.project;
  const { path, document } = generationCompanion(parent);
  const view = object(request);
  if (!equalJson(request, uniqueRecord(document.requests, "id", view.id))) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Stored Request does not match the frozen Submit.");
  }
  const capability = uniqueRecord(document.engines, "id", view.engineCapabilityId);
  uniqueRecord(capability.offers, "id", view.offerId);
  const base = await resolveContext(parent, path, document, view.baseContextId, limits);
  const active = document.activeContextId === view.baseContextId ? base :
    await resolveContext(parent, path, document, document.activeContextId, limits);
  return Object.freeze({
    original, requestBytes, requestIdentity: identity, project,
    baseContext: base.snapshot, activeContextStatus: compareActiveContext(parent, active.snapshot),
    scopeAnchors: inspectScopeAnchors(view, base.snapshot),
    resourceBindings: inspectGenerationResources(parent, path, document, view, "request"),
  });
}

function object(value: unknown): Record<string, unknown> {
  if (!value || typeof value !== "object" || Array.isArray(value)) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a Generation Exchange object.");
  }
  return value as Record<string, unknown>;
}

function uniqueRecord(value: unknown, key: string, id: unknown): Record<string, unknown> {
  const matches = Array.isArray(value) ? value.map(object).filter(entry => entry[key] === id) : [];
  if (typeof id !== "string" || id.length === 0 || matches.length !== 1) {
    throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Expected one matching generation record.");
  }
  return matches[0]!;
}

function generationCompanion(project: OstfpInspection) {
  const manifest = object(parseJson(project.readMember("manifest.json").copyBytes()));
  const descriptor = uniqueRecord(manifest.documents, "role", "generation");
  const path = descriptor.path;
  if (typeof path !== "string" || descriptor.version !== "1.1.0") {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a Generative Music 1.1 companion.");
  }
  return { path, document: object(parseJson(project.readMember(path).copyBytes(), "round-trip")) };
}

function inspectGenerationResources(
  project: OstfpInspection, path: string, document: Record<string, unknown>,
  view: Record<string, unknown>, kind: "request" | "candidate",
) {
  const items = (name: string) => Array.isArray(view[name]) ? (view[name] as unknown[]).map(object) : [];
  const references: [string, unknown][] = [];
  const addList = (pointer: string, value: unknown) => {
    if (Array.isArray(value)) for (const [index, id] of value.entries()) references.push([`${pointer}/${index}`, id]);
  };
  const addField = (pointer: string, value: unknown) => {
    if (value !== undefined) references.push([pointer, value]);
  };
  const addContinuity = (pointer: string, value: unknown) => {
    if (value !== undefined) addList(`${pointer}/stateResourceIds`, object(value).stateResourceIds);
  };
  if (kind === "request") {
    for (const [i, item] of items("conditioning").entries()) addList(`/conditioning/${i}/resourceIds`, item.resourceIds);
    for (const [i, item] of items("constraints").entries()) {
      addField(`/constraints/${i}/parametersResourceId`, item.parametersResourceId);
      addContinuity(`/constraints/${i}/continuity`, item.continuity);
    }
    if (view.reproducibility !== undefined) {
      const contract = object(view.reproducibility);
      addList("/reproducibility/parametersResourceIds", contract.parametersResourceIds);
      addField("/reproducibility/environmentResourceId", contract.environmentResourceId);
    }
  } else {
    for (const [i, item] of items("outputs").entries()) addList(`/outputs/${i}/resourceIds`, item.resourceIds);
    for (const [i, item] of items("assessments").entries()) addList(`/assessments/${i}/evidenceResourceIds`, item.evidenceResourceIds);
    for (const [i, item] of items("editabilityClaims").entries()) {
      if (item.evidence !== undefined) addList(`/editabilityClaims/${i}/evidence/resourceIds`, object(item.evidence).resourceIds);
    }
    for (const [i, item] of items("continuityResults").entries()) addContinuity(`/continuityResults/${i}/continuity`, item.continuity);
  }
  const engines = Array.isArray(document.engines) ? document.engines.map(object) : [];
  for (const [i, capability] of engines.entries()) {
    if (typeof view.engineCapabilityId !== "string" || capability.id !== view.engineCapabilityId ||
        capability.engine === undefined) continue;
    const engine = object(capability.engine);
    addList(`/engines/${i}/engine/configurationResourceIds`, engine.configurationResourceIds);
    addField(`/engines/${i}/engine/environmentResourceId`, engine.environmentResourceId);
  }
  const resources = new Map(
    (Array.isArray(document.resources) ? document.resources.map(object) : []).map(resource => [resource.id, resource]),
  );
  return Object.freeze(references.map(([pointer, id]) => {
    const source = pointer.startsWith("/engines/") ? "companion" : kind;
    const resource = resources.get(id);
    if (typeof id !== "string" || resource === undefined) return Object.freeze({ source, pointer, id, status: "undeclared" as const });
    try {
      const bytes = project.resolveResource(path, "generationResource", id);
      return Object.freeze({ source, pointer, id, status: "bound" as const, bytes });
    } catch (error) {
      if (error instanceof SdkError && error.diagnostic.code === "SDK.UNRESOLVED_RESOURCE") {
        return Object.freeze({ source, pointer, id, status: "unbound" as const });
      }
      throw error;
    }
  }));
}

async function resolveContext(
  project: OstfpInspection, path: string, document: Record<string, unknown>, id: unknown, limits: OstfpLimits,
) {
  const context = uniqueRecord(document.contexts, "id", id);
  if (typeof context.projectResourceId !== "string") {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a context projectResourceId.");
  }
  const bytes = project.resolveResource(path, "generationResource", context.projectResourceId);
  return { bytes, snapshot: await inspectContext(bytes, context, limits) };
}

export async function inspectContext(bytes: ByteSequence, context: Record<string, unknown>, limits: OstfpLimits) {
  const snapshot = await inspectOstfp(bytes.copyBytes(), limits);
  await checkContextPins(snapshot, context);
  return snapshot;
}

type MusicalProject = OstfpInspection<"5.4.0" | "6.0.0">;

async function checkContextPins(snapshot: MusicalProject, context: Record<string, unknown>) {
  const manifest = object(parseJson(snapshot.readMember("manifest.json").copyBytes()));
  const documents = Array.isArray(manifest.documents) ? manifest.documents.map(object) : [];
  const production = documents.find(document => document.role === "productionSession");
  const score = await snapshot.readMember(snapshot.scorePath).identify();
  if (score.sha256 !== context.scoreSha256 || production?.sha256 !== context.productionSha256) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Context Score or Production does not match the declared identity.");
  }
  if (documents.some(document => document.role === "generation" || document.role === "reproducibility")) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "A musical context cannot contain native generation or reproducibility history.");
  }
  if (snapshot.requiredOpaqueDocumentPaths.length || snapshot.unresolvedExternalAssetIds.length || snapshot.unboundResources.length ||
      snapshot.resourceUses.some(use => use.status !== "bound")) {
    throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Context contains an unsupported or unresolved musical dependency.");
  }
}

export interface BaselineGenerationContextInput {
  readonly id: string;
  readonly contextId: string;
  readonly snapshotUri: string;
  readonly maxDocumentBytes: number;
}

/** Author a fresh standalone Generative Music context for a closed 5.4 musical snapshot. */
export async function authorBaselineGenerationContext(source: Uint8Array, limits: OstfpLimits, input: BaselineGenerationContextInput) {
  return authorBoundBaselineGenerationContext(await inspectOstfp(source, limits), input);
}

async function authorBoundBaselineGenerationContext(snapshot: OstfpInspection, input: BaselineGenerationContextInput) {
  const { id, contextId, snapshotUri, maxDocumentBytes } = input;
  if (![id, contextId].every(value => typeof value === "string" && /^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$(?![\s\S])/u.test(value)) ||
      typeof snapshotUri !== "string" || !snapshotUri.trim()) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected document and context IDs and a snapshot locator.");
  }
  const documents = closedMusicalSnapshotDocuments(snapshot);
  const snapshotIdentity = await snapshot.original.identify();
  const scoreIdentity = await snapshot.score.original.identify();
  const production = documents.find(document => document.role === "productionSession");
  const productionPin = production === undefined ? {} : { productionSha256: production.sha256 };
  const resource = { id: "context-project", kind: "snapshot-project", uri: snapshotUri, ...snapshotIdentity,
    mediaType: "application/vnd.ostf-project+zip" };
  const context = { id: contextId, projectResourceId: resource.id, scoreSha256: scoreIdentity.sha256, ...productionPin };
  const output = ByteSequence.capture(new TextEncoder().encode(JSON.stringify({
    profile: "OSTF-Generative-Music", profileVersion: "1.1.0", id,
    score: { formatVersion: "5.4.0", sha256: scoreIdentity.sha256 }, ...productionPin,
    activeContextId: contextId, resources: [resource], contexts: [context],
  })), maxDocumentBytes);
  return Object.freeze({ output, outputIdentity: await output.identify(), snapshot: snapshot.original,
    snapshotIdentity, scoreIdentity });
}

/** Bind a newly authored context and an independent snapshot ZIP to a 5.4 parent. */
export async function attachBaselineGenerationContext(
  parentSource: Uint8Array, parentLimits: OstfpLimits, snapshotSource: Uint8Array, snapshotLimits: OstfpLimits,
  input: BaselineGenerationContextInput & { readonly documentPath: string; readonly snapshotPath: string; readonly assetId: string },
) {
  const parent = await inspectOstfp(parentSource, parentLimits);
  const snapshot = await inspectOstfp(snapshotSource, snapshotLimits);
  const context = await authorBoundBaselineGenerationContext(snapshot, input);
  const manifestMember = parent.readMember("manifest.json");
  const manifest = object(parseJson(manifestMember.copyBytes()));
  const { documentPath, snapshotPath, assetId } = input;
  if (typeof documentPath !== "string" || typeof snapshotPath !== "string" || typeof assetId !== "string" ||
      !/^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$(?![\s\S])/u.test(assetId)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a valid snapshot asset ID and two member paths.");
  }
  const keys = new Set(parent.memberPaths.map(zipPathKey));
  if (keys.has(zipPathKey(documentPath)) || keys.has(zipPathKey(snapshotPath)) || zipPathKey(documentPath) === zipPathKey(snapshotPath) ||
      (manifest.documents as unknown[]).some(value => {
        const row = object(value);
        return row.role === "generation" || row.id === input.id;
      }) || (manifest.assets as unknown[]).some(value => object(value).id === assetId)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Generation attachment collides with existing paths, IDs or role.");
  }
  requireMatchingGenerationContext(parent, snapshot);
  const limit = parentLimits.maxExpandedBytes;
  const updated = [
    ["documents", { id: input.id, path: documentPath, role: "generation", family: "OSTF-Generative-Music",
      version: "1.1.0", sha256: context.outputIdentity.sha256 }],
    ["assets", { id: assetId, path: snapshotPath, purpose: "other", mediaType: "application/vnd.ostf-project+zip",
      sha256: context.snapshotIdentity.sha256, sizeBytes: context.snapshotIdentity.byteLength }],
    ["bindings", { documentPath, resourceKind: "generationResource", resourceId: "context-project", assetId }],
  ] as const;
  let manifestBytes = manifestMember;
  for (const [field, value] of updated) {
    manifestBytes = appendValidatedRootArrayMember(manifestBytes.copyBytes(), field, value, limit);
  }
  const reserved = new Set(["mimetype", "manifest.json", parent.scorePath]);
  const trailing = parent.memberPaths.filter(path => !reserved.has(path)).map(path => [path, parent.readMember(path)] as const);
  const output = writeStoredOstfp(parent.scorePath, parent.readMember("mimetype"), manifestBytes, parent.score.original,
    [...trailing, [documentPath, context.output], [snapshotPath, context.snapshot]], parentLimits);
  const inspection = await inspectOstfp(output.copyBytes(), parentLimits);
  const document = object(parseJson(inspection.readMember(documentPath).copyBytes()));
  const resolved = await resolveContext(inspection, documentPath, document, document.activeContextId, snapshotLimits);
  requireMatchingGenerationContext(inspection, resolved.snapshot);
  return Object.freeze({ original: parent.original, output: inspection.original, outputIdentity: await inspection.original.identify(),
    snapshotIdentity: context.snapshotIdentity, inspection });
}

/** Validate the selected active context without requiring an exchange request. */
export async function validateBaselineActiveGenerationContext(source: Uint8Array, limits: OstfpLimits, snapshotLimits: OstfpLimits) {
  return inspectBaselineActiveGenerationContext(await inspectOstfp(source, limits), snapshotLimits);
}

export async function inspectBaselineActiveGenerationContext(project: OstfpInspection, snapshotLimits: OstfpLimits) {
  return inspectActiveGenerationContext(project, snapshotLimits, "baseline-active-generation-context");
}

export async function inspectEditionGenerationContext(project: OstfpInspection<"6.0.0">, snapshotLimits: OstfpLimits) {
  if (project.score.version !== "6.0.0") throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected OSTFP 2.0.0.");
  return inspectActiveGenerationContext(project, snapshotLimits, "edition-active-generation-context");
}

async function inspectActiveGenerationContext<Scope extends "baseline-active-generation-context" | "edition-active-generation-context">(
  project: MusicalProject, snapshotLimits: OstfpLimits, scope: Scope,
) {
  const manifest = object(parseJson(project.readMember("manifest.json").copyBytes()));
  const descriptor = (manifest.documents as unknown[]).map(object).find(row => row.role === "generation");
  if (descriptor === undefined) return Object.freeze({ scope, status: "absent" as const, diagnostics: Object.freeze([]) });
  const documentPath = descriptor.path as string;
  const document = object(parseJson(project.readMember(documentPath).copyBytes()));
  let pointer = "/activeContextId";
  try {
    if (scope === "edition-active-generation-context" && (descriptor.family !== "OSTF-Generative-Music" || descriptor.version !== "1.2.0")) {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Active snapshot validation requires Generative Music 1.2.0.");
    }
    const context = uniqueRecord(document.contexts, "id", document.activeContextId);
    const index = (document.contexts as unknown[]).findIndex(value => object(value).id === context.id);
    pointer = `/contexts/${index}/projectResourceId`;
    const resource = uniqueRecord(document.resources, "id", context.projectResourceId);
    if (resource.kind !== "snapshot-project" || resource.mediaType !== "application/vnd.ostf-project+zip") {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Active context must reference a snapshot-project ZIP.");
    }
    const bytes = project.resolveResource(documentPath, "generationResource", context.projectResourceId as string);
    const snapshot = scope === "edition-active-generation-context"
      ? await inspectEditionOstfp(bytes.copyBytes(), snapshotLimits) : await inspectOstfp(bytes.copyBytes(), snapshotLimits);
    await checkContextPins(snapshot, context);
    if (snapshot.history?.entries.length) throw new SdkError("SDK.INVALID_STRUCTURE", "Musical snapshots must be history-free.");
    const snapshotManifest = object(parseJson(snapshot.readMember("manifest.json").copyBytes()));
    if ((snapshotManifest.documents as unknown[]).map(object).some(row =>
      !["productionSession", "expression", "dsp"].includes(row.role as string))) {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Snapshot contains a companion outside the supported musical owners.");
    }
    const owners = new Set([project.scorePath, ...(manifest.documents as unknown[]).map(object).filter(row =>
      ["productionSession", "expression", "dsp"].includes(row.role as string)).map(row => row.path as string)]);
    const boundAssets = new Set((snapshotManifest.bindings as unknown[]).map(value => object(value).assetId));
    if (project.unboundResources.some(item => owners.has(item.documentPath)) ||
        (snapshotManifest.assets as unknown[]).some(value => !boundAssets.has(object(value).id))) {
      throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Active musical context contains unresolved resources or unowned assets.");
    }
    requireMatchingGenerationContext(project, snapshot);
    return Object.freeze({ scope, status: "match" as const, documentPath, contextId: context.id as string,
      snapshotIdentity: await bytes.identify(), diagnostics: Object.freeze([]) });
  } catch (error) {
    if (!(error instanceof SdkError)) throw error;
    return Object.freeze({ scope, status: "invalid" as const, documentPath,
      diagnostics: Object.freeze([Object.freeze({ ...error.diagnostic, documentPath, pointer })]) });
  }
}

function requireMatchingGenerationContext(parent: MusicalProject, snapshot: MusicalProject): void {
  const state = compareActiveContext(parent, snapshot);
  if (state !== "match") {
    throw new SdkError(state === "unsupported" ? "SDK.UNRESOLVED_RESOURCE" : "SDK.STALE_ARTIFACT",
      "Generation snapshot does not match the parent's active musical state.");
  }
}

function musicalProjection(snapshot: MusicalProject, requireClosedManifest = true) {
  const manifest = object(parseJson(snapshot.readMember("manifest.json").copyBytes()));
  const rows = (value: unknown) => Array.isArray(value) ? value.map(object) : [];
  const owners = new Map<unknown, string>([[snapshot.scorePath, "score"]]);
  const documents: Record<string, unknown> = { score: object(manifest.score).sha256 };
  for (const document of rows(manifest.documents)) {
    const role = document.role;
    if (role === "productionSession" || role === "expression" || role === "dsp") {
      owners.set(document.path, role);
      documents[role] = [document.id, document.family, document.version, document.sha256];
    }
  }
  const assets = new Map(rows(manifest.assets).map(asset => [asset.id, asset]));
  const bindings: Record<string, unknown> = {};
  for (const binding of rows(manifest.bindings)) {
    const owner = owners.get(binding.documentPath);
    if (owner === undefined) continue;
    const asset = assets.get(binding.assetId)!;
    bindings[JSON.stringify([owner, binding.resourceKind, binding.resourceId])] =
      [asset.sha256, asset.sizeBytes, asset.mediaType, asset.purpose];
  }
  const supported = snapshot.requiredOpaqueDocumentPaths.length === 0 &&
    (!requireClosedManifest || snapshot.unresolvedExternalAssetIds.length === 0) &&
    !snapshot.unboundResources.some(use => owners.has(use.documentPath)) &&
    !snapshot.resourceUses.some(use => owners.has(use.documentPath) && use.status !== "bound");
  return { documents, bindings, supported };
}

function compareActiveContext(parent: MusicalProject, snapshot: MusicalProject) {
  // External descriptors have no owner. Musical owners still require bound internal bytes.
  const left = musicalProjection(parent, false);
  const right = musicalProjection(snapshot);
  if (!left.supported || !right.supported) return "unsupported";
  return equalJson(left.documents, right.documents) && equalJson(left.bindings, right.bindings) ? "match" : "mismatch";
}

function count(value: unknown): value is number {
  return typeof value === "number" && Number.isSafeInteger(value) && value >= 0;
}

export function inspectWaveSamples(bytes: ByteSequence, allowFloat: boolean) {
  const read = (offset: number, size: number) => {
    const data = bytes.copyRange(offset, size, 24);
    return new DataView(data.buffer, data.byteOffset, data.byteLength);
  };
  if (bytes.byteLength < 12) return undefined;
  const header = read(0, 12);
  if (header.getUint32(0) !== 0x52494646 || header.getUint32(8) !== 0x57415645 ||
      header.getUint32(4, true) !== bytes.byteLength - 8) return undefined;
  let format: { channels: number; sampleRate: number; alignment: number; bits: number; floatingPoint: boolean } | undefined;
  let data: { size: number; offset: number } | undefined;
  let offset = 12;
  for (let chunks = 0; offset < bytes.byteLength; chunks++) {
    if (chunks >= 4096 || bytes.byteLength - offset < 8) return undefined;
    const chunk = read(offset, 8);
    const id = chunk.getUint32(0), size = chunk.getUint32(4, true);
    const start = offset + 8;
    offset = start + size + size % 2;
    if (offset > bytes.byteLength) return undefined;
    if (id === 0x666d7420) {
      if (format || size < 16) return undefined;
      const fmt = read(start, 16);
      const channels = fmt.getUint16(2, true), sampleRate = fmt.getUint32(4, true);
      const alignment = fmt.getUint16(12, true), bits = fmt.getUint16(14, true);
      if (![1, 2].includes(channels) || !sampleRate || ![8, 16, 24, 32].includes(bits) ||
          alignment !== channels * bits / 8 ||
          fmt.getUint32(8, true) !== sampleRate * alignment) return undefined;
      const tag = fmt.getUint16(0, true);
      let floatingPoint = tag === 3;
      if (tag === 0xfffe) {
        if (size < 40) return undefined;
        const extension = read(start + 16, 24);
        const extensionSize = extension.getUint16(0, true);
        // The PCM and IEEE float subtypes differ in the first GUID field.
        const subtype = extension.getBigUint64(8);
        floatingPoint = subtype === 0x0300000000001000n;
        if (extensionSize < 22 || extensionSize > size - 18 || extension.getUint16(2, true) !== bits ||
            (subtype !== 0x0100000000001000n && !floatingPoint) ||
            extension.getBigUint64(16) !== 0x800000aa00389b71n) return undefined;
        let channelMask = extension.getUint32(4, true);
        if (channelMask !== 0) {
          let positions = 0;
          for (; channelMask !== 0; channelMask &= channelMask - 1) positions++;
          if (positions !== channels) return undefined;
        }
      } else if (tag !== 1 && !floatingPoint) return undefined;
      if (floatingPoint && (!allowFloat || bits !== 32)) return undefined;
      format = { channels, sampleRate, alignment, bits, floatingPoint };
    } else if (id === 0x64617461) {
      if (!format || data !== undefined) return undefined;
      data = { size, offset: start };
    }
  }
  if (!format || data === undefined || data.size % format.alignment !== 0) return undefined;
  return { ...format, frameCount: data.size / format.alignment, dataOffset: data.offset };
}

export function inspectPcmWave(bytes: ByteSequence) {
  const wave = inspectWaveSamples(bytes, false);
  if (!wave) return undefined;
  const { floatingPoint: _, ...pcm } = wave;
  return pcm;
}

export function signedWavePcmReader(bytes: DataView, bits: 16 | 24 | 32): (index: number) => number {
  if (bits === 16) return index => bytes.getInt16(index * 2, true);
  if (bits === 32) return index => bytes.getInt32(index * 4, true);
  return index => {
    const offset = index * 3;
    return bytes.getInt8(offset + 2) * 65536 + bytes.getUint16(offset, true);
  };
}

function pcmWaveFrames(bytes: ByteSequence) {
  const decoded = inspectPcmWave(bytes);
  if (decoded === undefined) return undefined;
  const { frameCount, channels, sampleRate } = decoded;
  return { frameCount, channels, sampleRate };
}

function frameRangeStatus(
  range: Record<string, unknown>, snapshot: Pick<OstfpInspection, "resolveResource">, productionPath: string | undefined,
  readDocument: (path: string) => unknown, media: Map<string, ReturnType<typeof pcmWaveFrames>>,
  allowAnchor = false,
) {
  const { assetId, startFrame, frameCount } = range;
  if (typeof assetId !== "string" || !count(startFrame) || !count(frameCount) ||
      (frameCount === 0 && !allowAnchor) || !count(startFrame + frameCount) || !productionPath) return "unresolved";
  const production = object(readDocument(productionPath));
  const assets = Array.isArray(production.assets) ? production.assets.map(object) : [];
  const matches = assets.filter(asset => asset.id === assetId && asset.purpose === "audioSource");
  const asset = matches[0];
  if (matches.length !== 1 || !asset || !count(asset.frameCount)) return "unresolved";
  const end = startFrame + frameCount;
  if (end > asset.frameCount) return "unresolved";
  if (!media.has(assetId)) {
    try {
      media.set(assetId, pcmWaveFrames(snapshot.resolveResource(productionPath, "productionAsset", assetId)));
    } catch (error) {
      if (error instanceof SdkError && error.diagnostic.code === "SDK.UNRESOLVED_RESOURCE") return "unresolved";
      throw error;
    }
  }
  const actual = media.get(assetId);
  if (!actual) return "unsupported";
  return actual.frameCount === asset.frameCount && actual.channels === asset.audioChannels &&
    actual.sampleRate === asset.sampleRateHz ? "resolved" : "unresolved";
}

function boundSourceFrameRate(snapshot: Pick<OstfpInspection, "readMember" | "resolveResource">, range: Record<string, unknown>) {
  const read = (path: string) => parseJson(snapshot.readMember(path).copyBytes());
  const manifest = object(read("manifest.json"));
  const documents = Array.isArray(manifest.documents) ? manifest.documents.map(object) : [];
  const path = documents.find(document => document.role === "productionSession")?.path;
  const media = new Map<string, ReturnType<typeof pcmWaveFrames>>();
  const status = frameRangeStatus(range, snapshot, typeof path === "string" ? path : undefined, read, media);
  return status === "resolved" ? media.get(range.assetId as string)!.sampleRate : status;
}

function tickRangeStatus(score: Record<string, unknown>, range: Record<string, unknown>, allowAnchor = false) {
  const { domain, startTick, durationTicks, performancePlanId, visitId } = range;
  if (domain !== "source-ticks" && domain !== "performance-ticks") return "unsupported";
  if (!count(startTick) || !count(durationTicks) || !count(startTick + durationTicks)) return "unresolved";
  if (durationTicks === 0 && !allowAnchor) return "unsupported";
  const limit = object(score.timeline).duration;
  if (!count(limit)) return "unsupported";
  const end = startTick + durationTicks;
  if (domain === "source-ticks") return end <= limit ? "resolved" : "unresolved";
  const window = finiteVisitWindow(score, limit, performancePlanId, visitId);
  return window && startTick >= window.offset && end <= window.offset + window.length ? "resolved" : "unresolved";
}

function finiteVisitWindow(score: Record<string, unknown>, limit: number, performancePlanId: unknown, visitId: unknown) {
  if (typeof performancePlanId !== "string" || typeof visitId !== "string") return null;
  try {
    const { plan, visit } = finiteVisit(score, performancePlanId, visitId);
    const visits = orderedFiniteVisits(plan);
    let offset = 0;
    let length = 0;
    let segments: ReturnType<typeof visitSourceRanges> = [];
    for (const entry of visits) {
      const ranges = visitSourceRanges(score, entry);
      const selected = entry === visit;
      if (selected) segments = ranges;
      for (const [a, b] of ranges) {
        if (b > limit) return null;
        if (selected) length += b - a;
        else offset += b - a;
        if (!count(offset + length)) return null;
      }
      if (selected) break;
    }
    return { offset, length, segments };
  } catch (error) {
    if (error instanceof SdkError && error.diagnostic.code === "SDK.INVALID_STRUCTURE") return null;
    throw error;
  }
}

function inspectScopeAnchors(request: Record<string, unknown>, snapshot: OstfpInspection) {
  const scope = object(request.scope);
  const score = object(parseJson(snapshot.readMember(snapshot.scorePath).copyBytes()));
  const evidence = [];
  const media = new Map<string, ReturnType<typeof pcmWaveFrames>>();
  const documents = new Map<string, unknown>();
  const readDocument = (path: string) => {
    if (!documents.has(path)) documents.set(path, parseJson(snapshot.readMember(path).copyBytes()));
    return documents.get(path);
  };
  for (const role of ["target", "readContext", "protected"] as const) {
    const raw = scope[role];
    const selections = role === "target" ? [raw] : Array.isArray(raw) ? raw : [];
    for (const [selectionIndex, entry] of selections.entries()) {
      const selection = object(entry);
      const ranges = Array.isArray(selection.ranges) ? selection.ranges.map(object) : [];
      for (const [rangeIndex, range] of ranges.entries()) {
        if (range.domain === "source-frames" ? range.frameCount !== 0 : range.durationTicks !== 0) continue;
        let status = "unresolved";
        if (role === "target" && selection.contextId === request.baseContextId &&
            (request.operation === "insert" || request.operation === "continue")) {
          if (range.domain === "source-frames") {
            const manifest = object(readDocument("manifest.json"));
            const production = Array.isArray(manifest.documents) ?
              manifest.documents.map(object).find(document => document.role === "productionSession") : undefined;
            const path = typeof production?.path === "string" ? production.path : undefined;
            status = frameRangeStatus(range, snapshot, path, readDocument, media, true);
          } else {
            status = tickRangeStatus(score, range, true);
          }
        }
        evidence.push(Object.freeze({
          role, selectionIndex, rangeIndex, domain: range.domain, startTick: range.startTick,
          performancePlanId: range.performancePlanId, visitId: range.visitId,
          assetId: range.assetId, startFrame: range.startFrame, status,
        }));
      }
    }
  }
  return Object.freeze(evidence);
}

const coreEntityPaths = new Map([
  ["track", ["/tracks"]], ["section", ["/timeline/sections"]], ["chord", ["/harmony/chords"]],
  ["scale", ["/harmony/scales"]], ["resource", ["/resources"]], ["soundSlot", ["/soundSlots"]],
  ["performancePlan", ["/performancePlans"]], ["visit", ["/performancePlans", "/visits"]],
  ["takeGroup", ["/takeGroups"]], ["specialTrack", ["/specialTracks/tracks"]],
  ["lyricDocument", ["/lyrics/documents"]], ["lyricPhrase", ["/lyrics/phrases"]],
  ["lyricUnit", ["/lyrics/units"]], ["lyricAlignment", ["/lyrics/alignments"]], ["lyricVoice", ["/lyrics/voices"]],
  ["clip", ["/tracks", "/clips"]], ["note", ["/tracks", "/clips", "/notes"]],
  ["midiEvent", ["/tracks", "/clips", "/midiEvents"]], ["vocalPerformance", ["/tracks", "/clips", "/vocalPerformances"]],
]);
const productionEntityPaths = new Map([
  ["asset", ["/assets"]], ["audioRegion", ["/audioRegions"]], ["channel", ["/channels"]],
  ["device", ["/devices"]], ["audioTakeGroup", ["/audioTakeGroups"]],
]);
const profileEntities = new Map([
  ["model", { document: "score", pointer: "/musicalModel", types: new Map([
    ["document", []], ["object", ["/objects"]], ["relation", ["/relations"]], ["clock", ["/clocks"]],
    ["timeMap", ["/timeMaps"]], ["occurrence", ["/occurrences"]],
  ]) }],
  ["notation", { document: "score", pointer: "/notation", types: new Map([
    ["document", []], ["part", ["/parts"]], ["partGroup", ["/partGroups"]], ["instrument", ["/instruments"]],
    ["staff", ["/staves"]], ["voice", ["/voices"]], ["measure", ["/measures"]], ["event", ["/events"]],
    ["attributeChange", ["/attributeChanges"]], ["mark", ["/marks"]], ["span", ["/spans"]],
    ["lyric", ["/lyrics"]], ["navigation", ["/navigation"]], ["layout", ["/layouts"]],
  ]) }],
  ["audio", { document: "production", pointer: "/audioModel", types: new Map([
    ["document", []], ["source", ["/sources"]], ["analysis", ["/analyses"]], ["hypothesis", ["/hypotheses"]],
    ["object", ["/objects"]], ["representation", ["/representations"]], ["decomposition", ["/decompositions"]],
    ["editPlan", ["/editPlans"]], ["render", ["/renders"]], ["operation", ["/editPlans", "/operations"]],
  ]) }],
]);

function indexEntities(document: unknown, collections: string[]) {
  let entries = [{ value: document, owner: undefined as unknown }];
  for (const collection of collections) {
    entries = entries.flatMap(({ value }) => {
      const children = resolvePointer(value, collection);
      const owner = resolvePointer(value, "/id");
      return Array.isArray(children) ? children.map(value => ({ value, owner })) : [];
    });
  }
  const index = new Map<string, unknown[]>();
  for (const { value, owner } of entries) {
    const id = resolvePointer(value, "/id");
    if (typeof id !== "string") continue;
    const owners = index.get(id) ?? [];
    owners.push(collections.length <= 1 ? undefined : owner);
    index.set(id, owners);
  }
  return index;
}

const audioDependencies: Readonly<Record<string, Readonly<Record<string, string>>>> = {
  source: { assetId: "asset", originalAssetId: "asset", derivedFromSourceIds: "source" },
  analysis: { supersedesAnalysisIds: "analysis", "inputs.*.sourceId": "source", "proxyMaps.*.proxySourceId": "source",
    "proxyMaps.*.originalSourceId": "source", "engine.configurationAssetId": "asset" },
  hypothesis: { analysisId: "analysis" },
  object: { analysisId: "analysis", hypothesisId: "hypothesis", parentObjectIds: "object", supersedesObjectIds: "object",
    "sourceRange.sourceId": "source" },
  representation: { objectId: "object", assetId: "asset", "waveform.sourceId": "source", "curve.sourceId": "source",
    "stft.sourceId": "source", "stft.windowAssetId": "asset", "engine.configurationAssetId": "asset" },
  decomposition: { analysisId: "analysis", hypothesisId: "hypothesis", processAssetId: "asset",
    "input.sourceId": "source", "components.*.objectId": "object", "components.*.representationId": "representation" },
  editPlan: { inputSourceIds: "source", analysisIds: "analysis", hypothesisIds: "hypothesis",
    unresolvedObjectIds: "object", supersedesPlanIds: "editPlan", "operations.*.id": "operation" },
  operation: { targetObjectId: "object", curveRepresentationId: "representation", maskRepresentationId: "representation",
    replacementRepresentationId: "representation", parametersAssetId: "asset", "engine.configurationAssetId": "asset" },
  render: { editPlanId: "editPlan", coveredAudioRegionIds: "audioRegion", outputAudioRegionIds: "audioRegion",
    "inputs.*.sourceId": "source", "dataInputs.*.assetId": "asset", "output.sourceId": "source", "engine.configurationAssetId": "asset" },
  audioRegion: { sourceAssetId: "asset" },
};

function dependencyFieldsAt(value: unknown, pattern: string) {
  let entries = [{ field: "", value }];
  for (const segment of pattern.split(".")) {
    entries = entries.flatMap(entry => {
      const prefix = entry.field ? entry.field + "." : "";
      if (segment === "*") {
        return Array.isArray(entry.value) ? entry.value.map((value, i) => ({ field: prefix + i, value })) : [];
      }
      const value = resolvePointer(entry.value, "/" + segment);
      return value === undefined ? [] : [{ field: prefix + segment, value }];
    });
  }
  return entries;
}

function createAudioDependencyAudit(
  snapshot: OstfpInspection, productionPath: string | undefined, production: unknown,
  resolveTyped?: (reference: Record<string, unknown>) => Readonly<{
    domain: unknown; type: unknown; id: unknown; ownerId: unknown; status: string;
  }>,
  manifest?: Record<string, unknown>,
) {
  if (!productionPath) return () => Object.freeze([]);
  const audio = resolvePointer(production, "/audioModel");
  const registries = new Map<string, Map<string, Record<string, unknown>[]>>();
  const records = (type: string, ownerId?: string): Map<string, Record<string, unknown>[]> => {
    const key = JSON.stringify([type, ownerId]);
    let registry = registries.get(key);
    if (registry) return registry;
    registry = new Map();
    const collection = productionEntityPaths.get(type) ?? profileEntities.get("audio")?.types.get(type);
    const root = productionEntityPaths.has(type) ? production : audio;
    const plans = type === "operation" && ownerId !== undefined ? records("editPlan").get(ownerId) : undefined;
    const entries = plans?.length === 1 ? resolvePointer(plans[0], "/operations") :
      collection?.length === 1 ? resolvePointer(root, collection[0]!) : [];
    for (const value of Array.isArray(entries) ? entries : []) {
      const entry = object(value);
      if (typeof entry.id !== "string") continue;
      const matches = registry.get(entry.id) ?? [];
      matches.push(entry);
      registry.set(entry.id, matches);
    }
    registries.set(key, registry);
    return registry;
  };
  const assetDigests = new Map(
    (Array.isArray(manifest?.assets) ? manifest.assets.map(object) : []).map(asset => [asset.id, asset.sha256]),
  );
  const boundDigests = new Map(
    (Array.isArray(manifest?.bindings) ? manifest.bindings.map(object) : [])
      .filter(binding => binding.documentPath === productionPath && binding.resourceKind === "productionAsset")
      .map(binding => [binding.resourceId, assetDigests.get(binding.assetId)]),
  );
  const visited = new Set<string>();
  return (
    roots: readonly Readonly<{ domain: unknown; type: unknown; id: unknown; ownerId?: unknown; status: string }>[],
  ) => {
    const findings = [];
    const pending: [string, string, string?][] = [];
    for (const root of roots) {
      if (root.domain === "audio" && root.status === "resolved" && typeof root.type === "string" &&
          typeof root.id === "string" && Object.hasOwn(audioDependencies, root.type)) {
        if (root.type !== "operation") pending.push([root.type, root.id]);
        else if (typeof root.ownerId === "string") pending.push([root.type, root.id, root.ownerId]);
      }
    }
    while (pending.length) {
      const [sourceType, sourceId, sourceOwnerId] = pending.pop()!;
      const key = JSON.stringify([sourceType, sourceId, sourceOwnerId]);
      if (visited.has(key)) continue;
      visited.add(key);
      const source = records(sourceType, sourceOwnerId).get(sourceId);
      if (source?.length !== 1) continue;
      const row = source[0]!;
      const pin = (field: string, expected: unknown, actual: unknown, targetType: string, targetId: unknown, sourcePin?: unknown) => {
        const status = actual === undefined || typeof expected !== "string" ? "unresolved" :
          expected === actual && (sourcePin === undefined || expected === sourcePin) ? "resolved" : "digest-mismatch";
        findings.push(Object.freeze({ sourceType, sourceId, sourceOwnerId, field, index: undefined,
          targetDomain: targetType === "score" ? "core" : "production", targetType, targetId,
          targetOwnerId: undefined, status, expectedSha256: expected, actualSha256: actual }));
      };
      if (manifest) {
        if (sourceType === "source") pin("assetSha256", row.assetSha256, boundDigests.get(row.assetId), "asset", row.assetId);
        const config = resolvePointer(row, "/engine/configurationSha256");
        const configId = resolvePointer(row, "/engine/configurationAssetId");
        if (config !== undefined) pin("engine.configurationSha256", config, boundDigests.get(configId), "asset", configId);
        if (sourceType === "render") {
          pin("scoreSha256", row.scoreSha256, resolvePointer(manifest, "/score/sha256"), "score", snapshot.scorePath);
          for (const { field, value } of dependencyFieldsAt(row, "inputs.*")) {
            const input = object(value);
            const sourceRows = typeof input.sourceId === "string" ? records("source").get(input.sourceId) : undefined;
            const inputSource = sourceRows?.length === 1 ? sourceRows[0] : undefined;
            pin(`${field}.assetSha256`, input.assetSha256, boundDigests.get(inputSource?.assetId), "asset", inputSource?.assetId,
              inputSource?.assetSha256 ?? null);
          }
          for (const { field, value } of dependencyFieldsAt(row, "dataInputs.*")) {
            const input = object(value);
            pin(`${field}.assetSha256`, input.assetSha256, boundDigests.get(input.assetId), "asset", input.assetId);
          }
        }
      }
      if (sourceType === "object" && resolveTyped) {
        const related = Array.isArray(row.relatedEntities) ? row.relatedEntities.map(object) : [];
        const references: [string, number | undefined, Record<string, unknown>][] =
          related.map((reference, index) => ["relatedEntities", index, reference]);
        if (row.musicalObjectId !== undefined) {
          references.push(["musicalObjectId", undefined, { domain: "model", type: "object", id: row.musicalObjectId }]);
        }
        for (const [field, index, reference] of references) {
          const target = resolveTyped(reference);
          if (target.status === "resolved" && target.domain === "audio" &&
              typeof target.type === "string" && typeof target.id === "string") {
            if (target.type !== "operation") pending.push([target.type, target.id]);
            else if (typeof target.ownerId === "string") pending.push([target.type, target.id, target.ownerId]);
          }
          findings.push(Object.freeze({ sourceType, sourceId, sourceOwnerId, field, index,
            targetDomain: target.domain, targetType: target.type, targetId: target.id,
            targetOwnerId: target.ownerId, status: target.status }));
        }
      }
      for (const [pattern, targetType] of Object.entries(audioDependencies[sourceType] ?? {})) {
        for (const { field, value } of dependencyFieldsAt(source[0], pattern)) {
          const targetOwnerId = targetType === "operation" ? sourceId : undefined;
          for (const [index, id] of (Array.isArray(value) ? value : [value]).entries()) {
            let status = "unresolved";
            if (typeof id === "string" && records(targetType, targetOwnerId).get(id)?.length === 1) {
              status = "resolved";
              if (targetType === "asset") {
                try {
                  snapshot.resolveResource(productionPath, "productionAsset", id);
                } catch (error) {
                  if (!(error instanceof SdkError) || error.diagnostic.code !== "SDK.UNRESOLVED_RESOURCE") throw error;
                  status = "unbound";
                }
              } else {
                pending.push(targetOwnerId === undefined ? [targetType, id] : [targetType, id, targetOwnerId]);
              }
            }
            findings.push(Object.freeze({ sourceType, sourceId, sourceOwnerId, field, index: Array.isArray(value) ? index : undefined,
              targetDomain: productionEntityPaths.has(targetType) ? "production" : "audio", targetType, targetId: id, targetOwnerId, status }));
          }
        }
      }
    }
    return Object.freeze(findings);
  };
}

const scoreDependencyFields: Readonly<Record<string, Readonly<Record<string, string>>>> = {
  "model/object": { members: "" },
  "model/relation": { from: "", to: "", occurrenceId: "model/occurrence", timeMapIds: "model/timeMap" },
  "model/timeMap": { fromClockId: "model/clock", toClockId: "model/clock", occurrenceId: "model/occurrence" },
  "model/occurrence": { performancePlanId: "core/performancePlan", visitId: "core/visit" },
  "notation/document": { performancePlanRefs: "" },
  "notation/instrument": { soundRefs: "" },
  "notation/part": { instrumentIds: "notation/instrument", musicalObjectId: "model/object" },
  "notation/partGroup": { partIds: "notation/part" },
  "notation/staff": { partId: "notation/part", "initialAttributes.instrumentId": "notation/instrument" },
  "notation/voice": { partId: "notation/part", defaultStaffId: "notation/staff" },
  "notation/measure": { partId: "notation/part", alignedMeasureIds: "notation/measure" },
  "notation/attributeChange": { partId: "notation/part", staffId: "notation/staff", measureId: "notation/measure",
    "attributes.instrumentId": "notation/instrument" },
  "notation/event": { partId: "notation/part", staffId: "notation/staff", voiceId: "notation/voice",
    measureId: "notation/measure", instrumentIds: "notation/instrument", musicalObjectId: "model/object",
    "grace.anchorEventId": "notation/event", "unpitched.instrumentId": "notation/instrument" },
  "notation/span": { eventIds: "notation/event", parentSpanId: "notation/span", lyricId: "notation/lyric",
    "start.eventId": "notation/event", "end.eventId": "notation/event",
    "start.measureId": "notation/measure", "end.measureId": "notation/measure" },
  "notation/mark": { partId: "notation/part", staffId: "notation/staff", voiceId: "notation/voice",
    "anchor.eventId": "notation/event", "anchor.measureId": "notation/measure", "harmony.coreRefs": "" },
  "notation/navigation": { targetId: "notation/navigation", "anchor.eventId": "notation/event",
    "anchor.measureId": "notation/measure", "end.eventId": "notation/event", "end.measureId": "notation/measure" },
  "notation/lyric": { eventId: "notation/event" },
  "notation/layout": { parentLayoutId: "notation/layout", targetRefs: "" },
};

function inspectOutputSelections(request: Record<string, unknown>, candidate: Record<string, unknown>, snapshot: OstfpInspection) {
  const manifest = object(parseJson(snapshot.readMember("manifest.json").copyBytes()));
  const paths = new Map<string, string>([["score", snapshot.scorePath]]);
  for (const entry of Array.isArray(manifest.documents) ? manifest.documents.map(object) : []) {
    const role = entry.role === "productionSession" ? "production" : entry.role;
    if ((role === "production" || role === "dsp" || role === "expression") && typeof entry.path === "string") {
      paths.set(role, entry.path);
    }
  }
  const cache = new Map<string, unknown>();
  const media = new Map<string, ReturnType<typeof pcmWaveFrames>>();
  const readDocument = (path: string) => {
    if (!cache.has(path)) cache.set(path, parseJson(snapshot.readMember(path).copyBytes()));
    return cache.get(path);
  };
  const entityIndices = new Map<string, ReturnType<typeof indexEntities>>();
  const requirements = Array.isArray(request.outputRequirements) ? request.outputRequirements.map(object) : [];
  const outputs = Array.isArray(candidate.outputs) ? candidate.outputs.map(object) : [];
  const inspectEntity = (entity: Record<string, unknown>, sameContext: boolean) => {
    const { domain, type, id, ownerId } = entity;
    const profile = typeof domain === "string" ? profileEntities.get(domain) : undefined;
    const registry = domain === "core" ? coreEntityPaths : domain === "production" ? productionEntityPaths : profile?.types;
    const collections = typeof type === "string" ? registry?.get(type) : undefined;
    let status = "unsupported";
    if (sameContext && collections && (collections.length > 1 || ownerId === undefined || domain === "notation")) {
      status = "unresolved";
      const path = paths.get(profile?.document ?? (domain === "core" ? "score" : "production"));
      if (path && typeof id === "string") {
        const root = readDocument(path);
        const source = profile ? resolvePointer(root, profile.pointer) : root;
        if (source === undefined) return Object.freeze({ domain, type, id, ownerId, status });
        if (profile && resolvePointer(source, "/profileVersion") !== "1.0.0") {
          return Object.freeze({ domain, type, id, ownerId, status: "unsupported" });
        }
        const key = JSON.stringify([domain, type]);
        if (!entityIndices.has(key)) entityIndices.set(key, indexEntities(source, collections));
        const owners = entityIndices.get(key)!.get(id);
        if (domain === "notation" && profile) {
          const notationKey = "notation ID namespace";
          if (!entityIndices.has(notationKey)) {
            const namespace = new Map<string, unknown[]>();
            for (const paths of profile.types.values()) {
              for (const [identifier, ids] of indexEntities(source, paths)) {
                namespace.set(identifier, namespace.has(identifier) || ids.length > 1 ? [undefined, undefined] : [undefined]);
              }
            }
            entityIndices.set(notationKey, namespace);
          }
          if (owners?.length === 1 && entityIndices.get(notationKey)!.get(id)?.length === 1 &&
              (ownerId === undefined || ownerId === resolvePointer(source, "/id"))) status = "resolved";
        } else if (domain === "audio" && type === "operation") {
          const plansKey = JSON.stringify(["audio", "editPlan"]);
          if (!entityIndices.has(plansKey)) entityIndices.set(plansKey, indexEntities(source, ["/editPlans"]));
          if (typeof ownerId === "string" && entityIndices.get(plansKey)!.get(ownerId)?.length === 1 &&
              owners?.filter(owner => owner === ownerId).length === 1) status = "resolved";
        } else if (owners?.length === 1 && owners[0] === ownerId &&
                   (collections.length <= 1 || (typeof ownerId === "string" && ownerId.length > 0))) status = "resolved";
      }
    }
    return Object.freeze({ domain, type, id, ownerId, status });
  };
  const sourceRows = new Map<string, Map<unknown, Record<string, unknown>>>();
  const scoreDependencies = (
    roots: readonly ReturnType<typeof inspectEntity>[], visited: Set<string>,
    audioRoots: ReturnType<typeof inspectEntity>[],
  ) => {
    const pending = [...roots];
    const findings = [];
    while (pending.length) {
      const { domain, type, id, status } = pending.pop()!;
      if (status !== "resolved" || (domain !== "model" && domain !== "notation") || typeof type !== "string") continue;
      const kind = `${domain}/${type}`;
      if (!Object.hasOwn(scoreDependencyFields, kind)) continue;
      const key = JSON.stringify([domain, type, id]);
      if (visited.has(key)) continue;
      visited.add(key);
      if (!sourceRows.has(kind)) {
        const profile = profileEntities.get(domain)!;
        const collection = profile.types.get(type)![0];
        const values = resolvePointer(readDocument(snapshot.scorePath), profile.pointer + (collection ?? ""));
        const rows = collection === undefined ? [object(values)] : Array.isArray(values) ? values.map(object) : [];
        sourceRows.set(kind, new Map(rows.map(row => [row.id, row])));
      }
      const row = sourceRows.get(kind)!.get(id);
      if (!row) continue;
      for (const [pattern, targetType] of Object.entries(scoreDependencyFields[kind]!)) {
        for (const { field, value } of dependencyFieldsAt(row, pattern)) {
          for (const [index, entry] of (Array.isArray(value) ? value : [value]).entries()) {
            const [targetDomain, targetKind] = targetType.split("/");
            const ref = targetType === "" ? object(entry) : {
              domain: targetDomain, type: targetKind, id: entry,
              ownerId: targetType === "core/visit" ? row.performancePlanId : undefined,
            };
            const target = inspectEntity(ref, true);
            findings.push(Object.freeze({ sourceDomain: domain, sourceType: type, sourceId: id, field,
              index: Array.isArray(value) ? index : undefined, target }));
            if (target.status === "resolved" && target.domain === "audio") audioRoots.push(target);
            else pending.push(target);
        }
        }
      }
    }
    return Object.freeze(findings);
  };
  const inspectSelection = (selection: Record<string, unknown>) => {
    const sameContext = selection.contextId === candidate.outputContextId;
    const targets = Array.isArray(selection.jsonPointers) ? selection.jsonPointers.map(object) : [];
    const pointers = targets.map(target => {
      const { document, pointer } = target;
      if (typeof document !== "string" || !["score", "production", "expression", "dsp"].includes(document) ||
          typeof pointer !== "string" || (pointer !== "" && !pointer.startsWith("/")) || /~(?![01])/.test(pointer)) {
        throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid generation output JSON Pointer.");
      }
      const path = sameContext ? paths.get(document) : undefined;
      if (path && !cache.has(path)) cache.set(path, parseJson(snapshot.readMember(path).copyBytes()));
      return Object.freeze({ document, pointer, resolved: path !== undefined && resolvePointer(cache.get(path), pointer) !== undefined });
    });
    const entities = (Array.isArray(selection.entities) ? selection.entities.map(object) : []).map(entity => inspectEntity(entity, sameContext));
    const ranges = (Array.isArray(selection.ranges) ? selection.ranges.map(object) : []).map(range => {
      const path = snapshot.scorePath;
      if (!cache.has(path)) cache.set(path, parseJson(snapshot.readMember(path).copyBytes()));
      const { domain, startTick, durationTicks, performancePlanId, visitId, assetId, startFrame, frameCount } = range;
      const status = !sameContext ? "unsupported" : domain === "source-frames" ?
        frameRangeStatus(range, snapshot, paths.get("production"), readDocument, media) :
        tickRangeStatus(object(cache.get(path)), range);
      return Object.freeze({
        domain, startTick, durationTicks,
        performancePlanId: domain === "performance-ticks" ? performancePlanId : undefined,
        visitId: domain === "performance-ticks" ? visitId : undefined, status,
        assetId: domain === "source-frames" ? assetId : undefined,
        startFrame: domain === "source-frames" ? startFrame : undefined,
        frameCount: domain === "source-frames" ? frameCount : undefined,
      });
    });
    const supported = sameContext && ranges.every(range => range.status !== "unsupported") &&
      entities.every(entity => entity.status !== "unsupported") &&
      ((selection.wholeProject === true && selection.jsonPointers === undefined && selection.entities === undefined &&
        selection.ranges === undefined) ||
       (selection.wholeProject === undefined && pointers.length + entities.length + ranges.length > 0));
    const resolved = pointers.every(pointer => pointer.resolved) && entities.every(entity => entity.status === "resolved") &&
      ranges.every(range => range.status === "resolved");
    const status = !supported ? "unsupported" : resolved ? "resolved" : "unresolved";
    return { status, pointers: Object.freeze(pointers), entities: Object.freeze(entities), ranges: Object.freeze(ranges) };
  };
  const selectorKeys = (selection: ReturnType<typeof inspectSelection>) => {
    const keys = [
      ...selection.pointers.map(({ document, pointer }) => JSON.stringify(["pointer", document, pointer])),
      ...selection.entities.map(({ domain, type, id, ownerId }) => JSON.stringify(["entity", domain, type, id, ownerId])),
      ...selection.ranges.map(({ domain, startTick, durationTicks, performancePlanId, visitId, assetId, startFrame, frameCount }) =>
        JSON.stringify(domain === "source-frames" ? ["range", domain, assetId, startFrame, frameCount] :
          ["range", domain, startTick, durationTicks, performancePlanId, visitId])),
    ];
    return keys.length ? keys : ["wholeProject"];
  };
  const bindings = outputs.map(output => {
    const requirement = uniqueRecord(requirements, "id", output.requirementId);
    const selection = inspectSelection(object(output.selection));
    const coverage = object(output.coverage);
    let coverageStatus: "corroborated" | "unverified" = "unverified";
    if (selection.status === "resolved" && coverage.status === "complete" &&
        typeof requirement.granularity === "string" && coverage.granularity === requirement.granularity &&
        Array.isArray(coverage.gaps) && coverage.gaps.length === 0 &&
        Array.isArray(coverage.covered) && coverage.covered.length > 0) {
      const universe = inspectSelection(object(coverage.universe));
      const covered = coverage.covered.map(entry => inspectSelection(object(entry)));
      if (universe.status === "resolved" && covered.every(entry => entry.status === "resolved")) {
        const keys = [...new Set(selectorKeys(universe))].sort();
        if (equalJson(keys, [...new Set(selectorKeys(selection))].sort()) &&
            equalJson(keys, [...new Set(covered.flatMap(selectorKeys))].sort())) coverageStatus = "corroborated";
      }
    }
    const productionPath = paths.get("production");
    let scoreRoots = selection.entities.filter(entity => entity.domain === "model" || entity.domain === "notation");
    let audioRoots = selection.entities.filter(entity => entity.domain === "audio");
    const scoreVisited = new Set<string>();
    const audioFindings: ReturnType<ReturnType<typeof createAudioDependencyAudit>>[number][] = [];
    const scoreFindings: ReturnType<typeof scoreDependencies>[number][] = [];
    const createAudit = () => createAudioDependencyAudit(
      snapshot, productionPath, productionPath ? readDocument(productionPath) : undefined,
      reference => {
        const target = inspectEntity(reference, true);
        if (target.status === "resolved" && (target.domain === "model" || target.domain === "notation")) scoreRoots.push(target);
        return target;
      },
      manifest,
    );
    let audioAudit: ReturnType<typeof createAudit> | undefined;
    while (scoreRoots.length || audioRoots.length) {
      for (const finding of scoreDependencies(scoreRoots, scoreVisited, audioRoots)) scoreFindings.push(finding);
      scoreRoots = [];
      if (audioRoots.length > 0) {
        audioAudit ??= createAudit();
        for (const finding of audioAudit(audioRoots)) audioFindings.push(finding);
        audioRoots = [];
      }
    }
    return Object.freeze({ outputId: output.id, requirementId: requirement.id, required: requirement.priority === "required",
      completeRequired: requirement.coverage === "complete", ...selection, coverageStatus,
      audioDependencies: Object.freeze(audioFindings), scoreDependencies: Object.freeze(scoreFindings) });
  });
  const missingRequiredOutputIds = requirements.filter(requirement => requirement.priority === "required" &&
    !outputs.some(output => output.requirementId === requirement.id)).map(requirement => requirement.id);
  return { outputSelections: Object.freeze(bindings), missingRequiredOutputIds: Object.freeze(missingRequiredOutputIds) };
}

export interface GenerationCandidateDiagnostic {
  readonly code: "missing-required-output" | "context-projection" | "resource-binding" |
    "output-selection" | "output-coverage" | "audio-dependency" | "score-dependency";
  readonly severity: "error" | "warning";
  readonly status: string;
  readonly outputId?: unknown;
  readonly requirementId?: unknown;
  readonly pointer?: string;
  readonly evidenceIndex?: number;
}

const terminalJobStates = new Set(["succeeded", "failed", "cancelled"]);

function jobEnvelope(original: ByteSequence, operation: string) {
  const root = object(parseJson(original.copyBytes(), "round-trip"));
  if (root.protocol !== "OSTF-Generation-Exchange" || root.protocolVersion !== "1.1.0" || root.operation !== operation) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Unexpected Generation Exchange operation.");
  }
  return root;
}

type InspectedSubmit = Awaited<ReturnType<typeof inspectGenerationSubmitBinding>>;

/** Local ledger for authoritatively approved submissions in one durable service namespace. */
export class GenerationSubmissionLedger {
  readonly #requests = new Map<string, Readonly<{ fingerprint: string; jobId: string }>>();
  readonly #keys = new Map<string, Readonly<{ fingerprint: string; jobId: string }>>();
  readonly #jobs = new Set<string>();
  readonly #expired = new Set<string>();
  #stateLost = false;

  constructor(readonly serviceNamespace: string) {
    if (typeof serviceNamespace !== "string" || !serviceNamespace) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a durable service namespace.");
    }
    Object.freeze(this);
  }

  /** Register an approved Submit. The requester identity is supplied by the authenticated host. */
  register(requester: string, submit: InspectedSubmit, newJobId: string) {
    if (this.#stateLost) return Object.freeze({ disposition: "rejected", code: "SERVICE_STATE_LOST" });
    const envelope = jobEnvelope(submit.original, "submit");
    const { idempotencyKey } = object(envelope.payload);
    const { id } = object(parseJson(submit.requestBytes.copyBytes(), "round-trip"));
    if (![requester, idempotencyKey, id, newJobId].every(value => typeof value === "string" && value.length > 0)) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected requester, request, idempotency and proposed job identities.");
    }
    const fingerprint = JSON.stringify([
      submit.requestIdentity.sha256, submit.requestIdentity.byteLength,
      submit.project.archiveIdentity.sha256, submit.project.archiveIdentity.byteLength,
    ]);
    const key = JSON.stringify([requester, idempotencyKey]);
    const requestKey = JSON.stringify([requester, id]);
    const byKey = this.#keys.get(key);
    if (byKey && byKey.fingerprint !== fingerprint) {
      return Object.freeze({ disposition: "rejected", code: "IDEMPOTENCY_CONFLICT" });
    }
    const byRequest = this.#requests.get(requestKey);
    if (byRequest && byRequest.fingerprint !== fingerprint) {
      return Object.freeze({ disposition: "rejected", code: "REQUEST_ID_CONFLICT" });
    }
    const prior = byKey ?? byRequest;
    if (prior) {
      if (this.#expired.has(prior.jobId)) return Object.freeze({ disposition: "rejected", code: "IDEMPOTENCY_EXPIRED" });
      this.#keys.set(key, prior);
      return Object.freeze({ disposition: "replayed", jobId: prior.jobId });
    }
    if (this.#jobs.has(newJobId)) throw new SdkError("SDK.INVALID_ARGUMENT", "The proposed job ID is already assigned.");
    const record = Object.freeze({ fingerprint, jobId: newJobId });
    this.#jobs.add(newJobId);
    this.#requests.set(requestKey, record);
    this.#keys.set(key, record);
    return Object.freeze({ disposition: "accepted", jobId: newJobId });
  }

  expire(jobId: string): void {
    if (!this.#jobs.has(jobId)) throw new SdkError("SDK.INVALID_ARGUMENT", "Unknown job for expiry.");
    this.#expired.add(jobId);
  }

  markStateLost(): void {
    this.#stateLost = true;
  }

  activeJobIds(): readonly string[] {
    return Object.freeze([...this.#jobs].filter(id => !this.#expired.has(id)));
  }

  verifyAdvancesFrom(previous: GenerationSubmissionLedger): void {
    const retains = (
      before: ReadonlyMap<string, Readonly<{ fingerprint: string; jobId: string }>>,
      after: ReadonlyMap<string, Readonly<{ fingerprint: string; jobId: string }>>,
    ) =>
      [...before].every(([key, value]) => equalJson(value, after.get(key)));
    if (this.serviceNamespace !== previous.serviceNamespace || (previous.#stateLost && !this.#stateLost) ||
        [...previous.#expired].some(jobId => !this.#expired.has(jobId)) ||
        !retains(previous.#keys, this.#keys) || !retains(previous.#requests, this.#requests)) {
      throw new SdkError("SDK.STALE_ARTIFACT", "Provider ledger would discard or change retained identity or state-loss evidence.");
    }
    if (previous.#stateLost && this.#jobs.size > previous.#jobs.size) {
      throw new SdkError("SDK.STALE_ARTIFACT", "Cannot accept new jobs in a state-lost namespace.");
    }
  }

  verifyRetainedJob(requester: string, submit: InspectedSubmit, jobId: string): void {
    const envelope = jobEnvelope(submit.original, "submit");
    const key = object(envelope.payload).idempotencyKey;
    const id = object(parseJson(submit.requestBytes.copyBytes(), "round-trip")).id;
    const record = this.#keys.get(JSON.stringify([requester, key]));
    const request = this.#requests.get(JSON.stringify([requester, id]));
    const fingerprint = JSON.stringify([
      submit.requestIdentity.sha256, submit.requestIdentity.byteLength,
      submit.project.archiveIdentity.sha256, submit.project.archiveIdentity.byteLength,
    ]);
    if (!record || request !== record || record.jobId !== jobId || record.fingerprint !== fingerprint || this.#expired.has(jobId)) {
      throw new SdkError("SDK.STALE_ARTIFACT", "Retained job does not match the submission ledger.");
    }
  }

  checkpoint(maxBytes: number): ByteSequence {
    const keys = new Map<string, string[]>();
    for (const [identity, record] of this.#keys) {
      const [, key] = JSON.parse(identity) as [string, string];
      const aliases = keys.get(record.jobId) ?? [];
      aliases.push(key);
      keys.set(record.jobId, aliases);
    }
    const jobs = [...this.#requests].map(([identity, record]) => {
      const [requester, requestId] = JSON.parse(identity) as [string, string];
      return { requester, requestId, jobId: record.jobId, fingerprint: JSON.parse(record.fingerprint),
        keys: keys.get(record.jobId), expired: this.#expired.has(record.jobId) };
    });
    return ByteSequence.capture(new TextEncoder().encode(JSON.stringify({
      version: 1, serviceNamespace: this.serviceNamespace, stateLost: this.#stateLost, jobs,
    })), maxBytes);
  }

  static restore(serviceNamespace: string, source: Uint8Array, maxBytes: number): GenerationSubmissionLedger {
    const ledger = new GenerationSubmissionLedger(serviceNamespace);
    const root = object(parseJson(ByteSequence.capture(source, maxBytes).copyBytes(), "round-trip"));
    if (root.version !== 1 || root.serviceNamespace !== serviceNamespace || typeof root.stateLost !== "boolean" ||
        !Array.isArray(root.jobs)) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Generation Submission ledger checkpoint header.");
    }
    for (const raw of root.jobs) {
      const { requester, requestId, jobId, fingerprint, keys, expired } = object(raw);
      if (typeof requester !== "string" || !requester || typeof requestId !== "string" || !requestId ||
          typeof jobId !== "string" || !jobId || typeof expired !== "boolean" ||
          !Array.isArray(fingerprint) || fingerprint.length !== 4 ||
          ![fingerprint[0], fingerprint[2]].every(value => typeof value === "string" &&
            value.length === 64 && !/[^0-9a-f]/.test(value)) ||
          ![fingerprint[1], fingerprint[3]].every(value => count(value) && value > 0)) {
        throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Generation Submission ledger record.");
      }
      const aliases = capabilityList(keys);
      const requestKey = JSON.stringify([requester, requestId]);
      if (ledger.#jobs.has(jobId) || ledger.#requests.has(requestKey)) {
        throw new SdkError("SDK.INVALID_STRUCTURE", "Duplicate job or Request in ledger checkpoint.");
      }
      const record = Object.freeze({ fingerprint: JSON.stringify(fingerprint), jobId });
      ledger.#jobs.add(jobId);
      ledger.#requests.set(requestKey, record);
      if (expired) ledger.#expired.add(jobId);
      for (const alias of aliases) {
        const key = JSON.stringify([requester, alias]);
        if (ledger.#keys.has(key)) throw new SdkError("SDK.INVALID_STRUCTURE", "Duplicate submission key in ledger checkpoint.");
        ledger.#keys.set(key, record);
      }
    }
    ledger.#stateLost = root.stateLost;
    return ledger;
  }
}

function capabilityList(value: unknown, allowed?: readonly string[], allowEmpty = false): string[] {
  if (!Array.isArray(value) || (!allowEmpty && !value.length) || new Set(value).size !== value.length ||
      !value.every((entry): entry is string => typeof entry === "string" && entry.length > 0 &&
        (allowed === undefined || allowed.includes(entry)))) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Generation Exchange capability list.");
  }
  return value;
}

function capabilityResourceIds(capability: Record<string, unknown>): string[] {
  const engine = object(capability.engine);
  const configuration = engine.configurationResourceIds === undefined ? [] :
    capabilityList(engine.configurationResourceIds, undefined, true);
  const environment = engine.environmentResourceId;
  return [...new Set(environment === undefined ? configuration : [...configuration, ...capabilityList([environment])])];
}

function capabilityResources(value: unknown[]) {
  const resources = value.map(object);
  capabilityList(resources.map(item => item.id), undefined, true);
  for (const { sha256, byteLength, kind, mediaType, uri } of resources) {
    if (typeof sha256 !== "string" || sha256.length !== 64 || /[^0-9a-f]/.test(sha256) ||
        !count(byteLength) || typeof kind !== "string" || !kind ||
        typeof mediaType !== "string" || !mediaType || typeof uri !== "string" || !uri) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid advertised resource descriptor.");
    }
  }
  return new Map(resources.map(item => [item.id, item]));
}

/** Read one explicit discovery exchange and retain its exact request and response. */
export function inspectGenerationCapabilities(request: Uint8Array, reply: Uint8Array, maxMessageBytes: number) {
  const originalRequest = ByteSequence.capture(request, maxMessageBytes);
  const originalReply = ByteSequence.capture(reply, maxMessageBytes);
  const query = jobEnvelope(originalRequest, "capabilitiesRequest");
  const response = jobEnvelope(originalReply, "capabilitiesResponse");
  if (typeof query.messageId !== "string" || !query.messageId || response.inReplyTo !== query.messageId) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Capabilities reply does not identify its request.");
  }
  const filters = object(query.payload);
  if (filters.operations !== undefined) capabilityList(filters.operations, ["generate", "regenerate", "continue", "insert", "delete", "transform"]);
  if (filters.outputModes !== undefined) capabilityList(filters.outputModes, ["audio", "symbolic", "hybrid"]);
  if (filters.knownCapabilityIds !== undefined) capabilityList(filters.knownCapabilityIds, undefined, true);
  const payload = object(response.payload);
  if ((payload.coverage !== "complete" && payload.coverage !== "filtered") ||
      !Array.isArray(payload.capabilities) || !Array.isArray(payload.resources)) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid capabilities response.");
  }
  const capabilities = payload.capabilities.map(object);
  const capabilityIds = capabilityList(capabilities.map(item => item.id), undefined, true);
  const resources = capabilityResources(payload.resources);
  for (const capability of capabilities) {
    if (!Array.isArray(capability.offers)) throw new SdkError("SDK.INVALID_STRUCTURE", "Expected capability offers.");
    capabilityList(capability.offers.map(item => object(item).id));
    if (capabilityResourceIds(capability).some(id => !resources.has(id))) {
      throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Advertised capability references a missing resource descriptor.");
    }
  }
  return Object.freeze({ originalRequest, originalReply, coverage: payload.coverage, capabilityIds: Object.freeze(capabilityIds) });
}

/** Corroborate the exact selected capability and one offer against discovery evidence. */
export function correlateGenerationOffer(discovery: ReturnType<typeof inspectGenerationCapabilities>, submit: InspectedSubmit) {
  const request = object(parseJson(submit.requestBytes.copyBytes(), "round-trip"));
  const response = object(jobEnvelope(discovery.originalReply, "capabilitiesResponse").payload);
  const selected = (response.capabilities as unknown[]).map(object).find(item => item.id === request.engineCapabilityId);
  const ids = { capabilityId: request.engineCapabilityId, offerId: request.offerId };
  if (selected === undefined) {
    return Object.freeze({ ...ids, status: discovery.coverage === "filtered" ? "unconfirmed" : "not-advertised",
      findings: Object.freeze([]), resourceIds: Object.freeze([]) });
  }
  const { document } = generationCompanion(submit.project.project);
  const stored = uniqueRecord(document.engines, "id", request.engineCapabilityId);
  if (!equalJson(stored, selected)) throw new SdkError("SDK.STALE_ARTIFACT", "Advertised capability differs from the frozen capability.");
  const resourceIds = verifyCapabilityResources(selected, response.resources as unknown[], document, submit.resourceBindings);
  const offer = uniqueRecord(selected.offers, "id", request.offerId);
  const base = submit.baseContext;
  const score = offer.maxDurationSeconds === undefined ? undefined : parseJson(base.readMember(base.scorePath).copyBytes());
  const findings = inspectOfferFeatures(request, offer, score, base);
  const status = findings.some(item => item.required && item.status === "incompatible") ? "incompatible" :
    findings.some(item => item.required) ? "unconfirmed" : "advertised";
  return Object.freeze({ ...ids, status, findings, resourceIds });
}

function verifyCapabilityResources(
  capability: Record<string, unknown>, advertised: unknown[], document: Record<string, unknown>,
  bindings: InspectedSubmit["resourceBindings"],
) {
  const available = capabilityResources(advertised);
  const ids = capabilityResourceIds(capability);
  const stored = new Map((Array.isArray(document.resources) ? document.resources.map(object) : []).map(item => [item.id, item]));
  const bound = new Set(bindings.filter(item => item.source === "companion" && item.status === "bound").map(item => item.id));
  for (const id of ids) {
    const expected = available.get(id);
    const actual = stored.get(id);
    if (!expected || !actual || !bound.has(id)) {
      throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Capability resource is absent from discovery or the frozen Submit binding.");
    }
    if (["kind", "mediaType", "sha256", "byteLength"].some(field => expected[field] !== actual[field])) {
      throw new SdkError("SDK.STALE_ARTIFACT", "Advertised capability resource identity differs from the frozen Submit.");
    }
  }
  return Object.freeze(ids);
}

/** Draft arithmetic for caller-selected step-tempo intervals. */
export function compareDraftDecimalIntervals(
  score: Uint8Array, intervals: readonly { tempoIndex: number; tickCount: number }[],
  offer: Uint8Array, limitPath: readonly (string | number)[],
): "within-limit" | "incompatible" {
  return compareSelectedDecimalIntervals(scopedDecimalReader(score).ratio, intervals, offer, limitPath);
}

function compareSelectedDecimalIntervals(
  readRatio: ReturnType<typeof scopedDecimalReader>["ratio"],
  intervals: readonly { tempoIndex: number; tickCount: number }[],
  offer: Uint8Array, limitPath: readonly (string | number)[],
) {
  const limit = scopedDecimalRatio(offer, limitPath);
  if (limit[0] <= 0n) throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a positive duration limit.");
  return compareDurationFractions(durationFromDecimalIntervals(readRatio, intervals), limit);
}

function durationFromDecimalIntervals(
  readRatio: ReturnType<typeof scopedDecimalReader>["ratio"],
  intervals: readonly { tempoIndex: number; tickCount: number }[],
) {
  if (intervals.length > 128) throw new SdkError("SDK.RESOURCE_LIMIT", "Exact duration supports up to 128 intervals.");
  if (!intervals.length || intervals.some(({ tickCount, tempoIndex }) => !count(tickCount) || !tickCount || !count(tempoIndex))) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected intervals with positive Tick counts and nonnegative tempo indices.");
  }
  const [ppq, ppqScale] = readRatio(["ppq"]);
  if (ppq <= 0n || ppq % ppqScale !== 0n) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected valid PPQ.");
  }
  const bound = 1n << 2048n;
  let duration: readonly [bigint, bigint] = [0n, 1n];
  for (const { tempoIndex, tickCount } of intervals) {
    const [bpm, bpmScale] = readRatio(["timeline", "tempoChanges", tempoIndex, "bpm"]);
    if (bpm <= 0n || bpm > 1000n * bpmScale) throw new SdkError("SDK.INVALID_STRUCTURE", "Expected valid BPM.");
    const numerator = 60n * BigInt(tickCount) * bpmScale;
    const denominator = (ppq / ppqScale) * bpm;
    const sum = frameFraction(duration[0] * denominator + numerator * duration[1], duration[1] * denominator);
    if (!sum || sum[0] >= bound || sum[1] >= bound) {
      throw new SdkError("SDK.NUMBER_RANGE", "Exact duration accumulation exceeds 2048 bits.");
    }
    duration = sum;
  }
  return duration;
}

function compareDurationFractions(duration: readonly [bigint, bigint], limit: readonly [bigint, bigint]) {
  if (limit[0] <= 0n) throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a positive duration limit.");
  const maximum = frameFraction(...limit);
  if (!maximum) throw new SdkError("SDK.NUMBER_RANGE", "Exact duration limit exceeds its arithmetic bounds.");
  const elapsedProduct = duration[0] * maximum[1];
  const limitProduct = maximum[0] * duration[1];
  const bound = 1n << 2048n;
  if (elapsedProduct >= bound || limitProduct >= bound) {
    throw new SdkError("SDK.NUMBER_RANGE", "Exact duration comparison exceeds 2048 bits.");
  }
  return elapsedProduct > limitProduct ? "incompatible" : "within-limit";
}

/** Compare a candidate Score's Source Tick range to the literal decimal Offer limit. */
export function compareCandidateSourceDurationLimit(
  score: Uint8Array, offer: Uint8Array, maxDocumentBytes: number,
  selection: { startTick: number; durationTicks: number },
): "within-limit" | "incompatible" {
  const source = ByteSequence.capture(score, maxDocumentBytes);
  const limitBytes = ByteSequence.capture(offer, maxDocumentBytes);
  const reader = scopedDecimalReader(source.copyBytes());
  const root = object(reader.value);
  if (root.format !== "OSTF" || root.version !== "6.0.0") {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a candidate OSTF 6.0.0 Score.");
  }
  if (!selection || !count(selection.startTick) || !count(selection.durationTicks) || !selection.durationTicks ||
      !count(selection.startTick + selection.durationTicks)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a positive Source Tick interval.");
  }
  const { startTick, durationTicks } = selection;
  const end = startTick + durationTicks;
  const duration = object(root.timeline).duration;
  if (!count(duration) || end > duration) {
    throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Source Tick range requires a covering Timeline duration.");
  }
  return compareDecimalSourceRanges(reader, [[startTick, end]], limitBytes.copyBytes(), ["maxDurationSeconds"]);
}

/** Compare a range in the bound PCM source's own frame clock with a literal Offer limit. */
export async function compareCandidateFrameDurationLimit(
  archive: Uint8Array, limits: OstfpLimits, offer: Uint8Array, maxDocumentBytes: number,
  selection: { assetId: string; startFrame: number; frameCount: number },
): Promise<"within-limit" | "incompatible"> {
  const { assetId, startFrame, frameCount } = selection ?? {};
  if (typeof assetId !== "string" || !assetId || !count(startFrame) || !count(frameCount) || !frameCount ||
      !count(startFrame + frameCount)) throw new SdkError("SDK.INVALID_ARGUMENT", "Expected an audio asset ID and a positive Source Frame interval.");
  const limit = scopedDecimalRatio(ByteSequence.capture(offer, maxDocumentBytes).copyBytes(), ["maxDurationSeconds"]);
  const project = await inspectNativeOstfpCandidate(archive, limits);
  const rate = boundSourceFrameRate(project, { assetId, startFrame, frameCount });
  if (rate === "unsupported") throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a supported PCM WAVE source.");
  if (rate === "unresolved") throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Source Frame range requires a matching bound audio asset.");
  return compareDurationFractions(frameFraction(BigInt(frameCount), BigInt(rate))!, limit);
}

/** Compare a draft finite Visit range to an Offer's literal decimal duration limit. */
export function compareDraftVisitDurationLimit(
  score: Uint8Array, offer: Uint8Array, maxDocumentBytes: number,
  selection: { performancePlanId: string; visitId: string; startTick: number; durationTicks: number },
): "within-limit" | "incompatible" {
  const scoreBytes = ByteSequence.capture(score, maxDocumentBytes);
  const offerBytes = ByteSequence.capture(offer, maxDocumentBytes);
  return compareDraftDecimalVisitDuration(scoreBytes.copyBytes(), selection.performancePlanId, selection.visitId,
    selection.startTick, selection.durationTicks, offerBytes.copyBytes(), ["maxDurationSeconds"]);
}

/** Resolve one finite Visit's Performance Tick range for the draft decimal comparison. */
function compareDraftDecimalVisitDuration(
  source: Uint8Array, planId: string, visitId: string, start: number, length: number,
  offer: Uint8Array, limitPath: readonly (string | number)[],
) {
  if (!count(start) || !count(length) || !length || !count(start + length)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a positive Performance Tick interval.");
  }
  const reader = scopedDecimalReader(source);
  const score = object(reader.value);
  if (score.format !== "OSTF" || (score.version !== "5.4.0" && score.version !== "6.0.0-draft.1" && score.version !== "6.0.0")) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected an OSTF 5.4.0, 6.0.0-draft.1 or 6.0.0 candidate Score.");
  }
  const timeline = object(score.timeline);
  const duration = Object.hasOwn(timeline, "duration") ? timeline.duration : Number.MAX_SAFE_INTEGER;
  const window = count(duration) ? finiteVisitWindow(score, duration, planId, visitId) : null;
  if (!window || start < window.offset || start + length > window.offset + window.length) {
    throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Performance Tick range does not resolve within the selected Visit.");
  }
  return compareDecimalSourceRanges(reader, selectedVisitSourceRanges(window, start, start + length), offer, limitPath);
}

function* selectedVisitSourceRanges(window: NonNullable<ReturnType<typeof finiteVisitWindow>>, start: number, end: number) {
  let offset = window.offset;
  for (const [a, b] of window.segments) {
    const next = offset + (b - a);
    const from = Math.max(start, offset), to = Math.min(end, next);
    if (from < to) yield [a + (from - offset), a + (to - offset)] as [number, number];
    offset = next;
  }
}

function compareDecimalSourceRanges(
  reader: ReturnType<typeof scopedDecimalReader>, ranges: Iterable<readonly [number, number]>,
  offer: Uint8Array, limitPath: readonly (string | number)[],
) {
  return compareSelectedDecimalIntervals(reader.ratio, decimalSourceIntervals(sourceTempos(object(reader.value)), ranges), offer, limitPath);
}

function decimalSourceIntervals(tempos: ReturnType<typeof sourceTempos>, ranges: Iterable<readonly [number, number]>) {
  if (!tempos?.length) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Selected source range has no effective tempo.");
  const intervals = [];
  for (const [first, last] of ranges) {
    if (tempos[0]!.at > first) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Selected source range has no effective tempo.");
    let low = 0, high = tempos.length;
    while (low + 1 < high) {
      const middle = Math.floor((low + high) / 2);
      if (tempos[middle]!.at <= first) low = middle;
      else high = middle;
    }
    for (let tempoIndex = low; tempoIndex < tempos.length; tempoIndex++) {
      const tempo = tempos[tempoIndex]!;
      if (tempo.at >= last) break;
      const tickCount = Math.min(tempos[tempoIndex + 1]?.at ?? last, last) - Math.max(tempo.at, first);
      if (intervals.length === 128) throw new SdkError("SDK.RESOURCE_LIMIT", "Exact duration supports up to 128 intervals.");
      intervals.push({ tempoIndex, tickCount });
    }
  }
  return intervals;
}

/** Internal exact Source Tick duration for a freeze starting at frame zero. */
export function draftFreezeFrameCounter(score: ByteSequence): (endTick: number, sampleRate: number) => number {
  const reader = scopedDecimalReader(score.copyBytes());
  const root = object(reader.value);
  const timelineEnd = object(root.timeline).duration;
  const tempos = sourceTempos(root);
  return (endTick, sampleRate) => {
    if (!count(timelineEnd) || endTick > timelineEnd) {
      throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Freeze endpoint requires a covering Timeline duration.");
    }
    const [numerator, denominator] = durationFromDecimalIntervals(reader.ratio, decimalSourceIntervals(tempos, [[0, endTick]]));
    const frames = (numerator * BigInt(sampleRate) + denominator - 1n) / denominator;
    if (frames > BigInt(Number.MAX_SAFE_INTEGER)) throw new SdkError("SDK.NUMBER_RANGE", "Freeze frame count exceeds the safe range.");
    return Number(frames);
  };
}

function compareOfferDuration(request: Record<string, unknown>, score: unknown, limit: unknown, snapshot?: OstfpInspection) {
  if (request.operation !== "transform" && request.operation !== "regenerate" && request.operation !== "delete") return "unconfirmed";
  const target = resolvePointer(request, "/scope/target");
  if (resolvePointer(target, "/contextId") !== request.baseContextId) return "unconfirmed";
  if (typeof limit !== "number" || !Number.isFinite(limit) || limit <= 0) return "unconfirmed";
  const [limitN, limitD] = bpmFraction(limit);
  const duration = resolvePointer(score, "/timeline/duration");
  const ppq = resolvePointer(score, "/ppq");
  const intervals: [number, number][] = [];
  if (resolvePointer(target, "/wholeProject") !== true) {
    const ranges = resolvePointer(target, "/ranges");
    if (!Array.isArray(ranges) || ranges.length !== 1 ||
        resolvePointer(target, "/entities") !== undefined || resolvePointer(target, "/jsonPointers") !== undefined) return "unconfirmed";
    const range = object(ranges[0]);
    if (range.domain === "source-frames") {
      if (!snapshot || !count(range.frameCount)) return "unconfirmed";
      const rate = boundSourceFrameRate(snapshot, range);
      if (typeof rate !== "number") return "unconfirmed";
      return BigInt(range.frameCount) * limitD > BigInt(rate) * limitN ? "incompatible" : "within-limit";
    }
    const { startTick: at, durationTicks: length } = range;
    if (!count(at) || !count(length) || !length || !count(at + length) || !count(duration)) return "unconfirmed";
    const end = at + length;
    if (range.domain === "source-ticks" && end <= duration) {
      intervals.push([at, end]);
    } else if (range.domain === "performance-ticks") {
      const window = finiteVisitWindow(object(score), duration, range.performancePlanId, range.visitId);
      if (!window || at < window.offset || end > window.offset + window.length) return "unconfirmed";
      for (const interval of selectedVisitSourceRanges(window, at, end)) intervals.push(interval);
    } else return "unconfirmed";
  } else {
    if (!count(duration)) return "unconfirmed";
    intervals.push([0, duration]);
  }
  if (!count(ppq) || ppq === 0) return "unconfirmed";
  const tempos = sourceTempos(object(score));
  const firstTempo = tempos?.[0];
  if (!firstTempo || intervals.some(([start]) => start < firstTempo.at)) return "unconfirmed";
  let elapsed: readonly [bigint, bigint] = [0n, 1n];
  for (const [start, end] of intervals) {
    let low = 0, high = tempos.length;
    while (low + 1 < high) {
      const middle = Math.floor((low + high) / 2);
      if (tempos[middle]!.at <= start) low = middle;
      else high = middle;
    }
    for (let i = low; i < tempos.length; i++) {
      const point = tempos[i]!;
      if (point.at >= end) break;
      const ticks = Math.min(end, tempos[i + 1]?.at ?? end) - Math.max(start, point.at);
      if (ticks <= 0) continue;
      const numerator = 60n * BigInt(ticks) * point.bpm[1];
      const denominator = BigInt(ppq) * point.bpm[0];
      const total = frameFraction(elapsed[0] * denominator + numerator * elapsed[1], elapsed[1] * denominator);
      if (!total) return "unconfirmed";
      elapsed = total;
      if (elapsed[0] * limitD > elapsed[1] * limitN) return "incompatible";
    }
  }
  return "within-limit";
}

function inspectOfferFeatures(request: Record<string, unknown>, offer: Record<string, unknown>, score?: unknown, snapshot?: OstfpInspection) {
  const rows = (value: unknown) => Array.isArray(value) ? value.map(object) : [];
  const supports = (values: unknown, value: unknown) => Array.isArray(values) && values.includes(value);
  const findings: Readonly<{ pointer: string; required: boolean; status: "incompatible" | "unconfirmed" }>[] = [];
  const require = (supported: boolean, pointer: string, required = true) => {
    if (!supported) findings.push(Object.freeze({ pointer, required, status: "incompatible" }));
  };
  require(supports(offer.operations, request.operation), "/operation");
  require(supports(offer.outputModes, request.outputMode), "/outputMode");
  require(count(request.candidateCount) && request.candidateCount >= 1 && request.candidateCount <= 256 &&
    (offer.maxCandidateCount === undefined || (count(offer.maxCandidateCount) && request.candidateCount <= offer.maxCandidateCount)),
  "/candidateCount");
  const language = resolvePointer(request, "/prompt/language");
  if (typeof language === "string") {
    if (!Array.isArray(offer.languages) || !offer.languages.length) {
      findings.push(Object.freeze({ pointer: "/prompt/language", required: true, status: "unconfirmed" }));
    } else {
      require(offer.languages.some(tag => typeof tag === "string" && tag.toLowerCase() === language.toLowerCase()), "/prompt/language");
    }
  }
  if (offer.maxDurationSeconds !== undefined) {
    const status = compareOfferDuration(request, score, offer.maxDurationSeconds, snapshot);
    if (status !== "within-limit") findings.push(Object.freeze({ pointer: "/scope/target", required: true, status }));
  }
  for (const [index, item] of rows(request.conditioning).entries()) {
    require(supports(offer.conditioningKinds, item.kind), `/conditioning/${index}/kind`);
  }
  const outputs = rows(request.outputRequirements);
  for (const [index, item] of outputs.entries()) {
    const required = item.priority === "required";
    require(supports(offer.outputKinds, item.kind), `/outputRequirements/${index}/kind`, required);
    require(supports(offer.granularities, item.granularity), `/outputRequirements/${index}/granularity`, required);
    if (item.audioFormat !== undefined) {
      require(rows(offer.audioFormats).some(format => equalJson(format, item.audioFormat)),
        `/outputRequirements/${index}/audioFormat`, required);
    }
  }
  for (const [index, item] of rows(request.editRequirements).entries()) {
    const matches = outputs.filter(output => output.id === item.outputRequirementId);
    const output = matches.length === 1 ? matches[0] : undefined;
    const supported = output !== undefined && supports(offer.materialDomains, item.materialDomain) &&
      rows(offer.editSupport).some(edit => edit.action === item.action && supports(edit.methods, item.method) &&
        supports(edit.granularities, output.granularity) && edit.featureId === item.featureId && edit.featureVersion === item.featureVersion);
    require(supported, `/editRequirements/${index}`, item.priority === "required");
  }
  for (const [index, item] of rows(request.constraints).entries()) {
    const supported = supports(offer.constraintKinds, item.kind);
    require(supported, `/constraints/${index}/kind`, item.priority === "required");
    if (supported && item.kind === "custom" && item.featureId !== undefined) {
      findings.push(Object.freeze({ pointer: `/constraints/${index}/featureId`, required: item.priority === "required", status: "unconfirmed" }));
    }
  }
  return Object.freeze(findings);
}

function jobProgress(value: unknown) {
  if (value === undefined) return null;
  const { phaseId, completedUnits, totalUnits, unit } = object(value);
  if (typeof phaseId !== "string" || !phaseId || !count(completedUnits) ||
      !count(totalUnits) || totalUnits < 1 || completedUnits > totalUnits ||
      (unit !== "work" && unit !== "frames" && unit !== "candidates")) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Generation Exchange progress.");
  }
  return Object.freeze({ phaseId, completedUnits, totalUnits, unit });
}

function jobSnapshot(value: unknown, submit: InspectedSubmit, original: ByteSequence) {
  const job = object(value);
  const request = object(parseJson(submit.requestBytes.copyBytes(), "round-trip"));
  const { jobId, requestId, requestSha256, sequence, state, cancellationRequested, candidateIds } = job;
  if (typeof requestId !== "string" || requestId !== request.id || requestSha256 !== submit.requestIdentity.sha256) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Job Request binding changed.");
  }
  if (typeof jobId !== "string" || !jobId || !count(sequence) || typeof state !== "string" ||
      (!terminalJobStates.has(state) && state !== "queued" && state !== "running") ||
      typeof cancellationRequested !== "boolean" || !Array.isArray(candidateIds) ||
      !candidateIds.every((id): id is string => typeof id === "string" && id.length > 0) ||
      new Set(candidateIds).size !== candidateIds.length ||
      (sequence === 0 && (state !== "queued" || cancellationRequested || candidateIds.length !== 0)) ||
      !count(request.candidateCount) || request.candidateCount < 1 || request.candidateCount > 256 ||
      candidateIds.length > request.candidateCount ||
      (state === "succeeded" && candidateIds.length !== request.candidateCount) ||
      (state === "failed" && (!Array.isArray(job.diagnostics) ||
        !job.diagnostics.some(item => object(item).severity === "error")))) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Generation Exchange JobSnapshot.");
  }
  return Object.freeze({ original, jobId, requestId, requestSha256: submit.requestIdentity.sha256, sequence,
    state, cancellationRequested, candidateIds: Object.freeze([...candidateIds]), progress: jobProgress(job.progress) });
}

/** Correlate accepted, replayed or rejected Submission to the exact Submit. */
export function inspectGenerationSubmission(message: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit) {
  const original = ByteSequence.capture(message, maxMessageBytes);
  const root = jobEnvelope(original, "submission");
  const submitRoot = jobEnvelope(submit.original, "submit");
  const payload = object(root.payload);
  const request = object(parseJson(submit.requestBytes.copyBytes(), "round-trip"));
  if (typeof submitRoot.messageId !== "string" || root.inReplyTo !== submitRoot.messageId) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Submission reply does not identify the Submit.");
  }
  if (payload.disposition === "rejected") {
    if (payload.requestId !== request.id || payload.requestSha256 !== submit.requestIdentity.sha256 ||
        !Array.isArray(payload.diagnostics) || payload.diagnostics.length === 0 ||
        "job" in payload || "engineCapability" in payload || "offerId" in payload) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid rejected Submission binding.");
    }
    return Object.freeze({ original, disposition: payload.disposition, job: null });
  }
  if ((payload.disposition !== "accepted" && payload.disposition !== "replayed") ||
      "requestId" in payload || "requestSha256" in payload) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Submission disposition.");
  }
  const { document } = generationCompanion(submit.project.project);
  const capability = uniqueRecord(document.engines, "id", request.engineCapabilityId);
  if (!equalJson(capability, payload.engineCapability) || payload.offerId !== request.offerId) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Submission capability or offer changed.");
  }
  const job = jobSnapshot(payload.job, submit, original);
  if (payload.disposition === "accepted" && job.sequence !== 0) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Initial acceptance requires sequence zero.");
  }
  return Object.freeze({ original, disposition: payload.disposition, job });
}

/** Retain the highest bound Job State and distinguish stale delivery from replay. */
export function inspectGenerationJobState(
  message: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit,
  previous: NonNullable<ReturnType<typeof inspectGenerationSubmission>["job"]>,
) {
  const original = ByteSequence.capture(message, maxMessageBytes);
  const root = jobEnvelope(original, "jobState");
  const next = jobSnapshot(root.payload, submit, original);
  return compareJobState(root.payload, next, submit, previous);
}

function compareJobState(
  value: unknown, next: ReturnType<typeof jobSnapshot>, submit: InspectedSubmit,
  previous: ReturnType<typeof jobSnapshot>,
) {
  if (next.jobId !== previous.jobId) throw new SdkError("SDK.STALE_ARTIFACT", "Job ID changed.");
  const priorSnapshot = retainedJobValue(previous.original);
  const prior = jobSnapshot(priorSnapshot, submit, previous.original);
  if (next.sequence < previous.sequence) return Object.freeze({ status: "stale", current: previous, received: next });
  if (next.sequence === previous.sequence && equalJson(value, priorSnapshot)) {
    return Object.freeze({ status: "replayed", current: previous, received: next });
  }
  const progressChanged = next.progress !== null && prior.progress !== null && next.progress.phaseId === prior.progress.phaseId &&
    (next.progress.unit !== prior.progress.unit || next.progress.totalUnits !== prior.progress.totalUnits ||
     next.progress.completedUnits < prior.progress.completedUnits);
  if (next.sequence === previous.sequence || terminalJobStates.has(previous.state) || progressChanged ||
      (previous.state === "running" && next.state === "queued") ||
      (previous.state === "queued" && next.state === "succeeded" && next.sequence === previous.sequence + 1) ||
      (previous.cancellationRequested && !next.cancellationRequested) ||
      !previous.candidateIds.every((id, index) => next.candidateIds[index] === id)) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Job State sequence or transition conflicts with the current snapshot.");
  }
  return Object.freeze({ status: "advanced", current: next, received: next });
}

function retainedJobValue(original: ByteSequence) {
  const root = object(parseJson(original.copyBytes(), "round-trip"));
  const payload = object(root.payload);
  if (root.protocol !== "OSTF-Generation-Exchange" || root.protocolVersion !== "1.1.0") {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a retained Generation Exchange 1.1 envelope.");
  }
  if (root.operation === "jobState") return payload;
  if (root.operation === "submission" || root.operation === "cancellation") {
    return payload.job;
  }
  throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a retained Job Snapshot envelope.");
}

/** Correlate a cancellation acknowledgement without projecting a terminal outcome. */
export function inspectGenerationCancellationReply(
  cancelRequest: Uint8Array, reply: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit,
  previous: ReturnType<typeof jobSnapshot>,
) {
  const originalRequest = ByteSequence.capture(cancelRequest, maxMessageBytes);
  const request = jobEnvelope(originalRequest, "cancel");
  const cancel = object(request.payload);
  if (typeof request.messageId !== "string" || !request.messageId ||
      (cancel.reason !== undefined && (typeof cancel.reason !== "string" || !cancel.reason))) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid cancellation request.");
  }
  if (cancel.jobId !== previous.jobId || cancel.requestSha256 !== submit.requestIdentity.sha256) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Cancellation request does not bind the retained job.");
  }
  const originalReply = ByteSequence.capture(reply, maxMessageBytes);
  const response = jobEnvelope(originalReply, "cancellation");
  if (response.inReplyTo !== request.messageId) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Cancellation reply does not identify its request.");
  }
  const payload = object(response.payload);
  const received = jobSnapshot(payload.job, submit, originalReply);
  const { disposition } = payload;
  if ((disposition !== "requested" && disposition !== "already-terminal" && disposition !== "denied") ||
      (disposition === "requested" && (terminalJobStates.has(received.state) || !received.cancellationRequested || received.sequence < 1)) ||
      (disposition === "already-terminal" && !terminalJobStates.has(received.state)) ||
      (disposition === "denied" && (!Array.isArray(payload.diagnostics) || payload.diagnostics.length === 0))) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Cancellation disposition conflicts with the returned snapshot.");
  }
  return Object.freeze({ originalRequest, disposition, ...compareJobState(payload.job, received, submit, previous) });
}

/** Correlate a polling reply to its actual request and the retained complete snapshot. */
export function inspectGenerationStatusReply(
  statusRequest: Uint8Array, reply: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit,
  previous: NonNullable<ReturnType<typeof inspectGenerationSubmission>["job"]>,
) {
  const originalRequest = ByteSequence.capture(statusRequest, maxMessageBytes);
  const request = jobEnvelope(originalRequest, "statusRequest");
  const payload = object(request.payload);
  const cursor = payload.afterSequence;
  if (typeof request.messageId !== "string" || !request.messageId ||
      (cursor !== undefined && (!count(cursor) || cursor > previous.sequence))) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid status request message ID or cursor.");
  }
  if (payload.jobId !== previous.jobId || payload.requestSha256 !== submit.requestIdentity.sha256) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Status request does not bind the retained job.");
  }
  const originalReply = ByteSequence.capture(reply, maxMessageBytes);
  const response = jobEnvelope(originalReply, "jobState");
  const snapshot = object(response.payload);
  if ((response.inReplyTo !== undefined && response.inReplyTo !== request.messageId) ||
      (typeof cursor === "number" && count(snapshot.sequence) && snapshot.sequence < cursor)) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Polling reply does not match the request or its cursor.");
  }
  return Object.freeze({ originalRequest, replyBinding: response.inReplyTo === undefined ? "job-and-cursor" : "message-id",
    ...inspectGenerationJobState(originalReply.copyBytes(), maxMessageBytes, submit, previous) });
}

/** Report local diagnostics from an inspected candidate while retaining its original evidence. */
export function validateGenerationCandidate(
  binding: Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>,
): readonly GenerationCandidateDiagnostic[] {
  const diagnostics: GenerationCandidateDiagnostic[] = [];
  const add = (finding: GenerationCandidateDiagnostic) => diagnostics.push(Object.freeze(finding));
  for (const requirementId of binding.missingRequiredOutputIds) {
    add({ code: "missing-required-output", severity: "error", status: "missing", requirementId });
  }
  for (const [name, status] of [
    ["base", binding.baseContextStatus], ["active", binding.activeContextStatus],
  ] as const) {
    if (status !== "match") add({ code: "context-projection", severity: status === "mismatch" ? "error" : "warning",
      status, pointer: name === "base" ? "/baseContextId" : "/activeContextId" });
  }
  for (const [evidenceIndex, item] of binding.resourceBindings.entries()) {
    if (item.status !== "bound") add({ code: "resource-binding", severity: "error", status: item.status,
      pointer: item.pointer, evidenceIndex });
  }
  for (const [i, output] of binding.outputSelections.entries()) {
    const owner = { outputId: output.outputId, requirementId: output.requirementId };
    if (output.status !== "resolved") add({ ...owner, code: "output-selection",
      severity: output.required && output.status === "unresolved" ? "error" : "warning",
      status: output.status, pointer: `/outputs/${i}/selection` });
    if (output.required && output.completeRequired && output.coverageStatus !== "corroborated") {
      add({ ...owner, code: "output-coverage", severity: "warning", status: output.coverageStatus,
        pointer: `/outputs/${i}/coverage` });
    }
    for (const [evidenceIndex, item] of output.audioDependencies.entries()) {
      if (item.status !== "resolved") add({ ...owner, code: "audio-dependency",
        severity: item.status === "unsupported" ? "warning" : "error", status: item.status, evidenceIndex });
    }
    for (const [evidenceIndex, item] of output.scoreDependencies.entries()) {
      if (item.target.status !== "resolved") add({ ...owner, code: "score-dependency",
        severity: item.target.status === "unsupported" ? "warning" : "error", status: item.target.status, evidenceIndex });
    }
  }
  return Object.freeze(diagnostics);
}

/** Correlate a candidate notification and resolve its stored context resources. */
export async function inspectGenerationCandidateBinding(
  message: Uint8Array,
  maxMessageBytes: number,
  submit: Awaited<ReturnType<typeof inspectGenerationSubmitBinding>>,
  expectedJobId: string,
  projectSource: Uint8Array,
  limits: OstfpLimits,
) {
  const original = ByteSequence.capture(message, maxMessageBytes);
  const root = object(parseJson(original.copyBytes(), "round-trip"));
  const payload = object(root.payload);
  const candidate = object(payload.candidate);
  const candidateId = candidate.id;
  const request = object(parseJson(submit.requestBytes.copyBytes(), "round-trip"));
  const sequence = payload.publishedAtSequence;
  if (root.protocol !== "OSTF-Generation-Exchange" || root.protocolVersion !== "1.1.0" ||
      root.operation !== "candidate" || typeof candidateId !== "string" || !candidateId || typeof sequence !== "number" ||
      !Number.isSafeInteger(sequence) || sequence < 1) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a Generation Exchange 1.1 candidate publication.");
  }
  if (!expectedJobId || payload.jobId !== expectedJobId || typeof request.id !== "string" ||
      payload.requestId !== request.id || candidate.requestId !== request.id ||
      payload.requestSha256 !== submit.requestIdentity.sha256 ||
      typeof request.engineCapabilityId !== "string" || typeof request.offerId !== "string" ||
      candidate.baseContextId !== request.baseContextId ||
      candidate.engineCapabilityId !== request.engineCapabilityId || candidate.offerId !== request.offerId) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Candidate publication does not match the job and frozen Request.");
  }
  const artifact = await inspectGenerationProjectArtifact(payload.resultProject, projectSource, limits);
  const project = artifact.project;
  const { path, document } = generationCompanion(project);
  if (!equalJson(candidate, uniqueRecord(document.candidates, "id", candidate.id)) ||
      !equalJson(request, uniqueRecord(document.requests, "id", request.id))) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Stored Candidate or Request does not match the publication binding.");
  }
  const base = await resolveContext(project, path, document, candidate.baseContextId, limits);
  const output = await resolveContext(project, path, document, candidate.outputContextId, limits);
  const active = document.activeContextId === candidate.baseContextId ? base :
    document.activeContextId === candidate.outputContextId ? output :
      await resolveContext(project, path, document, document.activeContextId, limits);
  return Object.freeze({
    original, artifact, publishedAtSequence: sequence, candidateId, jobId: expectedJobId,
    requestId: request.id, requestSha256: submit.requestIdentity.sha256,
    baseContextBytes: base.bytes, outputContextBytes: output.bytes,
    baseContext: base.snapshot, outputContext: output.snapshot,
    activeContextStatus: document.activeContextId === candidate.outputContextId ? compareActiveContext(project, active.snapshot) : "mismatch",
    baseContextStatus: compareActiveContext(submit.baseContext, base.snapshot),
    resourceBindings: inspectGenerationResources(project, path, document, candidate, "candidate"),
    ...inspectOutputSelections(request, candidate, output.snapshot),
  });
}

/** Corroborate delivery against a retained job without inventing a missing snapshot. */
export function correlateGenerationCandidate(
  candidate: Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>,
  job: NonNullable<ReturnType<typeof inspectGenerationSubmission>["job"]>,
  prior?: Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>,
) {
  if (candidate.jobId !== job.jobId || candidate.requestId !== job.requestId || candidate.requestSha256 !== job.requestSha256) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Candidate belongs to a different job or Request.");
  }
  if (prior !== undefined) {
    const currentPayload = object(jobEnvelope(candidate.original, "candidate").payload);
    const priorPayload = object(jobEnvelope(prior.original, "candidate").payload);
    if (prior.jobId !== candidate.jobId || prior.requestId !== candidate.requestId ||
        prior.requestSha256 !== candidate.requestSha256 || prior.candidateId !== candidate.candidateId ||
        prior.publishedAtSequence !== candidate.publishedAtSequence ||
        !equalJson(priorPayload.candidate, currentPayload.candidate) ||
        !equalJson(prior.artifact.archiveIdentity, candidate.artifact.archiveIdentity)) {
      throw new SdkError("SDK.STALE_ARTIFACT", "Candidate redelivery changed immutable publication identity.");
    }
  }
  const listed = job.candidateIds.includes(candidate.candidateId);
  if (candidate.publishedAtSequence > job.sequence) {
    if (listed || terminalJobStates.has(job.state)) {
      throw new SdkError("SDK.STALE_ARTIFACT", "Publication sequence conflicts with retained Job State.");
    }
    return Object.freeze({ status: "awaiting-job-state", candidate, job });
  }
  if (!listed) throw new SdkError("SDK.STALE_ARTIFACT", "Job State omits a candidate already claimed as published.");
  return Object.freeze({ status: "listed", candidate, job });
}

/** Validate available history without synthesizing missing sequences. */
export function inspectGenerationJobHistory(
  submit: InspectedSubmit,
  snapshots: readonly ReturnType<typeof jobSnapshot>[],
  publications: readonly Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>[] = [],
) {
  const entries = snapshots.map(snapshot => {
    const value = retainedJobValue(snapshot.original);
    return { value, snapshot: jobSnapshot(value, submit, snapshot.original) };
  }).sort((a, b) => a.snapshot.sequence - b.snapshot.sequence);
  const retained: ReturnType<typeof jobSnapshot>[] = [];
  const phases = new Map<string, NonNullable<ReturnType<typeof jobProgress>>>();
  for (const { value, snapshot } of entries) {
    const prior = retained.at(-1);
    if (prior && compareJobState(value, snapshot, submit, prior).status === "replayed") continue;
    const progress = snapshot.progress;
    if (progress) {
      const before = phases.get(progress.phaseId);
      if (before && (progress.unit !== before.unit || progress.totalUnits !== before.totalUnits ||
          progress.completedUnits < before.completedUnits)) {
        throw new SdkError("SDK.STALE_ARTIFACT", "Historical progress conflicts within a retained phase.");
      }
      phases.set(progress.phaseId, progress);
    }
    retained.push(snapshot);
  }
  const current = retained.at(-1);
  if (!current) throw new SdkError("SDK.INVALID_ARGUMENT", "Expected at least one retained Job Snapshot.");
  const published = new Map<string, Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>>();
  const candidates = publications.map(candidate => {
    const prior = published.get(candidate.candidateId);
    for (const snapshot of retained) if (snapshot !== current) correlateGenerationCandidate(candidate, snapshot);
    const correlation = correlateGenerationCandidate(candidate, current, prior);
    if (!prior) published.set(candidate.candidateId, candidate);
    return correlation;
  });
  const missingPublicationIds = current.candidateIds.filter(id => !published.has(id));
  return Object.freeze({
    current, snapshots: Object.freeze(retained), candidates: Object.freeze(candidates),
    missingPublicationIds: Object.freeze(missingPublicationIds),
  });
}

const generationDiagnosticCodes = new Set([
  "STRUCTURE_INVALID", "FAMILY_UNSUPPORTED", "CAPABILITY_UNSUPPORTED", "RESOURCE_UNAVAILABLE",
  "RESOURCE_HASH_MISMATCH", "CONTEXT_MISMATCH", "REQUEST_ID_CONFLICT", "IDEMPOTENCY_CONFLICT",
  "IDEMPOTENCY_EXPIRED", "SERVICE_STATE_LOST", "JOB_UNKNOWN", "JOB_OWNERSHIP_MISMATCH",
  "SEQUENCE_CONFLICT", "STATE_CONFLICT", "LIMIT_EXCEEDED", "INTERNAL_ERROR",
  "AUTHORIZATION_REQUIRED", "CANCEL_DENIED", "CONTRACT_UNMET",
]);

/** Read a wire diagnostic, and bind every identity the sender actually supplied. */
export function inspectGenerationDiagnostic(
  message: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit,
  expectedJobId?: string, expectedReplyTo?: string,
) {
  const original = ByteSequence.capture(message, maxMessageBytes);
  const root = jobEnvelope(original, "diagnostic");
  const { messageId, inReplyTo } = root;
  const payload = object(root.payload);
  const { jobId, requestSha256 } = payload;
  if (typeof messageId !== "string" || !messageId ||
      (inReplyTo !== undefined && (typeof inReplyTo !== "string" || !inReplyTo)) ||
      (jobId !== undefined && (typeof jobId !== "string" || !jobId || requestSha256 === undefined)) ||
      (requestSha256 !== undefined && (typeof requestSha256 !== "string" || requestSha256.length !== 64 || /[^0-9a-f]/.test(requestSha256))) ||
      !Array.isArray(payload.diagnostics) || !payload.diagnostics.length) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Generation Exchange diagnostic envelope.");
  }
  if ((inReplyTo !== undefined && expectedReplyTo !== undefined && inReplyTo !== expectedReplyTo) ||
      (jobId !== undefined && expectedJobId !== undefined && jobId !== expectedJobId) ||
      (requestSha256 !== undefined && requestSha256 !== submit.requestIdentity.sha256)) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Diagnostic identities do not match the retained exchange.");
  }
  const diagnostics = payload.diagnostics.map(value => {
    const { code, severity, message, requirementIds, resourceIds } = object(value);
    if (typeof code !== "string" || !generationDiagnosticCodes.has(code) ||
        (severity !== "info" && severity !== "warning" && severity !== "error") ||
        (message !== undefined && (typeof message !== "string" || !message))) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Generation Exchange diagnostic record.");
    }
    return Object.freeze({ code, severity, message,
      requirementIds: Object.freeze(requirementIds === undefined ? [] : capabilityList(requirementIds, undefined, true)),
      resourceIds: Object.freeze(resourceIds === undefined ? [] : capabilityList(resourceIds, undefined, true)) });
  });
  return Object.freeze({ original, messageId, inReplyTo, jobId, requestSha256, diagnostics: Object.freeze(diagnostics) });
}

/** Reconcile locally supplied job evidence and keep diagnostic notifications outside the state transition path. */
export function inspectGenerationClientJob(
  submit: InspectedSubmit,
  snapshots: readonly ReturnType<typeof jobSnapshot>[],
  publications: readonly Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>[],
  diagnosticMessages: readonly Uint8Array[], maxDiagnosticBytes: number,
) {
  const history = inspectGenerationJobHistory(submit, snapshots, publications);
  const diagnostics = diagnosticMessages.map(message =>
    inspectGenerationDiagnostic(message, maxDiagnosticBytes, submit, history.current.jobId));
  return Object.freeze({ history, diagnostics: Object.freeze(diagnostics) });
}

type GenerationHistory = ReturnType<typeof inspectGenerationJobHistory>;
export interface GenerationProviderJob {
  readonly requester: string;
  readonly requestPath: string;
  readonly submit: InspectedSubmit;
  readonly history: GenerationHistory;
}

function checkpointHex(bytes: ByteSequence): string {
  return Array.from(bytes.copyBytes(), value => value.toString(16).padStart(2, "0")).join("");
}

function readCheckpointHex(value: unknown): Uint8Array {
  if (typeof value !== "string" || value.length % 2 || /[^0-9a-f]/.test(value)) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid checkpoint byte field.");
  }
  const bytes = new Uint8Array(value.length / 2);
  for (let i = 0; i < bytes.length; i++) bytes[i] = Number.parseInt(value.slice(i * 2, i * 2 + 2), 16);
  return bytes;
}

/** Restore and recheck the original messages and archives in a joint provider checkpoint. */
export async function restoreGenerationProviderCheckpoint(
  serviceNamespace: string, source: Uint8Array, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits,
) {
  const root = object(parseJson(ByteSequence.capture(source, maxBytes).copyBytes(), "round-trip"));
  if (root.version !== 1 || !Array.isArray(root.jobs)) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Generation provider checkpoint.");
  }
  const ledger = GenerationSubmissionLedger.restore(serviceNamespace, readCheckpointHex(root.ledger), maxBytes);
  const outstanding = new Set(ledger.activeJobIds());
  const jobs = [];
  for (const entry of root.jobs.map(object)) {
    if (typeof entry.requester !== "string" || typeof entry.requestPath !== "string" ||
        !Array.isArray(entry.snapshots) || !entry.snapshots.length || !Array.isArray(entry.publications)) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid retained Generation provider job.");
    }
    const submit = await inspectGenerationSubmitBinding(
      readCheckpointHex(entry.submit), maxMessageBytes, maxMessageBytes, readCheckpointHex(entry.project), limits, entry.requestPath,
    );
    const snapshots = entry.snapshots.map(value => {
      const original = ByteSequence.capture(readCheckpointHex(value), maxMessageBytes);
      return jobSnapshot(retainedJobValue(original), submit, original);
    });
    const current = inspectGenerationJobHistory(submit, snapshots).current;
    if (!outstanding.delete(current.jobId)) throw new SdkError("SDK.STALE_ARTIFACT", "Unexpected or duplicate retained job.");
    ledger.verifyRetainedJob(entry.requester, submit, current.jobId);
    const publications = [];
    for (const item of entry.publications.map(object)) {
      publications.push(await inspectGenerationCandidateBinding(
        readCheckpointHex(item.message), maxMessageBytes, submit, current.jobId, readCheckpointHex(item.project), limits,
      ));
    }
    const history = inspectGenerationJobHistory(submit, snapshots, publications);
    if (history.missingPublicationIds.length || history.candidates.some(candidate => candidate.status !== "listed")) {
      throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Retained job and candidate publications must form one complete checkpoint.");
    }
    jobs.push(Object.freeze({ requester: entry.requester, requestPath: entry.requestPath, submit, history }));
  }
  if (outstanding.size) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Active ledger jobs are missing from the provider checkpoint.");
  return Object.freeze({ ledger, jobs: Object.freeze(jobs) });
}

/** Validate and atomically publish one complete provider checkpoint through revisioned storage. */
export async function saveGenerationProviderCheckpoint(
  storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string | undefined,
  ledger: GenerationSubmissionLedger, jobs: readonly GenerationProviderJob[],
  maxBytes: number, maxMessageBytes: number, limits: OstfpLimits,
) {
  let encodedBytes = 0;
  const encode = (bytes: ByteSequence) => {
    encodedBytes += bytes.byteLength * 2;
    if (encodedBytes > maxBytes) throw new SdkError("SDK.RESOURCE_LIMIT", "Provider checkpoint exceeds the byte limit.");
    return checkpointHex(bytes);
  };
  const data = ByteSequence.capture(new TextEncoder().encode(JSON.stringify({
    version: 1, ledger: encode(ledger.checkpoint(maxBytes)),
    jobs: jobs.map(job => ({
      requester: job.requester, requestPath: job.requestPath,
      submit: encode(job.submit.original), project: encode(job.submit.project.project.original),
      snapshots: job.history.snapshots.map(snapshot => encode(snapshot.original)),
      publications: job.history.candidates.map(({ candidate }) => ({
        message: encode(candidate.original), project: encode(candidate.artifact.project.original),
      })),
    })),
  })), maxBytes);
  const next = await restoreGenerationProviderCheckpoint(ledger.serviceNamespace, data.copyBytes(), maxBytes, maxMessageBytes, limits);
  if (expectedRevision !== undefined) {
    const stored = await storage.read(storageKey);
    if (stored?.revision !== expectedRevision) return Object.freeze({ state: "conflict" as const });
    const previous = await restoreGenerationProviderCheckpoint(
      ledger.serviceNamespace, stored.bytes.copyBytes(), maxBytes, maxMessageBytes, limits,
    );
    next.ledger.verifyAdvancesFrom(previous.ledger);
    const nextJobs = new Map(next.jobs.map(job => [job.history.current.jobId, job]));
    for (const job of previous.jobs) {
      const later = nextJobs.get(job.history.current.jobId);
      if (!later) {
        if (!terminalJobStates.has(job.history.current.state)) {
          throw new SdkError("SDK.STALE_ARTIFACT", "Cannot expire a retained nonterminal job.");
        }
        continue;
      }
      const sequences = new Set(later.history.snapshots.map(snapshot => snapshot.sequence));
      if (job.history.snapshots.some(snapshot => !sequences.has(snapshot.sequence))) {
        throw new SdkError("SDK.STALE_ARTIFACT", "Provider checkpoint would discard a retained Job Snapshot.");
      }
      inspectGenerationJobHistory(later.submit, [...job.history.snapshots, ...later.history.snapshots],
        [...job.history.candidates, ...later.history.candidates].map(item => item.candidate));
    }
  }
  return saveEfficientCheckpoint(storage, storageKey, expectedRevision, data, maxBytes);
}

/** Commit an approved Submit before exposing its acceptance or replay response. */
export async function commitGenerationProviderSubmit(
  storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string | undefined,
  serviceNamespace: string, requester: string, submit: InspectedSubmit, requestPath: string,
  proposedJobId: string, responseMessageId: string, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits,
) {
  const saved = await storage.read(storageKey);
  if (saved?.revision !== expectedRevision) return Object.freeze({ state: "conflict" as const });
  const restored = saved ? await restoreGenerationProviderCheckpoint(
    serviceNamespace, saved.bytes.copyBytes(), maxBytes, maxMessageBytes, limits,
  ) : { ledger: new GenerationSubmissionLedger(serviceNamespace), jobs: [] };
  const { ledger } = restored;
  const jobs = [...restored.jobs];
  const requestEnvelope = jobEnvelope(submit.original, "submit");
  const request = object(parseJson(submit.requestBytes.copyBytes(), "round-trip"));
  if (typeof requestEnvelope.messageId !== "string" || !requestEnvelope.messageId ||
      typeof responseMessageId !== "string" || !responseMessageId) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected Submit and response message IDs.");
  }
  const decision = ledger.register(requester, submit, proposedJobId);
  let payload: Record<string, unknown>;
  if (decision.disposition === "rejected") {
    payload = { disposition: "rejected", requestId: request.id, requestSha256: submit.requestIdentity.sha256,
      diagnostics: [{ code: decision.code, severity: "error" }] };
  } else {
    const { document } = generationCompanion(submit.project.project);
    const engineCapability = uniqueRecord(document.engines, "id", request.engineCapabilityId);
    const prior = jobs.find(entry => entry.history.current.jobId === decision.jobId);
    if (decision.disposition === "replayed" && prior === undefined) {
      throw new SdkError("SDK.STALE_ARTIFACT", "Retained replay job has no durable snapshot.");
    }
    const job = prior === undefined ? {
      jobId: decision.jobId, requestId: request.id, requestSha256: submit.requestIdentity.sha256,
      sequence: 0, state: "queued", cancellationRequested: false, candidateIds: [],
    } : retainedJobValue(prior.history.current.original);
    payload = { disposition: decision.disposition, job, engineCapability, offerId: request.offerId };
  }
  const response = ByteSequence.capture(new TextEncoder().encode(JSON.stringify({
    protocol: "OSTF-Generation-Exchange", protocolVersion: "1.1.0", operation: "submission",
    messageId: responseMessageId, inReplyTo: requestEnvelope.messageId, payload,
  })), maxMessageBytes);
  const reply = inspectGenerationSubmission(response.copyBytes(), maxMessageBytes, submit);
  if (reply.job === null) return Object.freeze({ state: "rejected" as const, response });
  if (reply.disposition === "accepted") {
    jobs.push(Object.freeze({ requester, requestPath, submit, history: inspectGenerationJobHistory(submit, [reply.job]) }));
  }
  const write = await saveGenerationProviderCheckpoint(
    storage, storageKey, expectedRevision, ledger, jobs, maxBytes, maxMessageBytes, limits,
  );
  return write.state === "saved" ? Object.freeze({ ...write, response }) : write;
}

/** Commit a verified candidate and its next running Job State as one revision. */
export async function commitGenerationProviderCandidate(
  storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string,
  serviceNamespace: string, requester: string, jobId: string, publication: Uint8Array,
  resultProject: Uint8Array, stateMessageId: string, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits,
) {
  const stored = await storage.read(storageKey);
  if (!stored || stored.revision !== expectedRevision) return Object.freeze({ state: "conflict" as const });
  const { ledger, jobs } = await restoreGenerationProviderCheckpoint(
    serviceNamespace, stored.bytes.copyBytes(), maxBytes, maxMessageBytes, limits,
  );
  const retained = jobs.find(job => job.requester === requester && job.history.current.jobId === jobId);
  if (!retained) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "No retained job for this requester.");
  if (typeof stateMessageId !== "string" || !stateMessageId) throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a Job State message ID.");
  const { submit, history } = retained;
  const current = history.current;
  const candidate = await inspectGenerationCandidateBinding(publication, maxMessageBytes, submit, jobId, resultProject, limits);
  const prior = history.candidates.find(item => item.candidate.candidateId === candidate.candidateId)?.candidate;
  const encodeState = (payload: unknown) => ByteSequence.capture(new TextEncoder().encode(JSON.stringify({
    protocol: "OSTF-Generation-Exchange", protocolVersion: "1.1.0", operation: "jobState",
    messageId: stateMessageId, payload,
  })), maxMessageBytes);
  if (prior) {
    correlateGenerationCandidate(candidate, current, prior);
    return Object.freeze({ state: "replayed" as const, revision: stored.revision,
      publication: candidate.original, jobState: encodeState(retainedJobValue(current.original)) });
  }
  if (current.state !== "running" || candidate.publishedAtSequence !== current.sequence + 1) {
    throw new SdkError("SDK.STALE_ARTIFACT", "New publication must advance a running job by one sequence.");
  }
  if (candidate.activeContextStatus !== "match" || candidate.baseContextStatus !== "match" ||
      candidate.resourceBindings.some(resource => resource.status !== "bound")) {
    throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Publication context or explicit resource closure is unconfirmed.");
  }
  const state = encodeState({ ...object(retainedJobValue(current.original)), sequence: candidate.publishedAtSequence,
    candidateIds: [...current.candidateIds, candidate.candidateId] });
  const next = inspectGenerationJobState(state.copyBytes(), maxMessageBytes, submit, current).current;
  const updated = inspectGenerationJobHistory(submit, [...history.snapshots, next],
    [...history.candidates.map(item => item.candidate), candidate]);
  const write = await saveGenerationProviderCheckpoint(
    storage, storageKey, expectedRevision, ledger,
    jobs.map(job => job === retained ? { ...job, history: updated } : job), maxBytes, maxMessageBytes, limits,
  );
  return write.state === "saved" ? Object.freeze({ ...write, publication: candidate.original, jobState: state }) : write;
}

/** Reply to a job control request using the authenticated host's requester scope. */
export async function respondGenerationProviderJob(
  storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string,
  serviceNamespace: string, requester: string, message: Uint8Array, responseMessageId: string, allowCancel: boolean,
  maxBytes: number, maxMessageBytes: number, limits: OstfpLimits,
) {
  const requestBytes = ByteSequence.capture(message, maxMessageBytes);
  const view = object(parseJson(requestBytes.copyBytes(), "round-trip"));
  if ((view.operation !== "statusRequest" && view.operation !== "cancel") ||
      typeof requester !== "string" || !requester || typeof responseMessageId !== "string" || !responseMessageId) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a job control operation and host identities.");
  }
  const request = jobEnvelope(requestBytes, view.operation);
  const payload = object(request.payload);
  const { jobId, requestSha256, afterSequence, reason } = payload;
  if (typeof request.messageId !== "string" || !request.messageId || typeof jobId !== "string" || !jobId ||
      typeof requestSha256 !== "string" || requestSha256.length !== 64 || /[^0-9a-f]/.test(requestSha256) ||
      (afterSequence !== undefined && !count(afterSequence)) ||
      (reason !== undefined && (typeof reason !== "string" || !reason))) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Generation Exchange job control request.");
  }
  const encode = (operation: string, body: unknown) => ByteSequence.capture(new TextEncoder().encode(JSON.stringify({
    protocol: "OSTF-Generation-Exchange", protocolVersion: "1.1.0", messageId: responseMessageId,
    inReplyTo: request.messageId, operation, payload: body,
  })), maxMessageBytes);
  const stored = await storage.read(storageKey);
  if (!stored || stored.revision !== expectedRevision) return Object.freeze({ state: "conflict" as const });
  const { ledger, jobs } = await restoreGenerationProviderCheckpoint(
    serviceNamespace, stored.bytes.copyBytes(), maxBytes, maxMessageBytes, limits,
  );
  const retained = jobs.find(job => job.requester === requester && job.history.current.jobId === jobId &&
    job.history.current.requestSha256 === requestSha256);
  if (!retained) return Object.freeze({ state: "replied" as const, revision: stored.revision,
    response: encode("diagnostic", { diagnostics: [{ code: "JOB_UNKNOWN", severity: "error" }] }) });
  const { history, submit } = retained;
  const current = history.current;
  const snapshot = retainedJobValue(current.original);
  const reply = (operation: string, body: unknown) => Object.freeze({
    state: "replied" as const, revision: stored.revision, response: encode(operation, body),
  });
  if (view.operation === "statusRequest") {
    if (typeof afterSequence === "number" && afterSequence > current.sequence) {
      return reply("diagnostic", { jobId, requestSha256, diagnostics: [{ code: "SEQUENCE_CONFLICT", severity: "error" }] });
    }
    return reply("jobState", snapshot);
  }
  if (terminalJobStates.has(current.state)) return reply("cancellation", { disposition: "already-terminal", job: snapshot });
  if (allowCancel !== true) return reply("cancellation", { disposition: "denied", job: snapshot,
    diagnostics: [{ code: "CANCEL_DENIED", severity: "error" }] });
  if (current.cancellationRequested) return reply("cancellation", { disposition: "requested", job: snapshot });
  const response = encode("cancellation", { disposition: "requested",
    job: { ...object(snapshot), sequence: current.sequence + 1, cancellationRequested: true } });
  const update = inspectGenerationCancellationReply(requestBytes.copyBytes(), response.copyBytes(), maxMessageBytes, submit, current);
  const next = inspectGenerationJobHistory(submit, [...history.snapshots, update.current], history.candidates.map(item => item.candidate));
  const write = await saveGenerationProviderCheckpoint(
    storage, storageKey, expectedRevision, ledger,
    jobs.map(job => job === retained ? { ...job, history: next } : job), maxBytes, maxMessageBytes, limits,
  );
  return write.state === "saved" ? Object.freeze({ ...write, response }) : write;
}

/** Commit a trusted worker update. Publication and cancellation flags use their dedicated operations. */
export async function commitGenerationProviderJobState(
  storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string,
  serviceNamespace: string, requester: string, jobId: string, message: Uint8Array,
  maxBytes: number, maxMessageBytes: number, limits: OstfpLimits,
) {
  const stored = await storage.read(storageKey);
  if (!stored || stored.revision !== expectedRevision) return Object.freeze({ state: "conflict" as const });
  const { ledger, jobs } = await restoreGenerationProviderCheckpoint(
    serviceNamespace, stored.bytes.copyBytes(), maxBytes, maxMessageBytes, limits,
  );
  const retained = jobs.find(job => job.requester === requester && job.history.current.jobId === jobId);
  if (!retained) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "No retained job for this requester.");
  const { submit, history } = retained;
  const current = history.current;
  const update = inspectGenerationJobState(message, maxMessageBytes, submit, current);
  if (update.status === "replayed") {
    return Object.freeze({ state: "replayed" as const, revision: stored.revision, jobState: update.received.original });
  }
  const next = update.current;
  if (update.status !== "advanced" || next.sequence !== current.sequence + 1 ||
      next.cancellationRequested !== current.cancellationRequested || !equalJson(next.candidateIds, current.candidateIds)) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Worker update must advance one sequence and retain cancellation and publication state.");
  }
  const previousValue = object(retainedJobValue(current.original));
  const nextValue = object(retainedJobValue(next.original));
  if (equalJson(previousValue, { ...nextValue, sequence: current.sequence })) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "A new sequence requires a changed job snapshot.");
  }
  const updated = inspectGenerationJobHistory(submit, [...history.snapshots, next], history.candidates.map(item => item.candidate));
  const write = await saveGenerationProviderCheckpoint(
    storage, storageKey, expectedRevision, ledger,
    jobs.map(job => job === retained ? { ...job, history: updated } : job), maxBytes, maxMessageBytes, limits,
  );
  return write.state === "saved" ? Object.freeze({ ...write, jobState: next.original }) : write;
}

/** Recover a retained Submission for the authenticated requester without writing or creating work. */
export async function readGenerationProviderSubmission(
  storage: EfficientCheckpointStorage, storageKey: string, serviceNamespace: string,
  requester: string, originalSubmit: Uint8Array, responseMessageId: string,
  maxBytes: number, maxMessageBytes: number, limits: OstfpLimits,
  authorize?: () => boolean | Promise<boolean>,
): Promise<ByteSequence | undefined> {
  // The transport supplies a live check bound to its authenticated route.
  const checkAuthorization = async () => {
    if (authorize !== undefined && await authorize() !== true) {
      throw new SdkError("SDK.STALE_ARTIFACT", "Submission recovery authorization expired or was revoked.");
    }
  };
  const original = ByteSequence.capture(originalSubmit, maxMessageBytes);
  if (authorize !== undefined) await checkAuthorization();
  const envelope = jobEnvelope(original, "submit");
  if (typeof requester !== "string" || !requester || typeof envelope.messageId !== "string" ||
      !envelope.messageId || typeof responseMessageId !== "string" || !responseMessageId) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected an authenticated requester and message IDs.");
  }
  const stored = await storage.read(storageKey);
  if (!stored) {
    await checkAuthorization();
    return undefined;
  }
  const { jobs } = await restoreGenerationProviderCheckpoint(
    serviceNamespace, stored.bytes.copyBytes(), maxBytes, maxMessageBytes, limits,
  );
  const expected = original.copyBytes();
  const retained = jobs.find(({ requester: owner, submit }) =>
    owner === requester && submit.original.byteLength === expected.length &&
    submit.original.copyBytes().every((value, index) => value === expected[index]));
  if (!retained) {
    await checkAuthorization();
    return undefined;
  }
  const request = object(parseJson(retained.submit.requestBytes.copyBytes(), "round-trip"));
  const { document } = generationCompanion(retained.submit.project.project);
  const engineCapability = uniqueRecord(document.engines, "id", request.engineCapabilityId);
  const response = ByteSequence.capture(new TextEncoder().encode(JSON.stringify({
    protocol: "OSTF-Generation-Exchange", protocolVersion: "1.1.0", operation: "submission",
    messageId: responseMessageId, inReplyTo: envelope.messageId,
    payload: { disposition: "replayed", job: retainedJobValue(retained.history.current.original),
      engineCapability, offerId: request.offerId },
  })), maxMessageBytes);
  inspectGenerationSubmission(response.copyBytes(), maxMessageBytes, retained.submit);
  await checkAuthorization();
  return response;
}
