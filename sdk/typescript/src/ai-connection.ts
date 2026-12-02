import { ByteSequence } from "./index.js";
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
}>;
type Lookup = (requestId: string, knownJobId: string | undefined) => Promise<Job>;
export type Transport = Readonly<{
  submit: (request: ApprovedRequest) => Promise<Job>;
  status?: Lookup;
  cancel?: Lookup;
}>;
type Connection = { grant: Grant; transport: Transport };
type TrackedJob = { owner: Grant; operation: string; latest?: Job };
const states = new Set(["queued", "running", "succeeded", "failed", "cancelled"]);
const terminal = new Set(["succeeded", "failed", "cancelled"]);
const text = (value: string): boolean => typeof value === "string" && value.length > 0;

/** Trusted application-side lifecycle for AI provider adapters. No network or credentials. */
export class AiConnectionManager {
  #generation = 0;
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
    const id = `ai:${++this.#generation}`;
    const { clientId, providerId, endpointId, principalId, scopeId, maxBytes, expiresAtMs } = grant;
    const snapshot = Object.freeze({ clientId, providerId, endpointId, principalId, scopeId,
      maxBytes, expiresAtMs, operations: Object.freeze([...grant.operations]) });
    this.#connections.set(id, { grant: snapshot, transport: {
      submit: transport.submit.bind(transport),
      ...(typeof transport.status === "function" && { status: transport.status.bind(transport) }),
      ...(typeof transport.cancel === "function" && { cancel: transport.cancel.bind(transport) }),
    } });
    return id;
  }

  /** End the grant immediately; any provider job may continue. */
  disconnect(clientId: string, connectionId: string): void {
    this.#require(clientId, connectionId);
    this.#connections.delete(connectionId);
  }

  /** Send immutable bytes whose disclosure the application has already approved. */
  async submit(clientId: string, connectionId: string, request: ApprovedRequest): Promise<Job> {
    const connection = this.#active(clientId, connectionId);
    if (!text(request.requestId) || request.scopeId !== connection.grant.scopeId ||
        !connection.grant.operations.includes(request.operation) || !(request.payload instanceof ByteSequence)) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Request is outside the approved connection scope.");
    }
    if (request.payload.byteLength > connection.grant.maxBytes) {
      throw new SdkError("SDK.RESOURCE_LIMIT", "Request exceeds the negotiated byte limit.");
    }
    const key = JSON.stringify([clientId, request.requestId]);
    if (this.#jobs.has(key)) {
      throw new SdkError("SDK.IDEMPOTENCY_CONFLICT", "Request already recorded. Check the existing job.");
    }
    const { requestId, scopeId, operation, payload: bytes } = request;
    const payload = Object.freeze({ requestId, scopeId, operation, payload: bytes });
    const job = { owner: connection.grant, operation: request.operation };
    this.#jobs.set(key, job);
    const reply = await connection.transport.submit(payload).catch((error: unknown) => {
      this.#active(clientId, connectionId);
      throw error;
    });
    return this.#accept(clientId, connectionId, payload.requestId, job, reply);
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
        !Number.isSafeInteger(reply.sequence) || reply.sequence < 0 || !states.has(reply.state)) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Provider reply does not match the recorded request.");
    }
    const prior = job.latest;
    if (prior && (prior.jobId !== reply.jobId || prior.sequence > reply.sequence ||
        (prior.sequence === reply.sequence || terminal.has(prior.state)) && prior.state !== reply.state)) {
      throw new SdkError("SDK.STALE_ARTIFACT", "Provider reply conflicts with the accepted job state.");
    }
    job.latest = Object.freeze({
      requestId, jobId: reply.jobId, sequence: reply.sequence, state: reply.state,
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
