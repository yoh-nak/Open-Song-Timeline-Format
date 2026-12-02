import { ByteSequence, type ArtifactIdentity } from "./index.js";
import { SdkError } from "./errors.js";

type Grant = Readonly<{
  clientId: string; providerId: string; endpointId: string; principalId: string;
  scopeId: string; operations: readonly string[]; maxBytes: number; expiresAtMs: number;
}>;
type ApprovedRequest = Readonly<{
  requestId: string; scopeId: string; operation: string; payload: ByteSequence;
}>;
type Job = Readonly<{
  requestId: string; jobId: string; sequence: number;
  state: "queued" | "running" | "succeeded" | "failed" | "cancelled";
  cancellationRequested?: boolean;
}>;
type Attempt = Readonly<Pick<Grant, "clientId" | "providerId" | "endpointId" | "principalId" | "scopeId"> & {
  version: 1; requestId: string; operation: string; payloadIdentity: ArtifactIdentity;
}>;
type Lookup = (requestId: string, knownJobId: string | undefined) => Promise<Job>;
export type Transport = Readonly<{
  submit: (request: ApprovedRequest) => Promise<Job>;
  status?: Lookup;
  cancel?: Lookup;
  recover?: (request: ApprovedRequest) => Promise<Job>;
}>;
type Connection = { grant: Grant; transport: Transport };
type TrackedJob = { owner: Grant; operation: string; latest?: Job };
const states = new Set(["queued", "running", "succeeded", "failed", "cancelled"]);
const terminal = new Set(["succeeded", "failed", "cancelled"]);
const text = (value: string): boolean => typeof value === "string" && value.length > 0;

/** Trusted application-side lifecycle for AI provider adapters. No network or credentials. */
export class AiConnectionManager {
  #generation = 0;
  #instanceId: string | undefined;
  readonly #connections = new Map<string, Connection>();
  readonly #jobs = new Map<string, TrackedJob>();

  /** Register an authorized, negotiated grant and an adapter already bound to that provider. */
  connect(grant: Grant, transport: Transport): string {
    if (![grant.clientId, grant.providerId, grant.endpointId, grant.principalId, grant.scopeId].every(text) ||
        !Array.isArray(grant.operations) || !grant.operations.length || !grant.operations.every(text) ||
        !Number.isSafeInteger(grant.maxBytes) || grant.maxBytes < 1 ||
        !Number.isSafeInteger(grant.expiresAtMs) || grant.expiresAtMs <= Date.now() ||
        typeof transport.submit !== "function") {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected an active negotiated grant and provider adapter.");
    }
    if (this.#generation === Number.MAX_SAFE_INTEGER) {
      throw new SdkError("SDK.RESOURCE_LIMIT", "Connection generations exhausted.");
    }
    this.#instanceId ??= globalThis.crypto?.randomUUID?.();
    if (this.#instanceId === undefined) throw new SdkError("SDK.CRYPTO_UNAVAILABLE", "Connection identity is unavailable.");
    const id = `ai:${this.#instanceId}:${++this.#generation}`;
    const { clientId, providerId, endpointId, principalId, scopeId, maxBytes, expiresAtMs } = grant;
    const snapshot = Object.freeze({ clientId, providerId, endpointId, principalId, scopeId,
      maxBytes, expiresAtMs, operations: Object.freeze([...grant.operations]) });
    this.#connections.set(id, { grant: snapshot, transport: {
      submit: transport.submit.bind(transport),
      ...(typeof transport.status === "function" && { status: transport.status.bind(transport) }),
      ...(typeof transport.cancel === "function" && { cancel: transport.cancel.bind(transport) }),
      ...(typeof transport.recover === "function" && { recover: transport.recover.bind(transport) }),
    } });
    return id;
  }

  /** End the grant immediately; any provider job may continue. */
  disconnect(clientId: string, connectionId: string): void {
    this.#require(clientId, connectionId);
    this.#connections.delete(connectionId);
  }

  /** Send immutable bytes whose disclosure the application has already approved. */
  async submit(
    clientId: string, connectionId: string, request: ApprovedRequest,
    recordAttempt?: (attempt: Attempt) => Promise<boolean>,
  ): Promise<Job> {
    const connection = this.#active(clientId, connectionId);
    const payload = this.#approved(connection.grant, request);
    const job = this.#track(connection.grant, payload);
    if (recordAttempt !== undefined) {
      const attempt = await this.#attempt(connection.grant, payload);
      this.#active(clientId, connectionId);
      if (await recordAttempt(attempt) !== true) {
        throw new SdkError("SDK.IDEMPOTENCY_CONFLICT", "Could not reserve a new durable attempt. Nothing was sent.");
      }
      this.#active(clientId, connectionId);
    }
    const reply = await connection.transport.submit(payload).catch((error: unknown) => {
      this.#active(clientId, connectionId);
      throw error;
    });
    return this.#accept(clientId, connectionId, payload.requestId, job, reply);
  }

  /** Recover a journaled request on a newly authorized connection using a read-only provider lookup. */
  async resume(clientId: string, connectionId: string, request: ApprovedRequest, retained: Attempt): Promise<Job> {
    const { grant, transport } = this.#active(clientId, connectionId);
    const approved = this.#approved(grant, request);
    const expected = await this.#attempt(grant, approved);
    if (retained?.version !== expected.version || retained.clientId !== clientId ||
        retained.providerId !== expected.providerId || retained.endpointId !== expected.endpointId ||
        retained.principalId !== expected.principalId || retained.scopeId !== expected.scopeId ||
        retained.requestId !== expected.requestId || retained.operation !== expected.operation ||
        retained.payloadIdentity?.sha256 !== expected.payloadIdentity.sha256 ||
        retained.payloadIdentity.byteLength !== expected.payloadIdentity.byteLength) {
      throw new SdkError("SDK.STALE_ARTIFACT", "Saved attempt does not match this route and approved request.");
    }
    if (transport.recover === undefined) {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Adapter does not support read-only restart recovery.");
    }
    this.#active(clientId, connectionId);
    const job = this.#track(grant, approved);
    const reply = await transport.recover(approved).catch((error: unknown) => {
      this.#active(clientId, connectionId);
      throw error;
    });
    return this.#accept(clientId, connectionId, approved.requestId, job, reply);
  }

  #approved(grant: Grant, request: ApprovedRequest): ApprovedRequest {
    const { requestId, scopeId, operation, payload } = request;
    if (!text(requestId) || scopeId !== grant.scopeId || !grant.operations.includes(operation) ||
        !(payload instanceof ByteSequence)) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Request is outside the approved connection scope.");
    }
    if (payload.byteLength > grant.maxBytes) throw new SdkError("SDK.RESOURCE_LIMIT", "Request exceeds the negotiated byte limit.");
    return Object.freeze({ requestId, scopeId, operation, payload });
  }

  #track(owner: Grant, request: ApprovedRequest): TrackedJob {
    const key = JSON.stringify([owner.clientId, request.requestId]);
    if (this.#jobs.has(key)) {
      throw new SdkError("SDK.IDEMPOTENCY_CONFLICT", "Request already recorded. Check the existing job.");
    }
    const job = { owner, operation: request.operation };
    this.#jobs.set(key, job);
    return job;
  }

  async #attempt(grant: Grant, request: ApprovedRequest): Promise<Attempt> {
    const { clientId, providerId, endpointId, principalId, scopeId } = grant;
    return Object.freeze({ version: 1, clientId, providerId, endpointId, principalId, scopeId,
      requestId: request.requestId, operation: request.operation, payloadIdentity: await request.payload.identify() });
  }

  /** Check an existing job with a current grant for the same client, route and scope. */
  status(clientId: string, connectionId: string, requestId: string): Promise<Job> {
    return this.#follow(clientId, connectionId, requestId, "status");
  }

  /** Ask to cancel; only a provider response with state cancelled confirms cancellation. */
  cancel(clientId: string, connectionId: string, requestId: string): Promise<Job> {
    return this.#follow(clientId, connectionId, requestId, "cancel");
  }

  async #follow(clientId: string, connectionId: string, requestId: string, action: "status" | "cancel"): Promise<Job> {
    const { grant, transport } = this.#active(clientId, connectionId);
    const job = this.#jobs.get(JSON.stringify([clientId, requestId]));
    if (!job || job.owner.clientId !== clientId || job.owner.providerId !== grant.providerId ||
        job.owner.endpointId !== grant.endpointId || job.owner.principalId !== grant.principalId ||
        job.owner.scopeId !== grant.scopeId || !grant.operations.includes(job.operation)) {
      throw new SdkError("SDK.STALE_ARTIFACT", "Job is unavailable on this connection.");
    }
    const lookup = transport[action];
    if (typeof lookup !== "function") {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Provider does not support this job operation.");
    }
    const reply = await lookup(requestId, job.latest?.jobId).catch((error: unknown) => {
      this.#active(clientId, connectionId);
      throw error;
    });
    return this.#accept(clientId, connectionId, requestId, job, reply);
  }

  #accept(clientId: string, connectionId: string, requestId: string, job: TrackedJob, reply: Job): Job {
    this.#active(clientId, connectionId);
    if (!reply || reply.requestId !== requestId || !text(reply.jobId) ||
        !Number.isSafeInteger(reply.sequence) || reply.sequence < 0 || !states.has(reply.state) ||
        (reply.cancellationRequested !== undefined && typeof reply.cancellationRequested !== "boolean")) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Provider reply does not match the recorded request.");
    }
    const prior = job.latest;
    const previousCancellation = prior?.cancellationRequested;
    const sameSequence = prior?.sequence === reply.sequence;
    if (prior && (prior.jobId !== reply.jobId || prior.sequence > reply.sequence ||
        (sameSequence || terminal.has(prior.state)) && prior.state !== reply.state ||
        (reply.cancellationRequested !== undefined && previousCancellation !== undefined &&
          (sameSequence || previousCancellation) && previousCancellation !== reply.cancellationRequested))) {
      throw new SdkError("SDK.STALE_ARTIFACT", "Provider reply conflicts with the accepted job state.");
    }
    const cancellationRequested = reply.cancellationRequested ??
      (sameSequence || previousCancellation === true ? previousCancellation : undefined);
    job.latest = Object.freeze({
      requestId, jobId: reply.jobId, sequence: reply.sequence, state: reply.state,
      ...(cancellationRequested !== undefined && { cancellationRequested }),
    });
    return job.latest;
  }

  #require(clientId: string, connectionId: string): Connection {
    const connection = this.#connections.get(connectionId);
    if (!connection || connection.grant.clientId !== clientId) {
      throw new SdkError("SDK.STALE_ARTIFACT", "Connection is unavailable for this caller.");
    }
    return connection;
  }

  #active(clientId: string, connectionId: string): Connection {
    const connection = this.#require(clientId, connectionId);
    if (connection.grant.expiresAtMs <= Date.now()) {
      this.#connections.delete(connectionId);
      throw new SdkError("SDK.STALE_ARTIFACT", "Connection authorization has expired.");
    }
    return connection;
  }
}
