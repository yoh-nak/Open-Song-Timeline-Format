import { ByteSequence } from "./index.js";
import { SdkError } from "./errors.js";
import { ProjectSyncHost, type ProjectSyncSnapshot } from "./tool-project-sync.js";

type Projector = (artifact: ByteSequence) => ReadonlyMap<string, ByteSequence>;
type Edit = (artifact: ByteSequence, proposal: ByteSequence) => ByteSequence | Promise<ByteSequence>;
type Replace = (expected: ByteSequence, next: ByteSequence) => boolean | Promise<boolean>;

/** Manage one external OSTF document in a serialized control process. */
export class ExternalOstfSession {
  readonly #sync: ProjectSyncHost;
  readonly #grants = new Map<string, Map<string, Edit>>();
  readonly #applied = new Set<string>();
  readonly #undo: ByteSequence[] = [];
  readonly #redo: ByteSequence[] = [];
  readonly #project: Projector;
  readonly #compareAndReplace: Replace | undefined;
  #current: ByteSequence;
  #persisted: ByteSequence;
  #savedRevision = 1;
  #closed = false;
  #busy = false;

  constructor(
    instanceId: string, original: ByteSequence, project: Projector,
    compareAndReplace?: Replace,
  ) {
    if (!(original instanceof ByteSequence)) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected an owned OSTF artifact.");
    }
    this.#current = this.#persisted = original;
    this.#project = project;
    this.#compareAndReplace = compareAndReplace;
    this.#sync = new ProjectSyncHost(instanceId, project(original));
  }

  get revision(): number { return this.#sync.projectRevision; }
  get savedRevision(): number { return this.#savedRevision; }

  /** The manager passes only the authorized scope and validated operation handlers. */
  join(scope: string, edits: ReadonlyMap<string, Edit> = new Map()): ProjectSyncSnapshot {
    this.#requireIdle();
    const handlers = new Map(edits);
    const snapshot = this.#sync.subscribe(scope);
    this.#grants.set(snapshot.subscriptionId, handlers);
    return snapshot;
  }

  /** Replace the read grant and edit handlers together, issuing a fresh subscription. */
  replaceSubscription(subscriptionId: string, scope: string, edits: ReadonlyMap<string, Edit> = new Map()): ProjectSyncSnapshot {
    this.#requireIdle();
    const handlers = new Map(edits);
    const snapshot = this.#sync.replaceSubscription(subscriptionId, scope);
    this.#grants.delete(subscriptionId);
    this.#grants.set(snapshot.subscriptionId, handlers);
    return snapshot;
  }

  notice(subscriptionId: string, afterRevision: number): ReturnType<ProjectSyncHost["notice"]> {
    return this.#sync.notice(subscriptionId, afterRevision);
  }

  read(subscriptionId: string, minimumRevision: number): ProjectSyncSnapshot {
    return this.#sync.read(subscriptionId, minimumRevision);
  }

  leave(subscriptionId: string): void {
    this.#requireIdle();
    this.#sync.unsubscribe(subscriptionId);
    this.#grants.delete(subscriptionId);
  }

  /** Apply an explicitly confirmed proposal through its manager-authorized handler. */
  async apply(subscriptionId: string, revision: number, proposalId: string, operation: string, payload: ByteSequence): Promise<number> {
    this.#requireIdle();
    this.#sync.read(subscriptionId, revision);
    if (revision !== this.revision) throw new SdkError("SDK.STALE_ARTIFACT", "Project revision changed.");
    const handler = this.#grants.get(subscriptionId)?.get(operation);
    if (typeof handler !== "function" || !proposalId || typeof proposalId !== "string" || !(payload instanceof ByteSequence)) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected an authorized operation and a bound proposal.");
    }
    if (this.#applied.has(proposalId)) throw new SdkError("SDK.IDEMPOTENCY_CONFLICT", "Proposal was already applied.");
    this.#busy = true;
    try {
      const next = await handler(this.#current, payload);
      if (!(next instanceof ByteSequence) || this.#sameBytes(this.#current, next)) {
        throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a changed, verified complete artifact.");
      }
      const previous = this.#current;
      const committed = this.#publish(next);
      this.#undo.push(previous);
      this.#redo.length = 0;
      this.#applied.add(proposalId);
      return committed;
    } finally {
      this.#busy = false;
    }
  }

  /** Restore the previous successful edit as a new revision. Manager only. */
  undo(): number {
    return this.#restore(this.#undo, this.#redo, "undo");
  }

  /** Restore an undone edit as a new revision. Manager only. */
  redo(): number {
    return this.#restore(this.#redo, this.#undo, "redo");
  }

  #restore(from: ByteSequence[], to: ByteSequence[], action: string): number {
    this.#requireIdle();
    const target = from.at(-1);
    if (!target) throw new SdkError("SDK.INVALID_ARGUMENT", `No edit to ${action}.`);
    this.#busy = true;
    try {
      const previous = this.#current;
      const revision = this.#publish(target);
      from.pop();
      to.push(previous);
      return revision;
    } finally {
      this.#busy = false;
    }
  }

  /** Return the complete current revision for explicit export. Manager only. */
  exportSnapshot(): Readonly<{ revision: number; artifact: ByteSequence }> {
    this.#requireIdle();
    return Object.freeze({ revision: this.revision, artifact: this.#current });
  }

  /** Save only through the bound, atomic compare-and-replace storage adapter. Manager only. */
  async save(): Promise<number> {
    this.#requireIdle();
    if (!this.#compareAndReplace) {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "No conditional writer is bound. Export a copy instead.");
    }
    this.#busy = true;
    try {
      if (await this.#compareAndReplace(this.#persisted, this.#current) !== true) {
        throw new SdkError("SDK.STALE_ARTIFACT", "Storage changed or the conditional write failed.");
      }
      this.#persisted = this.#current;
      this.#savedRevision = this.revision;
      return this.#savedRevision;
    } finally {
      this.#busy = false;
    }
  }

  /** Load a verified saved artifact into a clean session at the expected revision. Manager only. */
  reloadSaved(expectedRevision: number, artifact: ByteSequence): number {
    return this.#reload(expectedRevision, artifact, false);
  }

  /** After explicit confirmation, replace the reviewed working revision with a verified saved artifact. Manager only. */
  discardAndReloadSaved(expectedRevision: number, artifact: ByteSequence): number {
    return this.#reload(expectedRevision, artifact, true);
  }

  #reload(expectedRevision: number, artifact: ByteSequence, discardUnsaved: boolean): number {
    this.#requireIdle();
    const unsaved = this.revision !== this.#savedRevision;
    if (expectedRevision !== this.revision || (unsaved && !discardUnsaved)) {
      throw new SdkError("SDK.STALE_ARTIFACT", "Cannot reload a changed revision or unsaved session.");
    }
    if (!(artifact instanceof ByteSequence)) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected an owned saved artifact.");
    }
    if (!unsaved && this.#sameBytes(artifact, this.#persisted)) return this.#savedRevision;
    this.#busy = true;
    try {
      this.#savedRevision = this.#publish(artifact);
      this.#persisted = artifact;
      this.#undo.length = 0;
      this.#redo.length = 0;
      return this.#savedRevision;
    } finally {
      this.#busy = false;
    }
  }

  close(): void {
    this.#requireIdle();
    this.#sync.close();
    this.#grants.clear();
    this.#undo.length = 0;
    this.#redo.length = 0;
    this.#applied.clear();
    this.#closed = true;
  }

  #publish(next: ByteSequence): number {
    const revision = this.#sync.publishCommitted(this.revision, this.#project(next));
    this.#current = next;
    return revision;
  }

  #sameBytes(a: ByteSequence, b: ByteSequence): boolean {
    if (a === b) return true;
    if (a.byteLength !== b.byteLength) return false;
    // Large OSTFPs can include WAV files. Compare exact bytes without copying both archives.
    const comparisonChunkBytes = 64 * 1024;
    for (let offset = 0; offset < a.byteLength; offset += comparisonChunkBytes) {
      const length = Math.min(comparisonChunkBytes, a.byteLength - offset);
      const left = a.copyRange(offset, length, comparisonChunkBytes);
      const right = b.copyRange(offset, length, comparisonChunkBytes);
      if (!left.every((byte, index) => byte === right[index])) return false;
    }
    return true;
  }

  #requireIdle(): void {
    if (this.#closed || this.#busy) {
      throw new SdkError("SDK.STALE_ARTIFACT", "Session is closed or already processing an operation.");
    }
  }
}
