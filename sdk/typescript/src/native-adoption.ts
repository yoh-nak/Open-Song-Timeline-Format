import { ByteSequence, SdkError, type ArtifactIdentity } from "./index.js";
import { saveEfficientCheckpoint, type EfficientCheckpointStorage } from "./efficient_checkpoint_storage.js";
import { equalJson, parseJson } from "./json.js";
import { verifyDraftGenerationPackageScope, verifyDraftRenderReplacementPackageScope, type DraftGenerationArtifacts } from "./native-generation.js";
import { inspectNativeOstfpDraft } from "./package.js";
import type { OstfpLimits } from "./zip.js";
import { verifyDraftDspFallbackReplacement } from "./dsp-fallback-replacement.js";

type AdoptionReceipt = {
  id: string;
  base: ArtifactIdentity;
  candidate: ArtifactIdentity;
} & (
  { outcome: ArtifactIdentity; renderReplacement?: Readonly<{ previousRenderId: string; replacementRenderId: string }>;
    dspFallbackReplacement?: never } |
  { outcome?: never; renderReplacement?: never; dspFallbackReplacement: Readonly<{ alternativeId: string }> }
);

function checkpoint(project: ByteSequence, receipts: readonly AdoptionReceipt[], maxBytes: number) {
  const header = new TextEncoder().encode(JSON.stringify({ format: "OSTF-Draft-Adoption-1", receipts }));
  const length = 4 + header.length + project.byteLength;
  if (!Number.isSafeInteger(maxBytes) || maxBytes < 0 || length > maxBytes || header.length > 0xffffffff) {
    throw new SdkError("SDK.RESOURCE_LIMIT", "Draft adoption checkpoint exceeds its byte limit.");
  }
  const bytes = new Uint8Array(length);
  new DataView(bytes.buffer).setUint32(0, header.length);
  bytes.set(header, 4);
  bytes.set(project.copyBytes(), 4 + header.length);
  return ByteSequence.capture(bytes, maxBytes);
}

export async function readDraftAdoption(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number) {
  if (typeof namespace !== "string" || !namespace || !Number.isSafeInteger(maxBytes) || maxBytes < 0) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected adoption namespace and byte limit.");
  }
  const row = await storage.read(namespace);
  if (!row) return undefined;
  if (row.bytes.byteLength > maxBytes) throw new SdkError("SDK.RESOURCE_LIMIT", "Draft adoption checkpoint exceeds its byte limit.");
  const bytes = row.bytes.copyBytes();
  const invalid = () => new SdkError("SDK.INVALID_STRUCTURE", "Invalid draft adoption checkpoint.");
  if (bytes.length < 5) throw invalid();
  const end = 4 + new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength).getUint32(0);
  if (end >= bytes.length) throw invalid();
  const value = parseJson(bytes.subarray(4, end), "round-trip") as { format?: string; receipts?: AdoptionReceipt[] } | null;
  if (value?.format !== "OSTF-Draft-Adoption-1" || !Array.isArray(value.receipts)) throw invalid();
  const ids = new Set<string>();
  for (const receipt of value.receipts) {
    if (!receipt || typeof receipt.id !== "string" || !receipt.id || ids.has(receipt.id)) throw invalid();
    ids.add(receipt.id);
  }
  return { revision: row.revision, project: ByteSequence.capture(bytes.subarray(end), maxBytes), receipts: value.receipts };
}

export async function initializeDraftAdoption(storage: EfficientCheckpointStorage, namespace: string,
  project: Uint8Array, limits: OstfpLimits, maxBytes: number) {
  const inspected = await inspectNativeOstfpDraft(project, limits);
  return saveEfficientCheckpoint(storage, namespace, undefined, checkpoint(inspected.original, [], maxBytes), maxBytes);
}

export async function adoptDraftGenerationCandidate(
  storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, adoptionId: string,
  base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits,
  request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number,
) {
  validateAdoptionId(adoptionId);
  const candidate = ByteSequence.capture(output.project, limits.maxArchiveBytes);
  const verified = await verifyDraftGenerationPackageScope(base, { project: candidate.copyBytes(), context: output.context },
    limits, request, outcome, maxDocumentBytes);
  const receipt = Object.freeze({ id: adoptionId, base: verified.baseIdentity, candidate: verified.candidateIdentity,
    outcome: await verified.outcome.identify() });
  return publishAdoption(storage, namespace, maxBytes, candidate, receipt);
}

/** Explicit adoption for a package with a verified single-Render replacement. */
export async function adoptDraftRenderReplacementCandidate(
  storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, adoptionId: string,
  base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits,
  request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number, previousRenderId: string, replacementRenderId: string,
) {
  validateAdoptionId(adoptionId);
  const candidate = ByteSequence.capture(output.project, limits.maxArchiveBytes);
  const verified = await verifyDraftRenderReplacementPackageScope(base, { project: candidate.copyBytes(), context: output.context },
    limits, request, outcome, maxDocumentBytes, previousRenderId, replacementRenderId);
  const receipt = Object.freeze({ id: adoptionId, base: verified.binding.sourceIdentity,
    candidate: verified.binding.candidateIdentity, outcome: verified.outcomeIdentity,
    renderReplacement: Object.freeze({ previousRenderId, replacementRenderId }) });
  return publishAdoption(storage, namespace, maxBytes, candidate, receipt);
}

/** Atomically adopt a verified Portable DSP fallback replacement and record its receipt. */
export async function adoptDraftDspFallbackReplacement(
  storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, adoptionId: string,
  source: Uint8Array, expected: ArtifactIdentity, candidate: Uint8Array, limits: OstfpLimits, alternativeId: string,
) {
  validateAdoptionId(adoptionId);
  const verified = await verifyDraftDspFallbackReplacement(source, expected, candidate, limits, alternativeId);
  const receipt = Object.freeze({
    id: adoptionId, base: verified.baseIdentity, candidate: await verified.output.identify(),
    dspFallbackReplacement: Object.freeze({ alternativeId: verified.alternativeId }),
  });
  return publishAdoption(storage, namespace, maxBytes, verified.output, receipt);
}

function validateAdoptionId(adoptionId: string) {
  if (typeof adoptionId !== "string" || !/^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$(?![\s\S])/u.test(adoptionId)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Invalid draft adoption ID.");
  }
}

async function publishAdoption(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number,
  candidate: ByteSequence, receipt: AdoptionReceipt) {
  const replay = (row: Awaited<ReturnType<typeof readDraftAdoption>>) => {
    const existing = row?.receipts.find(item => item.id === receipt.id);
    if (!existing) return undefined;
    if (!equalJson(existing, receipt)) throw new SdkError("SDK.IDEMPOTENCY_CONFLICT", "Draft adoption ID already binds different artifacts.");
    return Object.freeze({ state: "adopted" as const, receipt, replayed: true });
  };
  const current = await readDraftAdoption(storage, namespace, maxBytes);
  const repeated = replay(current);
  if (repeated) return repeated;
  if (!current || !equalJson(await current.project.identify(), receipt.base)) return Object.freeze({ state: "conflict" as const });
  const result = await saveEfficientCheckpoint(storage, namespace, current.revision,
    checkpoint(candidate, [...current.receipts, receipt], maxBytes), maxBytes);
  if (result.state === "saved") return Object.freeze({ state: "adopted" as const, receipt, replayed: false });
  if (result.state === "conflict") return replay(await readDraftAdoption(storage, namespace, maxBytes)) ?? result;
  return result;
}
