import { ByteSequence } from "./index.js";
import type { Transport } from "./ai-connection.js";
import { SdkError } from "./errors.js";
import { parseJson } from "./json.js";
import {
  inspectGenerationCancellationReply, inspectGenerationDiagnostic, inspectGenerationStatusReply, inspectGenerationSubmission,
  type inspectGenerationSubmitBinding,
} from "./generation_exchange.js";

type Binding = Awaited<ReturnType<typeof inspectGenerationSubmitBinding>>;
type Snapshot = NonNullable<ReturnType<typeof inspectGenerationSubmission>["job"]>;
type Job = Awaited<ReturnType<Transport["submit"]>>;
type ApprovedRequest = Parameters<Transport["submit"]>[0];

/** Bind one authorized frozen Generation Exchange 1.1 Submit to an AI connection adapter. */
export function createGenerationExchangeAiAdapter(
  binding: Binding, scopeId: string, maxMessageBytes: number,
  exchange: (message: ByteSequence) => Promise<ByteSequence>, nextMessageId: () => string,
  recoverSubmission?: (original: ByteSequence) => Promise<ByteSequence | undefined>,
): Transport {
  const { id: requestId } = parseJson(binding.requestBytes.copyBytes(), "round-trip") as { id?: unknown };
  const { messageId: submitMessageId } = parseJson(binding.original.copyBytes(), "round-trip") as { messageId?: unknown };
  if (typeof requestId !== "string" || !requestId || typeof submitMessageId !== "string" || !submitMessageId ||
      typeof scopeId !== "string" || !scopeId || !Number.isSafeInteger(maxMessageBytes) ||
      maxMessageBytes < binding.original.byteLength) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected an identified Submit, scope and sufficient message bound.");
  }
  const initialMessageId: string = submitMessageId;
  const messageIds = new Set([initialMessageId]);
  let current: Snapshot | undefined;
  let emitted = false;
  let busy = false;

  // The inspected wire parser admitted only Generation Exchange job states.
  const project = (job: Snapshot): Job => ({
    requestId: job.requestId, jobId: job.jobId, sequence: job.sequence, state: job.state as Job["state"],
    cancellationRequested: job.cancellationRequested,
  });
  async function receive(message: ByteSequence, messageId: string, jobId?: string): Promise<Uint8Array> {
    return readReply(await exchange(message), messageId, jobId);
  }
  function readReply(reply: ByteSequence, messageId: string, jobId?: string): Uint8Array {
    if (!(reply instanceof ByteSequence)) throw new SdkError("SDK.INVALID_ARGUMENT", "Expected an immutable provider reply.");
    if (reply.byteLength > maxMessageBytes) throw new SdkError("SDK.RESOURCE_LIMIT", "Provider reply exceeds maxMessageBytes.");
    const bytes = reply.copyBytes();
    const root = parseJson(bytes, "round-trip") as { operation?: unknown } | null;
    if (root?.operation === "diagnostic") {
      const notice = inspectGenerationDiagnostic(bytes, maxMessageBytes, binding, jobId, messageId);
      throw new SdkError("SDK.UNRESOLVED_RESOURCE", notice.diagnostics.map(item => item.code).join(", "));
    }
    return bytes;
  }
  async function serialized<T>(work: () => Promise<T>): Promise<T> {
    if (busy) throw new SdkError("SDK.STALE_ARTIFACT", "Adapter is processing another job operation.");
    busy = true;
    try {
      return await work();
    } finally {
      busy = false;
    }
  }
  function requireOriginal(request: ApprovedRequest): void {
    if (request.scopeId !== scopeId || request.requestId !== requestId ||
        request.payload.byteLength !== binding.original.byteLength) {
      throw new SdkError("SDK.STALE_ARTIFACT", "Approved request does not match this frozen Submit.");
    }
    const expected = binding.original.copyBytes();
    if (!request.payload.copyBytes().every((byte, index) => byte === expected[index])) {
      throw new SdkError("SDK.STALE_ARTIFACT", "Approved bytes do not match this frozen Submit.");
    }
  }
  async function readAcceptance(): Promise<Job> {
    if (recoverSubmission === undefined) {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Provider does not offer read-only recovery.");
    }
    const receipt = await recoverSubmission(binding.original);
    if (receipt === undefined) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Provider has no matching retained acceptance.");
    const recovered = inspectGenerationSubmission(readReply(receipt, initialMessageId), maxMessageBytes, binding);
    if (recovered.job === null) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Provider has no matching accepted job.");
    current = recovered.job;
    return project(current);
  }
  async function control(id: string, known: string | undefined, operation: "statusRequest" | "cancel"): Promise<Job> {
    return serialized(async () => {
      if (id === requestId && known === undefined && operation === "statusRequest" &&
          current === undefined && emitted && recoverSubmission !== undefined) {
        return readAcceptance();
      }
      const previous = current;
      if (id !== requestId || !previous || (known !== undefined && known !== previous.jobId)) {
        throw new SdkError("SDK.STALE_ARTIFACT", "No matching accepted job is available. No Submit was sent.");
      }
      const messageId = nextMessageId();
      if (typeof messageId !== "string" || !messageId || messageIds.has(messageId)) {
        throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a new job control message ID.");
      }
      const payload = { jobId: previous.jobId, requestSha256: previous.requestSha256,
        ...(operation === "statusRequest" && { afterSequence: previous.sequence }) };
      const message = ByteSequence.capture(new TextEncoder().encode(JSON.stringify({
        protocol: "OSTF-Generation-Exchange", protocolVersion: "1.1.0", messageId, operation, payload,
      })), maxMessageBytes);
      messageIds.add(messageId);
      const reply = await receive(message, messageId, previous.jobId);
      const request = message.copyBytes();
      const update = operation === "statusRequest"
        ? inspectGenerationStatusReply(request, reply, maxMessageBytes, binding, previous)
        : inspectGenerationCancellationReply(request, reply, maxMessageBytes, binding, previous);
      current = update.current;
      if ("disposition" in update && update.disposition === "denied") {
        throw new SdkError("SDK.INVALID_ARGUMENT", "Provider denied cancellation.");
      }
      return project(current);
    });
  }
  return Object.freeze({
    submit: request => serialized(async () => {
      requireOriginal(request);
      if (emitted) throw new SdkError("SDK.IDEMPOTENCY_CONFLICT", "Submit was already attempted.");
      emitted = true;
      const reply = await receive(binding.original, initialMessageId);
      const response = inspectGenerationSubmission(reply, maxMessageBytes, binding);
      if (!response.job) throw new SdkError("SDK.INVALID_STRUCTURE", "Provider rejected the Generation Exchange Submit.");
      current = response.job;
      return project(current);
    }),
    status: (id, known) => control(id, known, "statusRequest"),
    cancel: (id, known) => control(id, known, "cancel"),
    ...(recoverSubmission !== undefined && {
      recover: (request: ApprovedRequest) => serialized(async () => {
        requireOriginal(request);
        if (current !== undefined) throw new SdkError("SDK.IDEMPOTENCY_CONFLICT", "Use status for an accepted job.");
        emitted = true;
        return readAcceptance();
      }),
    }),
  } satisfies Transport);
}
