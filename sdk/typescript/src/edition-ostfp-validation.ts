import { SdkError } from "./errors.js";
import type { Diagnostic } from "./errors.js";
import type { CoreInspection } from "./core.js";
import { ByteSequence } from "./index.js";
import type { ArtifactIdentity } from "./index.js";
import { inspectEditionGenerationContext } from "./generation_exchange.js";
import { validateReproducibilityGraph } from "./implementation-profile.js";
import { parseJson } from "./json.js";
import { inspectOstfpHostInventory } from "./ostfp-host-inventory.js";
import { inspectEditionOstfpForValidation, CompanionProfileError, ExternalAssetError, ManifestBindingError, MemberDeclarationError, MemberIdentityError } from "./package.js";
import type { OstfpInspection } from "./package.js";
import { inspectCoreTakeGroups } from "./validation.js";
import type { OstfpLimits } from "./zip.js";

/** Result and available locations from the bounded 6.0 package checks. */
export interface EditionOstfpValidationReport {
  readonly project: OstfpInspection<"6.0.0"> | null;
  readonly diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string }>[];
  readonly error: Readonly<Diagnostic> | null;
  readonly errorMemberPath: string | null;
  readonly errorPointer: string | null;
  /** Identifies the resource, asset or document named by the primary error, when available. */
  readonly errorTargetId?: string;
}

/** Check a 6.0 OSTFP's bound members, Take Groups, Generation Context and Reproducibility graph. */
export async function validateEditionOstfp(
  source: Uint8Array, limits: OstfpLimits,
  externalAssets?: ReadonlyMap<string, Uint8Array>,
): Promise<EditionOstfpValidationReport> {
  const { report } = await validateCapturedEditionOstfp(source, limits, externalAssets);
  return report;
}

async function validateCapturedEditionOstfp(
  source: Uint8Array | ByteSequence, limits: OstfpLimits,
  externalAssets?: ReadonlyMap<string, Uint8Array>,
  externalFindings?: ExternalAssetError[],
  reportVersions?: (packageVersion: string, scoreVersion: string) => void,
  reportScore?: (path: string, score: CoreInspection<"6.0.0">, sha256: string) => void,
): Promise<{ report: EditionOstfpValidationReport; manifestPointer?: string }> {
  let project: EditionOstfpValidationReport["project"] = null;
  let memberPath: string | null = null;
  const diagnostics: Array<EditionOstfpValidationReport["diagnostics"][number]> = [];
  function reportGraph(path: string, data: ByteSequence): void {
    const graph = validateReproducibilityGraph(data.copyBytes(), limits.maxExpandedBytes, 32);
    for (const { code, pointer } of graph.findings) {
      diagnostics.push(Object.freeze({ memberPath: path, pointer, keyword: code }));
    }
    if (graph.truncated) diagnostics.push(Object.freeze({ memberPath: path, pointer: "", keyword: "SDK.RESOURCE_LIMIT" }));
  }
  try {
    const original = source instanceof ByteSequence ? source : ByteSequence.capture(source, limits.maxArchiveBytes);
    project = await inspectEditionOstfpForValidation(original, limits, (path, reproducibility) => {
      memberPath = path;
      if (path !== null && reproducibility !== undefined) {
        try {
          reportGraph(path, reproducibility);
        } catch (error) {
          // Keep the package reader's original rejection if the graph cannot be inspected.
          if (!(error instanceof SdkError)) throw error;
        }
      }
    }, externalAssets, externalFindings, reportVersions, reportScore);
    memberPath = project.scorePath;
    for (const { code, pointer } of inspectCoreTakeGroups(project.score, 100000).diagnostics) {
      diagnostics.push(Object.freeze({ memberPath, pointer, keyword: code }));
    }
    memberPath = "manifest.json";
    const manifest = parseJson(project.readMember(memberPath).copyBytes()) as {
      documents: Array<{ role: string; family: string; path: string }>;
    };
    for (const doc of manifest.documents) {
      memberPath = doc.path;
      if (doc.role === "generation" && doc.family === "OSTF-Generative-Music") {
        const context = await inspectEditionGenerationContext(project, limits);
        for (const { code, pointer } of context.diagnostics) {
          diagnostics.push(Object.freeze({ memberPath, pointer, keyword: code }));
        }
      }
      if (doc.role === "reproducibility" && doc.family === "OSTF-Reproducibility") {
        reportGraph(memberPath, project.readMember(memberPath));
      }
    }
  } catch (error) {
    if (!(error instanceof SdkError)) throw error;
    // Preflight can continue through the asset declarations while retaining the reader's first refusal.
    const rejected = externalFindings?.[0] ?? error;
    const external = rejected instanceof ExternalAssetError ? rejected : undefined;
    const companion = rejected instanceof CompanionProfileError ? rejected : undefined;
    const binding = rejected instanceof ManifestBindingError ? rejected : undefined;
    const member = rejected instanceof MemberDeclarationError ? rejected : undefined;
    const identity = rejected instanceof MemberIdentityError ? rejected : undefined;
    const targetId = external?.assetId ?? binding?.resourceId ?? companion?.documentId ?? member?.targetId ?? identity?.targetId;
    return { report: Object.freeze({ project, diagnostics: Object.freeze(diagnostics), error: rejected.diagnostic,
      errorMemberPath: external || binding || member ? "manifest.json" : companion?.memberPath ?? memberPath,
      errorPointer: rejected.pointer ?? null, ...(targetId === undefined ? {} : { errorTargetId: targetId }) }),
      ...(identity === undefined ? {} : { manifestPointer: identity.manifestPointer }) };
  }
  return { report: Object.freeze({ project, diagnostics: Object.freeze(diagnostics), error: null,
    errorMemberPath: null, errorPointer: null }) };
}

type Operation = Readonly<{ status: "ready" | "blocked" | "requires-check"; reason: string }>;
type Finding = Readonly<{ code: string; cause: string; memberPath?: string; pointer?: string; targetId?: string;
  manifestPointer?: string }>;

/** Portable opening assessment. Preview concerns saved retained audio only. */
export interface EditionOstfpPreflight {
  readonly version: 1;
  readonly originalIdentity: ArtifactIdentity | null;
  /** Version pair claimed by the Manifest. This does not imply support or verification. */
  readonly declaredVersions: Readonly<{ package: string; score: string }> | null;
  readonly documentVersions: Readonly<{
    package: string;
    score: string;
    documents: readonly Readonly<{ path: string; family: string; version: string }>[];
  }> | null;
  /** Separately verified Score metadata, present only when explicitly requested. */
  readonly scoreOverview?: Readonly<{
    memberPath: string;
    version: "6.0.0";
    title: string;
    ppq: number;
    identity: Readonly<ArtifactIdentity>;
  }> | null;
  /** Assets whose supplied bytes matched a Manifest declaration, in declaration order. */
  readonly verifiedExternalAssets?: readonly Readonly<{
    id: string; pointer: string; identity: Readonly<ArtifactIdentity>;
  }>[];
  readonly operations: Readonly<Record<"read" | "preserve" | "edit" | "preview" | "offlineRender" | "realTime", Operation> &
    { readScore?: Operation }>;
  readonly retainedAudioCandidates: readonly Readonly<{
    id: string;
    deviceId: string;
    graphId: string;
    assetId: string;
    assetStatus: string;
    savedRegionIds: readonly string[];
    relationship: string | null;
    issues: readonly string[];
  }>[];
  readonly findings: readonly Finding[];
}

/** Assess opening and exact input retention. Opt in to a separately verified Score overview. */
export async function preflightEditionOstfp(
  source: Uint8Array, limits: OstfpLimits, externalAssets?: ReadonlyMap<string, Uint8Array>,
  options: Readonly<{ includeScoreOverview?: boolean; expectedArchiveSha256?: string }> = {},
): Promise<EditionOstfpPreflight> {
  const { expectedArchiveSha256 } = options;
  if (expectedArchiveSha256 !== undefined && (typeof expectedArchiveSha256 !== "string" ||
      expectedArchiveSha256.length !== 64 || !/^[0-9a-f]{64}$/u.test(expectedArchiveSha256))) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a lowercase SHA-256 archive pin.", "/expectedArchiveSha256");
  }
  const findings: Finding[] = [];
  const verifiedExternalAssets: Array<NonNullable<EditionOstfpPreflight["verifiedExternalAssets"]>[number]> = [];
  let snapshot: ByteSequence | null = null;
  let report: EditionOstfpValidationReport | null = null;
  let declaredVersions: EditionOstfpPreflight["declaredVersions"] = null;
  let scoreOverview: NonNullable<EditionOstfpPreflight["scoreOverview"]> | null = null;
  const includeScoreOverview = options.includeScoreOverview === true;
  try {
    snapshot = ByteSequence.capture(source, limits.maxArchiveBytes);
  } catch (error) {
    if (!(error instanceof SdkError)) throw error;
    findings.push({ code: error.diagnostic.code, cause: error.diagnostic.message });
  }
  const reviewedIdentity = snapshot !== null && expectedArchiveSha256 !== undefined
    ? await snapshot.identify() : null;
  const staleArchive = reviewedIdentity !== null && reviewedIdentity.sha256 !== expectedArchiveSha256;
  if (staleArchive) {
    findings.push({ code: "SDK.STALE_ARTIFACT", targetId: "archive", pointer: "/originalIdentity/sha256",
      cause: "The archive changed since the previous assessment." });
  } else if (snapshot !== null) {
    const externalFindings: ExternalAssetError[] = [];
    const validation = await validateCapturedEditionOstfp(snapshot, limits, externalAssets, externalFindings,
      (packageVersion, scoreVersion) => { declaredVersions = { package: packageVersion, score: scoreVersion }; },
      includeScoreOverview ? (memberPath, score, sha256) => {
        scoreOverview = { memberPath, version: score.version, title: score.title, ppq: score.ppq,
          identity: { byteLength: score.original.byteLength, sha256 } };
      } : undefined);
    report = validation.report;
    if (report.error !== null) {
      findings.push({
        code: report.error.code, cause: report.error.message,
        ...(report.errorMemberPath === null ? {} : { memberPath: report.errorMemberPath }),
        ...(report.errorPointer === null ? {} : { pointer: report.errorPointer }),
        ...(report.errorTargetId === undefined ? {} : { targetId: report.errorTargetId }),
        ...(validation.manifestPointer === undefined ? {} : { manifestPointer: validation.manifestPointer }),
      });
    }
    for (const error of externalFindings.slice(1)) {
      findings.push({ code: error.diagnostic.code, cause: error.diagnostic.message, memberPath: "manifest.json",
        ...(error.pointer === undefined ? {} : { pointer: error.pointer }), targetId: error.assetId });
    }
    for (const item of report.diagnostics) {
      findings.push({ code: item.keyword, cause: "The bounded edition validator reported a finding.",
        memberPath: item.memberPath, pointer: item.pointer });
    }
  }

  const project = report?.error === null ? report.project : null;
  let documentVersions: EditionOstfpPreflight["documentVersions"] = null;
  let retainedAudioCandidates: EditionOstfpPreflight["retainedAudioCandidates"] = [];
  if (project !== null) {
    const inventory = await inspectOstfpHostInventory(project);
    documentVersions = {
      package: inventory.packageVersion, score: inventory.score.version,
      documents: inventory.documents.map(({ path, family, version }) => ({ path, family, version })),
    };
    const unresolvedAssets = new Set(project.unresolvedExternalAssetIds);
    for (const [index, { id: targetId }] of inventory.externalAssets.entries()) {
      const pointer = `/externalAssets/${index}`;
      if (unresolvedAssets.has(targetId)) {
        findings.push({ code: "unresolved-external-asset", cause: "The external asset was not supplied.",
          targetId, memberPath: "manifest.json", pointer });
      } else if (project.resolveExternalAsset !== undefined) {
        const identity = await project.resolveExternalAsset(targetId).identify();
        verifiedExternalAssets.push({ id: targetId, pointer, identity });
      }
    }
    const requiredOpaquePaths = new Set(project.requiredOpaqueDocumentPaths);
    for (const [index, { id, path }] of inventory.documents.entries()) {
      if (requiredOpaquePaths.has(path)) {
        findings.push({ code: "opaque-required-document", cause: "A required companion has no semantic reader.",
          memberPath: path, manifestPointer: `/documents/${index}/required`, targetId: id });
      }
    }
    for (const { documentPath, resourceId } of project.unboundResources) {
      findings.push({ code: "unbound-resource", cause: "The document resource has no local package binding.",
        memberPath: documentPath, targetId: resourceId });
    }
    retainedAudioCandidates = (project.storedRenderers?.alternatives ?? []).map(
      ({ id, deviceId, graphId, assetId, assetStatus, savedRegionIds, relationship, issues }) => ({
        id, deviceId, graphId, assetId, assetStatus, savedRegionIds, relationship: relationship ?? null, issues,
      }),
    );
  }

  const operation = (status: Operation["status"], reason: string): Operation => ({ status, reason });
  const blockedReason = staleArchive ? "archive-review-required" : "edition-unreadable";
  const later = (reason: string) => project === null
    ? operation("blocked", blockedReason) : operation("requires-check",
      project.requiredOpaqueDocumentPaths.length ? "required-companion-semantics-required" : reason);
  const hasRetainedAudio = retainedAudioCandidates.some(
    row => row.assetStatus === "bound" && row.savedRegionIds.length > 0 && row.issues.length === 0,
  );
  return {
    version: 1,
    originalIdentity: reviewedIdentity ?? (snapshot === null ? null : await snapshot.identify()),
    declaredVersions,
    documentVersions,
    ...(includeScoreOverview ? { scoreOverview } : {}),
    operations: {
      read: project === null ? operation("blocked", blockedReason) : operation("ready", "bounded-edition-read"),
      ...(includeScoreOverview ? { readScore: scoreOverview === null ? operation("blocked", blockedReason)
        : operation("ready", "bounded-score-overview") } : {}),
      preserve: snapshot === null ? operation("blocked", "input-not-captured") : operation("ready", "exact-original-bytes"),
      edit: later("edit-scope-and-dependencies-required"),
      preview: project !== null && !hasRetainedAudio ? operation("blocked", "no-bound-retained-audio-candidate")
        : later("retained-audio-subjects-and-decoder-required"),
      offlineRender: later("render-invocation-and-resources-required"),
      realTime: later("runtime-abi-and-host-evidence-required"),
    },
    retainedAudioCandidates,
    ...(verifiedExternalAssets.length ? { verifiedExternalAssets } : {}),
    findings,
  };
}
