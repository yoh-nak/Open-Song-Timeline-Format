import { ByteSequence, type ArtifactIdentity } from "./index.js";
import { SdkError } from "./errors.js";
import { equalJson, parseJson, removeValidatedObjectField, replaceValidatedNestedString } from "./json.js";
import { draftCompanionVersions, inspectNativeOstfpCandidate, inspectNativeOstfpDraft, inspectOstfp, type OstfpInspection } from "./package.js";
import { buildPackageEvidence, packageEvidenceFamily, type PackageEvidenceRole } from "./package-evidence.js";
import { rebindPreparedCandidateSession } from "./native-session.js";
import { authorDraftEvidence, verifyDraftEvidence } from "./native-evidence.js";
import { inspectNativeCoreDraft } from "./validation.js";
import { writeStoredOstfp, type OstfpLimits } from "./zip.js";

export interface DraftGenerationInput {
  readonly id: string;
  readonly trackId: string;
  readonly startTick: number;
  readonly durationTicks: number;
  readonly instruction: string;
}

function requireGenerationClosure(project: OstfpInspection<"6.0.0-draft.1" | "6.0.0">): void {
  if (project.unresolvedExternalAssetIds.length || project.unboundResources.length ||
      project.requiredOpaqueDocumentPaths.length || project.resourceUses.some(use => use.status !== "bound")) {
    throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Generation input requires resolved internal dependencies.");
  }
}

/** Inspect the active candidate Generation context and pin the exact package examined. */
export async function inspectCandidateGenerationInput(
  source: Uint8Array, limits: OstfpLimits, contextId: string, expectedArchive?: ArtifactIdentity,
) {
  if (typeof contextId !== "string" || !/^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$(?![\s\S])/u.test(contextId)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Invalid Generation context ID.");
  }
  const pin = expectedArchive === undefined ? undefined : { ...expectedArchive };
  if (pin && (!Number.isSafeInteger(pin.byteLength) || pin.byteLength < 0 ||
      typeof pin.sha256 !== "string" || !/^[0-9a-f]{64}$(?![\s\S])/u.test(pin.sha256))) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Invalid Generation archive identity.");
  }
  const project = await inspectNativeOstfpCandidate(source, limits);
  const archiveIdentity = await project.original.identify();
  if (pin && (pin.byteLength !== archiveIdentity.byteLength || pin.sha256 !== archiveIdentity.sha256)) {
    throw new SdkError("SDK.STALE_ARTIFACT", "The candidate Generation input archive has changed.");
  }
  const manifest = parseJson(project.readMember("manifest.json").copyBytes()) as {
    documents: { role: string; id: string; path: string }[];
  };
  const declaration = manifest.documents.find(row => row.role === "generation" && row.id === contextId);
  if (!declaration) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "The requested active Generation context is absent.");
  requireGenerationClosure(project);
  const context = project.readMember(declaration.path);
  return Object.freeze({ scope: "candidate-generation-input" as const, project, contextId,
    contextPath: declaration.path, context, archiveIdentity, contextIdentity: await context.identify() });
}

export async function authorDraftGenerationRequest(
  source: Uint8Array, limits: OstfpLimits, context: Uint8Array, maxDocumentBytes: number, input: DraftGenerationInput,
) {
  return (await buildDraftGenerationRequest(source, limits, context, maxDocumentBytes, input)).binding;
}

async function buildDraftGenerationRequest(
  source: Uint8Array, limits: OstfpLimits, context: Uint8Array, maxDocumentBytes: number, input: DraftGenerationInput,
) {
  const { id, trackId, startTick, durationTicks, instruction } = input;
  if (typeof id !== "string" || !/^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$(?![\s\S])/u.test(id) ||
      typeof trackId !== "string" || !trackId || typeof instruction !== "string" || !/[^ \t\r\n]/u.test(instruction) ||
      /[\uD800-\uDFFF]/u.test(trackId) || /[\uD800-\uDFFF]/u.test(instruction) ||
      !Number.isSafeInteger(startTick) || startTick < 0 || !Number.isSafeInteger(durationTicks) ||
      durationTicks <= 0 || durationTicks > Number.MAX_SAFE_INTEGER - startTick) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Invalid draft request ID, instruction or writable Tick scope.");
  }
  const verified = await verifyDraftEvidence(source, limits, context, maxDocumentBytes);
  if (verified.binding.kind !== "generation-context") {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Draft request requires a generation context.");
  }
  requireGenerationClosure(verified.project);
  const root = parseJson(verified.project.score.original.copyBytes()) as { tracks: { id?: string }[] };
  if (root.tracks.filter(track => track?.id === trackId).length !== 1) {
    throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Draft writable scope requires one declared Core Track.");
  }
  const request = Object.freeze({
    profile: "OSTF-Draft-Generation-Request", profileVersion: "0.1.0-draft.1", id,
    baseContext: Object.freeze({ id: verified.binding.id, artifact: await verified.original.identify() }),
    scope: Object.freeze({ clock: "score-tick", ppq: verified.project.score.ppq, trackId, startTick, durationTicks }),
    instruction,
  });
  ByteSequence.capture(new TextEncoder().encode(JSON.stringify(request)), maxDocumentBytes);
  return { binding: request, project: verified.project };
}

export async function verifyDraftGenerationRequest(
  source: Uint8Array, limits: OstfpLimits, context: Uint8Array, request: Uint8Array, maxDocumentBytes: number,
) {
  const original = ByteSequence.capture(request, maxDocumentBytes);
  const value = parseJson(original.copyBytes(), "round-trip") as Record<string, unknown> | null;
  if (!value || value.profile !== "OSTF-Draft-Generation-Request" || value.profileVersion !== "0.1.0-draft.1" ||
      !value.scope || typeof value.scope !== "object") {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid draft generation request.");
  }
  const { trackId, startTick, durationTicks } = value.scope as DraftGenerationInput;
  if (!Number.isInteger(startTick) || !Number.isInteger(durationTicks)) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected integer Tick values in draft request.");
  }
  const { binding, project } = await buildDraftGenerationRequest(source, limits, context, maxDocumentBytes,
    { id: value.id as string, instruction: value.instruction as string, trackId, startTick, durationTicks });
  if (!equalJson(value, binding)) throw new SdkError("SDK.STALE_ARTIFACT", "Draft request does not match the supplied context and scope.");
  return Object.freeze({ original, binding, project });
}

export interface DraftGenerationArtifacts {
  readonly project: Uint8Array;
  readonly context: Uint8Array;
}

export async function authorDraftGenerationOutcome(
  base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits,
  request: Uint8Array, maxDocumentBytes: number, id: string,
) {
  return (await buildDraftGenerationOutcome(base, output, limits, request, maxDocumentBytes, id)).binding;
}

async function buildDraftGenerationOutcome(
  base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits,
  request: Uint8Array, maxDocumentBytes: number, id: string,
) {
  if (typeof id !== "string" || !/^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$(?![\s\S])/u.test(id)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Invalid draft outcome ID.");
  }
  const [verifiedRequest, verifiedOutput] = await Promise.all([
    verifyDraftGenerationRequest(base.project, limits, base.context, request, maxDocumentBytes),
    verifyDraftEvidence(output.project, limits, output.context, maxDocumentBytes),
  ]);
  const baseIdentity = await verifiedRequest.project.original.identify();
  if (verifiedOutput.binding.kind !== "generation-context" || verifiedOutput.binding.id === verifiedRequest.binding.baseContext.id ||
      equalJson(verifiedOutput.binding.subject.artifact, baseIdentity)) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a distinct output generation context and package.");
  }
  requireGenerationClosure(verifiedOutput.project);
  const binding = Object.freeze({
    profile: "OSTF-Draft-Generation-Outcome", profileVersion: "0.1.0-draft.1", id,
    request: Object.freeze({ id: verifiedRequest.binding.id, artifact: await verifiedRequest.original.identify() }),
    baseContext: verifiedRequest.binding.baseContext,
    outputContext: Object.freeze({ id: verifiedOutput.binding.id, artifact: await verifiedOutput.original.identify() }),
  });
  ByteSequence.capture(new TextEncoder().encode(JSON.stringify(binding)), maxDocumentBytes);
  return { binding, verifiedRequest, outputProject: verifiedOutput.project };
}

export async function verifyDraftGenerationOutcome(
  base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits,
  request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number,
) {
  const original = ByteSequence.capture(outcome, maxDocumentBytes);
  const value = parseJson(original.copyBytes(), "round-trip") as Record<string, unknown> | null;
  if (!value || value.profile !== "OSTF-Draft-Generation-Outcome" || value.profileVersion !== "0.1.0-draft.1" || typeof value.id !== "string") {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid draft generation outcome.");
  }
  const { binding, verifiedRequest, outputProject } = await buildDraftGenerationOutcome(base, output, limits, request, maxDocumentBytes, value.id);
  if (!equalJson(value, binding)) throw new SdkError("SDK.STALE_ARTIFACT", "Draft outcome does not match the supplied request and contexts.");
  return Object.freeze({ original, binding, verifiedRequest, outputProject });
}

type ScoreObject = Record<string, unknown>;
type CandidateManifest = ScoreObject & { score: { sha256: string }; documents: {
  id: string; path: string; role: string; family: string; sha256: string;
}[] };
const noteFields = new Set(["id", "start", "duration", "pitch", "velocity"]);

function indexedObjects(value: unknown, owner: string): Map<string, ScoreObject> {
  if (!Array.isArray(value)) throw new SdkError("SDK.INVALID_STRUCTURE", `Expected ${owner} array.`);
  const index = new Map<string, ScoreObject>();
  for (const item of value) {
    if (!item || typeof item !== "object" || Array.isArray(item) || typeof item.id !== "string" || !item.id || index.has(item.id)) {
      throw new SdkError("SDK.INVALID_STRUCTURE", `Missing or ambiguous ${owner} ID.`);
    }
    index.set(item.id, item);
  }
  return index;
}

function tick(value: unknown, min = 0, max = Number.MAX_SAFE_INTEGER): number {
  if (typeof value !== "number" || !Number.isSafeInteger(value) || value < min || value > max) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Clip or Note numeric field.");
  }
  return value;
}

/** Check Score-only Note differences after binding the outcome to the exact artifacts. */
export async function verifyDraftGenerationNoteScope(
  base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits,
  request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number,
) {
  const verified = await verifyDraftGenerationOutcome(base, output, limits, request, outcome, maxDocumentBytes);
  return inspectNoteDifferences(verified);
}

function inspectNoteDifferences(verified: Awaited<ReturnType<typeof verifyDraftGenerationOutcome>>) {
  const scope = verified.verifiedRequest.binding.scope;
  const { tracks: baseTracks, ...baseRoot } = parseJson(verified.verifiedRequest.project.score.original.copyBytes(), "round-trip") as ScoreObject;
  const { tracks: outputTracks, ...outputRoot } = parseJson(verified.outputProject.score.original.copyBytes(), "round-trip") as ScoreObject;
  const before = indexedObjects(baseTracks, "Track"), after = indexedObjects(outputTracks, "Track");
  const outside = () => { throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Candidate changes data outside the supported Note scope."); };
  if (!equalJson(baseRoot, outputRoot) || !equalJson([...before.keys()], [...after.keys()])) outside();
  for (const [id, track] of before) if (id !== scope.trackId && !equalJson(track, after.get(id))) outside();
  const { clips: baseClips, ...baseTrack } = before.get(scope.trackId)!;
  const { clips: outputClips, ...outputTrack } = after.get(scope.trackId)!;
  const oldClips = indexedObjects(baseClips, "Clip"), newClips = indexedObjects(outputClips, "Clip");
  if (!equalJson(baseTrack, outputTrack) || !equalJson([...oldClips.keys()], [...newClips.keys()])) outside();
  const changes = [];
  for (const [clipId, { notes: oldNotes, ...clip }] of oldClips) {
    const { notes: newNotes, ...candidateClip } = newClips.get(clipId)!;
    if (!equalJson(clip, candidateClip)) outside();
    if (equalJson(oldNotes, newNotes)) continue;
    const left = indexedObjects(oldNotes, "Note"), right = indexedObjects(newNotes, "Note");
    if (!equalJson([...left.keys()].filter(id => right.has(id)), [...right.keys()].filter(id => left.has(id)))) outside();
    const clipStart = tick(clip.start);
    const clipDuration = tick(clip.duration, 1, Number.MAX_SAFE_INTEGER - clipStart);
    for (const id of new Set([...left.keys(), ...right.keys()])) {
      const previous = left.get(id), next = right.get(id);
      if (equalJson(previous, next)) continue;
      for (const note of [previous, next]) {
        if (!note) continue;
        if (Object.keys(note).some(field => !noteFields.has(field))) outside();
        const relative = tick(note.start, 0, clipDuration - 1);
        const duration = tick(note.duration, 1, clipDuration - relative);
        tick(note.pitch, 0, 127);
        if (note.velocity !== undefined) tick(note.velocity, 1, 127);
        if (clipStart + relative < scope.startTick || clipStart + relative + duration > scope.startTick + scope.durationTicks) outside();
      }
      changes.push(Object.freeze({ clipId, noteId: id, action: previous === undefined ? "add" : next === undefined ? "remove" : "update" }));
    }
  }
  return Object.freeze({ scope: "score-note-difference" as const, changes: Object.freeze(changes), outcome: verified.original });
}

/** Verify the bounded package delta, including exact dependent digest updates. */
export async function verifyDraftGenerationPackageScope(
  base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits,
  request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number,
) {
  const verified = await verifyDraftGenerationOutcome(base, output, limits, request, outcome, maxDocumentBytes);
  const notes = inspectNoteDifferences(verified);
  const left = verified.verifiedRequest.project, right = verified.outputProject;
  const outside = () => { throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Candidate package changes exceed the supported scope."); };
  const paths = new Set(right.memberPaths);
  if (left.scorePath !== right.scorePath || paths.size !== left.memberPaths.length || left.memberPaths.some(path => !paths.has(path))) outside();
  const limit = limits.maxExpandedBytes;
  const readManifest = (project: typeof left) => parseJson(project.readMember("manifest.json").copyBytes(), "round-trip") as CandidateManifest;
  const before = readManifest(left), after = readManifest(right);
  const scoreDigest = after.score.sha256;
  const productionDigest = after.documents.find(document => document.role === "productionSession")?.sha256;
  const compared = new Set([left.scorePath, "manifest.json"]);
  const rebound = [];
  const archivedExpressionReportPaths = [];
  const changesNoteMembership = notes.changes.some(change => change.action !== "update");
  const oldIds = new Set(before.documents.map(document => document.id));
  for (const [index, descriptor] of before.documents.entries()) {
    const target = after.documents[index];
    if (!target || target.path !== descriptor.path || target.role !== descriptor.role) outside();
    if (descriptor.family === packageEvidenceFamily && before.score.sha256 !== scoreDigest) {
      if (!target || changesNoteMembership || !notes.changes.length || oldIds.has(target.id)) outside();
      descriptor.id = target!.id;
      descriptor.sha256 = target!.sha256;
      compared.add(descriptor.path);
      rebound.push(descriptor.path);
      // The native reader has already verified the exact subject projection for this evidence member.
      continue;
    }
    if (!draftCompanionVersions.has(descriptor.role) && descriptor.role !== "distributedSession") continue;
    if (changesNoteMembership) outside();
    let member = left.readMember(descriptor.path);
    const record = parseJson(member.copyBytes(), "round-trip") as ScoreObject;
    if (notes.changes.length && Array.isArray(record.reports) && record.reports.length) {
      const targetRecord = parseJson(right.readMember(descriptor.path).copyBytes(), "round-trip") as ScoreObject;
      if (descriptor.role !== "expression" || Object.hasOwn(targetRecord, "reports")) outside();
      member = await archiveCandidateExpressionReports(left, descriptor.path, member, record, limits);
      archivedExpressionReportPaths.push(descriptor.path);
    }
    if (notes.changes.length && Array.isArray(record.renderAlternatives) && record.renderAlternatives.length) outside();
    const expected = descriptor.role === "distributedSession"
      ? await rebindPreparedCandidateSession(left.score.original, right.score.original, member, limit)
      : rebindCandidateCompanion(member, record, before.score.sha256, scoreDigest, productionDigest, limit);
    if (!equalJson(await expected.identify(), await right.readMember(descriptor.path).identify())) outside();
    if (descriptor.sha256 !== target!.sha256) rebound.push(descriptor.path);
    descriptor.sha256 = target!.sha256;
    compared.add(descriptor.path);
  }
  before.score.sha256 = scoreDigest;
  if (!equalJson(before, after)) outside();
  for (const path of left.memberPaths) {
    if (!compared.has(path) && !equalJson(await left.readMember(path).identify(), await right.readMember(path).identify())) outside();
  }
  return Object.freeze({ scope: "draft-package-difference" as const, changes: notes.changes, rebound: Object.freeze(rebound),
    archivedExpressionReportPaths: Object.freeze(archivedExpressionReportPaths),
    outcome: verified.original, baseIdentity: await left.original.identify(), candidateIdentity: await right.original.identify() });
}

function rebindCandidateCompanion(member: ByteSequence, record: ScoreObject, oldDigest: string, scoreDigest: string,
  productionDigest: string | undefined, limit: number): ByteSequence {
  if (oldDigest !== scoreDigest && Array.isArray(record.hostExtensions) && record.hostExtensions.length) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Production host extensions require separate Score edit review.");
  }
  let output = oldDigest === scoreDigest ? member : replaceValidatedNestedString(member.copyBytes(), "score", "sha256", scoreDigest, limit);
  if (typeof record.productionSha256 === "string" && record.productionSha256 !== productionDigest) {
    if (productionDigest === undefined) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Missing candidate Production binding.");
    output = replaceValidatedNestedString(output.copyBytes(), null, "productionSha256", productionDigest, limit);
  }
  return output;
}

async function archiveCandidateExpressionReports(
  project: OstfpInspection<"6.0.0-draft.1">, path: string, member: ByteSequence, document: ScoreObject, limits: OstfpLimits,
) {
  const reject = () => { throw new DraftCandidateReportReissueError(path, ["reports"]); };
  const entry = project.history?.entries.find(row => row.id === project.history?.sourceHistoryId);
  if (!entry || entry.kind !== "project" || entry.formatVersion !== "1.4.0" ||
      !Array.isArray(document.reports) || !document.reports.length ||
      document.reports.some(row => !row || typeof row !== "object" || (row as ScoreObject).basis !== "authored-fixture")) {
    return reject();
  }
  const original = await inspectOstfp(project.readMember(entry.path).copyBytes(), limits);
  const manifest = parseJson(original.readMember("manifest.json").copyBytes()) as CandidateManifest;
  if (!manifest.documents.some(row => row.path === path && row.role === "expression")) return reject();
  const historical = parseJson(original.readMember(path).copyBytes(), "round-trip") as ScoreObject;
  if (!equalJson(historical.reports, document.reports)) return reject();
  return removeValidatedObjectField(member.copyBytes(), null, "reports", limits.maxExpandedBytes);
}

interface CandidateRenderDependency {
  readonly renderId: string;
  readonly documentPath: string;
  readonly pointer: string;
  readonly previousScoreSha256: string;
  readonly candidateScoreSha256: string;
  readonly outputAssetId: string;
  readonly outputIdentity: ArtifactIdentity;
}

async function inspectCandidateRenderDependencies(project: OstfpInspection<"6.0.0-draft.1">, path: string,
  record: ScoreObject, original: ArtifactIdentity, candidate: ArtifactIdentity) {
  if (equalJson(original, candidate)) return [];
  const model = record.audioModel as {
    sources: { id: string; assetId: string }[];
    renders?: { id: string; scoreSha256: string; output: { sourceId: string } }[];
  } | undefined;
  const sources = new Map(model?.sources.map(source => [source.id, source.assetId]));
  const dependencies: CandidateRenderDependency[] = [];
  for (const [index, render] of (model?.renders ?? []).entries()) {
    const outputAssetId = sources.get(render.output.sourceId)!;
    const output = project.resolveResource(path, "productionAsset", outputAssetId);
    dependencies.push(Object.freeze({ renderId: render.id, documentPath: path,
      pointer: "/audioModel/renders/" + index + "/scoreSha256", previousScoreSha256: render.scoreSha256,
      candidateScoreSha256: candidate.sha256, outputAssetId, outputIdentity: await output.identify() }));
  }
  return dependencies;
}

/** Inspect saved Render dependencies of a proposed Score without packaging a candidate. */
export async function inspectDraftCandidateRenderDependencies(source: Uint8Array, limits: OstfpLimits, proposedScore: Uint8Array) {
  const project = await inspectNativeOstfpDraft(source, limits);
  const score = inspectNativeCoreDraft(proposedScore, limits.maxExpandedBytes);
  const manifest = parseJson(project.readMember("manifest.json").copyBytes()) as CandidateManifest;
  const production = manifest.documents.find(document => document.role === "productionSession");
  const originalScoreIdentity = await project.score.original.identify();
  const candidateScoreIdentity = await score.original.identify();
  const dependencies = production === undefined ? [] : await inspectCandidateRenderDependencies(project, production.path,
    parseJson(project.readMember(production.path).copyBytes()) as ScoreObject, originalScoreIdentity, candidateScoreIdentity);
  return Object.freeze({ scope: "draft-candidate-render-dependencies" as const, original: project.original,
    originalIdentity: await project.original.identify(), originalScoreIdentity, candidateScoreIdentity,
    dependencies: Object.freeze(dependencies) });
}

type ReplacementRender = { id: string; scoreSha256: string; editPlanId: string; mode: string; stage: string;
  inputs: unknown; dataInputs?: unknown; coveredAudioRegionIds: unknown; output: { sourceId: string } };
type ReplacementModel = { renders?: ReplacementRender[]; editPlans?: { id: string }[]; sources: { id: string; assetId: string }[] };

function candidateRenderProduction(project: OstfpInspection<"6.0.0-draft.1">) {
  const manifest = parseJson(project.readMember("manifest.json").copyBytes()) as CandidateManifest;
  const production = manifest.documents.find(document => document.role === "productionSession");
  if (!production) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Render replacement requires Production.");
  const document = parseJson(project.readMember(production.path).copyBytes()) as { audioModel?: ReplacementModel };
  if (!document.audioModel) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Render replacement requires an Audio Model.");
  return { path: production.path, model: document.audioModel };
}

/** Check independently supplied replacement Render bindings without admitting a Note-only candidate. */
export async function verifyDraftCandidateRenderReplacement(
  source: Uint8Array, sourceLimits: OstfpLimits, candidate: Uint8Array, candidateLimits: OstfpLimits,
  proposedScore: Uint8Array, previousRenderId: string, replacementRenderId: string,
) {
  const base = await inspectNativeOstfpDraft(source, sourceLimits);
  const output = await inspectNativeOstfpDraft(candidate, candidateLimits);
  const proposed = inspectNativeCoreDraft(proposedScore, candidateLimits.maxExpandedBytes);
  const scoreIdentity = await output.score.original.identify();
  if (!equalJson(scoreIdentity, await proposed.original.identify()) || equalJson(scoreIdentity, await base.score.original.identify())) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Replacement must bind the exact changed Score.");
  }
  const before = candidateRenderProduction(base), after = candidateRenderProduction(output);
  const oldRenders = before.model.renders ?? [];
  const previous = oldRenders.find(render => render.id === previousRenderId);
  const replacement = after.model.renders?.find(render => render.id === replacementRenderId);
  if (!previous || !replacement) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Requested Render record is missing.");
  const oldPlan = before.model.editPlans?.find(plan => plan.id === previous.editPlanId);
  const newPlan = after.model.editPlans?.find(plan => plan.id === replacement.editPlanId);
  if (before.path !== after.path || oldRenders.some(render => render.id === replacementRenderId) ||
      replacement.mode !== previous.mode || replacement.stage !== previous.stage ||
      !oldPlan || !equalJson(oldPlan, newPlan) || !equalJson(previous.inputs, replacement.inputs) ||
      !equalJson(previous.dataInputs ?? [], replacement.dataInputs ?? []) ||
      !equalJson(previous.coveredAudioRegionIds, replacement.coveredAudioRegionIds)) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Replacement changes the Render's supported plan, inputs or covered scope.");
  }
  const assetId = after.model.sources.find(row => row.id === replacement.output.sourceId)!.assetId;
  const previousAssetId = before.model.sources.find(row => row.id === previous.output.sourceId)!.assetId;
  const outputIdentity = await output.resolveResource(after.path, "productionAsset", assetId).identify();
  const previousIdentity = await base.resolveResource(before.path, "productionAsset", previousAssetId).identify();
  if (assetId === previousAssetId || equalJson(previousIdentity, outputIdentity)) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Replacement requires distinct bound output asset identity and bytes.");
  }
  return Object.freeze({ scope: "draft-replacement-render-binding" as const, previousRenderId, replacementRenderId,
    documentPath: after.path, scoreIdentity, previousAssetId, previousIdentity, assetId, outputIdentity,
    sourceIdentity: await base.original.identify(), candidateIdentity: await output.original.identify() });
}

/** Verify a single replacement Render package delta and the exact bound generation outcome. */
export async function verifyDraftRenderReplacementPackageScope(
  base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits,
  request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number, previousRenderId: string, replacementRenderId: string,
) {
  const verified = await verifyDraftGenerationOutcome(base, output, limits, request, outcome, maxDocumentBytes);
  const notes = inspectNoteDifferences(verified);
  const left = verified.verifiedRequest.project, right = verified.outputProject;
  const binding = await verifyDraftCandidateRenderReplacement(left.original.copyBytes(), limits, right.original.copyBytes(), limits,
    right.score.original.copyBytes(), previousRenderId, replacementRenderId);
  const outside = () => { throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Candidate changes data outside the Render replacement package scope."); };
  if (!notes.changes.length || notes.changes.some(change => change.action !== "update") || left.scorePath !== right.scorePath) outside();
  const read = (project: typeof left, path: string) => parseJson(project.readMember(path).copyBytes(), "round-trip") as ScoreObject;
  const rows = (value: unknown) => value as ScoreObject[];
  const before = read(left, "manifest.json"), after = read(right, "manifest.json");
  const assetRows = rows(after.assets);
  const newAssetIndex = assetRows.findIndex(asset => asset.id === binding.assetId);
  if (newAssetIndex < 0) outside();
  const newAsset = assetRows.splice(newAssetIndex, 1)[0]!;
  if (left.memberPaths.includes(newAsset.path as string)) outside();
  const addedBindingIndex = rows(after.bindings).findIndex(row => row.assetId === binding.assetId && row.documentPath === binding.documentPath &&
    row.resourceKind === "productionAsset" && row.resourceId === binding.assetId);
  if (addedBindingIndex < 0) outside();
  rows(after.bindings).splice(addedBindingIndex, 1);
  const productionDescriptor = rows(after.documents).find(doc => doc.path === binding.documentPath)!;
  const productionDigest = productionDescriptor.sha256 as string;
  productionDescriptor.sha256 = rows(before.documents).find(doc => doc.path === binding.documentPath)!.sha256;
  const oldScoreDigest = (before.score as ScoreObject).sha256 as string;
  const permitted = new Set([left.scorePath, "manifest.json", binding.documentPath]);
  const rebound = [];
  for (const [index, original] of rows(before.documents).entries()) {
    if (original.role !== "expression" && original.role !== "dsp") continue;
    const candidate = rows(after.documents)[index];
    if (!candidate || candidate.path !== original.path || candidate.role !== original.role) outside();
    const path = original.path as string;
    const member = left.readMember(path);
    const document = read(left, path);
    if ([document.reports, document.renderAlternatives].some(value => Array.isArray(value) && value.length)) outside();
    const expected = rebindCandidateCompanion(member, document, oldScoreDigest, binding.scoreIdentity.sha256,
      productionDigest, limits.maxExpandedBytes);
    if (!equalJson(await expected.identify(), await right.readMember(path).identify())) outside();
    if (candidate!.sha256 !== original.sha256) rebound.push(path);
    candidate!.sha256 = original.sha256;
    permitted.add(path);
  }
  (after.score as ScoreObject).sha256 = oldScoreDigest;
  if (!equalJson(before, after)) outside();
  if (right.memberPaths.length !== left.memberPaths.length + 1 || !right.memberPaths.includes(newAsset!.path as string)) outside();
  for (const path of left.memberPaths) {
    if (!right.memberPaths.includes(path) ||
        (!permitted.has(path) && !equalJson(await left.readMember(path).identify(), await right.readMember(path).identify()))) outside();
  }
  const oldProduction = read(left, binding.documentPath), newProduction = read(right, binding.documentPath);
  (newProduction.score as ScoreObject).sha256 = (oldProduction.score as ScoreObject).sha256;
  const oldModel = oldProduction.audioModel as ScoreObject, newModel = newProduction.audioModel as ScoreObject;
  const oldRender = rows(oldModel.renders).find(row => row.id === previousRenderId)!;
  const newRender = rows(newModel.renders).find(row => row.id === replacementRenderId)!;
  const oldOutput = oldRender.output as ScoreObject, newOutput = newRender.output as ScoreObject;
  const sourceRows = rows(newModel.sources);
  const newSourceIndex = sourceRows.findIndex(row => row.id === newOutput.sourceId);
  if (newSourceIndex < 0 || rows(oldModel.sources).some(row => row.id === newOutput.sourceId)) outside();
  const [newSource] = sourceRows.splice(newSourceIndex, 1);
  const oldSource = rows(oldModel.sources).find(row => row.id === oldOutput.sourceId)!;
  if (!equalJson({ ...newSource, id: oldSource.id, assetId: oldSource.assetId, assetSha256: oldSource.assetSha256 }, oldSource)) outside();
  const candidateAssets = rows(newProduction.assets);
  const assetIndex = candidateAssets.findIndex(row => row.id === binding.assetId);
  if (assetIndex < 0) outside();
  const [candidateAsset] = candidateAssets.splice(assetIndex, 1);
  const oldAsset = rows(oldProduction.assets).find(row => row.id === binding.previousAssetId)!;
  const assetMetadata = ({ id, uri, sha256, byteLength, ...fields }: ScoreObject) => fields;
  if (!equalJson(assetMetadata(candidateAsset!), assetMetadata(oldAsset))) outside();
  for (const region of rows(newProduction.audioRegions)) {
    if ((oldRender.outputAudioRegionIds as string[]).includes(region.id as string) && region.sourceAssetId === binding.assetId) {
      region.sourceAssetId = binding.previousAssetId;
    }
  }
  newRender.id = oldRender.id;
  newRender.scoreSha256 = oldRender.scoreSha256;
  newOutput.sourceId = oldOutput.sourceId;
  if (!equalJson(oldProduction, newProduction)) outside();
  return Object.freeze({ binding, scope: "draft-render-replacement-package-difference" as const,
    changes: notes.changes, rebound: Object.freeze(rebound), outcomeIdentity: await verified.original.identify() });
}

export class DraftCandidateReportReissueError extends SdkError {
  readonly documentPath: string;
  readonly fields: readonly string[];

  constructor(documentPath: string, fields: readonly string[]) {
    super("SDK.UNSUPPORTED_FORMAT", "Candidate requires separate report reissuance at " + documentPath + ".");
    this.name = "DraftCandidateReportReissueError";
    this.documentPath = documentPath;
    this.fields = Object.freeze([...fields]);
  }
}

/** Package a proposed Score and verify its Note scope before returning the candidate. */
export async function authorDraftGenerationCandidate(
  base: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, proposedScore: Uint8Array,
  input: { contextId: string; outcomeId: string; maxDocumentBytes: number;
    evidenceIds?: Partial<Record<PackageEvidenceRole, string>>; archiveExpressionReports?: readonly string[] },
) {
  const verified = await verifyDraftGenerationRequest(base.project, limits, base.context, request, input.maxDocumentBytes);
  const project = verified.project;
  const limit = limits.maxExpandedBytes;
  const score = ByteSequence.capture(proposedScore, limit);
  const scoreIdentity = await score.identify();
  const originalManifest = project.readMember("manifest.json").copyBytes();
  const manifestValue = parseJson(originalManifest, "round-trip") as CandidateManifest;
  const evidence = manifestValue.documents.map((document, index) => ({ document, index }))
    .filter(({ document }) => document.family === packageEvidenceFamily);
  const evidenceIds = input.evidenceIds ?? {};
  const archivePaths = new Set(input.archiveExpressionReports ?? []);
  const occupiedIds = new Set(manifestValue.documents.map(document => document.id));
  for (const role of Object.keys(evidenceIds)) {
    if (!evidence.some(({ document }) => document.role === role)) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "No candidate evidence of role " + role + ".");
    }
  }
  for (const { document } of evidence) {
    const id = evidenceIds[document.role as PackageEvidenceRole];
    if (id === undefined) throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Candidate requires separate evidence reissuance at " + document.path + ".");
    if (occupiedIds.has(id)) throw new SdkError("SDK.INVALID_ARGUMENT", "Candidate evidence IDs must be new and unique.");
    occupiedIds.add(id);
  }
  let manifest = replaceValidatedNestedString(originalManifest, "score", "sha256", scoreIdentity.sha256, limit);
  const companions = manifestValue.documents.map((descriptor, index) => ({ ...descriptor, index }))
    .filter(item => draftCompanionVersions.has(item.role) || item.role === "distributedSession")
    .sort((a, b) => Number(b.role === "productionSession") - Number(a.role === "productionSession"));
  const rewritten = new Map<string, ByteSequence>();
  let productionIdentity: ArtifactIdentity | undefined;
  const originalScoreIdentity = await project.score.original.identify();
  for (const { path, role, index } of companions) {
    let member = project.readMember(path);
    const record = parseJson(member.copyBytes(), "round-trip") as ScoreObject;
    const dependencies = role === "productionSession"
      ? await inspectCandidateRenderDependencies(project, path, record, originalScoreIdentity, scoreIdentity) : [];
    if (dependencies.length) {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Candidate requires new Render evidence at " + path + ": " +
        dependencies.map(item => item.renderId).join(", ") + ".");
    }
    if (scoreIdentity.sha256 !== manifestValue.score.sha256) {
      const fields = ["reports", "renderAlternatives"].filter(field => {
        const value = record[field];
        return Array.isArray(value) && value.length > 0;
      });
      if (role === "expression" && fields.length === 1 && fields[0] === "reports" && archivePaths.delete(path)) {
        member = await archiveCandidateExpressionReports(project, path, member, record, limits);
      } else if (fields.length) throw new DraftCandidateReportReissueError(path, fields);
    }
    const document = role === "distributedSession"
      ? await rebindPreparedCandidateSession(project.score.original, score, member, limit)
      : rebindCandidateCompanion(member, record, manifestValue.score.sha256, scoreIdentity.sha256, productionIdentity?.sha256, limit);
    const identity = await document.identify();
    if (role === "productionSession") productionIdentity = identity;
    manifest = replaceValidatedNestedString(manifest.copyBytes(), "documents", "sha256", identity.sha256, limit, index);
    rewritten.set(path, document);
  }
  if (archivePaths.size) throw new SdkError("SDK.INVALID_ARGUMENT", "No candidate Expression reports to archive at the selected paths.");
  const subject = parseJson(manifest.copyBytes(), "round-trip") as CandidateManifest;
  const encode = (value: object) => ByteSequence.capture(new TextEncoder().encode(JSON.stringify(value)), input.maxDocumentBytes);
  for (const { document, index } of evidence) {
    const role = document.role as PackageEvidenceRole;
    const id = evidenceIds[role]!;
    const content = encode(buildPackageEvidence(subject, role, id));
    manifest = replaceValidatedNestedString(manifest.copyBytes(), "documents", "id", id, limit, index);
    manifest = replaceValidatedNestedString(manifest.copyBytes(), "documents", "sha256", (await content.identify()).sha256, limit, index);
    rewritten.set(document.path, content);
  }
  const reserved = new Set(["mimetype", "manifest.json", project.scorePath]);
  const trailing = project.memberPaths.filter(path => !reserved.has(path))
    .map(path => [path, rewritten.get(path) ?? project.readMember(path)] as const);
  const candidate = writeStoredOstfp(project.scorePath, project.readMember("mimetype"), manifest, score, trailing, limits);
  const candidateBytes = candidate.copyBytes();
  const context = encode(await authorDraftEvidence(candidateBytes, limits, { kind: "generation-context", id: input.contextId }));
  const artifacts = { project: candidateBytes, context: context.copyBytes() };
  const requestBytes = verified.original.copyBytes();
  const outcome = encode(await authorDraftGenerationOutcome(base, artifacts, limits, requestBytes, input.maxDocumentBytes, input.outcomeId));
  const verification = await verifyDraftGenerationPackageScope(base, artifacts, limits, requestBytes, outcome.copyBytes(), input.maxDocumentBytes);
  if (!verification.changes.length) throw new SdkError("SDK.INVALID_ARGUMENT", "A candidate must contain a supported Note change.");
  return Object.freeze({ candidate, context, outcome, verification });
}
