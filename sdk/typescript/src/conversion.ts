import { ByteSequence, type ArtifactIdentity } from "./index.js";
import { inspectCore, inspectCoreValue } from "./core.js";
import { SdkError } from "./errors.js";
import type { Diagnostic, DiagnosticCode } from "./errors.js";
import type { OstfpInspection } from "./package.js";
import { companionNeedsDraftMigrationReview, draftAuthoredDspExample, draftCompanionVersions, inspectDeclaredResourceRegistry, inspectNativeOstfpDraft, inspectOstfp, inspectOstfpMigrationSource, isDraftAuthoredDspExample } from "./package.js";
import { renderScoreEditNamespace, rewriteDraftScoreEditProduction, rewriteDraftScoreMetadata } from "./package.js";
import { appendValidatedRootArrayMember, insertValidatedNestedString, omitValidatedRootArrayItems, parseJson, removeValidatedObjectField, replaceValidatedNestedString, rewriteValidatedObjectArray } from "./json.js";
import { coreResourceDeclarations, inspectCoreMigrationSource, inspectNativeCoreCandidate, inspectNativeCoreDraft, validateCoreSongReferences, validateCoreSpecialTrackReferences } from "./validation.js";
import { inspectNativeOstfpCandidate } from "./package.js";
import { writeStoredOstfp, type OstfpLimits } from "./zip.js";
import { authorBoundBaselinePreparedSession, migratePreparedSessionSnapshot, preparedSessionCandidateFamily,
  preparedSessionCandidateVersion, type BaselineSessionParticipant } from "./native-session.js";
import { zipPathKey } from "./zip-path.js";
import { inspectContext } from "./generation_exchange.js";
import { authorDraftEvidence, verifyDraftEvidence } from "./native-evidence.js";
import { buildPackageEvidence, candidatePackageEvidenceFamily, candidatePackageEvidenceVersion, type PackageEvidenceRole } from "./package-evidence.js";
import { authorDraftGenerationRequest, type DraftGenerationInput } from "./native-generation.js";

/** Determine eligibility for the package prototype without writing or rebinding it. */
interface OstfpMigrationOptions {
  readonly reissueAudioRenders?: boolean;
  readonly archiveReproducibilityPath?: string;
  readonly archiveGenerationPath?: string;
  readonly archiveOptionalSupplementPath?: string;
}

export function planNativeOstfpMigration(source: Awaited<ReturnType<typeof inspectOstfpMigrationSource>>, options: OstfpMigrationOptions = {}) {
  const path = options.archiveReproducibilityPath;
  if (path !== undefined && !source.profiles.some(row => row.role === "reproducibility" && row.path === path)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected an explicitly selected Reproducibility member.");
  }
  const generationPath = options.archiveGenerationPath;
  if (generationPath !== undefined && !source.profiles.some(row => row.role === "generation" && row.path === generationPath)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected an explicitly selected Generation member.");
  }
  const supplementPath = options.archiveOptionalSupplementPath;
  if (supplementPath !== undefined && !(source.inspection?.opaqueDocumentPaths.includes(supplementPath) &&
      !source.inspection.requiredOpaqueDocumentPaths.includes(supplementPath) &&
      source.profiles.some(row => row.role === "supplement" && row.path === supplementPath))) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected an explicitly selected optional supplement member.");
  }
  return planPackageMigration(source, options.reissueAudioRenders === true, undefined, undefined, path, generationPath, supplementPath);
}

/** Read exact baseline evidence members requiring explicit reissue for draft migration. */
export async function extractOstfpMigrationEvidence(source: Uint8Array, limits: OstfpLimits) {
  const preflight = await inspectOstfpMigrationSource(source, limits);
  const plan = planNativeOstfpMigration(preflight);
  const project = preflight.inspection;
  if (project === null) throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected an inspectable baseline OSTFP.");
  const manifest = parseJson(project.readMember("manifest.json").copyBytes()) as {
    documents: (Record<string, unknown> & { path: string })[];
    bindings: { documentPath: string; resourceKind: string; resourceId: string; assetId: string }[];
  };
  const descriptors = new Map(manifest.documents.map(row => [row.path, row]));
  const assets = new Map(preflight.assets.map(asset => [asset.id, asset]));
  const bindings = new Map(manifest.bindings.map(row =>
    [JSON.stringify([row.documentPath, row.resourceKind, row.resourceId]), row.assetId]));
  const evidence = [];
  for (const blocker of plan.blockers) {
    if (blocker.code !== "draft-evidence-reissue-required" || !("path" in blocker) || blocker.path === undefined) continue;
    const original = project.readMember(blocker.path);
    const descriptor = descriptors.get(blocker.path)!;
    const registry = inspectDeclaredResourceRegistry(original, descriptor, false);
    const resources = [];
    for (const [resourceId, resource] of registry.resources) {
      const assetId = bindings.get(JSON.stringify([blocker.path, registry.kind, resourceId]));
      const binding = assetId === undefined ? null : Object.freeze({
        assetId, assetPath: assets.get(assetId)!.path,
        original: project.resolveResource(blocker.path, registry.kind, resourceId),
      });
      resources.push(Object.freeze({ resourceId, resourceKind: registry.kind, kind: resource.kind as string, uri: resource.uri as string,
        identity: Object.freeze({ sha256: resource.sha256 as string, byteLength: resource.byteLength as number }),
        mediaType: resource.mediaType as string, dependencies: Object.freeze(registry.kind === "reproducibilityResource"
          ? [...(resource.dependencies as string[] | undefined ?? [])] : []),
        binding }));
    }
    evidence.push(Object.freeze({ path: blocker.path, original, identity: await original.identify(),
      resources: Object.freeze(resources) }));
  }
  return Object.freeze({ plan, evidence: Object.freeze(evidence) });
}

/** Inspect historical Generation contexts before any draft evidence is reissued. */
export async function planOstfpGenerationReissue(source: Uint8Array, limits: OstfpLimits, snapshotLimits: OstfpLimits) {
  return inspectHistoricalGeneration(await extractOstfpMigrationEvidence(source, limits), snapshotLimits);
}

async function inspectHistoricalGeneration(
  { plan, evidence }: Awaited<ReturnType<typeof extractOstfpMigrationEvidence>>, snapshotLimits: OstfpLimits,
) {
  const contexts: HistoricalGenerationContext[] = [];
  const requests = [];
  const candidates = [];
  for (const member of evidence) {
    const document = parseJson(member.original.copyBytes()) as Record<string, unknown>;
    if (document.profile !== "OSTF-Generative-Music") continue;
    if (!Array.isArray(document.contexts)) throw new SdkError("SDK.INVALID_STRUCTURE", "Expected Generation contexts array.");
    const resources = new Map(member.resources.map(resource => [resource.resourceId, resource]));
    const byContext = new Map<string, HistoricalGenerationContext>();
    for (const value of document.contexts) {
      const context = value as Record<string, unknown> | null;
      if (context === null || typeof context !== "object" || typeof context.id !== "string" ||
          !context.id || byContext.has(context.id) || typeof context.projectResourceId !== "string") {
        throw new SdkError("SDK.INVALID_STRUCTURE", "Missing or ambiguous Generation context identity.");
      }
      const resource = resources.get(context.projectResourceId);
      let diagnostic: Readonly<Diagnostic> | null = null;
      try {
        if (!resource?.binding) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Historical snapshot resource is not bound.");
        if (resource.kind !== "snapshot-project" || resource.mediaType !== "application/vnd.ostf-project+zip") {
          throw new SdkError("SDK.INVALID_STRUCTURE", "Historical context resource is not declared as an OSTFP.");
        }
        await inspectContext(resource.binding.original, context, snapshotLimits);
      } catch (error) {
        if (!(error instanceof SdkError) || error.diagnostic.code === "SDK.INVALID_ARGUMENT") throw error;
        diagnostic = error.diagnostic;
      }
      const inspected = Object.freeze({ documentPath: member.path, contextId: context.id,
        wasActive: context.id === document.activeContextId, projectResourceId: context.projectResourceId,
        snapshotIdentity: resource?.binding ? resource.identity : null, diagnostic });
      contexts.push(inspected);
      byContext.set(context.id, inspected);
    }
    const requestRows = historicalGenerationRows(document.requests, "request");
    const candidateRows = historicalGenerationRows(document.candidates, "candidate");
    const getContext = (id: unknown) => typeof id === "string" ? byContext.get(id) ?? null : null;
    for (const [requestId, row] of requestRows) {
      const base = getContext(row.baseContextId);
      requests.push(Object.freeze({ documentPath: member.path, requestId, base,
        diagnostic: base === null ? missingHistoricalReference("request base context") : base.diagnostic }));
    }
    for (const [candidateId, row] of candidateRows) {
      const base = getContext(row.baseContextId), output = getContext(row.outputContextId);
      const requestId = typeof row.requestId === "string" ? row.requestId : null;
      const request = requestId === null ? undefined : requestRows.get(requestId);
      const diagnostic = request === undefined ? missingHistoricalReference("candidate request")
        : base === null || output === null ? missingHistoricalReference("candidate base or output context")
        : request.baseContextId !== row.baseContextId
          ? Object.freeze({ code: "SDK.STALE_ARTIFACT" as const, message: "Historical candidate base differs from its request base." })
          : base.diagnostic ?? output.diagnostic;
      candidates.push(Object.freeze({ documentPath: member.path, candidateId, requestId, base, output, diagnostic }));
    }
  }
  return Object.freeze({ plan, contexts: Object.freeze(contexts),
    requests: Object.freeze(requests), candidates: Object.freeze(candidates) });
}

/** Migrate a verified historical musical snapshot and author a new external draft Context. */
export async function authorMigratedGenerationContext(
  source: Uint8Array, limits: OstfpLimits, snapshotLimits: OstfpLimits,
  input: { sourceContextId: string; contextId: string; maxDocumentBytes: number },
) {
  const extraction = await extractOstfpMigrationEvidence(source, limits);
  const historical = await inspectHistoricalGeneration(extraction, snapshotLimits);
  const selected = historical.contexts.find(row => row.contextId === input.sourceContextId);
  if (selected === undefined) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Historical Generation context was not found.");
  if (selected.diagnostic !== null) throw new SdkError(selected.diagnostic.code, selected.diagnostic.message);
  if (historical.contexts.some(row => row.contextId === input.contextId)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a new Generation context ID.");
  }
  const resource = extraction.evidence.find(row => row.path === selected.documentPath)?.resources
    .find(row => row.resourceId === selected.projectResourceId);
  if (!resource?.binding) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Historical snapshot resource is not bound.");
  const migration = await migrateOstfpToNativeDraft(resource.binding.original.copyBytes(), snapshotLimits);
  const binding = await authorDraftEvidence(migration.output.copyBytes(), snapshotLimits,
    { kind: "generation-context", id: input.contextId, historyId: "source" });
  const context = ByteSequence.capture(new TextEncoder().encode(JSON.stringify(binding)), input.maxDocumentBytes);
  return Object.freeze({ historical: selected, migration, context, contextIdentity: await context.identify() });
}

/** Associate fresh draft Context evidence with one explicitly selected historical candidate. */
export async function inspectMigratedGenerationLineage(
  source: Uint8Array, limits: OstfpLimits, draft: Uint8Array, draftLimits: OstfpLimits,
  context: Uint8Array, maxContextBytes: number,
  selection: MigratedGenerationSelection,
) {
  return buildMigratedGenerationLineage(source, limits, draft, draftLimits, context, maxContextBytes, selection);
}

export interface MigratedGenerationSelection {
  readonly candidateId: string;
  readonly contextRole: "base" | "output";
  readonly snapshotLimits: OstfpLimits;
}

async function buildMigratedGenerationLineage(
  source: Uint8Array, limits: OstfpLimits, draft: Uint8Array, draftLimits: OstfpLimits,
  context: Uint8Array, maxContextBytes: number, selection: MigratedGenerationSelection, newRequestId?: string,
) {
  if (selection.contextRole !== "base" && selection.contextRole !== "output") {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a historical candidate base or output Context.");
  }
  const extraction = await extractOstfpMigrationEvidence(source, limits);
  const historical = await inspectHistoricalGeneration(extraction, selection.snapshotLimits);
  if (newRequestId !== undefined && historical.requests.some(row => row.requestId === newRequestId)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a new Generation request ID.");
  }
  const candidate = historical.candidates.find(row => row.candidateId === selection.candidateId);
  if (!candidate) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Historical Generation candidate was not found.");
  if (candidate.diagnostic) throw new SdkError(candidate.diagnostic.code, candidate.diagnostic.message);
  const selected = candidate[selection.contextRole];
  const member = extraction.evidence.find(row => row.path === candidate.documentPath);
  if (!selected?.snapshotIdentity || !member) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Historical Context lineage is incomplete.");
  const verified = await verifyDraftEvidence(draft, draftLimits, context, maxContextBytes);
  if (verified.binding.kind !== "generation-context" ||
      historical.contexts.some(row => row.contextId === verified.binding.id)) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a new draft Generation Context.");
  }
  const history = verified.binding.historicalSource?.artifact;
  // The documented migration records the original snapshot as its migration source.
  const manifest = parseJson(verified.project.readMember("manifest.json").copyBytes()) as {
    migration?: { sourceHistoryId?: string };
  };
  if (history?.sha256 !== selected.snapshotIdentity.sha256 || history.byteLength !== selected.snapshotIdentity.byteLength ||
      manifest.migration?.sourceHistoryId !== verified.binding.historicalSource?.id) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Draft Context does not derive from the selected historical snapshot.");
  }
  const resource = member.resources.find(row => row.resourceId === selected.projectResourceId);
  if (!resource?.binding) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Historical snapshot resource is not bound.");
  const replay = await migrateOstfpToNativeDraft(resource.binding.original.copyBytes(), draftLimits);
  if (!await matchesMigrationHistoryMember(replay.output, verified.binding.subject.artifact)) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Draft Context does not bind the replayed migration output.");
  }
  return Object.freeze({
    historical: Object.freeze({ packageIdentity: extraction.plan.historyIdentity, documentIdentity: member.identity,
      documentPath: member.path, requestId: candidate.requestId, candidateId: candidate.candidateId,
      contextRole: selection.contextRole, contextId: selected.contextId, snapshotIdentity: selected.snapshotIdentity }),
    fresh: Object.freeze({ contextId: verified.binding.id, contextIdentity: await verified.original.identify(),
      packageIdentity: verified.binding.subject.artifact }),
  });
}

/** Author a new request from the verified migrated Context and return lineage separately. */
export async function authorMigratedGenerationRequest(
  source: Uint8Array, limits: OstfpLimits, draft: Uint8Array, draftLimits: OstfpLimits,
  context: Uint8Array, maxDocumentBytes: number,
  selection: MigratedGenerationSelection, input: DraftGenerationInput,
) {
  const draftBytes = ByteSequence.capture(draft, draftLimits.maxArchiveBytes).copyBytes();
  const contextBytes = ByteSequence.capture(context, maxDocumentBytes).copyBytes();
  const requestInput = { ...input };
  const lineage = await buildMigratedGenerationLineage(source, limits, draftBytes, draftLimits, contextBytes,
    maxDocumentBytes, selection, requestInput.id);
  const binding = await authorDraftGenerationRequest(draftBytes, draftLimits, contextBytes, maxDocumentBytes, requestInput);
  const request = ByteSequence.capture(new TextEncoder().encode(JSON.stringify(binding)), maxDocumentBytes);
  return Object.freeze({ lineage, binding, request, requestIdentity: await request.identify() });
}

interface HistoricalGenerationContext {
  readonly documentPath: string;
  readonly contextId: string;
  readonly wasActive: boolean;
  readonly projectResourceId: string;
  readonly snapshotIdentity: ArtifactIdentity | null;
  readonly diagnostic: Readonly<Diagnostic> | null;
}

function historicalGenerationRows(value: unknown, kind: string) {
  const result = new Map<string, Record<string, unknown>>();
  if (value === undefined) return result;
  if (!Array.isArray(value)) throw new SdkError("SDK.INVALID_STRUCTURE", `Expected historical Generation ${kind} array.`);
  for (const row of value) {
    if (row === null || typeof row !== "object" || typeof row.id !== "string" || !row.id || result.has(row.id)) {
      throw new SdkError("SDK.INVALID_STRUCTURE", `Missing or ambiguous historical Generation ${kind} ID.`);
    }
    result.set(row.id, row);
  }
  return result;
}

function missingHistoricalReference(kind: string): Readonly<Diagnostic> {
  return Object.freeze({ code: "SDK.UNRESOLVED_RESOURCE", message: `Missing historical Generation ${kind}.` });
}

function planPackageMigration(source: Awaited<ReturnType<typeof inspectOstfpMigrationSource>>,
  reissueAudioRenders: boolean, allowedRenderExtension?: string, preparedSessionPath?: string, archivedPath?: string, archivedGenerationPath?: string, archivedSupplementPath?: string) {
  const blockers = source.blockers.filter(item => item.code !== "target-format-not-finalized");
  const dsp = source.profiles.find(profile => profile.role === "dsp");
  const dspPinned = dsp !== undefined && source.inspection !== null &&
    Object.hasOwn(parseJson(source.inspection.readMember(dsp.path).copyBytes()) as object, "productionSha256");
  const graphIds = new Set(source.inspection?.dspGraphIds);
  for (const profile of source.profiles.slice(1)) {
    if ((profile.role === "reproducibility" && profile.path === archivedPath) ||
        (profile.role === "generation" && profile.path === archivedGenerationPath)) continue;
    if (profile.role === "supplement" && profile.path === archivedSupplementPath) continue;
    if (profile.role === "distributedSession" && profile.path === preparedSessionPath) continue;
    if (source.inspection && profile.role === "supplement" && profile.family === draftAuthoredDspExample &&
        profile.version === "1.0.0" && isDraftAuthoredDspExample(source.inspection.readMember(profile.path))) continue;
    if (profile.role === "generation" || profile.role === "reproducibility") {
      blockers.push({ code: "draft-evidence-reissue-required", path: profile.path });
      continue;
    }
    if (!draftCompanionVersions.has(profile.role) || source.inspection === null) {
      blockers.push({ code: "draft-companion-unsupported", path: profile.path });
    } else if (companionNeedsDraftMigrationReview(profile.role, profile.path, source.inspection, graphIds, dspPinned, reissueAudioRenders, allowedRenderExtension)) {
      blockers.push({ code: profile.role === "productionSession" ? "draft-production-review-required" : "draft-companion-review-required", path: profile.path });
    }
  }
  return Object.freeze({
    original: source.original,
    historyIdentity: source.archiveIdentity,
    targetScoreVersion: "6.0.0-draft.1" as const,
    targetPackageVersion: "2.0.0-draft.1" as const,
    reissueAudioRenders,
    ...(archivedPath === undefined ? {} : { archiveReproducibilityPath: archivedPath }),
    ...(archivedGenerationPath === undefined ? {} : { archiveGenerationPath: archivedGenerationPath }),
    ...(archivedSupplementPath === undefined ? {} : { archiveOptionalSupplementPath: archivedSupplementPath }),
    eligible: blockers.length === 0,
    blockers: Object.freeze(blockers.map(item => Object.freeze(item))),
  });
}

/** Explicitly open one historical baseline project under independent ZIP limits. */
export async function inspectDraftHistoryProject(
  draft: OstfpInspection<"6.0.0-draft.1">, historyId: string, limits: OstfpLimits,
) {
  return inspectBaselineHistoryProject(draft, historyId, limits);
}

async function inspectBaselineHistoryProject(draft: OstfpInspection<"6.0.0-draft.1" | "6.0.0">, historyId: string, limits: OstfpLimits) {
  const { entry, member } = await readNativeHistoryProject(draft, historyId, limits, "1.4.0");
  const project = await inspectOstfpMigrationSource(member.copyBytes(), limits);
  if (project.packageVersion !== entry.formatVersion) throw new SdkError("SDK.INVALID_MANIFEST", "Historical ZIP version disagrees with the history record.");
  return Object.freeze({ entry, project, evidenceProfiles: Object.freeze(project.profiles.filter(profile =>
    profile.role === "generation" || profile.role === "reproducibility")) });
}

/** Return the exact baseline migration source, independently bounded and re-inspected. */
export async function restoreDraftMigrationSource(source: Uint8Array, limits: OstfpLimits, historyLimits: OstfpLimits) {
  const draft = await inspectNativeOstfpDraft(source, limits);
  return restoreNativeMigrationSource(draft, historyLimits);
}

/** Return the exact baseline migration source from a candidate package. */
export async function restoreCandidateMigrationSource(source: Uint8Array, limits: OstfpLimits, historyLimits: OstfpLimits) {
  return restoreNativeMigrationSource(await inspectNativeOstfpCandidate(source, limits), historyLimits);
}

async function restoreNativeMigrationSource(draft: OstfpInspection<"6.0.0-draft.1" | "6.0.0">, historyLimits: OstfpLimits) {
  const id = draft.history?.sourceHistoryId;
  if (!id) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Package has no declared migration source.");
  const { entry, project } = await inspectBaselineHistoryProject(draft, id, historyLimits);
  if (project.inspection === null || project.scoreVersion !== "5.4.0") {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected an inspectable Core 5.4.0 migration source.");
  }
  return Object.freeze({ original: draft.original, historyId: entry.id, output: project.original,
    outputIdentity: project.archiveIdentity });
}

/** Explicitly open one recorded pre-edit draft project under independent ZIP limits. */
export async function inspectDraftHistorySnapshot(draft: OstfpInspection<"6.0.0-draft.1">, historyId: string, limits: OstfpLimits) {
  const { entry, member } = await readNativeHistoryProject(draft, historyId, limits, "2.0.0-draft.1");
  return Object.freeze({ entry, project: await inspectNativeOstfpDraft(member.copyBytes(), limits) });
}

/** Return a selected draft project history member without replaying or applying it. */
export async function restoreDraftHistorySnapshot(
  source: Uint8Array, limits: OstfpLimits, historyId: string, historyLimits: OstfpLimits,
) {
  const draft = await inspectNativeOstfpDraft(source, limits);
  const { entry, project } = await inspectDraftHistorySnapshot(draft, historyId, historyLimits);
  return Object.freeze({ original: draft.original, historyId: entry.id, output: project.original,
    outputIdentity: Object.freeze({ sha256: entry.sha256, byteLength: entry.byteLength }) });
}

/** Append the input candidate ZIP itself as a named checkpoint. */
export async function appendCandidateHistorySnapshot(
  source: Uint8Array, limits: OstfpLimits, historyId: string, path: string,
) {
  const project = await inspectNativeOstfpCandidate(source, limits);
  const manifestBytes = project.readMember("manifest.json").copyBytes();
  const manifest = parseJson(manifestBytes) as { documents: { family: string }[]; history?: unknown[] };
  if (manifest.documents.some(document => document.family === candidatePackageEvidenceFamily)) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Appending history requires embedded evidence reissue.");
  }
  const entry = { id: historyId, path, kind: "project", formatVersion: "2.0.0", ...await project.original.identify() };
  const updated = manifest.history === undefined
    ? insertValidatedNestedString(manifestBytes, null, "packageVersion", "history", [entry], limits.maxExpandedBytes)
    : appendValidatedRootArrayMember(manifestBytes, "history", entry, limits.maxExpandedBytes);
  const reserved = new Set(["mimetype", "manifest.json", project.scorePath]);
  const trailing = project.memberPaths.filter(name => !reserved.has(name))
    .map(name => [name, project.readMember(name)] as const);
  trailing.push([path, project.original]);
  const output = writeStoredOstfp(project.scorePath, project.readMember("mimetype"), updated,
    project.score.original, trailing, limits);
  const inspection = await inspectNativeOstfpCandidate(output.copyBytes(), limits);
  return Object.freeze({ original: project.original, output: inspection.original, historyId, outputIdentity: await inspection.original.identify() });
}

/** Restore the exact bytes of a selected candidate project history member. */
export async function restoreCandidateHistorySnapshot(
  source: Uint8Array, limits: OstfpLimits, historyId: string, historyLimits: OstfpLimits,
) {
  const candidate = await inspectNativeOstfpCandidate(source, limits);
  const { entry, member } = await readNativeHistoryProject(candidate, historyId, historyLimits, "2.0.0");
  const project = await inspectNativeOstfpCandidate(member.copyBytes(), historyLimits);
  return Object.freeze({ original: candidate.original, historyId: entry.id, output: project.original,
    outputIdentity: Object.freeze({ sha256: entry.sha256, byteLength: entry.byteLength }) });
}

async function readNativeHistoryProject(draft: OstfpInspection<"6.0.0-draft.1" | "6.0.0">, historyId: string,
  limits: OstfpLimits, version: string) {
  const entry = draft.history?.entries.find(item => item.id === historyId);
  if (!entry) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Historical project ID was not declared.");
  if (entry.kind !== "project" || entry.formatVersion !== version) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", `Expected a historical OSTFP ${version} project.`);
  }
  const member = draft.readMember(entry.path);
  if (member.byteLength > limits.maxArchiveBytes) throw new SdkError("SDK.RESOURCE_LIMIT", "Historical ZIP exceeds its archive limit.");
  if (!await matchesMigrationHistoryMember(member, entry)) throw new SdkError("SDK.INVALID_MANIFEST", "Historical ZIP identity mismatch.");
  return { entry, member };
}

/** Compare an already bounded history member to its declared exact identity. */
export async function matchesMigrationHistoryMember(member: ByteSequence, expected: ArtifactIdentity) {
  const actual = await member.identify();
  return actual.byteLength === expected.byteLength && actual.sha256 === expected.sha256;
}

/** Migrate a standalone 5.4 score to 6.0 with the host-selected bytes for every declared resource. */
export async function migrateCoreWithSuppliedResources(
  source: Uint8Array, suppliedResources: ReadonlyMap<string, Uint8Array>,
  maxScoreBytes: number, maxResourceBytes: number, maxTotalResourceBytes: number,
) {
  if ([maxResourceBytes, maxTotalResourceBytes].some(v => !Number.isSafeInteger(v) || v < 0)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected nonnegative resource byte limits.");
  }
  const score = ByteSequence.capture(source, maxScoreBytes);
  const root = parseJson(score.copyBytes());
  inspectCoreValue(score, root);
  const declarations = coreResourceDeclarations((root as { resources: unknown[] }).resources);
  if (!suppliedResources || typeof suppliedResources.keys !== "function" || typeof suppliedResources.get !== "function") {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a resource map keyed by Core ID.");
  }
  for (const id of suppliedResources.keys()) {
    if (!declarations.has(id)) throw new SdkError("SDK.INVALID_ARGUMENT", "Supplied an undeclared Core resource.");
  }
  // Own every input before the first asynchronous digest or conversion.
  const captured = new Map<string, ByteSequence>();
  let remaining = maxTotalResourceBytes;
  for (const id of declarations.keys()) {
    const input = suppliedResources.get(id);
    if (input === undefined) throw new SdkError("SDK.UNRESOLVED_RESOURCE", `Missing Core resource: ${id}.`);
    const bytes = ByteSequence.capture(input, Math.min(remaining, maxResourceBytes));
    remaining -= bytes.byteLength;
    captured.set(id, bytes);
  }
  const byUri = new Map<string, string>();
  const resources = [];
  for (const [id, bytes] of captured) {
    const { uri, sha256 } = declarations.get(id)!;
    const identity = await bytes.identify();
    if (sha256 !== undefined && identity.sha256 !== sha256) {
      throw new SdkError("SDK.STALE_ARTIFACT", `Supplied bytes differ from the declared SHA-256 for ${id}.`);
    }
    if (byUri.has(uri) && byUri.get(uri) !== identity.sha256) {
      throw new SdkError("SDK.STALE_ARTIFACT", "Different supplied bytes for the same saved Core URI.");
    }
    byUri.set(uri, identity.sha256);
    resources.push(Object.freeze({ resourceId: id, uri, declaredSha256: sha256 ?? null, identity, bytes }));
  }
  const resolve = (id: string) => {
    const bytes = captured.get(id);
    if (bytes === undefined) throw new SdkError("SDK.UNRESOLVED_RESOURCE", `Missing Core resource: ${id}.`);
    return bytes;
  };
  // Only the internal draft carries this suffix. Bound its workspace by the actual input size.
  const draftLimit = score.byteLength + "-draft.1".length;
  const draft = await migrateCoreToDraft(score.copyBytes(), draftLimit, resolve);
  const edition = await migrateDraftCoreForCandidate(draft.output.copyBytes(), draftLimit, resolve, maxScoreBytes);
  const migration = Object.freeze({ ...edition, original: draft.original, originalIdentity: draft.originalIdentity });
  return Object.freeze({ migration, resources: Object.freeze(resources) });
}

/** Migrate standalone 5.4 Core and return both exact artifacts. */
export async function migrateCoreToNativeDraft(source: Uint8Array, maxByteLength: number) {
  return migrateCoreToDraft(source, maxByteLength);
}

async function migrateCoreToDraft(source: Uint8Array, maxByteLength: number, resolveResource?: (id: string) => ByteSequence) {
  const preflight = await inspectCoreMigrationSource(source, maxByteLength);
  if (resolveResource) {
    for (const resource of preflight.resources) {
      if (!resource.id) throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a Core resource ID.");
      const identity = await resolveResource(resource.id).identify();
      if (resource.sha256 !== null && identity.sha256 !== resource.sha256) {
        throw new SdkError("SDK.STALE_ARTIFACT", "Bound Core resource SHA-256 differs from the Score.");
      }
    }
  }
  const blockers = preflight.blockers.filter(item => item.code !== "target-format-not-finalized" &&
    !(resolveResource && item.code === "standalone-resource-unverified"));
  if (preflight.specialTrackDiagnostic && blockers.every(item => item.code === "special-track-references-unverified")) {
    throw new SdkError(preflight.specialTrackDiagnostic.code, preflight.specialTrackDiagnostic.message);
  }
  if (blockers.length) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", `Draft Core migration blocked: ${blockers.map(item => `${item.code} at ${item.pointer}`).join(", ")}.`);
  }
  const edited = replaceValidatedNestedString(preflight.original.copyBytes(), null, "version", "6.0.0-draft.1", maxByteLength);
  const inspection = inspectNativeCoreDraft(edited.copyBytes(), maxByteLength);
  return Object.freeze({ original: preflight.original, originalIdentity: preflight.identity, output: inspection.original,
    outputIdentity: await inspection.original.identify(), inspection });
}

/** Convert a standalone draft Core in the verified baseline-compatible subset. */
export async function migrateDraftCoreToCandidate(source: Uint8Array, maxByteLength: number) {
  return migrateDraftCoreForCandidate(source, maxByteLength);
}

async function migrateDraftCoreForCandidate(source: Uint8Array, maxByteLength: number,
  resolveResource?: (id: string) => ByteSequence, maxOutputBytes = maxByteLength) {
  const { original, originalIdentity } = await projectDraftCore(source, maxByteLength, resolveResource);
  const edited = replaceValidatedNestedString(original.copyBytes(), null, "version", "6.0.0", maxOutputBytes);
  const inspection = inspectNativeCoreCandidate(edited.copyBytes(), maxOutputBytes);
  return Object.freeze({ original, originalIdentity, output: inspection.original,
    outputIdentity: await inspection.original.identify(), inspection });
}

/** Project standalone draft Core when the baseline migration reproduces the exact input. */
export async function projectDraftCoreToBaseline(source: Uint8Array, maxByteLength: number) {
  return projectDraftCore(source, maxByteLength);
}

async function projectDraftCore(source: Uint8Array, maxByteLength: number, resolveResource?: (id: string) => ByteSequence) {
  const { original } = inspectNativeCoreDraft(source, maxByteLength);
  const draftBytes = original.copyBytes();
  const candidate = replaceValidatedNestedString(draftBytes, null, "version", "5.4.0", maxByteLength);
  const replay = await migrateCoreToDraft(candidate.copyBytes(), maxByteLength, resolveResource);
  const replayBytes = replay.output.copyBytes();
  if (replayBytes.length !== draftBytes.length || replayBytes.some((byte, index) => byte !== draftBytes[index])) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Baseline projection cannot reproduce the exact draft Score.");
  }
  const inspection = inspectCore(candidate.copyBytes(), maxByteLength);
  return Object.freeze({ original, originalIdentity: replay.outputIdentity, output: inspection.original,
    outputIdentity: replay.originalIdentity, inspection });
}

/** Project a candidate Core to 5.4 when version-only replay reproduces the exact candidate bytes. */
export async function projectCandidateCoreToBaseline(source: Uint8Array, maxByteLength: number) {
  return projectCandidateCore(source, maxByteLength);
}

async function projectCandidateCore(source: Uint8Array, maxByteLength: number, resolveResource?: (id: string) => ByteSequence) {
  const { original } = inspectNativeCoreCandidate(source, maxByteLength);
  const candidateBytes = original.copyBytes();
  const draft = replaceValidatedNestedString(candidateBytes, null, "version", "6.0.0-draft.1", maxByteLength);
  const projection = await projectDraftCore(draft.copyBytes(), maxByteLength, resolveResource);
  const replay = replaceValidatedNestedString(draft.copyBytes(), null, "version", "6.0.0", maxByteLength).copyBytes();
  if (replay.length !== candidateBytes.length || replay.some((byte, index) => byte !== candidateBytes[index])) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Baseline projection cannot reproduce the exact candidate Score.");
  }
  return Object.freeze({ original, originalIdentity: await original.identify(), output: projection.output,
    outputIdentity: projection.outputIdentity, inspection: projection.inspection });
}

/** Write and re-open the draft-1 migration of an eligible baseline package. */
export async function migrateOstfpToNativeDraft(source: Uint8Array, limits: OstfpLimits, options: OstfpMigrationOptions = {}) {
  const migrationOptions = { ...options };
  const preflight = await inspectOstfpMigrationSource(source, limits);
  const plan = planNativeOstfpMigration(preflight, migrationOptions);
  const project = preflight.inspection;
  if (preflight.specialTrackDiagnostic && plan.blockers.every(item => item.code === "special-track-references-unverified")) {
    throw new SdkError(preflight.specialTrackDiagnostic.code, preflight.specialTrackDiagnostic.message);
  }
  if (!plan.eligible || project === null) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", `Draft migration blocked: ${plan.blockers.map(item => item.code).join(", ")}.`);
  }
  const limit = limits.maxExpandedBytes;
  const originalScore = project.score.original.copyBytes();
  validateCoreSongReferences(originalScore, limit);
  const score = replaceValidatedNestedString(originalScore, null, "version", plan.targetScoreVersion, limit);
  const scoreIdentity = await score.identify();
  const occupied = new Set(project.memberPaths.map(zipPathKey));
  let suffix = 0;
  let path = "history/source.ostfp";
  while (occupied.has(zipPathKey(path))) path = `history/source-${++suffix}.ostfp`;
  const id = "source";
  const history = [{ id, path, kind: "project", formatVersion: preflight.packageVersion, ...plan.historyIdentity }];
  const oldManifest = project.readMember("manifest.json").copyBytes();
  let manifest = replaceValidatedNestedString(oldManifest, null, "packageVersion", plan.targetPackageVersion, limit);
  manifest = replaceValidatedNestedString(manifest.copyBytes(), "score", "version", plan.targetScoreVersion, limit);
  manifest = replaceValidatedNestedString(manifest.copyBytes(), "score", "sha256", scoreIdentity.sha256, limit);
  manifest = insertValidatedNestedString(manifest.copyBytes(), null, "packageVersion", "history", history, limit);
  manifest = insertValidatedNestedString(manifest.copyBytes(), null, "packageVersion", "migration", { sourceHistoryId: id }, limit);
  const archivedPaths = new Set([plan.archiveReproducibilityPath, plan.archiveGenerationPath, plan.archiveOptionalSupplementPath].filter(path => path !== undefined));
  const archivedOnlyAssets = new Set<string>();
  if (archivedPaths.size) {
    const { bindings, assets } = parseJson(oldManifest) as {
      bindings: { documentPath: string; assetId: string }[]; assets: { id: string }[];
    };
    const shared = new Set(bindings.filter(row => !archivedPaths.has(row.documentPath)).map(row => row.assetId));
    const omittedBindings = new Set<number>();
    for (const [index, row] of bindings.entries()) {
      if (!archivedPaths.has(row.documentPath)) continue;
      omittedBindings.add(index);
      if (!shared.has(row.assetId)) archivedOnlyAssets.add(row.assetId);
    }
    const omittedAssets = new Set(assets.flatMap((asset, index) => archivedOnlyAssets.has(asset.id) ? [index] : []));
    if (omittedBindings.size) manifest = omitValidatedRootArrayItems(manifest.copyBytes(), "bindings", omittedBindings, limit);
    if (omittedAssets.size) manifest = omitValidatedRootArrayItems(manifest.copyBytes(), "assets", omittedAssets, limit);
  }
  const trailing: [string, ByteSequence][] = preflight.assets.filter(asset => !archivedOnlyAssets.has(asset.id))
    .map(asset => [asset.path, project.readMember(asset.path)]);
  const companions = preflight.profiles.slice(1).map((profile, index) => ({ profile, index }));
  companions.sort((a, b) => Number(b.profile.role === "productionSession") - Number(a.profile.role === "productionSession"));
  let productionDigest: string | undefined;
  for (const { profile, index } of companions) {
    if (archivedPaths.has(profile.path)) continue;
    if (profile.role === "supplement") {
      trailing.push([profile.path, project.readMember(profile.path)]);
      continue;
    }
    const version = draftCompanionVersions.get(profile.role)!;
    const oldDocument = project.readMember(profile.path).copyBytes();
    const document = rewriteMigrationCompanion(oldDocument, version, plan.targetScoreVersion, scoreIdentity.sha256, limit,
      productionDigest, profile.role === "productionSession" && plan.reissueAudioRenders ? { id, path: profile.path } : undefined);
    const identity = await document.identify();
    if (profile.role === "productionSession") productionDigest = identity.sha256;
    manifest = replaceValidatedNestedString(manifest.copyBytes(), "documents", "version", version, limit, index);
    manifest = replaceValidatedNestedString(manifest.copyBytes(), "documents", "sha256", identity.sha256, limit, index);
    trailing.push([profile.path, document]);
  }
  if (archivedPaths.size) {
    const omitted = new Set(companions.filter(row => archivedPaths.has(row.profile.path)).map(row => row.index));
    manifest = omitValidatedRootArrayItems(manifest.copyBytes(), "documents", omitted, limit);
  }
  trailing.push([path, plan.original]);
  const output = writeStoredOstfp(project.scorePath, project.readMember("mimetype"), manifest, score, trailing, limits);
  const inspection = await inspectNativeOstfpDraft(output.copyBytes(), limits);
  return Object.freeze({ plan, output: inspection.original, outputIdentity: await inspection.original.identify(), inspection });
}

/** Convert a scoped draft OSTFP, retaining its original ZIP and unchanged member bytes. */
export async function migrateDraftOstfpToCandidate(source: Uint8Array, limits: OstfpLimits,
  options: { readonly reissueAudioRenders?: boolean } = {}) {
  const project = await inspectNativeOstfpDraft(source, limits);
  const oldManifest = project.readMember("manifest.json").copyBytes();
  const { documents } = parseJson(oldManifest) as { documents: { id: string; role: string; path: string }[] };
  const limit = limits.maxExpandedBytes;
  const { output: score, outputIdentity: scoreIdentity } = await migrateDraftCoreForCandidate(project.score.original.copyBytes(), limit,
    id => project.resolveResource(project.scorePath, "coreResource", id));
  let manifest = replaceValidatedNestedString(oldManifest, null, "packageVersion", "2.0.0", limit);
  manifest = replaceValidatedNestedString(manifest.copyBytes(), "score", "version", "6.0.0", limit);
  manifest = replaceValidatedNestedString(manifest.copyBytes(), "score", "sha256", scoreIdentity.sha256, limit);
  const updated = new Map<string, ByteSequence>();
  const ordered = documents.map((document, index) => ({ ...document, index }))
    .sort((a, b) => Number(b.role === "productionSession") - Number(a.role === "productionSession"));
  let productionDigest: string | undefined;
  let renderSourcePath: string | undefined;
  for (const { role, path, index } of ordered) {
    if (role === "distributedSession") {
      const snapshot = await migratePreparedSessionSnapshot(project.score.original, score, project.readMember(path), limit);
      updated.set(path, snapshot);
      manifest = replaceValidatedNestedString(manifest.copyBytes(), "documents", "family", preparedSessionCandidateFamily, limit, index);
      manifest = replaceValidatedNestedString(manifest.copyBytes(), "documents", "version", preparedSessionCandidateVersion, limit, index);
      manifest = replaceValidatedNestedString(manifest.copyBytes(), "documents", "sha256", (await snapshot.identify()).sha256, limit, index);
      continue;
    }
    const draftVersion = draftCompanionVersions.get(role);
    if (draftVersion === undefined) continue;
    const oldDocument = project.readMember(path).copyBytes();
    const renders = (parseJson(oldDocument) as OriginalCompanion).audioModel?.renders;
    if (renders?.length && !options.reissueAudioRenders) {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Candidate migration of stored Audio Model renders requires separate review.");
    }
    const version = draftVersion.replace(/-draft\.1$/u, "");
    let document = rewriteMigrationCompanion(oldDocument, version, "6.0.0", scoreIdentity.sha256, limit, productionDigest);
    if (renders?.length) {
      const paths = new Set(project.memberPaths.map(zipPathKey));
      const ids = new Set(project.history?.entries.map(row => row.id));
      let suffix = 0;
      let id = "candidate-render-source";
      while (ids.has(id) || paths.has(zipPathKey(`history/${id}.ostfp`))) id = `candidate-render-source-${++suffix}`;
      renderSourcePath = `history/${id}.ostfp`;
      const entry = { id, path: renderSourcePath, kind: "project", formatVersion: "2.0.0-draft.1",
        ...await project.original.identify() };
      manifest = Object.hasOwn(parseJson(oldManifest) as object, "history")
        ? appendValidatedRootArrayMember(manifest.copyBytes(), "history", entry, limit)
        : insertValidatedNestedString(manifest.copyBytes(), null, "packageVersion", "history", [entry], limit);
      const occupied = new Set(renders.map(render => render.id));
      let next = 0;
      document = rewriteValidatedObjectArray(document.copyBytes(), "audioModel", "renders", renders.map(render => {
        if (Object.keys(render.extensions ?? {}).some(key => key !== renderMigrationNamespace && key !== renderScoreEditNamespace)) {
          throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Candidate Render migration cannot rebind unknown Render extensions.");
        }
        let newId: string;
        do newId = `candidate-render-${++next}`; while (occupied.has(newId));
        const extensions = { [renderCandidateMigrationNamespace]: { version: "1.0.0", data: {
          sourceHistoryId: id, productionPath: path, renderId: render.id, scoreSha256: render.scoreSha256,
        } } };
        return { strings: { id: newId, scoreSha256: scoreIdentity.sha256, determinism: "stored-output-only" }, appendAfter: "id",
          added: render.extensions === undefined ? { extensions } : {},
          objects: render.extensions === undefined ? {} : { extensions } };
      }), limit);
    }
    const identity = await document.identify();
    if (role === "productionSession") productionDigest = identity.sha256;
    updated.set(path, document);
    manifest = replaceValidatedNestedString(manifest.copyBytes(), "documents", "version", version, limit, index);
    manifest = replaceValidatedNestedString(manifest.copyBytes(), "documents", "sha256", identity.sha256, limit, index);
  }
  const evidence = ordered.flatMap<{ role: PackageEvidenceRole; id: string; path: string; index: number }>(document => {
    const { role } = document;
    return role === "generation" || role === "reproducibility" ? [{ ...document, role }] : [];
  });
  if (evidence.length) {
    if (!renderSourcePath) {
      const paths = new Set(project.memberPaths.map(zipPathKey));
      const ids = new Set(project.history?.entries.map(row => row.id));
      let suffix = 0;
      let id = "candidate-evidence-source";
      while (ids.has(id) || paths.has(zipPathKey(`history/${id}.ostfp`))) id = `candidate-evidence-source-${++suffix}`;
      renderSourcePath = `history/${id}.ostfp`;
      const entry = { id, path: renderSourcePath, kind: "project", formatVersion: "2.0.0-draft.1",
        ...await project.original.identify() };
      manifest = Object.hasOwn(parseJson(oldManifest) as object, "history")
        ? appendValidatedRootArrayMember(manifest.copyBytes(), "history", entry, limit)
        : insertValidatedNestedString(manifest.copyBytes(), null, "packageVersion", "history", [entry], limit);
    }
    const subject = omitValidatedRootArrayItems(manifest.copyBytes(), "documents", new Set(evidence.map(row => row.index)), limit);
    const subjectText = new TextDecoder().decode(subject.copyBytes());
    const activeManifest = parseJson(subject.copyBytes(), "round-trip") as Record<string, unknown>;
    for (const { role, id, path, index } of evidence) {
      const { subject: _, ...header } = buildPackageEvidence(activeManifest, role, id);
      const document = ByteSequence.capture(new TextEncoder().encode(`${JSON.stringify(header).slice(0, -1)},"subject":${subjectText}}`), limit);
      updated.set(path, document);
      manifest = replaceValidatedNestedString(manifest.copyBytes(), "documents", "family", candidatePackageEvidenceFamily, limit, index);
      manifest = replaceValidatedNestedString(manifest.copyBytes(), "documents", "version", candidatePackageEvidenceVersion, limit, index);
      manifest = replaceValidatedNestedString(manifest.copyBytes(), "documents", "sha256", (await document.identify()).sha256, limit, index);
    }
  }
  const reserved = new Set(["mimetype", "manifest.json", project.scorePath]);
  const trailing = project.memberPaths.filter(path => !reserved.has(path))
    .map((path): [string, ByteSequence] => [path, updated.get(path) ?? project.readMember(path)]);
  if (renderSourcePath) trailing.push([renderSourcePath, project.original]);
  const output = writeStoredOstfp(project.scorePath, project.readMember("mimetype"), manifest, score, trailing, limits);
  const inspection = await inspectNativeOstfpCandidate(output.copyBytes(), limits);
  return Object.freeze({ original: project.original, originalIdentity: await project.original.identify(),
    output: inspection.original, outputIdentity: await inspection.original.identify(), inspection });
}

/** Verify exact candidate ZIP bytes by replaying a selected archived draft Render migration. */
export async function verifyCandidateAudioRenderMigration(source: Uint8Array, limits: OstfpLimits,
  historyId: string, historyLimits: OstfpLimits) {
  const candidate = await inspectNativeOstfpCandidate(source, limits);
  const entry = candidate.history?.entries.find(row => row.id === historyId);
  if (!entry || entry.kind !== "project" || entry.formatVersion !== "2.0.0-draft.1") {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a draft OSTFP Render migration history entry.");
  }
  const archived = candidate.readMember(entry.path);
  const archivedProject = await inspectNativeOstfpDraft(archived.copyBytes(), historyLimits);
  const replay = await migrateDraftOstfpToCandidate(archived.copyBytes(), limits, { reissueAudioRenders: true });
  if (archivedProject.history?.entries.some(row => row.id === historyId) ||
      !replay.inspection.history?.entries.some(row => row.id === historyId && row.path === entry.path)) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "The archived draft project has no stored Render to reissue.");
  }
  if (!await matchesMigrationHistoryMember(candidate.original, replay.outputIdentity)) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Candidate ZIP differs from the archived Render migration replay.");
  }
  return Object.freeze({ sourceHistoryId: historyId, sourceIdentity: replay.originalIdentity,
    outputIdentity: replay.outputIdentity });
}

/** Preserve baseline observations in history and author an unknown assertion for the migrated subject. */
export async function authorMigratedReproducibilitySubject(
  source: Uint8Array, limits: OstfpLimits,
  input: { documentPath: string; claimId: string; maxDocumentBytes: number },
) {
  const migration = await migrateOstfpToNativeDraft(source, limits, { archiveReproducibilityPath: input.documentPath });
  const historical = await inspectDraftHistoryProject(migration.inspection, "source", limits);
  const document = historical.project.inspection!.readMember(input.documentPath);
  const old = parseJson(document.copyBytes()) as { id: unknown; claims?: { id: unknown }[]; observations?: { id: unknown }[] };
  if (input.claimId === old.id || old.claims?.some(row => row.id === input.claimId)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a new Reproducibility claim ID.");
  }
  const binding = await authorDraftEvidence(migration.output.copyBytes(), limits,
    { kind: "reproducibility-claim", id: input.claimId, historyId: "source" });
  const evidence = ByteSequence.capture(new TextEncoder().encode(JSON.stringify(binding)), input.maxDocumentBytes);
  return Object.freeze({ migration, evidence, evidenceIdentity: await evidence.identify(),
    historicalDocumentIdentity: await document.identify() });
}

type BaselineProjectionManifest = {
  documents?: { path: string; role: string; version: string }[];
  history?: { id: string; path: string }[];
  migration?: unknown;
};

const baselineProjectionVersions: ReadonlyMap<string, string> = new Map([
  ["productionSession", "0.7.0"], ["expression", "1.0.0"], ["dsp", "1.0.0"],
]);

function baselineProjectionCompanionBlockers(manifest: BaselineProjectionManifest) {
  return Object.freeze((manifest.documents ?? []).flatMap(({ path, role, version }, index) => {
    if (role === "supplement" || baselineProjectionVersions.has(role)) return [];
    const code = role === "generation" ? "generation-subject-reissue-required"
      : role === "reproducibility" ? "reproducibility-subject-reissue-required"
      : role === "distributedSession" ? "distributed-session-state-projection-required"
      : "unsupported-companion";
    return [Object.freeze({ code, path, role, version, documentPath: "manifest.json", pointer: `/documents/${index}` })];
  }));
}

async function openBaselineCompanionInspection(source: Uint8Array, limits: OstfpLimits) {
  const draft = await inspectNativeOstfpDraft(source, limits);
  const manifest = parseJson(draft.readMember("manifest.json").copyBytes()) as BaselineProjectionManifest;
  const inspection = Object.freeze({ scope: "draft-ostfp-baseline-companions" as const, original: draft.original,
    originalIdentity: await draft.original.identify(), blockers: baselineProjectionCompanionBlockers(manifest) });
  return { draft, inspection };
}

/** Inspect companion compatibility without constructing a baseline package. */
export async function inspectDraftOstfpBaselineCompanions(source: Uint8Array, limits: OstfpLimits) {
  return (await openBaselineCompanionInspection(source, limits)).inspection;
}

/** Preserve blocked companion bytes alongside their exact source ZIP identity. */
export async function extractDraftOstfpBaselineBlockedCompanions(
  source: Uint8Array, limits: OstfpLimits, maxExtractedBytes: number,
) {
  if (!Number.isSafeInteger(maxExtractedBytes) || maxExtractedBytes < 0) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative safe extraction byte limit.");
  }
  const { draft, inspection } = await openBaselineCompanionInspection(source, limits);
  const { entries, extractedBytes } = await extractCompanionMembers(draft, inspection.blockers, maxExtractedBytes);
  return Object.freeze({ scope: "draft-ostfp-baseline-blocked-companion-extraction" as const,
    original: inspection.original, originalIdentity: inspection.originalIdentity, entries, extractedBytes });
}

/** Extract exact baseline members that need review before draft rebinding. */
export async function extractOstfpMigrationReviewCompanions(
  source: Uint8Array, limits: OstfpLimits, maxExtractedBytes: number,
) {
  if (!Number.isSafeInteger(maxExtractedBytes) || maxExtractedBytes < 0) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative safe extraction byte limit.");
  }
  const preflight = await inspectOstfpMigrationSource(source, limits);
  if (preflight.inspection === null) throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected an inspectable baseline OSTFP.");
  const plan = planNativeOstfpMigration(preflight);
  const blockers = plan.blockers.flatMap(blocker =>
    (blocker.code === "draft-production-review-required" || blocker.code === "draft-companion-review-required" ||
      blocker.code === "draft-companion-unsupported" || blocker.code === "required-opaque-document" ||
      blocker.code === "vocal-references-unverified") &&
    "path" in blocker && blocker.path !== undefined ? [{ code: blocker.code, path: blocker.path }] : []);
  const byPath = new Map<string, (typeof blockers)[number]>();
  for (const blocker of blockers) if (!byPath.has(blocker.path)) byPath.set(blocker.path, blocker);
  const { entries, extractedBytes } = await extractCompanionMembers(preflight.inspection, [...byPath.values()], maxExtractedBytes);
  return Object.freeze({ scope: "ostfp-migration-review-companion-extraction" as const,
    original: plan.original, originalIdentity: plan.historyIdentity, entries, extractedBytes });
}

async function extractCompanionMembers<Blocker extends { readonly path: string }>(
  project: Pick<OstfpInspection, "readMember">, blockers: readonly Blocker[], maxExtractedBytes: number,
) {
  let extractedBytes = 0;
  const members = blockers.map(blocker => {
    const bytes = project.readMember(blocker.path);
    if (bytes.byteLength > maxExtractedBytes - extractedBytes) {
      throw new SdkError("SDK.RESOURCE_LIMIT", "Blocked companions exceed the extraction byte limit.");
    }
    extractedBytes += bytes.byteLength;
    return { blocker, bytes };
  });
  const entries = [];
  for (const { blocker, bytes } of members) {
    entries.push(Object.freeze({ blocker, bytes, identity: await bytes.identify() }));
  }
  return Object.freeze({ entries: Object.freeze(entries), extractedBytes });
}

export interface BaselinePreparedSessionProjection {
  readonly participants: readonly BaselineSessionParticipant[];
  readonly maxDocumentBytes: number;
}

export interface DraftOstfpBaselineProjectionOptions {
  readonly preparedSession?: BaselinePreparedSessionProjection;
  readonly maxArchivedEvidenceBytes?: number;
}

/** Project current active draft members into a 5.4 package with newly bound companions. */
export async function projectDraftOstfpToBaseline(source: Uint8Array, limits: OstfpLimits,
  options: DraftOstfpBaselineProjectionOptions = {}) {
  return projectNativeOstfpToBaseline(source, limits, options, false);
}

/** Project a candidate package with supported active companions into fixed 5.4. */
export async function projectCandidateOstfpToBaseline(source: Uint8Array, limits: OstfpLimits,
  options: DraftOstfpBaselineProjectionOptions = {}) {
  return projectNativeOstfpToBaseline(source, limits, options, true);
}

async function projectNativeOstfpToBaseline(source: Uint8Array, limits: OstfpLimits,
  options: DraftOstfpBaselineProjectionOptions, candidate: boolean) {
  const draft = candidate ? await inspectNativeOstfpCandidate(source, limits) : await inspectNativeOstfpDraft(source, limits);
  const originalIdentity = await draft.original.identify();
  const limit = limits.maxExpandedBytes;
  const originalManifest = draft.readMember("manifest.json").copyBytes();
  const declared = parseJson(originalManifest) as BaselineProjectionManifest;
  const companionBlockers = baselineProjectionCompanionBlockers(declared);
  const cap = options.maxArchivedEvidenceBytes;
  if (cap !== undefined && (!Number.isSafeInteger(cap) || cap < 0)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative safe evidence archive byte limit.");
  }
  const evidence = cap === undefined ? [] : companionBlockers.filter(item =>
    item.role === "generation" || item.role === "reproducibility");
  const archivedPaths = new Set(evidence.map(item => item.path));
  const blockers = companionBlockers.filter(item => !archivedPaths.has(item.path) &&
    (item.role !== "distributedSession" || options.preparedSession === undefined));
  if (options.preparedSession !== undefined && !declared.documents?.some(item => item.role === "distributedSession")) {
    throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Draft OSTFP has no prepared session companion.");
  }
  if (blockers.length) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Baseline projection blocked: " +
      blockers.map(item => item.code + " at " + item.path).join(", ") + ".");
  }
  const archivedEvidence = cap === undefined ? undefined : await extractCompanionMembers(draft, evidence, cap);
  const sourceDocuments = (declared.documents ?? []);
  const omitted = new Set(sourceDocuments.flatMap((entry, index) => archivedPaths.has(entry.path) ? [index] : []));
  const documents = sourceDocuments.filter(entry => !archivedPaths.has(entry.path)).map((entry, index) => ({ ...entry, index }));
  const score = candidate
    ? (await projectCandidateCore(draft.score.original.copyBytes(), limit, id => draft.resolveResource(draft.scorePath, "coreResource", id))).output
    : replaceValidatedNestedString(draft.score.original.copyBytes(), null, "version", "5.4.0", limit);
  validateCoreSpecialTrackReferences(score.copyBytes(), limit);
  const scoreIdentity = await score.identify();
  let manifest = replaceValidatedNestedString(originalManifest, null, "packageVersion", "1.4.0", limit);
  manifest = replaceValidatedNestedString(manifest.copyBytes(), "score", "version", "5.4.0", limit);
  manifest = replaceValidatedNestedString(manifest.copyBytes(), "score", "sha256", scoreIdentity.sha256, limit);
  for (const key of ["history", "migration"] as const) {
    if (Object.hasOwn(declared, key)) manifest = removeValidatedObjectField(manifest.copyBytes(), null, key, limit);
  }
  if (omitted.size) manifest = omitValidatedRootArrayItems(manifest.copyBytes(), "documents", omitted, limit);
  const excluded = new Set(["mimetype", "manifest.json", draft.scorePath, ...archivedPaths, ...(declared.history ?? []).map(entry => entry.path)]);
  const rewritten = new Map<string, ByteSequence>();
  let productionDigest: string | undefined;
  let preparedSession: Awaited<ReturnType<typeof authorBoundBaselinePreparedSession>> | undefined;
  let preparedSessionPath: string | undefined;
  documents.sort((a, b) => Number(b.role === "productionSession") - Number(a.role === "productionSession"));
  for (const { path, role, index } of documents) {
    if (role === "supplement") continue;
    if (role === "distributedSession") {
      const { participants, maxDocumentBytes } = options.preparedSession!;
      preparedSession = await authorBoundBaselinePreparedSession(draft, limits, draft.readMember(path).copyBytes(),
        score.copyBytes(), participants, maxDocumentBytes);
      preparedSessionPath = path;
      rewritten.set(path, preparedSession.output);
      manifest = replaceValidatedNestedString(manifest.copyBytes(), "documents", "family", "OSTF-Distributed-Session-0.7", limit, index);
      manifest = replaceValidatedNestedString(manifest.copyBytes(), "documents", "version", "0.7", limit, index);
      manifest = replaceValidatedNestedString(manifest.copyBytes(), "documents", "sha256", preparedSession.outputIdentity.sha256, limit, index);
      continue;
    }
    const version = baselineProjectionVersions.get(role)!;
    const bytes = draft.readMember(path).copyBytes();
    let document = rewriteMigrationCompanion(bytes, version, "5.4.0", scoreIdentity.sha256, limit, productionDigest);
    const parsed = parseJson(bytes) as OriginalCompanion & { hostExtensions?: unknown[] };
    if (role === "productionSession" && parsed.hostExtensions?.length) {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Production host extensions require separate projection review at " + path + ".");
    }
    const renders = parsed.audioModel?.renders;
    if (role === "productionSession" && renders?.length) {
      if (candidate) {
        const historyId = renders[0]?.extensions?.[renderCandidateMigrationNamespace]?.data?.sourceHistoryId;
        if (typeof historyId !== "string" ||
            renders.some(render => render.extensions?.[renderCandidateMigrationNamespace]?.data?.sourceHistoryId !== historyId)) {
          throw new SdkError("SDK.UNSUPPORTED_FORMAT", `Candidate Render projection requires a shared reissue history at ${path}.`);
        }
        await verifyCandidateAudioRenderMigration(draft.original.copyBytes(), limits, historyId, limits);
      }
      document = rewriteValidatedObjectArray(document.copyBytes(), "audioModel", "renders",
        projectionRenderUpdates(renders, path, originalIdentity, scoreIdentity.sha256, candidate), limit);
    }
    const { sha256 } = await document.identify();
    if (role === "productionSession") productionDigest = sha256;
    rewritten.set(path, document);
    manifest = replaceValidatedNestedString(manifest.copyBytes(), "documents", "version", version, limit, index);
    manifest = replaceValidatedNestedString(manifest.copyBytes(), "documents", "sha256", sha256, limit, index);
  }
  const trailing = draft.memberPaths.filter(path => !excluded.has(path))
    .map((path): [string, ByteSequence] => [path, rewritten.get(path) ?? draft.readMember(path)]);
  const output = writeStoredOstfp(draft.scorePath, draft.readMember("mimetype"), manifest, score, trailing, limits);
  const baseline = await inspectOstfpMigrationSource(output.copyBytes(), limits);
  const preflight = planPackageMigration(baseline, true, renderProjectionNamespace, preparedSessionPath);
  // Successful baseline inspection already rejects missing required assets.
  const baselineBlockers = preflight.blockers.filter(item => !candidate || item.code !== "unresolved-external-asset");
  if (baselineBlockers.length || baseline.inspection === null) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", `Baseline projection blocked: ${baselineBlockers.map(item => item.code).join(", ")}.`);
  }
  return Object.freeze({ original: draft.original, originalIdentity,
    output: baseline.inspection.original, outputIdentity: baseline.archiveIdentity, inspection: baseline.inspection,
    ...(preparedSession === undefined ? {} : { preparedSession }),
    ...(archivedEvidence === undefined ? {} : { archivedEvidence }),
    omittedHistoryIds: Object.freeze((declared.history ?? []).map(entry => entry.id)) });
}

const renderMigrationNamespace = "org.ostf.render-migration";
const renderCandidateMigrationNamespace = "org.ostf.render-candidate-migration";
const renderProjectionNamespace = "org.ostf.render-baseline-projection";

function projectionRenderUpdates(renders: readonly ProductionRender[], path: string, original: ArtifactIdentity, scoreSha256: string,
  candidate: boolean) {
  const occupied = new Set(renders.map(render => render.id));
  const migrationNamespace = candidate ? renderCandidateMigrationNamespace : renderMigrationNamespace;
  let next = 0;
  return renders.map<Parameters<typeof rewriteValidatedObjectArray>[3][number]>(render => {
    if (Object.keys(render.extensions ?? {}).some(key => key !== migrationNamespace && key !== renderScoreEditNamespace)) {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Baseline Render projection cannot rebind unknown Render extensions.");
    }
    let id: string;
    do id = `baseline-render-${++next}`; while (occupied.has(id));
    const extensions = { [renderProjectionNamespace]: { version: "1.0.0", data: {
      sourceArchive: original, productionPath: path, renderId: render.id, scoreSha256: render.scoreSha256,
    } } };
    return {
      strings: { id, scoreSha256, determinism: "stored-output-only" },
      appendAfter: "id",
      added: render.extensions === undefined ? { extensions } : {},
      objects: render.extensions === undefined ? {} : { extensions },
    };
  });
}
type RenderMigrationLink = { sourceHistoryId: string; productionPath: string; renderId: string; scoreSha256: string };
type RenderScoreEditLink = RenderMigrationLink & { field: "title" | "subtitle" };
type ProductionRender = { id: string; scoreSha256: string; output: { sourceId: string };
  extensions?: Record<string, { version: string; data: RenderMigrationLink & { field?: unknown } }> };
type OriginalCompanion = { productionSha256?: string;
  audioModel?: { renders?: ProductionRender[]; sources: { id: string; assetId: string }[] } };

function rewriteMigrationCompanion(source: Uint8Array, version: string, scoreVersion: string, scoreSha: string,
  limit: number, productionDigest?: string, history?: { id: string; path: string }): ByteSequence {
  let document = replaceValidatedNestedString(source, null, "profileVersion", version, limit);
  document = replaceValidatedNestedString(document.copyBytes(), "score", "formatVersion", scoreVersion, limit);
  document = replaceValidatedNestedString(document.copyBytes(), "score", "sha256", scoreSha, limit);
  const original = parseJson(source) as OriginalCompanion;
  const renders = original.audioModel?.renders;
  if (history && renders?.length) {
    const occupiedIds = new Set(renders.map(render => render.id));
    let next = 0;
    document = rewriteValidatedObjectArray(document.copyBytes(), "audioModel", "renders", renders.map(render => {
      let newId: string;
      do newId = `migration-render-${++next}`; while (occupiedIds.has(newId));
      return {
        strings: { id: newId, scoreSha256: scoreSha, determinism: "stored-output-only" },
        appendAfter: "id",
        added: { extensions: { [renderMigrationNamespace]: { version: "1.0.0", data: {
          sourceHistoryId: history.id, productionPath: history.path, renderId: render.id, scoreSha256: render.scoreSha256,
        } } } },
      };
    }), limit);
  }
  if (Object.hasOwn(original, "productionSha256")) {
    if (!productionDigest) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Draft companion requires Production.");
    document = replaceValidatedNestedString(document.copyBytes(), null, "productionSha256", productionDigest, limit);
  }
  return document;
}

type BoundManifest = {
  documents?: { role: string; path: string }[];
  assets?: { id: string; sizeBytes: number; sha256: string }[];
  bindings?: { documentPath: string; resourceKind: string; resourceId: string; assetId: string }[];
};

function productionBindingIdentities(manifest: BoundManifest, path: string) {
  const assets = new Map(manifest.assets?.map(asset => [asset.id, asset]));
  const pairs = (manifest.bindings ?? []).filter(binding => binding.documentPath === path && binding.resourceKind === "productionAsset");
  return new Map(pairs.map(binding => {
    const asset = assets.get(binding.assetId)!;
    return [binding.resourceId, { sha256: asset.sha256, byteLength: asset.sizeBytes }] as const;
  }));
}

function activeRenderMigrationDocument(draft: OstfpInspection<"6.0.0-draft.1"> | OstfpInspection) {
  const manifest = parseJson(draft.readMember("manifest.json").copyBytes()) as BoundManifest;
  const path = manifest.documents?.find(document => document.role === "productionSession")?.path;
  if (!path) return null;
  const production = draft.readMember(path);
  const document = parseJson(production.copyBytes()) as OriginalCompanion;
  return { manifest, path, production, document };
}

type ActiveRenderMigrationDocument = NonNullable<ReturnType<typeof activeRenderMigrationDocument>>;
export interface DraftAudioRenderMigrationDiagnostic extends Diagnostic {
  readonly documentPath: string;
  readonly pointer: string;
}

class AudioRenderMigrationError extends SdkError {
  constructor(code: DiagnosticCode, message: string, readonly documentPath: string, readonly pointer: string) {
    super(code, message);
  }
}

export interface BaselineAudioRenderReplayOptions extends DraftOstfpBaselineProjectionOptions {
  readonly candidateSource?: boolean;
}

/** Verify a selected baseline Render and all members reproduced by the projection. */
export async function verifyBaselineAudioRenderProjection(
  baselineSource: Uint8Array, baselineLimits: OstfpLimits, renderId: string,
  draftSource: Uint8Array, draftLimits: OstfpLimits, options: BaselineAudioRenderReplayOptions = {},
) {
  const { verified, errors } = await auditBaselineRenderProjection(baselineSource, baselineLimits, draftSource, draftLimits, options, renderId);
  if (errors.length) throw errors[0];
  return verified[0]!;
}

/** Audit declared baseline Render projections with one replay of the supplied draft. */
export async function validateBaselineAudioRenderProjections(
  baselineSource: Uint8Array, baselineLimits: OstfpLimits, draftSource: Uint8Array, draftLimits: OstfpLimits,
  options: BaselineAudioRenderReplayOptions = {},
) {
  const { verified, errors } = await auditBaselineRenderProjection(baselineSource, baselineLimits, draftSource, draftLimits, options);
  return Object.freeze({ scope: "baseline-audio-render-projections" as const, verified: Object.freeze(verified),
    diagnostics: Object.freeze(errors.map(error => Object.freeze({
      ...error.diagnostic, documentPath: error.documentPath, pointer: error.pointer,
    }))) });
}

async function auditBaselineRenderProjection(
  baselineSource: Uint8Array, baselineLimits: OstfpLimits, draftSource: Uint8Array, draftLimits: OstfpLimits,
  options: BaselineAudioRenderReplayOptions, renderId?: string,
) {
  const baseline = await inspectOstfp(baselineSource, baselineLimits);
  const production = activeRenderMigrationDocument(baseline);
  const renders = production?.document.audioModel?.renders ?? [];
  if (!Array.isArray(renders) || renders.some(render => render === null || typeof render !== "object" || typeof render.id !== "string") ||
      new Set(renders.map(render => render.id)).size !== renders.length) {
    throw new SdkError("SDK.INVALID_MANIFEST", "Invalid baseline Render collection.");
  }
  const selected = renders.map((render, index) => ({ render, index })).filter(({ render }) => renderId === undefined
    ? Object.hasOwn(render.extensions ?? {}, renderProjectionNamespace) : render.id === renderId);
  const errors: AudioRenderMigrationError[] = [];
  if (!production || !selected.length) {
    if (renderId !== undefined) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Baseline Render is missing.");
    return { verified: [], errors };
  }
  const suppliedDraft = ByteSequence.capture(draftSource, draftLimits.maxArchiveBytes);
  const draftIdentity = await suppliedDraft.identify();
  const linked = [];
  for (const { render, index } of selected) {
    const pointer = `/audioModel/renders/${index}/extensions/${renderProjectionNamespace}`;
    const extension = render.extensions?.[renderProjectionNamespace] as
      { version?: unknown; data?: { sourceArchive?: ArtifactIdentity; renderId?: string } } | undefined;
    const expected = extension?.data?.sourceArchive;
    if (extension?.version !== "1.0.0" || !expected || typeof extension.data?.renderId !== "string") {
      errors.push(new AudioRenderMigrationError("SDK.INVALID_MANIFEST", "Missing or invalid Render projection evidence.", production.path, pointer));
    } else if (draftIdentity.sha256 !== expected.sha256 || draftIdentity.byteLength !== expected.byteLength) {
      errors.push(new AudioRenderMigrationError("SDK.STALE_ARTIFACT", "Draft ZIP identity differs from projection evidence.",
        production.path, pointer + "/data/sourceArchive"));
    } else {
      linked.push({ renderId: render.id, sourceRenderId: extension.data.renderId });
    }
  }
  if (!linked.length) return { verified: [], errors };
  const session = production.manifest.documents?.find(document => document.role === "distributedSession");
  const replayOptions = session === undefined || options.preparedSession !== undefined ? options : { ...options, preparedSession: {
    participants: (parseJson(baseline.readMember(session.path).copyBytes()) as { participants: readonly BaselineSessionParticipant[] }).participants,
    maxDocumentBytes: draftLimits.maxExpandedBytes,
  } };
  const replay = await projectNativeOstfpToBaseline(suppliedDraft.copyBytes(), draftLimits, replayOptions,
    options.candidateSource === true);
  try {
    await checkBaselineProjectionMembers(baseline, replay.inspection);
  } catch (error) {
    if (!(error instanceof AudioRenderMigrationError)) throw error;
    errors.push(error);
    return { verified: [], errors };
  }
  const baselineIdentity = await baseline.original.identify();
  return { verified: linked.map(link => Object.freeze({ ...link, draftIdentity, baselineIdentity, productionPath: production.path })), errors };
}

/** Reproduce a baseline prepared session using an independently supplied participant roster. */
export async function verifyBaselinePreparedSessionProjection(
  baselineSource: Uint8Array, baselineLimits: OstfpLimits, draftSource: Uint8Array, draftLimits: OstfpLimits,
  preparedSession: BaselinePreparedSessionProjection,
  options: Pick<DraftOstfpBaselineProjectionOptions, "maxArchivedEvidenceBytes"> = {},
) {
  const baseline = await inspectOstfp(baselineSource, baselineLimits);
  const replay = await projectDraftOstfpToBaseline(draftSource, draftLimits, { ...options, preparedSession });
  await checkBaselineProjectionMembers(baseline, replay.inspection);
  const session = replay.preparedSession!;
  return Object.freeze({ baselineIdentity: await baseline.original.identify(), draftIdentity: replay.originalIdentity,
    sessionIdentity: session.outputIdentity, sourceSessionIdentity: session.originalIdentity,
    scoreIdentity: session.scoreIdentity, anchor: session.anchor });
}

/** Author an external 5.4 exact-byte provenance report after replaying the projection. */
export async function authorBaselineProjectionProvenance(
  baselineSource: Uint8Array, baselineLimits: OstfpLimits, draftSource: Uint8Array, draftLimits: OstfpLimits,
  input: { id: string; draftUri: string; baselineUri: string; maxDocumentBytes: number;
    preparedSession?: BaselinePreparedSessionProjection; maxArchivedEvidenceBytes?: number },
) {
  if (typeof input.id !== "string" || !/^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$(?![\s\S])/u.test(input.id) ||
      typeof input.draftUri !== "string" || !input.draftUri.trim() ||
      typeof input.baselineUri !== "string" || !input.baselineUri.trim() || input.draftUri === input.baselineUri) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a report ID and distinct source and result locators.");
  }
  const baseline = await inspectOstfp(baselineSource, baselineLimits);
  const replay = await projectDraftOstfpToBaseline(draftSource, draftLimits,
    input);
  await checkBaselineProjectionMembers(baseline, replay.inspection);
  const baselineIdentity = await baseline.original.identify();
  const draftIdentity = replay.originalIdentity;
  const scoreIdentity = await baseline.score.original.identify();
  const mediaType = "application/vnd.ostf-project+zip";
  const report = ByteSequence.capture(new TextEncoder().encode(JSON.stringify({
    profile: "OSTF-Reproducibility", profileVersion: "1.0.0", id: input.id,
    score: { formatVersion: "5.4.0", sha256: scoreIdentity.sha256 },
    resources: [
      { id: "draft-source", kind: "source", uri: input.draftUri, ...draftIdentity, mediaType },
      { id: "baseline-output", kind: "output", uri: input.baselineUri, ...baselineIdentity, mediaType,
        dependencies: ["draft-source"] },
    ],
  })), input.maxDocumentBytes);
  return Object.freeze({ report, reportIdentity: await report.identify(), draftIdentity, baselineIdentity, scoreIdentity });
}

async function checkBaselineProjectionMembers(baseline: OstfpInspection, replay: OstfpInspection): Promise<void> {
  const expectedPaths = new Set(replay.memberPaths);
  const actualPaths = new Set(baseline.memberPaths);
  for (const path of actualPaths) {
    if (!expectedPaths.has(path)) throw new AudioRenderMigrationError("SDK.STALE_ARTIFACT", "Unexpected baseline member.", path, "");
  }
  // Compare the manifest last so altered member bytes are reported at their own path.
  for (const path of [...replay.memberPaths.filter(path => path !== "manifest.json"), "manifest.json"]) {
    if (!actualPaths.has(path) || !await matchesMigrationHistoryMember(baseline.readMember(path),
      await replay.readMember(path).identify())) {
      throw new AudioRenderMigrationError("SDK.STALE_ARTIFACT", "Baseline member differs from reproduced projection.", path, "");
    }
  }
}

function readRenderMigrationLink(draft: OstfpInspection<"6.0.0-draft.1">, path: string, render: ProductionRender, index: number) {
  const pointer = `/audioModel/renders/${index}/extensions/${renderMigrationNamespace}`;
  const extension = render.extensions?.[renderMigrationNamespace];
  if (!extension || typeof extension !== "object") throw new AudioRenderMigrationError("SDK.INVALID_MANIFEST", "Invalid audio render migration extension.", path, pointer);
  if (extension.version !== "1.0.0") {
    throw new AudioRenderMigrationError("SDK.UNSUPPORTED_FORMAT", "Unsupported audio render migration record version.", path, pointer + "/version");
  }
  const historyId = draft.history?.sourceHistoryId;
  if (!historyId || extension.data?.sourceHistoryId !== historyId) {
    throw new AudioRenderMigrationError("SDK.INVALID_MANIFEST", "Audio render migration references a different source project.", path, pointer + "/data/sourceHistoryId");
  }
  if (extension.data.productionPath !== path) {
    throw new AudioRenderMigrationError("SDK.INVALID_MANIFEST", "Audio render migration references a different Production member.", path, pointer + "/data/productionPath");
  }
  return { ...extension.data, sourceHistoryId: historyId };
}

async function checkRenderMigrationDocuments(draft: OstfpInspection<"6.0.0-draft.1">, active: ActiveRenderMigrationDocument,
  historyId: string, historyLimits: OstfpLimits, opened?: (project: OstfpInspection) => void) {
  const { manifest, path, production } = active;
  const historyIndex = draft.history?.entries.findIndex(entry => entry.id === historyId) ?? -1;
  const historyPointer = historyIndex < 0 ? "/migration/sourceHistoryId" : `/history/${historyIndex}`;
  const { entry, project } = await inspectDraftHistoryProject(draft, historyId, historyLimits).catch(error => {
    if (!(error instanceof SdkError)) throw error;
    throw new AudioRenderMigrationError(error.diagnostic.code, error.message, "manifest.json", historyPointer);
  });
  const plan = planNativeOstfpMigration(project, { reissueAudioRenders: true });
  const baseline = project.inspection;
  if (baseline) opened?.(baseline);
  if (!plan.eligible || !baseline || !project.profiles.some(profile => profile.role === "productionSession" && profile.path === path)) {
    throw new AudioRenderMigrationError("SDK.UNSUPPORTED_FORMAT", "Historical project is outside the audio render migration contract.", "manifest.json", historyPointer);
  }
  const scoreLimit = Math.max(historyLimits.maxExpandedBytes, draft.score.original.byteLength);
  const sourceScore = baseline.score.original.copyBytes();
  try {
    validateCoreSongReferences(sourceScore, scoreLimit);
    validateCoreSpecialTrackReferences(sourceScore, scoreLimit);
  } catch (error) {
    if (!(error instanceof SdkError)) throw error;
    throw new AudioRenderMigrationError(error.diagnostic.code, error.message, "manifest.json", historyPointer);
  }
  const expectedScore = replaceValidatedNestedString(sourceScore, null, "version", plan.targetScoreVersion, scoreLimit);
  const scoreIdentity = await expectedScore.identify();
  if (draft.scorePath !== baseline.scorePath || !await matchesMigrationHistoryMember(draft.score.original, scoreIdentity)) {
    throw new AudioRenderMigrationError("SDK.STALE_ARTIFACT", "Active Score differs from the render migration result.", draft.scorePath, "");
  }
  const expected = rewriteMigrationCompanion(baseline.readMember(path).copyBytes(), draftCompanionVersions.get("productionSession")!,
    plan.targetScoreVersion, scoreIdentity.sha256, Math.max(historyLimits.maxExpandedBytes, production.byteLength), undefined,
    { id: historyId, path });
  if (!await matchesMigrationHistoryMember(production, await expected.identify())) {
    throw new AudioRenderMigrationError("SDK.STALE_ARTIFACT", "Active Production differs from the render migration result.", path, "");
  }
  return { ...checkHistoricalProductionBindings(baseline, manifest, path, entry), previous: baseline };
}

function checkHistoricalProductionBindings(baseline: OstfpInspection<"5.4.0" | "6.0.0-draft.1">,
  manifest: BoundManifest, path: string, entry: ArtifactIdentity) {
  const originalManifest = parseJson(baseline.readMember("manifest.json").copyBytes()) as BoundManifest;
  const activeBindings = productionBindingIdentities(manifest, path);
  const originalBindings = productionBindingIdentities(originalManifest, path);
  if (activeBindings.size !== originalBindings.size || [...originalBindings].some(([id, original]) => {
    const active = activeBindings.get(id);
    return !active || active.sha256 !== original.sha256 || active.byteLength !== original.byteLength;
  })) throw new AudioRenderMigrationError("SDK.STALE_ARTIFACT", "Production asset bindings differ from the historical project.", "manifest.json", "/bindings");
  return { historyIdentity: Object.freeze({ sha256: entry.sha256, byteLength: entry.byteLength }), activeBindings };
}

function readRenderScoreEditLink(draft: OstfpInspection<"6.0.0-draft.1">, path: string, render: ProductionRender, index: number): RenderScoreEditLink {
  const pointer = `/audioModel/renders/${index}/extensions/${renderScoreEditNamespace}`;
  const extension = render.extensions?.[renderScoreEditNamespace];
  if (!extension || typeof extension !== "object") throw new AudioRenderMigrationError("SDK.INVALID_MANIFEST", "Invalid render Score edit extension.", path, pointer);
  if (extension.version !== "1.0.0") throw new AudioRenderMigrationError("SDK.UNSUPPORTED_FORMAT", "Unsupported render Score edit record version.", path, pointer + "/version");
  const data = extension.data;
  if (typeof data?.sourceHistoryId !== "string" || !data.sourceHistoryId) {
    throw new AudioRenderMigrationError("SDK.INVALID_MANIFEST", "Missing pre-edit project reference.", path, pointer + "/data/sourceHistoryId");
  }
  if (data.productionPath !== path) throw new AudioRenderMigrationError("SDK.INVALID_MANIFEST", "Render Score edit references a different Production member.", path, pointer + "/data/productionPath");
  if (data.field !== "title" && data.field !== "subtitle") {
    throw new AudioRenderMigrationError("SDK.INVALID_MANIFEST", "Render Score edit must name title or subtitle.", path, pointer + "/data/field");
  }
  return { ...data, field: data.field };
}

async function checkRenderScoreEditDocuments(draft: OstfpInspection<"6.0.0-draft.1">, active: ActiveRenderMigrationDocument,
  link: RenderScoreEditLink, historyLimits: OstfpLimits, opened?: (project: OstfpInspection<"6.0.0-draft.1">) => void) {
  const { manifest, path, production } = active;
  const historyIndex = draft.history?.entries.findIndex(entry => entry.id === link.sourceHistoryId) ?? -1;
  const historyPointer = historyIndex < 0 ? "/history" : `/history/${historyIndex}`;
  const { entry, project } = await inspectDraftHistorySnapshot(draft, link.sourceHistoryId, historyLimits).catch(error => {
    if (!(error instanceof SdkError)) throw error;
    throw new AudioRenderMigrationError(error.diagnostic.code, error.message, "manifest.json", historyPointer);
  });
  opened?.(project);
  const oldManifest = parseJson(project.readMember("manifest.json").copyBytes()) as BoundManifest;
  if (!oldManifest.documents?.some(document => document.role === "productionSession" && document.path === path)) {
    throw new AudioRenderMigrationError("SDK.INVALID_MANIFEST", "Pre-edit project has a different Production member.", "manifest.json", historyPointer);
  }
  const activeHistory = new Map(draft.history?.entries.map(item => [item.id, item]));
  if (draft.history?.sourceHistoryId !== project.history?.sourceHistoryId || project.history?.entries.some(item => {
    const retained = activeHistory.get(item.id);
    return !retained || retained.path !== item.path || retained.formatVersion !== item.formatVersion || retained.kind !== item.kind ||
      retained.sha256 !== item.sha256 || retained.byteLength !== item.byteLength;
  })) throw new AudioRenderMigrationError("SDK.STALE_ARTIFACT", "Existing project history differs from the pre-edit snapshot.", "manifest.json", "/history");
  const scoreBytes = draft.score.original;
  const activeSong = (parseJson(scoreBytes.copyBytes()) as { song: { title: string; subtitle?: string } }).song;
  let scoreIdentity: ArtifactIdentity;
  try {
    scoreIdentity = await rewriteDraftScoreMetadata(project.score.original.copyBytes(), link.field, activeSong[link.field] ?? null,
      Math.max(historyLimits.maxExpandedBytes, scoreBytes.byteLength)).identify();
  } catch (error) {
    if (!(error instanceof SdkError)) throw error;
    throw new AudioRenderMigrationError(error.diagnostic.code === "SDK.INVALID_ARGUMENT" ? "SDK.STALE_ARTIFACT" : error.diagnostic.code,
      error.message, draft.scorePath, `/song/${link.field}`);
  }
  if (draft.scorePath !== project.scorePath || !await matchesMigrationHistoryMember(scoreBytes, scoreIdentity)) {
    throw new AudioRenderMigrationError("SDK.STALE_ARTIFACT", "Active Score differs from the single-field edit.", draft.scorePath, "");
  }
  let expected: ByteSequence;
  try {
    expected = rewriteDraftScoreEditProduction(project.readMember(path).copyBytes(), scoreIdentity.sha256, link.field,
      { id: entry.id, path, sha256: entry.sha256 }, Math.max(historyLimits.maxExpandedBytes, production.byteLength));
  } catch (error) {
    if (!(error instanceof SdkError)) throw error;
    throw new AudioRenderMigrationError(error.diagnostic.code, error.message, "manifest.json", historyPointer);
  }
  if (!await matchesMigrationHistoryMember(production, await expected.identify())) {
    throw new AudioRenderMigrationError("SDK.STALE_ARTIFACT", "Active Production differs from the render Score edit result.", path, "");
  }
  return { ...checkHistoricalProductionBindings(project, manifest, path, entry), previous: project };
}

function renderMigrationVerification(active: ActiveRenderMigrationDocument, render: ProductionRender, link: RenderMigrationLink,
  checked: ReturnType<typeof checkHistoricalProductionBindings>, sourceAssets: ReadonlyMap<string, string>) {
  return Object.freeze({ renderId: render.id, originalRenderId: link.renderId, sourceHistoryId: link.sourceHistoryId,
    productionPath: active.path, historyIdentity: checked.historyIdentity,
    outputIdentity: Object.freeze(checked.activeBindings.get(sourceAssets.get(render.output.sourceId)!)!) });
}

/** Verify one reissue using the checked bindings of both archives and the exact migration transform. */
export async function verifyDraftAudioRenderMigration(draft: OstfpInspection<"6.0.0-draft.1">, renderId: string, historyLimits: OstfpLimits) {
  return verifyRenderReissue(draft, renderId, historyLimits, renderMigrationNamespace, readRenderMigrationLink,
    (view, active, link, limits) => checkRenderMigrationDocuments(view, active, link.sourceHistoryId, limits));
}

export async function verifyDraftAudioRenderScoreEdit(draft: OstfpInspection<"6.0.0-draft.1">, renderId: string, historyLimits: OstfpLimits) {
  return verifyRenderReissue(draft, renderId, historyLimits, renderScoreEditNamespace, readRenderScoreEditLink, checkRenderScoreEditDocuments);
}

type ReadRenderLink<Link extends RenderMigrationLink> =
  (view: OstfpInspection<"6.0.0-draft.1">, path: string, render: ProductionRender, index: number) => Link;
type CheckRenderDocuments<Link extends RenderMigrationLink> =
  (view: OstfpInspection<"6.0.0-draft.1">, active: ActiveRenderMigrationDocument, link: Link, limits: OstfpLimits) =>
    Promise<ReturnType<typeof checkHistoricalProductionBindings>>;

async function verifyRenderReissue<Link extends RenderMigrationLink>(
  draft: OstfpInspection<"6.0.0-draft.1">, renderId: string, historyLimits: OstfpLimits,
  namespace: string, readLink: ReadRenderLink<Link>, checkDocuments: CheckRenderDocuments<Link>,
) {
  const active = activeRenderMigrationDocument(draft);
  if (!active) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Active Production is missing.");
  const renders = active.document.audioModel?.renders ?? [];
  const index = renders.findIndex(render => render.id === renderId);
  const render = renders[index];
  if (!render || !Object.hasOwn(render.extensions ?? {}, namespace)) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Render reissue record is missing.");
  const link = readLink(draft, active.path, render, index);
  const checked = await checkDocuments(draft, active, link, historyLimits);
  const sourceAssets = new Map(active.document.audioModel!.sources.map(source => [source.id, source.assetId]));
  return renderMigrationVerification(active, render, link, checked, sourceAssets);
}

/** Audit all declared render migration claims with a single bounded read of the source history. */
export async function validateDraftAudioRenderMigrations(source: Uint8Array, limits: OstfpLimits, historyLimits: OstfpLimits) {
  return validateRenderReissues(source, limits, historyLimits, "draft-audio-render-migrations", renderMigrationNamespace,
    readRenderMigrationLink, (view, active, link, bounds) => checkRenderMigrationDocuments(view, active, link.sourceHistoryId, bounds));
}

export async function validateDraftAudioRenderScoreEdits(source: Uint8Array, limits: OstfpLimits, historyLimits: OstfpLimits) {
  return validateRenderReissues(source, limits, historyLimits, "draft-audio-render-score-edits", renderScoreEditNamespace,
    readRenderScoreEditLink, checkRenderScoreEditDocuments);
}

async function validateRenderReissues<Link extends RenderMigrationLink, Scope extends string>(
  source: Uint8Array, limits: OstfpLimits, historyLimits: OstfpLimits, scope: Scope,
  namespace: string, readLink: ReadRenderLink<Link>, checkDocuments: CheckRenderDocuments<Link>,
) {
  const draft = await inspectNativeOstfpDraft(source, limits);
  const active = activeRenderMigrationDocument(draft);
  const diagnostics: DraftAudioRenderMigrationDiagnostic[] = [];
  const verified: ReturnType<typeof renderMigrationVerification>[] = [];
  const candidates: { render: ProductionRender; link: Link }[] = [];
  const recordDiagnostic = (error: unknown, documentPath: string, pointer: string) => {
    if (!(error instanceof SdkError)) throw error;
    diagnostics.push(Object.freeze({ ...error.diagnostic,
      documentPath: error instanceof AudioRenderMigrationError ? error.documentPath : documentPath,
      pointer: error instanceof AudioRenderMigrationError ? error.pointer : pointer }));
  };
  if (active) {
    const model = active.document.audioModel;
    for (const [index, render] of (model?.renders ?? []).entries()) {
      if (!Object.hasOwn(render.extensions ?? {}, namespace)) continue;
      try {
        candidates.push({ render, link: readLink(draft, active.path, render, index) });
      } catch (error) {
        recordDiagnostic(error, active.path, `/audioModel/renders/${index}`);
      }
    }
    if (candidates.length) {
      try {
        const checked = await checkDocuments(draft, active, candidates[0]!.link, historyLimits);
        const sourceAssets = new Map(model!.sources.map(source => [source.id, source.assetId]));
        for (const { render, link } of candidates) verified.push(renderMigrationVerification(active, render, link, checked, sourceAssets));
      } catch (error) {
        recordDiagnostic(error, active.path, "");
      }
    }
  }
  return Object.freeze({ scope,
    verified: Object.freeze(verified), diagnostics: Object.freeze(diagnostics) });
}

export interface DraftAudioRenderProvenanceLimits {
  readonly historyLimits: OstfpLimits;
  readonly maxHops: number;
  readonly maxTotalArchiveBytes: number;
  readonly maxTotalExpandedBytes: number;
}

export interface DraftAudioRenderProvenanceHop extends ReturnType<typeof renderMigrationVerification> {
  readonly kind: "score-edit" | "migration";
}

export interface DraftAudioRenderProvenanceDiagnostic extends DraftAudioRenderMigrationDiagnostic {
  readonly hopIndex: number;
  readonly renderId: string;
}

/** Follow one render's declared chain under independent and cumulative history limits. */
export async function inspectDraftAudioRenderProvenance(
  draft: OstfpInspection<"6.0.0-draft.1">, renderId: string, limits: DraftAudioRenderProvenanceLimits,
) {
  const nestedLimits = limits.historyLimits;
  for (const bound of [limits.maxHops, limits.maxTotalArchiveBytes, limits.maxTotalExpandedBytes,
    nestedLimits.maxArchiveBytes, nestedLimits.maxExpandedBytes, nestedLimits.maxMembers]) {
    if (!Number.isSafeInteger(bound) || bound < 0) throw new SdkError("SDK.INVALID_ARGUMENT", "Render provenance limits must be non-negative safe integers.");
  }
  const hops: DraftAudioRenderProvenanceHop[] = [];
  const seen = new Set([(await draft.original.identify()).sha256]);
  let current = draft, currentRenderId = renderId, historyArchiveBytes = 0, historyExpandedBytes = 0;
  const finish = (status: "baseline" | "unlinked" | "incomplete", diagnostic: DraftAudioRenderProvenanceDiagnostic | null = null) =>
    Object.freeze({ status, hops: Object.freeze(hops), renderId: currentRenderId, historyArchiveBytes, historyExpandedBytes, diagnostic });
  const opened = (project: OstfpInspection<"5.4.0" | "6.0.0-draft.1">) => {
    for (const path of project.memberPaths) historyExpandedBytes += project.readMember(path).byteLength;
  };
  while (true) {
    let documentPath = "manifest.json", pointer = "/documents";
    try {
      const active = activeRenderMigrationDocument(current);
      if (!active) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Active Production is missing.");
      documentPath = active.path;
      const renders = active.document.audioModel?.renders ?? [];
      const index = renders.findIndex(render => render.id === currentRenderId);
      pointer = index < 0 ? "/audioModel/renders" : `/audioModel/renders/${index}`;
      const render = renders[index];
      if (!render) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Render provenance target is missing.");
      const extensions = render.extensions ?? {};
      const migration = Object.hasOwn(extensions, renderMigrationNamespace);
      const scoreEdit = Object.hasOwn(extensions, renderScoreEditNamespace);
      if (migration && scoreEdit) throw new SdkError("SDK.INVALID_MANIFEST", "Render has conflicting provenance declarations.");
      if (!migration && !scoreEdit) return finish("unlinked");
      const link = scoreEdit ? readRenderScoreEditLink(current, active.path, render, index) : readRenderMigrationLink(current, active.path, render, index);
      const historyIndex = current.history?.entries.findIndex(entry => entry.id === link.sourceHistoryId) ?? -1;
      documentPath = "manifest.json";
      pointer = historyIndex < 0 ? "/history" : `/history/${historyIndex}`;
      const entry = current.history?.entries[historyIndex];
      if (!entry) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Render provenance history member is missing.");
      const bounds = { maxArchiveBytes: Math.min(nestedLimits.maxArchiveBytes, limits.maxTotalArchiveBytes - historyArchiveBytes),
        maxExpandedBytes: Math.min(nestedLimits.maxExpandedBytes, limits.maxTotalExpandedBytes - historyExpandedBytes),
        maxMembers: nestedLimits.maxMembers };
      if (seen.has(entry.sha256)) throw new SdkError("SDK.INVALID_MANIFEST", "Render provenance repeats a project identity.");
      if (hops.length >= limits.maxHops || entry.byteLength > bounds.maxArchiveBytes) {
        throw new SdkError("SDK.RESOURCE_LIMIT", "Render provenance history budget exceeded.");
      }
      seen.add(entry.sha256);
      historyArchiveBytes += entry.byteLength;
      const sourceAssets = new Map(active.document.audioModel!.sources.map(source => [source.id, source.assetId]));
      if (scoreEdit) {
        const checked = await checkRenderScoreEditDocuments(current, active, link as RenderScoreEditLink, bounds, opened);
        hops.push(Object.freeze({ kind: "score-edit", ...renderMigrationVerification(active, render, link, checked, sourceAssets) }));
        current = checked.previous;
        currentRenderId = link.renderId;
      } else {
        const checked = await checkRenderMigrationDocuments(current, active, link.sourceHistoryId, bounds, opened);
        hops.push(Object.freeze({ kind: "migration", ...renderMigrationVerification(active, render, link, checked, sourceAssets) }));
        currentRenderId = link.renderId;
        return finish("baseline");
      }
    } catch (error) {
      if (!(error instanceof SdkError)) throw error;
      return finish("incomplete", Object.freeze({ ...error.diagnostic, hopIndex: hops.length, renderId: currentRenderId,
        documentPath: error instanceof AudioRenderMigrationError ? error.documentPath : documentPath,
        pointer: error instanceof AudioRenderMigrationError ? error.pointer : pointer }));
    }
  }
}

/** Explicitly project a package to its existing Score; retain the package separately. */
export function projectOstfpToScore(packageView: OstfpInspection) {
  if (packageView.score.version !== "5.4.0") throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a Core 5.4.0 Score.");
  return Object.freeze({
    direction: "OSTFP 1.4.0 / Core 5.4.0 -> Core 5.4.0" as const,
    originalPackage: packageView.original,
    output: packageView.score.original,
    omittedMemberPaths: Object.freeze(packageView.memberPaths.filter((path) => path !== packageView.scorePath)),
    unresolvedExternalAssetIds: packageView.unresolvedExternalAssetIds,
  });
}

