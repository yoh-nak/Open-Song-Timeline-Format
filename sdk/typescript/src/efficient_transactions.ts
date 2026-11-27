import { SdkError } from "./errors.js";
import { parseJson } from "./json.js";
import { efficientDiagnosticCodes } from "./efficient_exchange.js";
import { ByteSequence } from "./index.js";
import type { ArtifactIdentity } from "./index.js";
import type { checkEfficientProposalResources, inspectEfficientProposal } from "./efficient_exchange.js";

type Proposal = Awaited<ReturnType<typeof inspectEfficientProposal>>;
type Preflight = Awaited<ReturnType<typeof checkEfficientProposalResources>>;
type Phase = "waiting-resources" | "awaiting-host" | "ready" | "rejected" | "discarded" | "expired" | "applied";

export interface EfficientTransactionSnapshot {
  readonly transactionId: string;
  readonly proposal: Readonly<ArtifactIdentity>;
  readonly sequence: number;
  /** Local phase; awaiting-host is not a wire protocol state. */
  readonly phase: Phase;
  readonly missingBlobs: readonly Readonly<ArtifactIdentity>[];
  readonly reason?: string;
}

function sameIdentity(a: Readonly<ArtifactIdentity>, b: Readonly<ArtifactIdentity>): boolean {
  return a.sha256 === b.sha256 && a.byteLength === b.byteLength;
}

function sameMissing(a: readonly Readonly<ArtifactIdentity>[], b: readonly Readonly<ArtifactIdentity>[]): boolean {
  return a.length === b.length && a.every((item, i) => sameIdentity(item, b[i]!));
}

/** Local retention for one authenticated caller/service namespace supplied by the host. */
export class EfficientTransactionStore {
  readonly #records = new Map<string, EfficientTransactionSnapshot>();
  readonly #keys = new Map<string, string>();
  readonly #recheck = new Set<string>();
  readonly #previouslyReady = new Set<string>();

  constructor(readonly maxTransactions: number, readonly namespace?: string) {
    if (!Number.isSafeInteger(maxTransactions) || maxTransactions < 0) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative transaction limit.");
    }
  }

  retain(proposal: Proposal, preflight: Preflight): EfficientTransactionSnapshot {
    if (!sameIdentity(proposal.proposalIdentity, preflight.proposalIdentity)) {
      throw new SdkError("SDK.STALE_ARTIFACT", "Preflight belongs to another proposal.");
    }
    const { transactionId, idempotencyKey, proposalIdentity } = proposal;
    const existing = this.#records.get(transactionId);
    const keyOwner = this.#keys.get(idempotencyKey);
    if (existing || keyOwner !== undefined) {
      if (!existing || keyOwner !== transactionId || !sameIdentity(existing.proposal, proposalIdentity)) {
        throw new SdkError("SDK.IDEMPOTENCY_CONFLICT", "Transaction ID or key already binds a different proposal.");
      }
      return existing;
    }
    if (this.#records.size >= this.maxTransactions) {
      throw new SdkError("SDK.RESOURCE_LIMIT", "Transaction retention is full.");
    }
    const snapshot = this.#fromPreflight(transactionId, proposalIdentity, 0, preflight);
    this.#records.set(transactionId, snapshot);
    this.#keys.set(idempotencyKey, transactionId);
    return snapshot;
  }

  query(transactionId: string, proposal: Readonly<ArtifactIdentity>): EfficientTransactionSnapshot {
    const current = this.#records.get(transactionId);
    if (!current || !sameIdentity(current.proposal, proposal)) {
      throw new SdkError("SDK.STALE_ARTIFACT", "Transaction or exact proposal is not retained.");
    }
    return current;
  }

  queryDigest(transactionId: string, proposalSha256: string): EfficientTransactionSnapshot {
    const current = this.#records.get(transactionId);
    if (!current || current.proposal.sha256 !== proposalSha256) {
      throw new SdkError("SDK.STALE_ARTIFACT", "Transaction or exact proposal is not retained.");
    }
    return current;
  }

  refresh(transactionId: string, preflight: Preflight): EfficientTransactionSnapshot {
    const current = this.query(transactionId, preflight.proposalIdentity);
    if (current.phase !== "waiting-resources" && current.phase !== "awaiting-host") return current;
    const next = this.#fromPreflight(transactionId, current.proposal, current.sequence + 1, preflight);
    if (next.phase === "waiting-resources" && this.#previouslyReady.has(transactionId)) return current;
    this.#recheck.delete(transactionId);
    if (current.phase === next.phase && sameMissing(current.missingBlobs, next.missingBlobs)) return current;
    this.#records.set(transactionId, next);
    return next;
  }

  /** Called by the host only after its own scope, semantic and authority checks. */
  accept(transactionId: string, proposal: Readonly<ArtifactIdentity>): EfficientTransactionSnapshot {
    const current = this.query(transactionId, proposal);
    if (current.phase === "ready") return current;
    if (current.phase !== "awaiting-host" || this.#recheck.has(transactionId)) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Transaction is not awaiting host acceptance.");
    }
    return this.#transition(current, "ready");
  }

  end(
    transactionId: string, proposal: Readonly<ArtifactIdentity>,
    phase: "rejected" | "discarded" | "expired", reason: string,
  ): EfficientTransactionSnapshot {
    if ((phase !== "rejected" && phase !== "discarded" && phase !== "expired") || typeof reason !== "string" || !reason) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a terminal phase and a nonempty reason.");
    }
    const current = this.query(transactionId, proposal);
    if (["rejected", "discarded", "expired", "applied"].includes(current.phase)) return current;
    return this.#transition(current, phase, reason);
  }

  /** Host boundary: publish a prepared in-memory result while the retained transaction is still ready. */
  applyAccepted(transactionId: string, proposal: Readonly<ArtifactIdentity>, publish: () => void): boolean {
    const current = this.query(transactionId, proposal);
    if (current.phase !== "ready") return false;
    publish();
    this.#transition(current, "applied");
    return true;
  }

  snapshots(): readonly EfficientTransactionSnapshot[] {
    return Object.freeze([...this.#records.values()]);
  }

  /** Export a storage checkpoint for this host-assigned namespace. */
  checkpoint(maxBytes: number): ByteSequence {
    if (typeof this.namespace !== "string" || this.namespace.length === 0) checkpointError();
    const records = [...this.#keys].map(([idempotencyKey, transactionId]) => ({
      idempotencyKey, ...this.#records.get(transactionId)!,
      ...(this.#previouslyReady.has(transactionId) && this.#records.get(transactionId)?.phase === "awaiting-host" ? { phase: "ready" } : {}),
    }));
    return ByteSequence.capture(new TextEncoder().encode(JSON.stringify({
      format: "OSTF-Local-Transaction-Checkpoint", version: 1, namespace: this.namespace, records,
    })), maxBytes);
  }

  /** Restore all records or fail without returning a partial store. */
  static restore(source: Uint8Array, maxBytes: number, maxTransactions: number, namespace: string): EfficientTransactionStore {
    if (typeof namespace !== "string" || !namespace) checkpointError();
    const original = ByteSequence.capture(source, maxBytes);
    const root = checkpointObject(parseJson(original.copyBytes()), ["format", "version", "namespace", "records"]);
    if (root.format !== "OSTF-Local-Transaction-Checkpoint" || root.version !== 1 ||
        root.namespace !== namespace || !Array.isArray(root.records)) checkpointError();
    const store = new EfficientTransactionStore(maxTransactions, namespace);
    if (root.records.length > maxTransactions) throw new SdkError("SDK.RESOURCE_LIMIT", "Transaction checkpoint exceeds retention capacity.");
    for (const item of root.records) {
      const row = checkpointObject(item, ["idempotencyKey", "transactionId", "proposal", "sequence", "phase", "missingBlobs", "reason"]);
      const { idempotencyKey, transactionId, sequence, phase, reason } = row;
      if (typeof idempotencyKey !== "string" || !idempotencyKey || [...idempotencyKey].length > 200 ||
          typeof transactionId !== "string" || !/^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}(?![\s\S])/.test(transactionId) ||
          typeof sequence !== "number" || !Number.isSafeInteger(sequence) || sequence < 0 ||
          !Array.isArray(row.missingBlobs) || store.#records.has(transactionId) || store.#keys.has(idempotencyKey)) checkpointError();
      if (phase !== "waiting-resources" && phase !== "awaiting-host" && phase !== "ready" &&
          phase !== "rejected" && phase !== "discarded" && phase !== "expired" && phase !== "applied") checkpointError();
      const terminal = phase === "rejected" || phase === "discarded" || phase === "expired";
      if ((phase === "waiting-resources") !== (row.missingBlobs.length > 0) ||
          (terminal ? typeof reason !== "string" || !reason : reason !== undefined)) checkpointError();
      const proposal = checkpointIdentity(row.proposal);
      const missingBlobs = Object.freeze(row.missingBlobs.map(checkpointIdentity));
      const requiresFreshCheck = phase === "ready" || phase === "awaiting-host";
      if (requiresFreshCheck) store.#recheck.add(transactionId);
      if (phase === "ready") store.#previouslyReady.add(transactionId);
      store.#records.set(transactionId, Object.freeze({ transactionId, proposal, sequence, missingBlobs,
        phase: requiresFreshCheck ? "awaiting-host" : phase, ...(typeof reason === "string" ? { reason } : {}) }));
      store.#keys.set(idempotencyKey, transactionId);
    }
    return store;
  }

  #fromPreflight(
    transactionId: string, proposal: Readonly<ArtifactIdentity>, sequence: number, preflight: Preflight,
  ): EfficientTransactionSnapshot {
    const missingBlobs = Object.freeze(preflight.missingBlobs.map((blob) => Object.freeze({ ...blob })));
    if ((preflight.state === "waiting-resources") !== (missingBlobs.length > 0)) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Inconsistent local preflight resource evidence.");
    }
    return Object.freeze({ transactionId, proposal: Object.freeze({ ...proposal }), sequence, missingBlobs,
      phase: preflight.state === "waiting-resources" ? "waiting-resources" : "awaiting-host" });
  }

  #transition(current: EfficientTransactionSnapshot, phase: Phase, reason?: string): EfficientTransactionSnapshot {
    const next = Object.freeze({ ...current, phase, sequence: current.sequence + 1,
      missingBlobs: Object.freeze([]), ...(reason === undefined ? {} : { reason }) });
    this.#records.set(current.transactionId, next);
    return next;
  }
}

/** Serialize a retained wire state; host-pending evidence cannot be sent as a ProposalStatus. */
export function makeEfficientProposalStatus(
  snapshot: EfficientTransactionSnapshot, messageId: string, maxMessageBytes: number,
  inReplyTo?: string, diagnosticCode?: string,
): ByteSequence {
  const validId = (value: unknown) => typeof value === "string" && /^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}(?![\s\S])/.test(value);
  if (!validId(messageId) || (inReplyTo !== undefined && !validId(inReplyTo)) ||
      !validId(snapshot.transactionId) || !/^[0-9a-f]{64}(?![\s\S])/.test(snapshot.proposal.sha256) ||
      !Number.isSafeInteger(snapshot.sequence) || snapshot.sequence < 0) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Invalid ProposalStatus identifier or sequence.");
  }
  if (!["waiting-resources", "ready", "rejected", "discarded", "expired", "applied"].includes(snapshot.phase) ||
      (snapshot.phase === "waiting-resources") !== (snapshot.missingBlobs.length > 0)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Local transaction phase cannot be serialized as ProposalStatus.");
  }
  const code = diagnosticCode ?? (snapshot.phase === "expired" ? "transaction-expired" :
    snapshot.phase === "discarded" ? "already-terminal" : undefined);
  if ((snapshot.phase === "rejected" && (!snapshot.reason || code === undefined)) ||
      (code !== undefined && (!snapshot.reason || !efficientDiagnosticCodes.has(code)))) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a valid wire diagnostic for this transaction state.");
  }
  const message = {
    protocol: "OSTF-Efficient-Exchange", protocolVersion: "1.0.0", operation: "proposalStatus", messageId,
    ...(inReplyTo === undefined ? {} : { inReplyTo }),
    payload: { transactionId: snapshot.transactionId, proposalSha256: snapshot.proposal.sha256,
      sequence: snapshot.sequence, state: snapshot.phase, missingBlobs: snapshot.missingBlobs,
      diagnostics: code === undefined ? [] : [{ code, message: snapshot.reason }] },
  };
  return ByteSequence.capture(new TextEncoder().encode(JSON.stringify(message)), maxMessageBytes);
}

function checkpointError(): never {
  throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid local transaction checkpoint or namespace.");
}

function checkpointObject(value: unknown, keys: readonly string[]): Record<string, unknown> {
  if (value === null || typeof value !== "object" || Array.isArray(value) ||
      Object.keys(value).some((key) => !keys.includes(key))) checkpointError();
  return value as Record<string, unknown>;
}

function checkpointIdentity(value: unknown): Readonly<ArtifactIdentity> {
  const row = checkpointObject(value, ["sha256", "byteLength"]);
  const { sha256, byteLength } = row;
  if (typeof sha256 !== "string" || !/^[0-9a-f]{64}(?![\s\S])/.test(sha256) ||
      typeof byteLength !== "number" || !Number.isSafeInteger(byteLength) || byteLength < 0) checkpointError();
  return Object.freeze({ sha256, byteLength });
}
