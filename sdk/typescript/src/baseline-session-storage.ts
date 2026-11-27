import { ByteSequence } from "./index.js";
import { SdkError } from "./errors.js";
import { saveEfficientCheckpoint, type EfficientCheckpointStorage } from "./efficient_checkpoint_storage.js";
import { verifyBaselineSessionStateHistory } from "./native-session.js";
import type { OstfpLimits } from "./zip.js";

const magic = Uint8Array.of(79, 83, 84, 70, 83, 48, 55, 1);

function checkStorageArguments(namespace: string, maxBytes: number) {
  if (typeof namespace !== "string" || !namespace || !Number.isSafeInteger(maxBytes) || maxBytes < 0) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a session storage namespace and byte limit.");
  }
}

function encode(records: readonly ByteSequence[], maxBytes: number) {
  let size = magic.length;
  for (const record of records) {
    size += 4 + record.byteLength;
    if (size > maxBytes || !Number.isSafeInteger(size) || record.byteLength > 0xffffffff) {
      throw new SdkError("SDK.RESOURCE_LIMIT", "Session checkpoint exceeds its byte limit.");
    }
  }
  const output = new Uint8Array(size);
  const view = new DataView(output.buffer);
  output.set(magic);
  let offset = magic.length;
  for (const record of records) {
    view.setUint32(offset, record.byteLength);
    output.set(record.copyBytes(), offset + 4);
    offset += 4 + record.byteLength;
  }
  return ByteSequence.capture(output, maxBytes);
}

function decode(bytes: ByteSequence, maxBytes: number) {
  if (bytes.byteLength > maxBytes) throw new SdkError("SDK.RESOURCE_LIMIT", "Session checkpoint exceeds its byte limit.");
  const data = bytes.copyBytes();
  const invalid = () => new SdkError("SDK.INVALID_STRUCTURE", "Invalid baseline session checkpoint.");
  if (!magic.every((byte, i) => data[i] === byte)) throw invalid();
  const view = new DataView(data.buffer, data.byteOffset, data.byteLength);
  const records: Uint8Array[] = [];
  let offset = magic.length;
  while (offset < data.length) {
    if (records.length >= 100003 || data.length - offset < 4) throw invalid();
    const size = view.getUint32(offset);
    offset += 4;
    if (size === 0 || size > data.length - offset) throw invalid();
    records.push(data.subarray(offset, offset + size));
    offset += size;
  }
  const [score, snapshot, ...events] = records;
  if (!score || !snapshot) throw invalid();
  return { score, snapshot, events };
}

export async function initializeBaselineSessionHistory(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number,
  score: Uint8Array, snapshot: Uint8Array, limits: OstfpLimits, maxDocumentBytes: number, authenticatedParticipantId: string) {
  checkStorageArguments(namespace, maxBytes);
  const verified = await verifyBaselineSessionStateHistory(score, snapshot, [], limits, maxDocumentBytes, authenticatedParticipantId);
  return saveEfficientCheckpoint(storage, namespace, undefined, encode([verified.score, verified.originalSnapshot], maxBytes), maxBytes);
}

export async function readBaselineSessionHistory(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number,
  limits: OstfpLimits, maxDocumentBytes: number, authenticatedParticipantId: string) {
  checkStorageArguments(namespace, maxBytes);
  const checkpoint = await storage.read(namespace);
  if (checkpoint === undefined) return undefined;
  const { score, snapshot, events } = decode(checkpoint.bytes, maxBytes);
  const history = await verifyBaselineSessionStateHistory(score, snapshot, events, limits, maxDocumentBytes, authenticatedParticipantId);
  if (history.events.length !== events.length) throw new SdkError("SDK.INVALID_STRUCTURE", "Checkpoint contains redundant events.");
  return Object.freeze({ revision: checkpoint.revision, history });
}

export async function commitBaselineSessionStateEvent(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number,
  event: Uint8Array, limits: OstfpLimits, maxDocumentBytes: number, authenticatedParticipantId: string) {
  checkStorageArguments(namespace, maxBytes);
  const incoming = ByteSequence.capture(event, maxDocumentBytes);
  const checkpoint = await storage.read(namespace);
  if (checkpoint === undefined) return Object.freeze({ state: "conflict" as const });
  const { score, snapshot, events } = decode(checkpoint.bytes, maxBytes);
  const history = await verifyBaselineSessionStateHistory(score, snapshot, [...events, incoming.copyBytes()],
    limits, maxDocumentBytes, authenticatedParticipantId);
  if (events.some((event, index) => {
    const retained = history.events[index]?.copyBytes();
    return retained === undefined || retained.length !== event.length || event.some((byte, i) => byte !== retained[i]);
  })) throw new SdkError("SDK.INVALID_STRUCTURE", "Checkpoint contains redundant events.");
  if (history.events.length === events.length) {
    return Object.freeze({ state: "replayed" as const, revision: checkpoint.revision, stateRevision: history.stateRevision });
  }
  if (history.events.length !== events.length + 1) throw new SdkError("SDK.INVALID_STRUCTURE", "Checkpoint contains redundant events.");
  const written = await saveEfficientCheckpoint(storage, namespace, checkpoint.revision,
    encode([history.score, history.originalSnapshot, ...history.events], maxBytes), maxBytes);
  return written.state === "saved" ? Object.freeze({ ...written, stateRevision: history.stateRevision }) : written;
}
