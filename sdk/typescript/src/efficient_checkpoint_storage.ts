import { SdkError } from "./errors.js";
import type { ByteSequence } from "./index.js";

export interface EfficientCheckpointRecord {
  /** Storage-generated revision, never reused within the namespace. */
  readonly revision: string;
  readonly bytes: ByteSequence;
}

export interface EfficientCheckpointStorage {
  read(namespace: string): Promise<EfficientCheckpointRecord | undefined>;
  /** Atomically compare the revision and durably replace the full checkpoint. */
  replace(namespace: string, expectedRevision: string | undefined, bytes: ByteSequence):
    Promise<{ readonly state: "saved"; readonly revision: string } | { readonly state: "conflict" }>;
}

export type EfficientCheckpointWrite =
  | Readonly<{ state: "saved"; revision: string; reconciled: boolean }>
  | Readonly<{ state: "conflict" }>
  | Readonly<{ state: "unknown" }>;

/** Never resubmits a write after an uncertain transport/storage failure. */
export async function saveEfficientCheckpoint(
  storage: EfficientCheckpointStorage, namespace: string, expectedRevision: string | undefined,
  bytes: ByteSequence, maxBytes: number,
): Promise<EfficientCheckpointWrite> {
  if (typeof namespace !== "string" || !namespace ||
      (expectedRevision !== undefined && (typeof expectedRevision !== "string" || !expectedRevision)) ||
      !Number.isSafeInteger(maxBytes) || maxBytes < 0) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a namespace, valid optional revision and byte limit.");
  }
  if (bytes.byteLength > maxBytes) throw new SdkError("SDK.RESOURCE_LIMIT", "Checkpoint exceeds storage byte limit.");
  const expected = await bytes.identify();
  try {
    const written = await storage.replace(namespace, expectedRevision, bytes);
    if (written.state === "conflict") return Object.freeze({ state: "conflict" });
    if (written.state === "saved") {
      const { revision } = written;
      if (typeof revision === "string" && revision && revision !== expectedRevision) {
        return Object.freeze({ state: "saved", revision, reconciled: false });
      }
    }
  } catch {
    // A failure may have occurred after the storage transaction committed.
  }
  try {
    const read = await storage.read(namespace);
    if (read) {
      const { revision, bytes: storedBytes } = read;
      if (typeof revision === "string" && revision && revision !== expectedRevision &&
          storedBytes.byteLength === expected.byteLength && (await storedBytes.identify()).sha256 === expected.sha256) {
        return Object.freeze({ state: "saved", revision, reconciled: true });
      }
    }
  } catch {
    // No reliable evidence of either outcome is available.
  }
  return Object.freeze({ state: "unknown" });
}
