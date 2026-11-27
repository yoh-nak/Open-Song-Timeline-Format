import { SdkError } from "./errors.js";
import { ByteSequence } from "./index.js";
import type { ArtifactIdentity } from "./index.js";
import type { inspectBoundInventory, inspectEfficientProposal } from "./efficient_exchange.js";
import { EfficientTransactionStore } from "./efficient_transactions.js";
import { parseJson } from "./json.js";

type Inventory = Awaited<ReturnType<typeof inspectBoundInventory>>;
type Proposal = Awaited<ReturnType<typeof inspectEfficientProposal>>;

export type EfficientCommitReceipt = Readonly<{
  transactionId: string; proposalSha256: string; commitKey: string;
  outcome: "applied" | "not-applied"; resultInventorySha256?: string;
  diagnostic?: "access-denied" | "stale-base" | "already-terminal";
}>;

function canonical(value: unknown): string {
  if (Array.isArray(value)) return "[" + value.map(canonical).join(",") + "]";
  if (value !== null && typeof value === "object") {
    return "{" + Object.entries(value).sort(([a], [b]) => a < b ? -1 : a > b ? 1 : 0)
      .map(([key, item]) => JSON.stringify(key) + ":" + canonical(item)).join(",") + "}";
  }
  return JSON.stringify(value);
}

function musicalView(inventory: Inventory): string {
  if (inventory.kind !== "musical-snapshot") {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Commit requires a musical snapshot.");
  }
  const { manifest } = parseJson(inventory.inventoryBytes.copyBytes(), "round-trip") as {
    manifest: { score: unknown; documents: unknown[]; assets: unknown[]; bindings: unknown[] };
  };
  return canonical({
    projectId: inventory.projectId, score: manifest.score,
    documents: manifest.documents.map(canonical).sort(), assets: manifest.assets.map(canonical).sort(),
    bindings: manifest.bindings.map(canonical).sort(),
    members: inventory.members.filter(({ path }) => path !== "manifest.json" && path !== "mimetype").map(canonical).sort(),
  });
}

function sameIdentity(a: Readonly<ArtifactIdentity>, b: Readonly<ArtifactIdentity>): boolean {
  return a.sha256 === b.sha256 && a.byteLength === b.byteLength;
}

/** In-memory reference host for one project and one authenticated caller/service scope. */
export class EfficientCommitHost {
  #active: Inventory;
  #receipts = new Map<string, EfficientCommitReceipt>();
  #applied = new Set<string>();
  #committing = false;

  constructor(initial: Inventory, readonly maxReceipts: number) {
    if (!Number.isSafeInteger(maxReceipts) || maxReceipts < 0) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative commit receipt limit.");
    }
    musicalView(initial);
    this.#active = initial;
  }

  current(): Inventory { return this.#active; }

  /** A missing receipt has an unknown outcome and does not authorize a retry with a new key. */
  recover(transactionId: string, proposalSha256: string, commitKey: string) {
    const receipt = this.#receipts.get(commitKey);
    if (receipt && (receipt.transactionId !== transactionId || receipt.proposalSha256 !== proposalSha256)) {
      throw new SdkError("SDK.IDEMPOTENCY_CONFLICT", "Commit key already binds another proposal.");
    }
    return receipt ?? Object.freeze({ transactionId, proposalSha256, commitKey,
      outcome: "unknown" as const, diagnostic: "outcome-unknown" as const });
  }

  checkpoint(transactions: EfficientTransactionStore, maxBytes: number): ByteSequence {
    if (this.#committing) invalidCommitCheckpoint();
    const transactionCheckpoint = parseJson(transactions.checkpoint(maxBytes).copyBytes());
    const receipts = [...this.#receipts.values()];
    checkReceiptCoverage(receipts, transactions, this.#active);
    return ByteSequence.capture(new TextEncoder().encode(JSON.stringify({
      format: "OSTF-Local-Commit-Checkpoint", version: 1, active: this.#active.inventoryIdentity,
      transactions: transactionCheckpoint, receipts,
    })), maxBytes);
  }

  static restore(
    source: Uint8Array, maxBytes: number, maxReceipts: number, maxTransactions: number, namespace: string, active: Inventory,
  ) {
    const original = ByteSequence.capture(source, maxBytes);
    const value = checkpointRow(parseJson(original.copyBytes()), ["format", "version", "active", "transactions", "receipts"]);
    if (value.format !== "OSTF-Local-Commit-Checkpoint" || value.version !== 1 || !Array.isArray(value.receipts) ||
        canonical(value.active) !== canonical(active.inventoryIdentity)) invalidCommitCheckpoint();
    const host = new EfficientCommitHost(active, maxReceipts);
    if (value.receipts.length > maxReceipts) throw new SdkError("SDK.RESOURCE_LIMIT", "Commit receipt retention is full.");
    const txBytes = new TextEncoder().encode(JSON.stringify(value.transactions));
    const transactions = EfficientTransactionStore.restore(txBytes, maxBytes, maxTransactions, namespace);
    const receipts = value.receipts.map(readReceipt);
    checkReceiptCoverage(receipts, transactions, active);
    for (const receipt of receipts) {
      host.#receipts.set(receipt.commitKey, receipt);
      if (receipt.outcome === "applied") host.#applied.add(receipt.transactionId);
    }
    return Object.freeze({ host, transactions });
  }

  /** The synchronous host check must re-evaluate authority and current dependencies. */
  commit(
    transactions: EfficientTransactionStore, proposal: Proposal, commitKey: string,
    hostCheck: (current: Inventory, result: Inventory) => boolean,
  ): EfficientCommitReceipt {
    if (this.#committing || typeof commitKey !== "string" || !commitKey || [...commitKey].length > 200) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Invalid or reentrant commit.");
    }
    const { transactionId, proposalIdentity, baseInventory, resultInventory } = proposal;
    const retained = this.#receipts.get(commitKey);
    if (retained) {
      if (retained.transactionId !== transactionId || retained.proposalSha256 !== proposalIdentity.sha256) {
        throw new SdkError("SDK.IDEMPOTENCY_CONFLICT", "Commit key already binds another proposal.");
      }
      return retained;
    }
    if (this.#receipts.size >= this.maxReceipts) throw new SdkError("SDK.RESOURCE_LIMIT", "Commit receipt retention is full.");
    if (!baseInventory || !resultInventory || baseInventory.projectId !== this.#active.projectId ||
        resultInventory.projectId !== this.#active.projectId) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Commit requires pinned snapshots of the active project.");
    }
    const bound = parseJson(proposal.proposalBytes.copyBytes(), "round-trip") as {
      baseInventory: ArtifactIdentity; resultInventory: ArtifactIdentity;
    };
    if (!sameIdentity(bound.baseInventory, baseInventory.inventoryIdentity) ||
        !sameIdentity(bound.resultInventory, resultInventory.inventoryIdentity)) {
      throw new SdkError("SDK.STALE_ARTIFACT", "Proposal and supplied snapshots do not match.");
    }
    const status = transactions.query(transactionId, proposalIdentity);
    const receipt = (diagnostic?: EfficientCommitReceipt["diagnostic"]): EfficientCommitReceipt =>
      Object.freeze({ transactionId, proposalSha256: proposalIdentity.sha256, commitKey,
        ...(diagnostic ? { outcome: "not-applied" as const, diagnostic } :
          { outcome: "applied" as const, resultInventorySha256: resultInventory.inventoryIdentity.sha256 }) });
    this.#committing = true;
    try {
      let outcome: EfficientCommitReceipt;
      if (status.phase !== "ready" || this.#applied.has(transactionId)) outcome = receipt("already-terminal");
      else if (musicalView(this.#active) !== musicalView(baseInventory)) outcome = receipt("stale-base");
      else if (hostCheck(this.#active, resultInventory) !== true) outcome = receipt("access-denied");
      else if (transactions.query(transactionId, proposalIdentity).phase !== "ready") outcome = receipt("already-terminal");
      else {
        musicalView(resultInventory);
        const applied = receipt();
        if (transactions.applyAccepted(transactionId, proposalIdentity, () => {
          this.#receipts.set(commitKey, applied);
          this.#applied.add(transactionId);
          this.#active = resultInventory;
        })) return applied;
        outcome = receipt("already-terminal");
      }
      this.#receipts.set(commitKey, outcome);
      return outcome;
    } finally {
      this.#committing = false;
    }
  }
}

function invalidCommitCheckpoint(): never {
  throw new SdkError("SDK.INVALID_STRUCTURE", "Commit checkpoint does not match the active inventory or retained transactions.");
}

function checkpointRow(value: unknown, keys: readonly string[]): Record<string, unknown> {
  if (!value || typeof value !== "object" || Array.isArray(value) ||
      Object.keys(value).some((key) => !keys.includes(key))) invalidCommitCheckpoint();
  return value as Record<string, unknown>;
}

function readReceipt(value: unknown): EfficientCommitReceipt {
  const row = checkpointRow(value, ["transactionId", "proposalSha256", "commitKey", "outcome", "resultInventorySha256", "diagnostic"]);
  const { transactionId, proposalSha256, commitKey, outcome, resultInventorySha256, diagnostic } = row;
  if (typeof transactionId !== "string" || typeof proposalSha256 !== "string" ||
      !/^[0-9a-f]{64}(?![\s\S])/.test(proposalSha256) || typeof commitKey !== "string" || !commitKey ||
      [...commitKey].length > 200) invalidCommitCheckpoint();
  if (outcome === "applied" && typeof resultInventorySha256 === "string" &&
      /^[0-9a-f]{64}(?![\s\S])/.test(resultInventorySha256) && diagnostic === undefined) {
    return Object.freeze({ transactionId, proposalSha256, commitKey, outcome, resultInventorySha256 });
  }
  if (outcome === "not-applied" && resultInventorySha256 === undefined &&
      (diagnostic === "access-denied" || diagnostic === "stale-base" || diagnostic === "already-terminal")) {
    return Object.freeze({ transactionId, proposalSha256, commitKey, outcome, diagnostic });
  }
  invalidCommitCheckpoint();
}

function checkReceiptCoverage(
  receipts: readonly EfficientCommitReceipt[], transactions: EfficientTransactionStore, active: Inventory,
): void {
  const keys = new Set<string>();
  const applied = new Set<string>();
  let latest: string | undefined;
  for (const receipt of receipts) {
    if (keys.has(receipt.commitKey)) invalidCommitCheckpoint();
    keys.add(receipt.commitKey);
    const transaction = transactions.queryDigest(receipt.transactionId, receipt.proposalSha256);
    if (receipt.outcome === "applied") {
      if (transaction.phase !== "applied" || applied.has(receipt.transactionId)) invalidCommitCheckpoint();
      applied.add(receipt.transactionId);
      latest = receipt.resultInventorySha256;
    }
  }
  if ((latest !== undefined && latest !== active.inventoryIdentity.sha256) ||
      transactions.snapshots().some((snapshot) => snapshot.phase === "applied" && !applied.has(snapshot.transactionId))) {
    invalidCommitCheckpoint();
  }
}
