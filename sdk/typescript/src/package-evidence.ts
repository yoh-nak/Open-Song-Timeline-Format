import { SdkError } from "./errors.js";
import { equalJson, parseJson } from "./json.js";
import type { ByteSequence } from "./index.js";

export const packageEvidenceFamily = "OSTF-Draft-Package-Evidence";
export const packageEvidenceVersion = "0.1.0-draft.1";
export type PackageEvidenceRole = "generation" | "reproducibility";
type ManifestValue = Record<string, unknown> & { documents: Record<string, unknown>[] };

export function buildPackageEvidence(manifest: Record<string, unknown>, role: PackageEvidenceRole, id: string) {
  if ((role !== "generation" && role !== "reproducibility") || typeof id !== "string" ||
      !/^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$(?![\s\S])/u.test(id)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Invalid package evidence role or ID.");
  }
  const { documents, ...fields } = manifest as ManifestValue;
  const subject = { ...fields, documents: documents.filter(document => document.family !== packageEvidenceFamily) };
  return { profile: packageEvidenceFamily, profileVersion: packageEvidenceVersion,
    kind: role === "generation" ? "generation-context" : "reproducibility-claim", id, subject,
    ...(role === "reproducibility" ? { assertion: "unknown" } : {}) };
}

export function verifyPackageEvidenceMember(manifest: Record<string, unknown>, role: PackageEvidenceRole, id: string, member: ByteSequence) {
  const value = parseJson(member.copyBytes(), "round-trip") as Record<string, unknown> | null;
  if (value?.profile !== packageEvidenceFamily || value.profileVersion !== packageEvidenceVersion) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a draft package evidence profile and version.");
  }
  if (!equalJson(value, buildPackageEvidence(manifest, role, id))) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Package evidence does not match its declared active subject.");
  }
}
