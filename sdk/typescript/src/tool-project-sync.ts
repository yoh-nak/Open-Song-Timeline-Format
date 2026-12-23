import { ByteSequence } from "./index.js";
import { SdkError } from "./errors.js";

export interface ProjectSyncSnapshot {
  readonly subscriptionId: string;
  readonly projectRevision: number;
  readonly view: ByteSequence;
}

/** Serialized, in-process Project Sync host for one uniquely identified open project. */
export class ProjectSyncHost {
  #revision = 1;
  #serial = 0;
  #closed = false;
  #subscriptions = new Map<string, string>();
  #views: Map<string, ByteSequence>;
  #instanceId: string;

  constructor(instanceId: string, views: ReadonlyMap<string, ByteSequence>) {
    if (typeof instanceId !== "string" || !instanceId) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a unique open project instance ID.");
    }
    this.#instanceId = instanceId;
    this.#views = this.#capture(views);
  }

  get projectRevision(): number { return this.#revision; }

  /** Register a host-authorized scope and return its initial snapshot in one operation. */
  subscribe(scope: string): ProjectSyncSnapshot {
    this.#requireOpen();
    const view = this.#views.get(scope);
    if (!view) throw new SdkError("SDK.INVALID_ARGUMENT", "Unrecognized read scope.");
    if (this.#serial === Number.MAX_SAFE_INTEGER) throw new SdkError("SDK.RESOURCE_LIMIT", "Subscription IDs exhausted.");
    const subscriptionId = this.#instanceId + ":" + ++this.#serial;
    this.#subscriptions.set(subscriptionId, scope);
    return Object.freeze({ subscriptionId, projectRevision: this.#revision, view });
  }

  /** Replace an active subscription and return only the newly authorized view at the current revision. */
  replaceSubscription(subscriptionId: string, scope: string): ProjectSyncSnapshot {
    this.#scope(subscriptionId);
    const replacement = this.subscribe(scope);
    this.unsubscribe(subscriptionId);
    return replacement;
  }

  /** Return the latest coalesced notice without consuming it; callers poll outside audio and UI focus. */
  notice(subscriptionId: string, afterRevision: number): Omit<ProjectSyncSnapshot, "view"> | undefined {
    this.#scope(subscriptionId);
    this.#checkRevision(afterRevision);
    if (afterRevision === this.#revision) return undefined;
    return Object.freeze({ subscriptionId, projectRevision: this.#revision });
  }

  /** Read the complete authorized view at the current revision. */
  read(subscriptionId: string, minimumRevision: number): ProjectSyncSnapshot {
    const scope = this.#scope(subscriptionId);
    this.#checkRevision(minimumRevision);
    return Object.freeze({ subscriptionId, projectRevision: this.#revision, view: this.#views.get(scope)! });
  }

  /** Publish all projections of a committed edit or Undo. No-op and rejected edits must not call this. */
  publishCommitted(expectedRevision: number, views: ReadonlyMap<string, ByteSequence>): number {
    this.#requireOpen();
    if (expectedRevision !== this.#revision) throw new SdkError("SDK.STALE_ARTIFACT", "Project revision changed.");
    if (this.#revision === Number.MAX_SAFE_INTEGER) throw new SdkError("SDK.RESOURCE_LIMIT", "Project revisions exhausted.");
    const next = this.#capture(views);
    // Iterating caller-owned views can re-enter publication or close the host.
    this.#requireOpen();
    if (expectedRevision !== this.#revision) throw new SdkError("SDK.STALE_ARTIFACT", "Project revision changed.");
    if (next.size !== this.#views.size || [...this.#views.keys()].some(scope => !next.has(scope))) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Published views must cover the existing read scopes.");
    }
    this.#views = next;
    return ++this.#revision;
  }

  /** Revoke one subscription. Resubscribing issues a fresh identifier. */
  unsubscribe(subscriptionId: string): void { this.#subscriptions.delete(subscriptionId); }

  /** End all subscriptions and reject subsequent reads. */
  close(): void {
    this.#closed = true;
    this.#subscriptions.clear();
    this.#views.clear();
  }

  #requireOpen(): void {
    if (this.#closed) throw new SdkError("SDK.STALE_ARTIFACT", "Project is closed.");
  }

  #scope(id: string): string {
    this.#requireOpen();
    const scope = this.#subscriptions.get(id);
    if (!scope) throw new SdkError("SDK.STALE_ARTIFACT", "Subscription is not active.");
    return scope;
  }

  #checkRevision(revision: number): void {
    if (!Number.isSafeInteger(revision) || revision < 1 || revision > this.#revision) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Revision is outside the current project history.");
    }
  }

  #capture(views: ReadonlyMap<string, ByteSequence>): Map<string, ByteSequence> {
    if (!views || typeof views[Symbol.iterator] !== "function") {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected named immutable project views.");
    }
    const copy = new Map(views);
    if (!copy.size || [...copy].some(([scope, view]) => typeof scope !== "string" || !scope || !(view instanceof ByteSequence))) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected named immutable project views.");
    }
    return copy;
  }
}

/** Track the latest readable view for one Tool subscription. Create a new client on reconnect. */
export class ProjectSyncClient {
  #subscriptionId: string;
  #minimumRevision: number;
  #snapshot: ProjectSyncSnapshot | undefined;
  #connected = true;

  constructor(initial: ProjectSyncSnapshot) {
    const id = initial?.subscriptionId;
    if (typeof id !== "string" || !id) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected an initial subscription snapshot.");
    }
    this.#subscriptionId = id;
    this.#snapshot = this.#capture(initial.projectRevision, initial.view);
    this.#minimumRevision = this.#snapshot.projectRevision;
  }

  /** A fresh view, unavailable while a refresh is pending or after disconnect. */
  get snapshot(): ProjectSyncSnapshot | undefined { return this.#snapshot; }

  /** Apply a newer notice and hide the stale view; ignore duplicates and other subscriptions. */
  notify(notice: Omit<ProjectSyncSnapshot, "view">): boolean {
    if (!this.#connected) return false;
    const id = notice?.subscriptionId;
    if (typeof notice !== "object" || Array.isArray(notice) || typeof id !== "string" || !id) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a project update notice with a subscription ID.");
    }
    if (id !== this.#subscriptionId) return false;
    const revision = notice.projectRevision;
    this.#checkRevision(revision);
    if (!this.#connected || revision <= this.#minimumRevision) return false;
    this.#minimumRevision = revision;
    this.#snapshot = undefined;
    return true;
  }

  /** The subscription and minimum revision to pass to the host's snapshot reader. */
  readRequest(): Omit<ProjectSyncSnapshot, "view"> | undefined {
    if (!this.#connected || this.#snapshot) return undefined;
    return Object.freeze({ subscriptionId: this.#subscriptionId, projectRevision: this.#minimumRevision });
  }

  /** Accept a complete reply only if it satisfies the latest outstanding refresh. */
  accept(snapshot: ProjectSyncSnapshot): boolean {
    if (!this.#connected || this.#snapshot) return false;
    const id = snapshot?.subscriptionId;
    if (typeof snapshot !== "object" || Array.isArray(snapshot) || typeof id !== "string" || !id) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a project snapshot with a subscription ID.");
    }
    if (id !== this.#subscriptionId) return false;
    const revision = snapshot.projectRevision;
    this.#checkRevision(revision);
    if (revision < this.#minimumRevision) return false;
    const reply = this.#capture(revision, snapshot.view);
    if (!this.#connected || this.#snapshot || revision < this.#minimumRevision) return false;
    this.#snapshot = reply;
    this.#minimumRevision = this.#snapshot.projectRevision;
    return true;
  }

  /** Hide the view and ignore all late replies for this connection. */
  disconnect(): void {
    this.#connected = false;
    this.#snapshot = undefined;
  }

  #checkRevision(revision: number): void {
    if (!Number.isSafeInteger(revision) || revision < 1) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a positive safe project revision.");
    }
  }

  #capture(projectRevision: number, view: ByteSequence): ProjectSyncSnapshot {
    this.#checkRevision(projectRevision);
    if (!(view instanceof ByteSequence)) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected an immutable project view.");
    }
    return Object.freeze({
      subscriptionId: this.#subscriptionId, projectRevision, view,
    });
  }
}
