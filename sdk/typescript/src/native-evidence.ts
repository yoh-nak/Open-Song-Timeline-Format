import { ByteSequence, type ArtifactIdentity } from "./index.js";
import { SdkError } from "./errors.js";
import { inspectNativeOstfpDraft } from "./package.js";
import type { OstfpLimits } from "./zip.js";
import { equalJson, parseJson } from "./json.js";

export interface DraftEvidenceInput {
  readonly kind: "generation-context" | "reproducibility-claim";
  readonly id: string;
  readonly historyId?: string;
}

/** Author a binding to an exact draft artifact without executing a request or making an observation. */
export async function authorDraftEvidence(source: Uint8Array, limits: OstfpLimits, input: DraftEvidenceInput) {
  return (await buildDraftEvidence(source, limits, input)).binding;
}

async function buildDraftEvidence(source: Uint8Array, limits: OstfpLimits, input: DraftEvidenceInput) {
  const { kind, id, historyId } = input;
  if ((kind !== "generation-context" && kind !== "reproducibility-claim") || typeof id !== "string" ||
      !/^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$(?![\s\S])/u.test(id)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a supported draft evidence kind and ID.");
  }
  const project = await inspectNativeOstfpDraft(source, limits);
  let historicalSource: Readonly<{ id: string; artifact: ArtifactIdentity }> | undefined;
  if (historyId !== undefined) {
    const entry = project.history?.entries.find(item => item.id === historyId && item.kind === "project");
    if (!entry) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Expected a project history entry for the historical source.");
    historicalSource = Object.freeze({ id: entry.id, artifact: Object.freeze({ sha256: entry.sha256, byteLength: entry.byteLength }) });
  }
  const binding = Object.freeze({
    profile: "OSTF-Draft-Evidence" as const, profileVersion: "0.1.0-draft.1" as const, kind, id,
    subject: Object.freeze({
      packageVersion: "2.0.0-draft.1" as const, artifact: await project.original.identify(),
      score: await project.score.original.identify(),
    }),
    ...(kind === "reproducibility-claim" ? { assertion: "unknown" as const } : {}),
    ...(historicalSource === undefined ? {} : { historicalSource }),
  });
  return { binding, project };
}

/** Verify a bounded external JSON binding against the exact draft package it claims. */
export async function verifyDraftEvidence(
  source: Uint8Array, limits: OstfpLimits, evidence: Uint8Array, maxEvidenceBytes: number,
) {
  const original = ByteSequence.capture(evidence, maxEvidenceBytes);
  const parsed = parseJson(original.copyBytes(), "round-trip");
  if (parsed === null || typeof parsed !== "object" || Array.isArray(parsed)) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a draft evidence object.");
  }
  const record = parsed as Record<string, unknown>;
  const { kind, id, historicalSource } = record;
  if (record.profile !== "OSTF-Draft-Evidence" || record.profileVersion !== "0.1.0-draft.1" ||
      (kind !== "generation-context" && kind !== "reproducibility-claim") || typeof id !== "string" ||
      (historicalSource !== undefined && (historicalSource === null || typeof historicalSource !== "object" ||
        Array.isArray(historicalSource) || typeof (historicalSource as { id?: unknown }).id !== "string"))) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid draft evidence discriminator or history reference.");
  }
  const historyId = (historicalSource as { id: string } | undefined)?.id;
  const { binding, project } = await buildDraftEvidence(source, limits, { kind, id, ...(historyId === undefined ? {} : { historyId }) });
  if (!equalJson(record, binding)) throw new SdkError("SDK.STALE_ARTIFACT", "Draft evidence does not match the supported binding for this package.");
  return Object.freeze({ original, binding, project });
}
