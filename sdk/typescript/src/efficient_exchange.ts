import { ByteSequence, SdkError } from "./index.js";
import { equalJson, jsonMemberByteLength, parseJson, resolvePointer } from "./json.js";
import { closedMusicalSnapshotDocuments, inspectDeclaredResourceRegistry, inspectOstfp, isFixedTransferHistory, matchesAssetDeclaration } from "./package.js";
import type { OstfpInspection } from "./package.js";
import { decodeZipPath, zipPathKey } from "./zip-path.js";
import { writeStoredOstfp } from "./zip.js";
import type { OstfpLimits } from "./zip.js";

const limitKeys = [
  "maxInventoryBytes", "maxMemberBytes", "maxChunkBytes", "maxFragmentBytes",
  "maxRecipeSegments", "maxStagedBytes", "maxTransactions",
] as const;
const operations = new Set([
  "inventoryRequest", "inventory", "blobRequest", "blobChunk", "fragmentRequest", "fragment",
  "propose", "proposalStatus", "statusRequest", "commit", "commitResult", "discard", "diagnostic",
]);

export interface EfficientInventoryRequest {
  readonly original: ByteSequence;
  readonly messageId: string;
  readonly inReplyTo?: string;
  readonly projectId: string;
  readonly inventorySha256?: string;
  readonly limits: Readonly<Partial<Record<typeof limitKeys[number], number>>>;
}

function invalid(pointer: string): never {
  throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Efficient Exchange value at " + (pointer || "/") + ".");
}

function object(value: unknown, pointer: string, keys?: readonly string[]): Record<string, unknown> {
  if (value === null || typeof value !== "object" || Array.isArray(value) ||
      (keys !== undefined && Object.keys(value).some((key) => !keys.includes(key)))) invalid(pointer);
  return value as Record<string, unknown>;
}

function id(value: unknown, pointer: string): string {
  if (typeof value !== "string" || !/^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}(?![\s\S])/.test(value)) invalid(pointer);
  return value;
}

function envelope(rootValue: unknown, expected: "inventoryRequest" | "inventory" | "blobRequest" | "blobChunk" | "fragmentRequest" | "fragment" | "propose" | "statusRequest" | "discard" | "proposalStatus" | "commit" | "commitResult") {
  const root = object(rootValue, "", [
    "protocol", "protocolVersion", "messageId", "operation", "payload", "inReplyTo", "extensions",
  ]);
  if (root.protocol !== "OSTF-Efficient-Exchange" || root.protocolVersion !== "1.0.0") {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected OSTF Efficient Exchange 1.0.0.");
  }
  const messageId = id(root.messageId, "/messageId");
  const inReplyTo = "inReplyTo" in root ? id(root.inReplyTo, "/inReplyTo") : undefined;
  if (typeof root.operation !== "string" || !operations.has(root.operation)) invalid("/operation");
  if (root.operation !== expected) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "unsupported-operation: expected " + expected + ".");
  }
  if ("extensions" in root) {
    for (const [namespace, value] of Object.entries(object(root.extensions, "/extensions"))) {
      if (!/^[a-z][a-z0-9-]*(?:\.[a-z0-9-]+)+(?![\s\S])/.test(namespace)) invalid("/extensions");
      const pointer = "/extensions/" + namespace;
      const extension = object(value, pointer, ["version", "data"]);
      if (typeof extension.version !== "string" || !extension.version) invalid(pointer + "/version");
      object(extension.data, pointer + "/data");
    }
  }
  return { payload: root.payload, messageId, inReplyTo };
}

/** Inspect a bounded inventory request and keep the original request bytes. */
export function inspectEfficientInventoryRequest(source: Uint8Array, maxByteLength: number): EfficientInventoryRequest {
  const original = ByteSequence.capture(source, maxByteLength);
  const message = envelope(parseJson(original.copyBytes()), "inventoryRequest");
  const { messageId, inReplyTo } = message;
  const payload = object(message.payload, "/payload", ["projectId", "inventorySha256", "limits"]);
  const projectId = id(payload.projectId, "/payload/projectId");
  const inventorySha256 = payload.inventorySha256;
  if ("inventorySha256" in payload &&
      (typeof inventorySha256 !== "string" || !/^[0-9a-f]{64}(?![\s\S])/.test(inventorySha256))) {
    invalid("/payload/inventorySha256");
  }
  const parsedLimits = "limits" in payload ? object(payload.limits, "/payload/limits", limitKeys) : {};
  const limits: Partial<Record<typeof limitKeys[number], number>> = {};
  for (const key of limitKeys) {
    if (!(key in parsedLimits)) continue;
    const value = parsedLimits[key];
    if (typeof value !== "number" || !Number.isSafeInteger(value) || value < 1) invalid("/payload/limits/" + key);
    limits[key] = value;
  }
  return Object.freeze({ original, messageId, projectId, limits: Object.freeze(limits),
    ...(inReplyTo === undefined ? {} : { inReplyTo }),
    ...(typeof inventorySha256 === "string" ? { inventorySha256 } : {}) });
}

function digest(value: unknown, pointer: string): string {
  if (typeof value !== "string" || !/^[0-9a-f]{64}(?![\s\S])/.test(value)) invalid(pointer);
  return value;
}

function byteLength(value: unknown, pointer: string): number {
  if (typeof value !== "number" || !Number.isSafeInteger(value) || value < 0) invalid(pointer);
  return value;
}

function array(value: unknown, pointer: string): readonly unknown[] {
  if (!Array.isArray(value)) invalid(pointer);
  return value;
}

/** Verify a standalone BoundInventory record and inspect its declared file closure. */
export type InventoryMemberAvailability = "missing" | "verified" | "identity-mismatch" | "manifest-view-mismatch";

/** Author a closed full-project Efficient Exchange inventory for a fixed 5.4 OSTFP. */
export async function makeFullProjectInventory(
  source: Uint8Array, limits: OstfpLimits, maxInventoryBytes: number, maxRecordBytes: number,
) {
  const project = await inspectClosedInventoryProject(source, limits, maxInventoryBytes, maxRecordBytes);
  const inventory = await authorInventory(project, "full-project", maxInventoryBytes, maxRecordBytes);
  return Object.freeze({ project, inventory });
}

/** Bind an already history-free 5.4 snapshot for an Efficient Exchange transaction. */
export async function makeMusicalSnapshotInventory(
  source: Uint8Array, limits: OstfpLimits, maxInventoryBytes: number, maxRecordBytes: number,
) {
  const project = await inspectClosedInventoryProject(source, limits, maxInventoryBytes, maxRecordBytes);
  closedMusicalSnapshotDocuments(project);
  const inventory = await authorInventory(project, "musical-snapshot", maxInventoryBytes, maxRecordBytes);
  return Object.freeze({ project, inventory });
}

async function inspectClosedInventoryProject(source: Uint8Array, limits: OstfpLimits, maxInventoryBytes: number, maxRecordBytes: number) {
  if (![maxInventoryBytes, maxRecordBytes].every(n => Number.isSafeInteger(n) && n >= 0)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected nonnegative inventory and record byte limits.");
  }
  const project = await inspectOstfp(source, limits);
  if (project.requiredOpaqueDocumentPaths.length) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Required opaque documents need dependency review.");
  }
  if (project.unresolvedExternalAssetIds.length || project.unboundResources.length ||
      project.resourceUses.some(use => use.status !== "bound")) {
    throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Transfer inventory requires closed local dependencies.");
  }
  return project;
}

async function authorInventory(project: OstfpInspection, kind: "full-project" | "musical-snapshot",
  maxInventoryBytes: number, maxRecordBytes: number) {
  const manifestBytes = project.readMember("manifest.json");
  if (manifestBytes.byteLength > maxInventoryBytes) throw new SdkError("SDK.RESOURCE_LIMIT", "Manifest exceeds the inventory limit.");
  const raw = manifestBytes.copyBytes();
  const manifest = parseJson(raw, "round-trip") as {
    projectId: string; assets: { path: string; mediaType: string }[];
  };
  const media = new Map(manifest.assets.map(asset => [asset.path, asset.mediaType]));
  media.set("mimetype", "text/plain");
  for (const path of project.opaqueDocumentPaths) media.set(path, "application/octet-stream");
  const prefix = JSON.stringify({ format: "OSTF-Transfer-Inventory", version: "1.0.0", projectId: manifest.projectId,
    kind, closure: "closed", manifestPath: "manifest.json" }).slice(0, -1) + ',"manifest":';
  const memberPrefix = ',"members":[';
  const encoder = new TextEncoder();
  let size = encoder.encode(prefix).length + raw.length + memberPrefix.length + 2;
  const rows: string[] = [];
  const members = new Map<string, ByteSequence>();
  for (const path of project.memberPaths) {
    const member = project.readMember(path);
    const { sha256, byteLength } = await member.identify();
    const row = JSON.stringify({ path, blob: { sha256, byteLength }, mediaType: media.get(path) ?? "application/json" });
    size += encoder.encode(row).length + (rows.length ? 1 : 0);
    if (size > maxInventoryBytes) throw new SdkError("SDK.RESOURCE_LIMIT", "Inventory exceeds its byte limit.");
    rows.push(row);
    members.set(path, member);
  }
  const value = prefix + new TextDecoder("utf-8", { fatal: true }).decode(raw) + memberPrefix + rows.join(",") + "]}";
  const inventory = ByteSequence.capture(encoder.encode(value), maxInventoryBytes);
  const { sha256, byteLength } = await inventory.identify();
  const header = JSON.stringify({ sha256, byteLength }).slice(0, -1) + ',"dataBase64":"';
  const middle = '","value":';
  if (header.length + 4 * Math.ceil(byteLength / 3) + middle.length + byteLength + 1 > maxRecordBytes) {
    throw new SdkError("SDK.RESOURCE_LIMIT", "Bound inventory exceeds its record byte limit.");
  }
  const record = encoder.encode(header + encodeBase64(inventory.copyBytes()) + middle + value + "}");
  const inspected = await inspectBoundInventory(record, maxRecordBytes, maxInventoryBytes, members);
  if (inspected.availability.some(row => row.status !== "verified")) invalid("/value/members");
  if (inspected.bindingEvidence.some(row => row.status !== "matched-declaration")) invalid("/value/manifest/bindings");
  return inspected;
}

export async function inspectBoundInventory(
  source: Uint8Array, maxRecordBytes: number, maxInventoryBytes: number,
  localMembers?: ReadonlyMap<string, ByteSequence>,
) {
  const original = ByteSequence.capture(source, maxRecordBytes);
  return inspectInventoryRecord(original, parseJson(original.copyBytes(), "round-trip"),
    maxInventoryBytes, localMembers);
}

/** Inspect an inventory publication while retaining the complete envelope bytes. */
export async function inspectEfficientInventoryResponse(
  source: Uint8Array, maxMessageBytes: number, maxInventoryBytes: number,
  localMembers?: ReadonlyMap<string, ByteSequence>,
) {
  const original = ByteSequence.capture(source, maxMessageBytes);
  const message = envelope(parseJson(original.copyBytes(), "round-trip"), "inventory");
  const payload = object(message.payload, "/payload", ["record"]);
  const inspection = await inspectInventoryRecord(original, payload.record, maxInventoryBytes, localMembers);
  return Object.freeze({ ...inspection, messageId: message.messageId,
    ...(message.inReplyTo === undefined ? {} : { inReplyTo: message.inReplyTo }) });
}

async function inspectInventoryRecord(
  original: ByteSequence, value: unknown, maxInventoryBytes: number,
  localMembers?: ReadonlyMap<string, ByteSequence>,
) {
  if (!Number.isSafeInteger(maxInventoryBytes) || maxInventoryBytes < 0) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative inventory byte limit.");
  }
  const bound = object(value, "", ["sha256", "byteLength", "dataBase64", "value"]);
  const sha256 = digest(bound.sha256, "/sha256");
  const size = byteLength(bound.byteLength, "/byteLength");
  if (size === 0) invalid("/byteLength");
  if (size > maxInventoryBytes) throw new SdkError("SDK.RESOURCE_LIMIT", "Inventory exceeds its decoded byte limit.");
  const inventoryBytes = decodeExactBase64(bound.dataBase64, size, maxInventoryBytes, "/dataBase64");
  const inventoryIdentity = await inventoryBytes.identify();
  if (inventoryIdentity.sha256 !== sha256) invalid("/sha256");
  const inventory = object(parseJson(inventoryBytes.copyBytes(), "round-trip"), "/value", [
    "format", "version", "projectId", "kind", "closure", "manifestPath", "manifest", "members",
  ]);
  if (!equalJson(inventory, bound.value)) invalid("/value");
  const { kind } = inventory;
  if (inventory.format !== "OSTF-Transfer-Inventory" || inventory.version !== "1.0.0" ||
      (kind !== "full-project" && kind !== "musical-snapshot") ||
      inventory.closure !== "closed" || inventory.manifestPath !== "manifest.json") invalid("/value");
  const projectId = id(inventory.projectId, "/value/projectId");
  const manifest = object(inventory.manifest, "/value/manifest", [
    "packageFormat", "packageVersion", "projectId", "title", "score", "documents", "assets",
    "bindings", "externalAssets", "metadata", "extensions",
  ]);
  if (manifest.packageFormat !== "OSTFP" || manifest.packageVersion !== "1.4.0" ||
      manifest.projectId !== projectId || typeof manifest.title !== "string") invalid("/value/manifest");
  const bindings = array(manifest.bindings, "/value/manifest/bindings");
  if ("externalAssets" in manifest && array(manifest.externalAssets, "/value/manifest/externalAssets").length) {
    invalid("/value/manifest/externalAssets");
  }

  const members = new Map<string, Readonly<{ path: string; sha256: string; byteLength: number; mediaType: string }>>();
  const keys = new Set<string>();
  for (const item of array(inventory.members, "/value/members")) {
    const member = object(item, "/value/members", ["path", "blob", "mediaType"]);
    const { path, mediaType } = member;
    if (typeof path !== "string" || path.endsWith("/") || /[\uD800-\uDFFF]/u.test(path) ||
        typeof mediaType !== "string" || !mediaType) invalid("/value/members");
    decodeZipPath(new TextEncoder().encode(path), 0x800);
    const key = zipPathKey(path);
    if (keys.has(key)) invalid("/value/members");
    keys.add(key);
    const blob = object(member.blob, "/value/members/blob", ["sha256", "byteLength"]);
    members.set(path, Object.freeze({ path, mediaType,
      sha256: digest(blob.sha256, "/value/members/blob/sha256"),
      byteLength: byteLength(blob.byteLength, "/value/members/blob/byteLength") }));
  }
  if (!members.has("manifest.json")) invalid("/value/members");
  const declared = new Set(["manifest.json", "mimetype"]);
  function requireMember(descriptor: unknown, pointer: string, asset = false): void {
    const entry = object(descriptor, pointer);
    const path = entry.path;
    if (typeof path !== "string" || declared.has(path)) invalid(pointer);
    const member = members.get(path);
    if (!member || member.sha256 !== digest(entry.sha256, pointer + "/sha256") ||
        (asset && (member.mediaType !== entry.mediaType ||
          member.byteLength !== byteLength(entry.sizeBytes, pointer + "/sizeBytes")))) invalid(pointer);
    declared.add(path);
  }
  requireMember(manifest.score, "/value/manifest/score");
  for (const input of array(manifest.documents, "/value/manifest/documents")) {
    const entry = object(input, "/value/manifest/documents");
    requireMember(entry, "/value/manifest/documents");
    if (kind === "musical-snapshot" && isFixedTransferHistory(entry)) {
      invalid("/value/manifest/documents");
    }
  }
  const documentPaths = new Set(declared);
  documentPaths.delete("manifest.json");
  documentPaths.delete("mimetype");
  const assetIds = new Map<string, Record<string, unknown>>();
  for (const input of array(manifest.assets, "/value/manifest/assets")) {
    const entry = object(input, "/value/manifest/assets");
    requireMember(entry, "/value/manifest/assets", true);
    const assetId = id(entry.id, "/value/manifest/assets/id");
    if (assetIds.has(assetId)) invalid("/value/manifest/assets/id");
    assetIds.set(assetId, entry);
  }
  const bindingKeys = new Set<string>();
  const declaredBindings: { documentPath: string; resourceKind: string; resourceId: string; assetId: string }[] = [];
  const kinds = ["coreResource", "productionAsset", "generationResource", "expressionResource",
    "dspResource", "reproducibilityResource"];
  for (const [index, input] of bindings.entries()) {
    const pointer = "/value/manifest/bindings/" + index;
    const binding = object(input, pointer, ["documentPath", "resourceId", "assetId", "resourceKind"]);
    const resource = id(binding.resourceId, pointer + "/resourceId");
    const asset = id(binding.assetId, pointer + "/assetId");
    const { documentPath, resourceKind } = binding;
    if (typeof documentPath !== "string" || !documentPaths.has(documentPath) ||
        typeof resourceKind !== "string" || !kinds.includes(resourceKind) || !assetIds.has(asset)) invalid(pointer);
    const key = JSON.stringify([documentPath, resourceKind, resource]);
    if (bindingKeys.has(key)) invalid(pointer);
    bindingKeys.add(key);
    declaredBindings.push({ documentPath, resourceKind, resourceId: resource, assetId: asset });
  }
  if ([...members.keys()].some((path) => !declared.has(path))) invalid("/value/members");
  const availability = [];
  const verified = new Map<string, ByteSequence>();
  const localSnapshot = [...members.values()].map((member) => ({ member, local: localMembers?.get(member.path) }));
  for (const { member, local } of localSnapshot) {
    let status: InventoryMemberAvailability = "missing";
    if (local !== undefined) {
      status = "identity-mismatch";
      if (local.byteLength === member.byteLength && (await local.identify()).sha256 === member.sha256) {
        status = "verified";
        if (member.path === "manifest.json") {
          try {
            if (!equalJson(parseJson(local.copyBytes(), "round-trip"), manifest)) status = "manifest-view-mismatch";
          } catch (error) {
            if (!(error instanceof SdkError)) throw error;
            status = "manifest-view-mismatch";
          }
        }
      }
    }
    if (local !== undefined && status === "verified") verified.set(member.path, local);
    availability.push(Object.freeze({ path: member.path, status }));
  }
  const score = object(manifest.score, "/value/manifest/score");
  const documents = new Map<string, Record<string, unknown>>();
  for (const input of array(manifest.documents, "/value/manifest/documents")) {
    const document = object(input, "/value/manifest/documents");
    documents.set(document.path as string, document);
  }
  const registries = new Map<string, ReturnType<typeof inspectDeclaredResourceRegistry> | null>();
  const bindingEvidence = declaredBindings.map((binding) => {
    const { documentPath, resourceKind, resourceId, assetId } = binding;
    const document = verified.get(documentPath);
    let status = "document-not-verified";
    if (document !== undefined) {
      const scoreDocument = documentPath === score.path;
      if (!registries.has(documentPath)) {
        try {
          registries.set(documentPath, inspectDeclaredResourceRegistry(document,
            scoreDocument ? score : documents.get(documentPath)!, scoreDocument));
        } catch (error) {
          if (!(error instanceof SdkError)) throw error;
          registries.set(documentPath, null);
        }
      }
      const registry = registries.get(documentPath);
      if (!registry) status = "invalid-resource-registry";
      else if (registry.kind !== resourceKind) status = "resource-kind-mismatch";
      else {
        const resource = registry.resources.get(resourceId);
        const asset = assetIds.get(assetId)!;
        if (!resource) status = "missing-resource";
        else status = matchesAssetDeclaration(resource, asset, asset.sizeBytes as number) ?
          "matched-declaration" : "resource-metadata-mismatch";
      }
    }
    return Object.freeze({ ...binding, status });
  });
  return Object.freeze({ original, inventoryBytes, inventoryIdentity, projectId, kind,
    members: Object.freeze([...members.values()]), availability: Object.freeze(availability),
    bindingEvidence: Object.freeze(bindingEvidence) });
}

function decodeExactBase64(data: unknown, size: number, maxBytes: number, pointer: string): ByteSequence {
  const padding = (3 - size % 3) % 3;
  if (typeof data !== "string" || data.length !== 4 * Math.ceil(size / 3) ||
      !data.endsWith("=".repeat(padding)) || /[^A-Za-z0-9+/]/.test(data.slice(0, data.length - padding))) {
    invalid(pointer);
  }
  const binary = atob(data);
  if (binary.length !== size || btoa(binary) !== data) invalid(pointer);
  return ByteSequence.capture(Uint8Array.from(binary, (char) => char.charCodeAt(0)), maxBytes);
}

function blobRange(payload: Record<string, unknown>) {
  const blob = object(payload.blob, "/payload/blob", ["sha256", "byteLength"]);
  const whole = byteLength(blob.byteLength, "/payload/blob/byteLength");
  const sha256 = digest(blob.sha256, "/payload/blob/sha256");
  const offset = byteLength(payload.offset, "/payload/offset");
  const length = byteLength(payload.byteLength, "/payload/byteLength");
  if (offset > whole || length > whole - offset || (length === 0 && whole !== 0)) invalid("/payload");
  return { blob: Object.freeze({ sha256, byteLength: whole }), offset, byteLength: length };
}

/** Inspect a bounded half-open request without obtaining any bytes. */
export function inspectEfficientBlobRequest(source: Uint8Array, maxMessageBytes: number, maxChunkBytes: number) {
  if (!Number.isSafeInteger(maxChunkBytes) || maxChunkBytes < 0) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative chunk byte limit.");
  }
  const original = ByteSequence.capture(source, maxMessageBytes);
  const { payload, messageId, inReplyTo } = envelope(parseJson(original.copyBytes()), "blobRequest");
  const range = blobRange(object(payload, "/payload", ["blob", "offset", "byteLength"]));
  if (range.byteLength > maxChunkBytes) throw new SdkError("SDK.RESOURCE_LIMIT", "Requested chunk exceeds its byte limit.");
  return Object.freeze({ original, messageId, inReplyTo, ...range });
}

/** Inspect a response against an already inspected request. */
export async function inspectEfficientBlobChunk(
  source: Uint8Array, maxMessageBytes: number, request: ReturnType<typeof inspectEfficientBlobRequest>,
) {
  const original = ByteSequence.capture(source, maxMessageBytes);
  const { payload, messageId, inReplyTo } = envelope(parseJson(original.copyBytes()), "blobChunk");
  const body = object(payload, "/payload", ["blob", "offset", "byteLength", "chunkSha256", "dataBase64"]);
  const range = blobRange(body);
  if (inReplyTo !== undefined && inReplyTo !== request.messageId) invalid("/inReplyTo");
  if (range.blob.sha256 !== request.blob.sha256 || range.blob.byteLength !== request.blob.byteLength ||
      range.offset !== request.offset || range.byteLength !== request.byteLength) invalid("/payload");
  const chunkSha256 = digest(body.chunkSha256, "/payload/chunkSha256");
  const chunk = decodeExactBase64(body.dataBase64, range.byteLength, request.byteLength, "/payload/dataBase64");
  if ((await chunk.identify()).sha256 !== chunkSha256) invalid("/payload/chunkSha256");
  if (range.byteLength === range.blob.byteLength && chunkSha256 !== range.blob.sha256) invalid("/payload/blob/sha256");
  return Object.freeze({ original, messageId, inReplyTo, ...range, chunkSha256, chunk });
}

/** Restore a retained chunk by checking its original request and reply again. */
export function restoreEfficientBlobChunk(
  requestBytes: Uint8Array, replyBytes: Uint8Array, maxMessageBytes: number, maxChunkBytes: number,
) {
  const request = inspectEfficientBlobRequest(requestBytes, maxMessageBytes, maxChunkBytes);
  return inspectEfficientBlobChunk(replyBytes, maxMessageBytes, request);
}

/** Assemble inspected pieces only after exact coverage and whole-blob verification. */
export async function assembleEfficientBlob(
  blob: Readonly<{ sha256: string; byteLength: number }>,
  chunks: readonly Awaited<ReturnType<typeof inspectEfficientBlobChunk>>[],
  maxBlobBytes: number, maxChunks: number,
): Promise<ByteSequence> {
  if (!Number.isSafeInteger(maxBlobBytes) || maxBlobBytes < 0 ||
      !Number.isSafeInteger(maxChunks) || maxChunks < 0) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected nonnegative blob byte and chunk count limits.");
  }
  const size = byteLength(blob.byteLength, "/blob/byteLength");
  const expected = digest(blob.sha256, "/blob/sha256");
  if (size > maxBlobBytes || chunks.length > maxChunks) {
    throw new SdkError("SDK.RESOURCE_LIMIT", "Blob assembly exceeds its byte or chunk count limit.");
  }
  if (!chunks.length) invalid("/chunks");
  const ordered = [...chunks].sort((left, right) => left.offset - right.offset);
  let edge = 0;
  let gap = false;
  let previousBytes: Uint8Array = new Uint8Array(0);
  let previousStart = 0;
  for (const piece of ordered) {
    const start = byteLength(piece.offset, "/chunks/offset");
    const length = byteLength(piece.byteLength, "/chunks/byteLength");
    if (piece.blob.sha256 !== expected || piece.blob.byteLength !== size || start > size ||
        length > size - start || (length === 0 && size !== 0) || piece.chunk.byteLength !== length) {
      invalid("/chunks");
    }
    if ((await piece.chunk.identify()).sha256 !== piece.chunkSha256) invalid("/chunks/chunkSha256");
    const end = start + length;
    gap ||= start > edge;
    const bytes = piece.chunk.copyBytes();
    for (let position = start; position < Math.min(edge, end); position++) {
      if (bytes[position - start] !== previousBytes[position - previousStart]) {
        throw new SdkError("SDK.INVALID_STRUCTURE", "Conflicting overlapping blob chunks.");
      }
    }
    if (end > edge) {
      edge = end;
      previousBytes = bytes;
      previousStart = start;
    }
  }
  if (gap || edge !== size) throw new SdkError("SDK.INVALID_STRUCTURE", "Blob chunk coverage is incomplete.");
  const output = new Uint8Array(size);
  for (const piece of ordered) output.set(piece.chunk.copyBytes(), piece.offset);
  const result = ByteSequence.capture(output, maxBlobBytes);
  if ((await result.identify()).sha256 !== expected) invalid("/blob/sha256");
  return result;
}

function encodeBase64(bytes: Uint8Array): string {
  let binary = "";
  for (let offset = 0; offset < bytes.length; offset += 4096) {
    binary += String.fromCharCode(...bytes.subarray(offset, offset + 4096));
  }
  return btoa(binary);
}

function blobChunkBytes(messageId: string, inReplyTo: string, range: ReturnType<typeof blobRange>, chunkSha256: string, dataBase64: string) {
  const { blob, offset, byteLength } = range;
  const response = { protocol: "OSTF-Efficient-Exchange", protocolVersion: "1.0.0", operation: "blobChunk",
    messageId, inReplyTo, payload: { blob, offset, byteLength, chunkSha256, dataBase64 } };
  return new TextEncoder().encode(JSON.stringify(response));
}

function requireBlobReplySpace(messageId: string, inReplyTo: string, range: ReturnType<typeof blobRange>, limit: number) {
  const overhead = blobChunkBytes(messageId, inReplyTo, range, range.blob.sha256, "").byteLength;
  if (4 * Math.ceil(range.byteLength / 3) > limit - overhead) {
    throw new SdkError("SDK.RESOURCE_LIMIT", "Requested chunk exceeds its message byte limit.");
  }
}

/** Serve one Efficient Exchange range through the host's authorized resolver. */
export async function readBlobRange(
  source: Uint8Array, messageId: string,
  resolve: (request: ReturnType<typeof inspectEfficientBlobRequest>) => ByteSequence | null | Promise<ByteSequence | null>,
  limits: { readonly maxBlobBytes: number; readonly maxChunkBytes: number; readonly maxMessageBytes: number },
): Promise<ByteSequence> {
  const { maxBlobBytes, maxChunkBytes, maxMessageBytes } = limits;
  if (typeof resolve !== "function" || !Number.isSafeInteger(maxBlobBytes) || maxBlobBytes < 0) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a blob resolver and a nonnegative blob byte limit.");
  }
  id(messageId, "/messageId");
  const request = inspectEfficientBlobRequest(source, maxMessageBytes, maxChunkBytes);
  if (request.blob.byteLength > maxBlobBytes) throw new SdkError("SDK.RESOURCE_LIMIT", "Complete blob exceeds its byte limit.");
  requireBlobReplySpace(messageId, request.messageId, request, maxMessageBytes);
  const original = await resolve(request);
  if (original === null) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "No authorized bytes for this request.");
  if (!(original instanceof ByteSequence)) throw new SdkError("SDK.INVALID_ARGUMENT", "Resolver must return immutable bytes or null.");
  return makeEfficientBlobChunk(request, original, messageId, maxChunkBytes, maxMessageBytes);
}

/** Author a local blobChunk response from an exact, caller-supplied blob. */
export async function makeEfficientBlobChunk(
  request: ReturnType<typeof inspectEfficientBlobRequest>, original: ByteSequence, messageId: string,
  maxChunkBytes: number, maxMessageBytes: number,
): Promise<ByteSequence> {
  id(messageId, "/messageId");
  id(request.messageId, "/inReplyTo");
  if (!Number.isSafeInteger(maxChunkBytes) || maxChunkBytes < 0 ||
      !Number.isSafeInteger(maxMessageBytes) || maxMessageBytes < 0) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected nonnegative chunk and message byte limits.");
  }
  const range = blobRange({ blob: request.blob, offset: request.offset, byteLength: request.byteLength });
  if (range.byteLength > maxChunkBytes) {
    throw new SdkError("SDK.RESOURCE_LIMIT", "Requested chunk exceeds its response limits.");
  }
  requireBlobReplySpace(messageId, request.messageId, range, maxMessageBytes);
  if (original.byteLength !== range.blob.byteLength || (await original.identify()).sha256 !== range.blob.sha256) {
    invalid("/payload/blob");
  }
  const bytes = original.copyRange(range.offset, range.byteLength, maxChunkBytes);
  const chunk = ByteSequence.capture(bytes, maxChunkBytes);
  const { sha256: chunkSha256 } = await chunk.identify();
  return ByteSequence.capture(blobChunkBytes(messageId, request.messageId, range, chunkSha256, encodeBase64(bytes)), maxMessageBytes);
}

/** Inspect selector syntax and bounds without resolving documents or entities. */
export function inspectEfficientFragmentRequest(source: Uint8Array, maxMessageBytes: number, maxSelectors: number) {
  if (!Number.isSafeInteger(maxSelectors) || maxSelectors < 0) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative selector count limit.");
  }
  const original = ByteSequence.capture(source, maxMessageBytes);
  const { payload, messageId, inReplyTo } = envelope(parseJson(original.copyBytes()), "fragmentRequest");
  const body = object(payload, "/payload", ["inventory", "selectors", "includeDeclaredDependencies", "maxBytes"]);
  const binding = object(body.inventory, "/payload/inventory", ["sha256", "byteLength"]);
  const inventory = Object.freeze({ sha256: digest(binding.sha256, "/payload/inventory/sha256"),
    byteLength: byteLength(binding.byteLength, "/payload/inventory/byteLength") });
  const maxBytes = byteLength(body.maxBytes, "/payload/maxBytes");
  const includeDeclaredDependencies = body.includeDeclaredDependencies;
  if (!maxBytes || typeof includeDeclaredDependencies !== "boolean") invalid("/payload");
  const requested = array(body.selectors, "/payload/selectors");
  if (!requested.length) invalid("/payload/selectors");
  if (requested.length > maxSelectors) throw new SdkError("SDK.RESOURCE_LIMIT", "Fragment selector count exceeds its limit.");
  const ids = new Set<string>();
  const selectors = requested.map((input, index) => {
    const location = "/payload/selectors/" + index;
    const selector = object(input, location, ["id", "documentPath", "pointer", "purpose", "entity"]);
    const selectorId = id(selector.id, location + "/id");
    if (ids.has(selectorId)) invalid(location + "/id");
    ids.add(selectorId);
    const { documentPath, pointer, purpose } = selector;
    if (typeof documentPath !== "string" || documentPath.endsWith("/") || /[\uD800-\uDFFF]/u.test(documentPath)) {
      invalid(location + "/documentPath");
    }
    decodeZipPath(new TextEncoder().encode(documentPath), 0x800);
    if (typeof pointer !== "string" || (pointer !== "" && !pointer.startsWith("/")) || /~(?![01])/.test(pointer)) {
      invalid(location + "/pointer");
    }
    if (purpose !== "target" && purpose !== "context" && purpose !== "dependency") invalid(location + "/purpose");
    let entity;
    if ("entity" in selector) {
      const where = location + "/entity";
      const reference = object(selector.entity, where, ["domain", "type", "id", "ownerId"]);
      const { domain, type } = reference;
      if (typeof domain !== "string" || !["core", "model", "notation", "production", "audio"].includes(domain) ||
          typeof type !== "string" || !/^[A-Za-z][A-Za-z0-9._:-]{0,63}(?![\s\S])/.test(type)) invalid(where);
      entity = Object.freeze({ domain, type, id: id(reference.id, where + "/id"),
        ...("ownerId" in reference ? { ownerId: id(reference.ownerId, where + "/ownerId") } : {}) });
    }
    return Object.freeze({ id: selectorId, documentPath, pointer, purpose, ...(entity ? { entity } : {}) });
  });
  return Object.freeze({ original, messageId, inReplyTo, inventory, maxBytes, includeDeclaredDependencies,
    selectors: Object.freeze(selectors) });
}

/** Build bounded fragment payload bytes from explicitly supplied, identity-checked local documents. */
export async function resolveEfficientFragment(
  request: ReturnType<typeof inspectEfficientFragmentRequest>,
  inventory: Awaited<ReturnType<typeof inspectBoundInventory>>,
  localDocuments: ReadonlyMap<string, ByteSequence>,
  maxPayloadBytes: number,
): Promise<ByteSequence> {
  if (!Number.isSafeInteger(maxPayloadBytes) || maxPayloadBytes < 0) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative fragment payload limit.");
  }
  if (request.inventory.sha256 !== inventory.inventoryIdentity.sha256 ||
      request.inventory.byteLength !== inventory.inventoryIdentity.byteLength) invalid("/inventory");
  const inventoryValue = object(parseJson(inventory.inventoryBytes.copyBytes(), "round-trip"), "/inventory");
  const manifest = object(inventoryValue.manifest, "/inventory/manifest");
  const scorePath = object(manifest.score, "/inventory/manifest/score").path;
  const documentPaths = new Set([scorePath]);
  for (const descriptor of array(manifest.documents, "/inventory/manifest/documents")) {
    documentPaths.add(object(descriptor, "/inventory/manifest/documents").path);
  }
  const members = new Map(inventory.members.map((member) => [member.path, member]));
  const locals = new Map(request.selectors.map(({ documentPath }) => [documentPath, localDocuments.get(documentPath)]));
  const documents = new Map<string, { value: unknown } | null>();
  const entries: Record<string, unknown>[] = [];
  const omissions: { selectorId: string; reason: string; detail: string }[] = [];
  const dependencyMembers: { path: string; mediaType: string; blob: { sha256: string; byteLength: number } }[] = [];
  const limit = Math.min(request.maxBytes, maxPayloadBytes);
  const encoder = new TextEncoder();
  function encode(): Uint8Array {
    return encoder.encode(JSON.stringify({
      inventory: request.inventory, entries, omissions, selectionComplete: omissions.length === 0,
      dependencyClosure: request.includeDeclaredDependencies ? "incomplete" : "not-requested", dependencyMembers,
    }));
  }
  for (const selector of request.selectors) {
    const { id: selectorId, documentPath, pointer, purpose } = selector;
    const member = members.get(documentPath);
    const local = locals.get(documentPath);
    if (!documentPaths.has(documentPath) || (selector.entity !== undefined &&
        (documentPath !== scorePath || selector.entity.domain !== "core" || selector.entity.ownerId !== undefined ||
          (selector.entity.type !== "track" && selector.entity.type !== "section")))) {
      omissions.push({ selectorId, reason: "unsupported", detail: "Selector requires unsupported document or entity resolution." });
      continue;
    }
    if (!member || !local) {
      omissions.push({ selectorId, reason: "not-found", detail: "Pinned document bytes are unavailable." });
      continue;
    }
    if (!documents.has(documentPath)) {
      let document = null;
      if (local.byteLength === member.byteLength && (await local.identify()).sha256 === member.sha256) {
        try {
          document = { value: parseJson(local.copyBytes(), "round-trip") };
        } catch (error) {
          if (!(error instanceof SdkError)) throw error;
        }
      }
      documents.set(documentPath, document);
    }
    const document = documents.get(documentPath);
    if (!document) {
      omissions.push({ selectorId, reason: "unsupported", detail: "Local bytes do not identify a supported pinned JSON document." });
      continue;
    }
    const value = resolvePointer(document.value, pointer);
    if (value === undefined) {
      omissions.push({ selectorId, reason: "not-found", detail: "JSON Pointer does not exist in the pinned document." });
      continue;
    }
    if (selector.entity !== undefined && !matchesFragmentCoreEntity(document.value, pointer, value, selector.entity)) {
      omissions.push({ selectorId, reason: "not-found", detail: "Core entity does not match the selected value." });
      continue;
    }
    entries.push({ selectorId, documentPath, documentSha256: member.sha256, pointer, purpose, value });
    if (encode().byteLength > limit) {
      entries.pop();
      omissions.push({ selectorId, reason: "too-large", detail: "Exact value exceeds the fragment payload budget." });
    }
  }
  let bytes = encode();
  while (bytes.byteLength > limit && entries.length) {
    const entry = entries.pop()!;
    omissions.push({ selectorId: entry.selectorId as string, reason: "too-large", detail: "Exact value exceeds the fragment payload budget." });
    bytes = encode();
  }
  if (request.includeDeclaredDependencies) {
    const assetPaths = new Map(array(manifest.assets, "/inventory/manifest/assets").map((item) => {
      const asset = object(item, "/inventory/manifest/assets");
      return [asset.id as string, asset.path as string];
    }));
    const matched = new Map(inventory.bindingEvidence.filter((item) =>
      item.documentPath === scorePath && item.resourceKind === "coreResource" && item.status === "matched-declaration")
      .map((item) => [item.resourceId, item.assetId]));
    const seen = new Set<string>();
    for (const entry of entries) {
      if (entry.documentPath !== scorePath || !/^\/resources\/(?:0|[1-9][0-9]*)(?![\s\S])/.test(entry.pointer as string)) continue;
      const resource = resolvePointer(entry.value, "/id");
      const assetId = typeof resource === "string" ? matched.get(resource) : undefined;
      const path = assetId === undefined ? undefined : assetPaths.get(assetId);
      if (path === undefined || seen.has(path)) continue;
      const member = members.get(path);
      if (member === undefined) continue;
      seen.add(path);
      dependencyMembers.push({ path, mediaType: member.mediaType,
        blob: { sha256: member.sha256, byteLength: member.byteLength } });
      const candidate = encode();
      if (candidate.byteLength > limit) dependencyMembers.pop();
      else bytes = candidate;
    }
  }
  return ByteSequence.capture(bytes, limit);
}



/** Inspect response coverage and inventory bindings, retaining the original envelope. */
export function inspectEfficientFragmentResponse(
  source: Uint8Array, maxMessageBytes: number, request: ReturnType<typeof inspectEfficientFragmentRequest>,
  inventory: Awaited<ReturnType<typeof inspectBoundInventory>>,
) {
  const original = ByteSequence.capture(source, maxMessageBytes);
  const raw = original.copyBytes();
  const { payload, messageId, inReplyTo } = envelope(parseJson(raw, "round-trip"), "fragment");
  if (inReplyTo !== undefined && inReplyTo !== request.messageId) invalid("/inReplyTo");
  const body = object(payload, "/payload", [
    "inventory", "entries", "omissions", "selectionComplete", "dependencyClosure", "dependencyMembers",
  ]);
  if (jsonMemberByteLength(raw, "payload") > request.maxBytes) {
    throw new SdkError("SDK.RESOURCE_LIMIT", "Fragment payload exceeds the requested byte limit.");
  }
  const pin = object(body.inventory, "/payload/inventory", ["sha256", "byteLength"]);
  if (!equalJson(pin, request.inventory) || !equalJson(pin, inventory.inventoryIdentity)) invalid("/payload/inventory");
  const pending = new Map(request.selectors.map((selector) => [selector.id, selector]));
  const members = new Map(inventory.members.map((member) => [member.path, member]));
  const view = object(parseJson(inventory.inventoryBytes.copyBytes(), "round-trip"), "/inventory");
  const manifest = object(view.manifest, "/inventory/manifest");
  const documents = new Set([object(manifest.score, "/inventory/manifest/score").path]);
  for (const item of array(manifest.documents, "/inventory/manifest/documents")) {
    documents.add(object(item, "/inventory/manifest/documents").path);
  }
  const entries = array(body.entries, "/payload/entries");
  for (const input of entries) {
    const entry = object(input, "/payload/entries", ["selectorId", "documentPath", "documentSha256", "pointer", "purpose", "value"]);
    const selector = pending.get(id(entry.selectorId, "/payload/entries/selectorId"));
    if (!selector || !documents.has(selector.documentPath) || entry.documentPath !== selector.documentPath ||
        entry.pointer !== selector.pointer || entry.purpose !== selector.purpose || !Object.hasOwn(entry, "value") ||
        digest(entry.documentSha256, "/payload/entries/documentSha256") !== members.get(selector.documentPath)?.sha256) {
      invalid("/payload/entries");
    }
    pending.delete(selector.id);
  }
  const omissions = array(body.omissions, "/payload/omissions");
  for (const input of omissions) {
    const entry = object(input, "/payload/omissions", ["selectorId", "reason", "detail"]);
    const selectorId = id(entry.selectorId, "/payload/omissions/selectorId");
    if (!pending.delete(selectorId) ||
        !["not-found", "not-authorized", "too-large", "unsupported", "dependency-unavailable"].includes(entry.reason as string) ||
        typeof entry.detail !== "string" || !entry.detail) invalid("/payload/omissions");
  }
  if (pending.size || body.selectionComplete !== (omissions.length === 0)) invalid("/payload/selectionComplete");
  const dependencies = array(body.dependencyMembers, "/payload/dependencyMembers");
  const closure = body.dependencyClosure;
  if (request.includeDeclaredDependencies ?
      closure !== "complete" && closure !== "incomplete" :
      closure !== "not-requested" || dependencies.length !== 0) invalid("/payload/dependencyClosure");
  const seen = new Set<string>();
  for (const item of dependencies) {
    const listed = object(item, "/payload/dependencyMembers", ["path", "blob", "mediaType"]);
    if (typeof listed.path !== "string" || seen.has(listed.path)) invalid("/payload/dependencyMembers");
    const member = members.get(listed.path);
    if (!member || listed.mediaType !== member.mediaType ||
        !equalJson(listed.blob, { sha256: member.sha256, byteLength: member.byteLength })) invalid("/payload/dependencyMembers");
    seen.add(listed.path);
  }
  return Object.freeze({ original, messageId, inReplyTo, entryCount: entries.length, omissionCount: omissions.length,
    selectionComplete: omissions.length === 0, reportedDependencyClosure: closure });
}

function matchesFragmentCoreEntity(
  doc: unknown, pointer: string, selected: unknown, entity: Readonly<{ id: string; type: string }>,
): boolean {
  const parent = entity.type === "track" ? "/tracks" : "/timeline/sections";
  if (resolvePointer(doc, "/format") !== "OSTF" || resolvePointer(doc, "/version") !== "5.4.0" ||
      !pointer.startsWith(parent + "/") || !/^(?:0|[1-9][0-9]*)(?![\s\S])/.test(pointer.slice(parent.length + 1))) return false;
  const collection = resolvePointer(doc, parent);
  return resolvePointer(selected, "/id") === entity.id && Array.isArray(collection) &&
    collection.filter((item) => resolvePointer(item, "/id") === entity.id).length === 1;
}

/** Compare each returned value with its exact local document when that document is supplied. */
export async function verifyEfficientFragmentValues(
  source: Uint8Array, maxMessageBytes: number, request: ReturnType<typeof inspectEfficientFragmentRequest>,
  inventory: Awaited<ReturnType<typeof inspectBoundInventory>>, localDocuments: ReadonlyMap<string, ByteSequence>,
) {
  const inspection = inspectEfficientFragmentResponse(source, maxMessageBytes, request, inventory);
  const root = object(parseJson(inspection.original.copyBytes(), "round-trip"), "");
  const payload = object(root.payload, "/payload");
  const selectors = new Map(request.selectors.map((selector) => [selector.id, selector]));
  const members = new Map(inventory.members.map((member) => [member.path, member]));
  const view = object(parseJson(inventory.inventoryBytes.copyBytes(), "round-trip"), "/inventory");
  const scorePath = object(object(view.manifest, "/inventory/manifest").score, "/inventory/manifest/score").path;
  const entries = array(payload.entries, "/payload/entries").map((item) => object(item, "/payload/entries"));
  const locals = new Map(entries.map((entry) => [entry.documentPath as string, localDocuments.get(entry.documentPath as string)]));
  const documents = new Map<string, { value: unknown } | null>();
  const evidence = [];
  for (const entry of entries) {
    const selectorId = entry.selectorId as string;
    const selector = selectors.get(selectorId)!;
    const path = selector.documentPath;
    const local = locals.get(path);
    const member = members.get(path)!;
    let status = "document-unavailable";
    if (local !== undefined) {
      if (!documents.has(path)) {
        let doc = null;
        if (local.byteLength === member.byteLength && (await local.identify()).sha256 === member.sha256) {
          try { doc = { value: parseJson(local.copyBytes(), "round-trip") }; }
          catch (error) { if (!(error instanceof SdkError)) throw error; }
        }
        documents.set(path, doc);
      }
      const doc = documents.get(path);
      if (!doc) status = "document-not-verified";
      else {
        const selected = resolvePointer(doc.value, selector.pointer);
        const entity = selector.entity;
        if (selected === undefined || !equalJson(selected, entry.value)) status = "value-mismatch";
        else if (entity === undefined) status = "verified";
        else if (path !== scorePath || entity.domain !== "core" || entity.ownerId !== undefined ||
            (entity.type !== "track" && entity.type !== "section")) status = "entity-unsupported";
        else status = matchesFragmentCoreEntity(doc.value, selector.pointer, selected, entity) ? "verified" : "entity-mismatch";
      }
    }
    evidence.push(Object.freeze({ selectorId, status }));
  }
  return Object.freeze({ ...inspection, valueEvidence: Object.freeze(evidence) });
}

/** Reconstruct exact output bytes from a standalone BlobRecipe and explicitly supplied immutable sources. */
export async function reconstructEfficientBlobRecipe(
  source: Uint8Array, maxRecipeBytes: number, maxOutputBytes: number, maxSegments: number,
  localBlobs: ReadonlyMap<string, ByteSequence>,
): Promise<ByteSequence> {
  if (!Number.isSafeInteger(maxOutputBytes) || maxOutputBytes < 0 ||
      !Number.isSafeInteger(maxSegments) || maxSegments < 0) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected nonnegative recipe output and segment limits.");
  }
  const original = ByteSequence.capture(source, maxRecipeBytes);
  const recipe = object(parseJson(original.copyBytes()), "", ["output", "segments"]);
  const output = object(recipe.output, "/output", ["sha256", "byteLength"]);
  const size = byteLength(output.byteLength, "/output/byteLength");
  const expected = digest(output.sha256, "/output/sha256");
  const segments = array(recipe.segments, "/segments");
  if (size > maxOutputBytes || segments.length > maxSegments) {
    throw new SdkError("SDK.RESOURCE_LIMIT", "Blob recipe exceeds the output or segment limit.");
  }
  if (!segments.length) invalid("/segments");
  let total = 0;
  const staged = segments.map((input, i) => {
    const pointer = "/segments/" + i;
    const segment = object(input, pointer);
    const length = byteLength(segment.byteLength, pointer + "/byteLength");
    if (length > size - total) invalid(pointer + "/byteLength");
    total += length;
    if (segment.kind === "copy") {
      object(segment, pointer, ["kind", "source", "offset", "byteLength"]);
      const blob = object(segment.source, pointer + "/source", ["sha256", "byteLength"]);
      const sourceSize = byteLength(blob.byteLength, pointer + "/source/byteLength");
      const sha256 = digest(blob.sha256, pointer + "/source/sha256");
      const offset = byteLength(segment.offset, pointer + "/offset");
      if (length === 0 || offset > sourceSize || length > sourceSize - offset) invalid(pointer);
      const local = localBlobs.get(sha256);
      if (local === undefined) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Blob recipe copy source is unavailable.");
      if (local.byteLength !== sourceSize) invalid(pointer + "/source");
      return { kind: "copy" as const, pointer, length, local, offset, sha256 };
    }
    if (segment.kind !== "literal") invalid(pointer + "/kind");
    object(segment, pointer, ["kind", "byteLength", "sha256", "dataBase64"]);
    const sha256 = digest(segment.sha256, pointer + "/sha256");
    return { kind: "literal" as const, pointer, length, data: segment.dataBase64, sha256 };
  });
  if (total !== size) invalid("/segments");
  const bytes = new Uint8Array(size);
  const verified = new Set<string>();
  let position = 0;
  for (const segment of staged) {
    if (segment.kind === "copy") {
      if (!verified.has(segment.sha256)) {
        if ((await segment.local.identify()).sha256 !== segment.sha256) invalid(segment.pointer + "/source");
        verified.add(segment.sha256);
      }
      bytes.set(segment.local.copyRange(segment.offset, segment.length, maxOutputBytes), position);
    } else {
      const literal = decodeExactBase64(segment.data, segment.length, maxOutputBytes, segment.pointer + "/dataBase64");
      if ((await literal.identify()).sha256 !== segment.sha256) invalid(segment.pointer + "/sha256");
      bytes.set(literal.copyBytes(), position);
    }
    position += segment.length;
  }
  const result = ByteSequence.capture(bytes, maxOutputBytes);
  if ((await result.identify()).sha256 !== expected) invalid("/output/sha256");
  return result;
}

/** Bind declared write scopes to two complete fixed 5.4 musical snapshots. */
export async function makeEfficientProposal(
  baseSource: Uint8Array, resultSource: Uint8Array, intent: Uint8Array, limits: OstfpLimits & {
    maxProposalBytes: number; maxInventoryBytes: number; maxRecordBytes: number; maxMessageBytes: number;
  },
) {
  const { maxProposalBytes, maxInventoryBytes, maxRecordBytes, maxMessageBytes } = limits;
  if (![maxProposalBytes, maxInventoryBytes, maxRecordBytes, maxMessageBytes].every(n => Number.isSafeInteger(n) && n >= 0)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected nonnegative proposal, inventory, record and message limits.");
  }
  const plan = object(parseJson(ByteSequence.capture(intent, maxProposalBytes).copyBytes(), "round-trip"), "/intent",
    ["messageId", "transactionId", "idempotencyKey", "id", "origin", "description", "documents", "assets"]);
  const [base, result] = await Promise.all([
    makeMusicalSnapshotInventory(baseSource, limits, maxInventoryBytes, maxRecordBytes),
    makeMusicalSnapshotInventory(resultSource, limits, maxInventoryBytes, maxRecordBytes),
  ]);
  const old = new Map(base.inventory.members.map(row => [row.path, row.sha256]));
  const current = new Map(result.inventory.members.map(row => [row.path, row.sha256]));
  const changes = (kind: "documents" | "assets") => array(plan[kind], "/intent/" + kind).map((item, index) => {
    const pointer = "/intent/" + kind + "/" + index;
    const keys = kind === "documents" ? ["path", "operation", "allowedPointers", "protectedPointers"] : ["path", "operation"];
    const row = object(item, pointer, keys);
    if (typeof row.path !== "string") invalid(pointer + "/path");
    const expectedSha256 = old.get(row.path), resultSha256 = current.get(row.path);
    return { path: row.path, operation: row.operation, expectedSha256, resultSha256,
      ...(kind === "documents" ? { allowedPointers: row.allowedPointers, protectedPointers: row.protectedPointers } : {}) };
  });
  const proposal = { id: plan.id, baseInventory: base.inventory.inventoryIdentity, resultInventory: result.inventory.inventoryIdentity,
    documents: changes("documents"), assets: changes("assets"), recipes: [], origin: plan.origin, description: plan.description };
  const encoder = new TextEncoder();
  const bytes = ByteSequence.capture(encoder.encode(JSON.stringify(proposal)), maxProposalBytes);
  const identity = await bytes.identify();
  const bound = { ...identity, dataBase64: "", value: proposal };
  const message = { protocol: "OSTF-Efficient-Exchange", protocolVersion: "1.0.0", messageId: plan.messageId, operation: "propose",
    payload: { transactionId: plan.transactionId, idempotencyKey: plan.idempotencyKey, proposal: bound } };
  if (encoder.encode(JSON.stringify(message)).length + 4 * Math.ceil(bytes.byteLength / 3) > maxMessageBytes) {
    throw new SdkError("SDK.RESOURCE_LIMIT", "Propose envelope exceeds its message limit.");
  }
  bound.dataBase64 = encodeBase64(bytes.copyBytes());
  const local = (project: OstfpInspection) => new Map(project.memberPaths.map(path => [path, project.readMember(path)]));
  return inspectEfficientProposal(encoder.encode(JSON.stringify(message)), maxMessageBytes, maxProposalBytes, maxInventoryBytes,
    [base.inventory, result.inventory], { before: local(base.project), after: local(result.project) });
}

/** Inspect a propose message without staging or applying its proposal. */
export async function inspectEfficientProposal(
  source: Uint8Array, maxMessageBytes: number, maxProposalBytes: number, maxInventoryBytes: number,
  retainedInventories: readonly Awaited<ReturnType<typeof inspectBoundInventory>>[] = [],
  localDocuments?: Readonly<{ before: ReadonlyMap<string, ByteSequence>; after: ReadonlyMap<string, ByteSequence> }>,
) {
  if (![maxProposalBytes, maxInventoryBytes].every((limit) => Number.isSafeInteger(limit) && limit >= 0)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected nonnegative proposal and inventory byte limits.");
  }
  const original = ByteSequence.capture(source, maxMessageBytes);
  const { payload, messageId, inReplyTo } = envelope(parseJson(original.copyBytes(), "round-trip"), "propose");
  const body = object(payload, "/payload", ["transactionId", "idempotencyKey", "proposal", "inventories"]);
  const transactionId = id(body.transactionId, "/payload/transactionId");
  const idempotencyKey = body.idempotencyKey;
  if (typeof idempotencyKey !== "string" || !idempotencyKey || [...idempotencyKey].length > 200) invalid("/payload/idempotencyKey");
  const bound = object(body.proposal, "/payload/proposal", ["sha256", "byteLength", "dataBase64", "value"]);
  const expected = blobIdentity({ sha256: bound.sha256, byteLength: bound.byteLength }, "/payload/proposal");
  if (!expected.byteLength) invalid("/payload/proposal/byteLength");
  if (expected.byteLength > maxProposalBytes) throw new SdkError("SDK.RESOURCE_LIMIT", "Proposal exceeds its decoded byte limit.");
  const proposalBytes = decodeExactBase64(bound.dataBase64, expected.byteLength, maxProposalBytes, "/payload/proposal/dataBase64");
  const proposalIdentity = await proposalBytes.identify();
  if (proposalIdentity.sha256 !== expected.sha256) invalid("/payload/proposal/sha256");
  const proposal = object(parseJson(proposalBytes.copyBytes(), "round-trip"), "/payload/proposal/value",
    ["id", "baseInventory", "resultInventory", "documents", "assets", "recipes", "origin", "description"]);
  if (!equalJson(proposal, bound.value)) invalid("/payload/proposal/value");
  const proposalId = id(proposal.id, "/payload/proposal/value/id");
  if (proposal.origin !== "user-authored" && proposal.origin !== "implementation-authored" && proposal.origin !== "authored-fixture") {
    invalid("/payload/proposal/value/origin");
  }
  if ("description" in proposal && (typeof proposal.description !== "string" || !proposal.description)) {
    invalid("/payload/proposal/value/description");
  }
  const changes = inspectProposalChanges(proposal);
  const base = blobIdentity(proposal.baseInventory, "/payload/proposal/value/baseInventory");
  const result = blobIdentity(proposal.resultInventory, "/payload/proposal/value/resultInventory");
  const embedded = "inventories" in body ? array(body.inventories, "/payload/inventories") : [];
  if (embedded.length > 2) invalid("/payload/inventories");
  const inventories = new Map<string, Awaited<ReturnType<typeof inspectBoundInventory>>>();
  const key = (identity: Readonly<{ sha256: string; byteLength: number }>) => identity.sha256 + ":" + identity.byteLength;
  for (const inventory of retainedInventories) {
    if (equalJson(inventory.inventoryIdentity, base) || equalJson(inventory.inventoryIdentity, result)) {
      inventories.set(key(inventory.inventoryIdentity), inventory);
    }
  }
  const seen = new Set<string>();
  for (const record of embedded) {
    const inventory = await inspectInventoryRecord(original, record, maxInventoryBytes);
    const identity = inventory.inventoryIdentity;
    const identityKey = key(identity);
    if ((!equalJson(identity, base) && !equalJson(identity, result)) || seen.has(identityKey)) invalid("/payload/inventories");
    seen.add(identityKey);
    inventories.set(identityKey, inventory);
  }
  const baseInventory = inventories.get(key(base));
  const resultInventory = inventories.get(key(result));
  for (const inventory of [baseInventory, resultInventory]) {
    if (!inventory) continue;
    const view = object(parseJson(inventory.inventoryBytes.copyBytes(), "round-trip"), "/inventory");
    const manifest = object(view.manifest, "/inventory/manifest");
    const score = object(manifest.score, "/inventory/manifest/score");
    if (inventory.kind !== "musical-snapshot" || score.format !== "OSTF" || score.version !== "5.4.0") {
      invalid("/payload/inventories");
    }
  }
  if (baseInventory && resultInventory && baseInventory.projectId !== resultInventory.projectId) invalid("/payload/inventories");
  if (baseInventory && resultInventory) compareProposalMembers(changes, baseInventory, resultInventory);
  const documentScopes = await checkProposalDocumentScopes(changes, baseInventory, resultInventory, localDocuments);
  const resultMembers = new Set(resultInventory?.members.map(key));
  const outputs = new Set<string>();
  for (const item of array(proposal.recipes, "/payload/proposal/value/recipes")) {
    const path = "/payload/proposal/value/recipes";
    const recipe = object(item, path, ["output", "segments"]);
    const output = blobIdentity(recipe.output, path + "/output");
    if (!array(recipe.segments, path + "/segments").length || outputs.has(output.sha256) ||
        (resultInventory !== undefined && !resultMembers.has(key(output)))) invalid(path);
    outputs.add(output.sha256);
  }
  return Object.freeze({ original, messageId, inReplyTo, transactionId, idempotencyKey, proposalId,
    proposalBytes, proposalIdentity, baseInventoryPresent: baseInventory !== undefined,
    resultInventoryPresent: resultInventory !== undefined, recipeOutputsChecked: resultInventory !== undefined,
    memberChangesChecked: baseInventory !== undefined && resultInventory !== undefined, documentScopes,
    baseInventory, resultInventory });
}

function blobIdentity(value: unknown, pointer: string) {
  const blob = object(value, pointer, ["sha256", "byteLength"]);
  return Object.freeze({ sha256: digest(blob.sha256, pointer + "/sha256"),
    byteLength: byteLength(blob.byteLength, pointer + "/byteLength") });
}

type ProposalChange = Readonly<{
  kind: "document" | "asset"; operation: "add" | "replace" | "remove";
  before: string | undefined; after: string | undefined;
  allowed: readonly string[]; protectedPaths: readonly string[];
}>;

function inspectProposalChanges(proposal: Record<string, unknown>): Map<string, ProposalChange> {
  const changes = new Map<string, ProposalChange>();
  for (const kind of ["document", "asset"] as const) {
    const group = "/payload/proposal/value/" + kind + "s";
    for (const [index, item] of array(proposal[kind + "s"], group).entries()) {
      const pointer = group + "/" + index;
      const keys = ["path", "operation", "expectedSha256", "resultSha256"];
      const change = object(item, pointer, kind === "document" ? [...keys, "allowedPointers", "protectedPointers"] : keys);
      const { path, operation } = change;
      if (typeof path !== "string" || path.endsWith("/") || /[\uD800-\uDFFF]/u.test(path) ||
          path === "manifest.json" || path === "mimetype" || changes.has(path)) invalid(pointer + "/path");
      decodeZipPath(new TextEncoder().encode(path), 0x800);
      if (operation !== "add" && operation !== "replace" && operation !== "remove") invalid(pointer + "/operation");
      const hasBefore = Object.hasOwn(change, "expectedSha256");
      const hasAfter = Object.hasOwn(change, "resultSha256");
      if (hasBefore !== (operation !== "add") || hasAfter !== (operation !== "remove")) invalid(pointer);
      const before = hasBefore ? digest(change.expectedSha256, pointer + "/expectedSha256") : undefined;
      const after = hasAfter ? digest(change.resultSha256, pointer + "/resultSha256") : undefined;
      let allowed: readonly unknown[] = [];
      let protectedPaths: readonly unknown[] = [];
      if (kind === "document") {
        allowed = array(change.allowedPointers, pointer + "/allowedPointers");
        protectedPaths = array(change.protectedPointers, pointer + "/protectedPointers");
        for (const values of [allowed, protectedPaths]) {
          if (new Set(values).size !== values.length || values.some((value) =>
            typeof value !== "string" || (value !== "" && !value.startsWith("/")) || /~(?![01])/.test(value))) invalid(pointer);
        }
        if (!allowed.length || (operation !== "replace" && (allowed.length !== 1 || allowed[0] !== ""))) invalid(pointer);
      }
      changes.set(path, { kind, operation, before, after, allowed: allowed as string[], protectedPaths: protectedPaths as string[] });
    }
  }
  return changes;
}

function compareProposalMembers(
  changes: ReadonlyMap<string, ProposalChange>, before: Awaited<ReturnType<typeof inspectBoundInventory>>,
  after: Awaited<ReturnType<typeof inspectBoundInventory>>,
): void {
  function snapshot(inventory: typeof before) {
    const view = object(parseJson(inventory.inventoryBytes.copyBytes(), "round-trip"), "/inventory");
    const manifest = object(view.manifest, "/inventory/manifest");
    const descriptors = new Map<string, { kind: "document" | "asset"; value: Record<string, unknown> }>();
    for (const [kind, rows] of [
      ["document", [manifest.score, ...array(manifest.documents, "/inventory/manifest/documents")]],
      ["asset", array(manifest.assets, "/inventory/manifest/assets")],
    ] as const) {
      for (const descriptor of rows) {
        const value = object(descriptor, "/inventory/manifest");
        descriptors.set(value.path as string, { kind, value });
      }
    }
    return { manifest, descriptors, members: new Map(inventory.members.map((member) => [member.path, member])) };
  }
  const left = snapshot(before);
  const right = snapshot(after);
  for (const field of ["packageFormat", "packageVersion", "projectId", "title", "metadata", "extensions"]) {
    if (!equalJson(left.manifest[field], right.manifest[field])) invalid("/inventory/manifest/" + field);
  }
  function bindings(manifest: Record<string, unknown>) {
    const assets = new Map(array(manifest.assets, "/inventory/manifest/assets").map((item) => {
      const asset = object(item, "/inventory/manifest/assets");
      return [asset.id, asset.path as string];
    }));
    const result = new Map<string, Record<string, unknown>>();
    for (const item of array(manifest.bindings, "/inventory/manifest/bindings")) {
      const binding = object(item, "/inventory/manifest/bindings");
      const key = JSON.stringify([binding.documentPath, binding.resourceKind, binding.resourceId]);
      result.set(key, binding);
    }
    return { assets, result };
  }
  const oldBindings = bindings(left.manifest);
  const newBindings = bindings(right.manifest);
  for (const key of new Set([...oldBindings.result.keys(), ...newBindings.result.keys()])) {
    const a = oldBindings.result.get(key);
    const b = newBindings.result.get(key);
    if (equalJson(a, b)) continue;
    for (const [binding, assets] of [[a, oldBindings.assets], [b, newBindings.assets]] as const) {
      if (binding && !changes.has(binding.documentPath as string) && !changes.has(assets.get(binding.assetId)!)) {
        invalid("/inventory/manifest/bindings");
      }
    }
  }
  const paths = new Set([...left.members.keys(), ...right.members.keys(), ...changes.keys()]);
  paths.delete("manifest.json");
  for (const path of paths) {
    const a = left.members.get(path);
    const b = right.members.get(path);
    const aDesc = left.descriptors.get(path);
    const bDesc = right.descriptors.get(path);
    const change = changes.get(path);
    if (!change) {
      if (!equalJson(a, b) || !equalJson(aDesc, bDesc)) invalid("/payload/proposal/value");
      continue;
    }
    if ((a === undefined && b === undefined) || change.before !== a?.sha256 || change.after !== b?.sha256 ||
        (a !== undefined && aDesc?.kind !== change.kind) ||
        (b !== undefined && bDesc?.kind !== change.kind)) invalid("/payload/proposal/value");
  }
}

async function checkProposalDocumentScopes(
  changes: ReadonlyMap<string, ProposalChange>,
  before: Awaited<ReturnType<typeof inspectBoundInventory>> | undefined,
  after: Awaited<ReturnType<typeof inspectBoundInventory>> | undefined,
  local?: Readonly<{ before: ReadonlyMap<string, ByteSequence>; after: ReadonlyMap<string, ByteSequence> }>,
) {
  const evidence: { path: string; status: "checked" | "not-available" }[] = [];
  const beforeMembers = new Map(before?.members.map((member) => [member.path, member]));
  const afterMembers = new Map(after?.members.map((member) => [member.path, member]));
  async function read(path: string, bytes: ByteSequence | undefined, member: { byteLength: number; sha256: string } | undefined) {
    if (!bytes || !member) return undefined;
    if (bytes.byteLength !== member.byteLength || (await bytes.identify()).sha256 !== member.sha256) {
      invalid("/localDocuments/" + escapeScopeToken(path));
    }
    return parseJson(bytes.copyBytes(), "round-trip");
  }
  const documents = [...changes].filter(([, change]) => change.kind === "document")
    .map(([path, change]) => ({ path, change, left: local?.before.get(path), right: local?.after.get(path) }));
  for (const { path, change, left, right } of documents) {
    const a = await read(path, left, beforeMembers.get(path));
    const b = await read(path, right, afterMembers.get(path));
    if (!before || !after || (change.before !== undefined && a === undefined) || (change.after !== undefined && b === undefined)) {
      evidence.push(Object.freeze({ path, status: "not-available" }));
      continue;
    }
    for (const pointer of change.protectedPaths) {
      const oldValue = resolvePointer(a, pointer);
      if (oldValue === undefined || !equalJson(oldValue, resolvePointer(b, pointer)) ||
          !protectedArrayPositionsMatch(a, b, pointer)) invalid(pointer);
    }
    inspectScopedDifference(a, b, "", change.allowed);
    evidence.push(Object.freeze({ path, status: "checked" }));
  }
  return Object.freeze(evidence);
}

function escapeScopeToken(key: string): string {
  return key.replace(/~/g, "~0").replace(/\//g, "~1");
}

function inspectScopedDifference(a: unknown, b: unknown, path: string, allowed: readonly string[]): void {
  if (equalJson(a, b) || allowed.some((prefix) => path === prefix || path.startsWith(prefix + "/"))) return;
  if (Array.isArray(a) && Array.isArray(b)) {
    if (a.length !== b.length) invalid(path);
    const counts = (values: unknown[]) => {
      const counts = new Map<string, number>();
      for (const value of values) {
        const id = resolvePointer(value, "/id");
        if (typeof id === "string") counts.set(id, (counts.get(id) ?? 0) + 1);
      }
      return counts;
    };
    const leftIds = counts(a);
    const rightIds = counts(b);
    for (let i = 0; i < a.length; i++) {
      const left = a[i];
      const right = b[i];
      if (equalJson(left, right)) continue;
      const leftId = resolvePointer(left, "/id");
      if (typeof leftId !== "string" || leftId !== resolvePointer(right, "/id") ||
          leftIds.get(leftId) !== 1 || rightIds.get(leftId) !== 1) invalid(path);
      inspectScopedDifference(left, right, path + "/" + i, allowed);
    }
    return;
  }
  if (a !== null && b !== null && typeof a === "object" && typeof b === "object" && !Array.isArray(a) && !Array.isArray(b)) {
    const left = a as Record<string, unknown>;
    const right = b as Record<string, unknown>;
    for (const key of new Set([...Object.keys(left), ...Object.keys(right)])) {
      inspectScopedDifference(Object.hasOwn(left, key) ? left[key] : undefined,
        Object.hasOwn(right, key) ? right[key] : undefined, path + "/" + escapeScopeToken(key), allowed);
    }
    return;
  }
  invalid(path);
}

function protectedArrayPositionsMatch(a: unknown, b: unknown, pointer: string): boolean {
  if (pointer === "") return true;
  let prefix = "";
  for (const step of pointer.slice(1).split("/")) {
    const parentA = resolvePointer(a, prefix);
    const parentB = resolvePointer(b, prefix);
    prefix += "/" + step;
    if (Array.isArray(parentA) || Array.isArray(parentB)) {
      if (!Array.isArray(parentA) || !Array.isArray(parentB)) return false;
      const left = resolvePointer(parentA, "/" + step);
      const right = resolvePointer(parentB, "/" + step);
      if (equalJson(left, right)) continue;
      const id = resolvePointer(left, "/id");
      if (typeof id !== "string" || id !== resolvePointer(right, "/id") ||
          parentA.filter((item) => resolvePointer(item, "/id") === id).length !== 1 ||
          parentB.filter((item) => resolvePointer(item, "/id") === id).length !== 1) return false;
    }
  }
  return true;
}

/** Check local proposal resources and validate exact native members without publishing or staging state. */
export async function checkEfficientProposalResources(
  source: Uint8Array, maxMessageBytes: number, maxProposalBytes: number, maxInventoryBytes: number,
  retainedInventories: readonly Awaited<ReturnType<typeof inspectBoundInventory>>[],
  localBlobs: ReadonlyMap<string, ByteSequence>, limits: OstfpLimits,
) {
  const proposal = await inspectEfficientProposal(source, maxMessageBytes, maxProposalBytes, maxInventoryBytes, retainedInventories);
  const { baseInventory, resultInventory } = proposal;
  const view = object(parseJson(proposal.proposalBytes.copyBytes(), "round-trip"), "/proposal");
  const missing = new Map<string, { sha256: string; byteLength: number }>();
  function requireIdentity(identity: { sha256: string; byteLength: number }) {
    missing.set(identity.sha256 + ":" + identity.byteLength, identity);
  }
  if (!baseInventory) requireIdentity(blobIdentity(view.baseInventory, "/proposal/baseInventory"));
  if (!resultInventory) requireIdentity(blobIdentity(view.resultInventory, "/proposal/resultInventory"));
  const selected = new Map<string, ByteSequence>();
  const recipes = new Map(array(view.recipes, "/proposal/recipes").map((item) => {
    const recipe = object(item, "/proposal/recipes");
    return [blobIdentity(recipe.output, "/proposal/recipes/output").sha256, recipe];
  }));
  const inputs = new Map<string, ByteSequence>();
  const candidates = [baseInventory, resultInventory].flatMap((inventory, index) =>
    (inventory?.members ?? []).map((member) => ({ member, base: index === 0 })));
  for (const { member } of candidates) {
    const bytes = localBlobs.get(member.sha256);
    if (bytes !== undefined) inputs.set(member.sha256, bytes);
  }
  const sourcesByRecipe = new Map<string, ReturnType<typeof blobIdentity>[]>();
  for (const { member, base } of candidates) {
    if (base || inputs.has(member.sha256) || sourcesByRecipe.has(member.sha256)) continue;
    const recipe = recipes.get(member.sha256);
    if (!recipe) continue;
    const sources = array(recipe.segments, "/proposal/recipes/segments").flatMap((item) => {
      const segment = object(item, "/proposal/recipes/segments");
      return segment.kind === "copy" ? [blobIdentity(segment.source, "/proposal/recipes/segments/source")] : [];
    });
    for (const identity of sources) {
      const bytes = localBlobs.get(identity.sha256);
      if (bytes !== undefined) inputs.set(identity.sha256, bytes);
    }
    sourcesByRecipe.set(member.sha256, sources);
  }
  let remainingRecipeBytes = limits.maxExpandedBytes;
  for (const { member, base } of candidates) {
    const identity = { sha256: member.sha256, byteLength: member.byteLength };
    let bytes = inputs.get(member.sha256);
    if (bytes === undefined && !base) {
      bytes = selected.get(member.sha256);
      const recipe = recipes.get(member.sha256);
      if (bytes === undefined && recipe !== undefined) {
        const unavailable = (sourcesByRecipe.get(member.sha256) ?? []).filter((item) => !inputs.has(item.sha256));
        if (unavailable.length) {
          unavailable.forEach(requireIdentity);
          continue;
        }
        const raw = new TextEncoder().encode(JSON.stringify(recipe));
        bytes = await reconstructEfficientBlobRecipe(raw, maxProposalBytes, remainingRecipeBytes,
          array(recipe.segments, "/proposal/recipes/segments").length, inputs);
        remainingRecipeBytes -= bytes.byteLength;
      }
    }
    if (bytes === undefined) requireIdentity(identity);
    else {
      if (bytes.byteLength !== member.byteLength || (await bytes.identify()).sha256 !== member.sha256) invalid("/localBlobs");
      selected.set(member.sha256, bytes);
    }
  }
  if (!baseInventory || !resultInventory || missing.size > 0) {
    return Object.freeze({ proposalIdentity: proposal.proposalIdentity, state: "waiting-resources" as const,
      missingBlobs: Object.freeze([...missing.values()].map((identity) => Object.freeze(identity))) });
  }

  async function nativeCandidate(inventory: NonNullable<typeof baseInventory>) {
    const view = object(parseJson(inventory.inventoryBytes.copyBytes(), "round-trip"), "/inventory");
    const manifest = object(view.manifest, "/inventory/manifest");
    const scorePath = object(manifest.score, "/inventory/manifest/score").path as string;
    const local = new Map(inventory.members.map((member) => [member.path, selected.get(member.sha256)!]));
    const manifestBytes = local.get("manifest.json")!;
    if (!equalJson(parseJson(manifestBytes.copyBytes(), "round-trip"), manifest)) invalid("/inventory/manifest");
    const mime = new TextEncoder().encode("application/vnd.ostf-project+zip");
    const trailing = [...local.entries()].filter(([path]) => path !== "manifest.json" && path !== scorePath && path !== "mimetype");
    const archive = writeStoredOstfp(scorePath, local.get("mimetype") ?? ByteSequence.capture(mime, mime.length),
      manifestBytes, local.get(scorePath)!, trailing, limits);
    const native = await inspectOstfp(archive.copyBytes(), limits);
    if (native.requiredOpaqueDocumentPaths.length > 0) {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Required opaque documents prevent local native validation.");
    }
    return local;
  }
  const before = await nativeCandidate(baseInventory);
  const after = await nativeCandidate(resultInventory);
  const documentScopes = await checkProposalDocumentScopes(inspectProposalChanges(view), baseInventory, resultInventory, { before, after });
  return Object.freeze({ proposalIdentity: proposal.proposalIdentity, state: "local-checks-passed" as const,
    missingBlobs: Object.freeze([]), documentScopes });
}

/** Inspect a read or discard request without changing the transaction store. */
export function inspectEfficientTransactionRequest(
  source: Uint8Array, maxMessageBytes: number, operation: "statusRequest" | "discard",
) {
  if (operation !== "statusRequest" && operation !== "discard") invalid("/operation");
  const original = ByteSequence.capture(source, maxMessageBytes);
  const { payload, messageId, inReplyTo } = envelope(parseJson(original.copyBytes()), operation);
  const body = object(payload, "/payload", ["transactionId", "proposalSha256"]);
  return Object.freeze({ original, operation, messageId, inReplyTo,
    transactionId: id(body.transactionId, "/payload/transactionId"),
    proposalSha256: digest(body.proposalSha256, "/payload/proposalSha256") });
}
export const efficientDiagnosticCodes = new Set([
  "unsupported-operation", "unsupported-family", "unsupported-capability", "access-denied", "limit-exceeded",
  "missing-resource", "invalid-inventory", "byte-mismatch", "invalid-fragment", "invalid-proposal",
  "scope-conflict", "protected-change", "stale-base", "idempotency-conflict", "already-terminal",
  "transaction-expired", "outcome-unknown", "internal-error",
]);

/** Inspect one wire status without changing the caller's retained view. */
export function inspectEfficientProposalStatus(source: Uint8Array, maxMessageBytes: number) {
  const original = ByteSequence.capture(source, maxMessageBytes);
  const { payload, messageId, inReplyTo } = envelope(parseJson(original.copyBytes()), "proposalStatus");
  const body = object(payload, "/payload", ["transactionId", "proposalSha256", "sequence", "state", "missingBlobs", "diagnostics"]);
  const transactionId = id(body.transactionId, "/payload/transactionId");
  const proposalSha256 = digest(body.proposalSha256, "/payload/proposalSha256");
  const sequence = byteLength(body.sequence, "/payload/sequence");
  const state = body.state;
  if (state !== "waiting-resources" && state !== "ready" && state !== "rejected" &&
      state !== "discarded" && state !== "expired" && state !== "applied") invalid("/payload/state");
  const missingBlobs = array(body.missingBlobs, "/payload/missingBlobs")
    .map((item) => blobIdentity(item, "/payload/missingBlobs"));
  if ((state === "waiting-resources") !== (missingBlobs.length > 0)) invalid("/payload/missingBlobs");
  const diagnostics = inspectWireDiagnostics(body.diagnostics);
  if (state === "rejected" && diagnostics.length === 0) invalid("/payload/diagnostics");
  return Object.freeze({ original, messageId, inReplyTo, transactionId, proposalSha256, sequence, state,
    missingBlobs: Object.freeze(missingBlobs), diagnostics: Object.freeze(diagnostics) });
}

/** Retain the latest consistent status of the exact same transaction and proposal. */
export function advanceEfficientProposalStatus(
  previous: ReturnType<typeof inspectEfficientProposalStatus>,
  incoming: ReturnType<typeof inspectEfficientProposalStatus>,
): ReturnType<typeof inspectEfficientProposalStatus> {
  if (previous.transactionId !== incoming.transactionId || previous.proposalSha256 !== incoming.proposalSha256) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Status belongs to a different transaction or proposal.");
  }
  if (incoming.sequence < previous.sequence) return previous;
  if (incoming.sequence === previous.sequence) {
    if (incoming.state !== previous.state || !equalJson(incoming.missingBlobs, previous.missingBlobs) ||
        !equalJson(incoming.diagnostics, previous.diagnostics)) invalid("/payload/sequence");
    return previous;
  }
  if (["rejected", "discarded", "expired", "applied"].includes(previous.state) ||
      (previous.state === "ready" && incoming.state === "waiting-resources")) invalid("/payload/state");
  return incoming;
}

function inspectWireDiagnostics(value: unknown) {
  return array(value, "/payload/diagnostics").map((item) => {
    const diagnostic = object(item, "/payload/diagnostics", ["code", "message", "path", "pointer"]);
    const { code, message, path, pointer } = diagnostic;
    if (typeof code !== "string" || !efficientDiagnosticCodes.has(code) || typeof message !== "string" || !message) {
      invalid("/payload/diagnostics");
    }
    if ("path" in diagnostic) {
      if (typeof path !== "string" || path.endsWith("/") || /[\uD800-\uDFFF]/u.test(path)) invalid("/payload/diagnostics/path");
      decodeZipPath(new TextEncoder().encode(path), 0x800);
    }
    if ("pointer" in diagnostic && (typeof pointer !== "string" ||
        (pointer !== "" && !pointer.startsWith("/")) || /~(?![01])/.test(pointer))) invalid("/payload/diagnostics/pointer");
    return Object.freeze({ code, message, ...(typeof path === "string" ? { path } : {}),
      ...(typeof pointer === "string" ? { pointer } : {}) });
  });
}

function commitFields(body: Record<string, unknown>) {
  const key = body.idempotencyKey;
  if (typeof key !== "string" || !key || [...key].length > 200) invalid("/payload/idempotencyKey");
  return { transactionId: id(body.transactionId, "/payload/transactionId"),
    proposalSha256: digest(body.proposalSha256, "/payload/proposalSha256"), idempotencyKey: key };
}

/** Inspect a commit request without applying it. */
export function inspectEfficientCommitRequest(source: Uint8Array, maxMessageBytes: number) {
  const original = ByteSequence.capture(source, maxMessageBytes);
  const { payload, messageId, inReplyTo } = envelope(parseJson(original.copyBytes()), "commit");
  const body = object(payload, "/payload", ["transactionId", "proposalSha256", "idempotencyKey"]);
  return Object.freeze({ original, messageId, inReplyTo, ...commitFields(body) });
}

/** Correlate a receipt with the requested transaction, proposal and exact proposed result. */
export function inspectEfficientCommitResult(
  source: Uint8Array, maxMessageBytes: number, request: ReturnType<typeof inspectEfficientCommitRequest>,
  expectedResultSha256: string,
) {
  const original = ByteSequence.capture(source, maxMessageBytes);
  const { payload, messageId, inReplyTo } = envelope(parseJson(original.copyBytes()), "commitResult");
  const body = object(payload, "/payload", ["transactionId", "proposalSha256", "idempotencyKey", "outcome",
    "resultInventorySha256", "diagnostics"]);
  const fields = commitFields(body);
  if ((inReplyTo !== undefined && inReplyTo !== request.messageId) || fields.transactionId !== request.transactionId ||
      fields.proposalSha256 !== request.proposalSha256 || fields.idempotencyKey !== request.idempotencyKey) invalid("/payload");
  const expected = digest(expectedResultSha256, "/expectedResultSha256");
  const diagnostics = inspectWireDiagnostics(body.diagnostics);
  const outcome = body.outcome;
  if (outcome !== "applied" && outcome !== "not-applied" && outcome !== "unknown") invalid("/payload/outcome");
  if (outcome === "applied") {
    if (digest(body.resultInventorySha256, "/payload/resultInventorySha256") !== expected) invalid("/payload/resultInventorySha256");
  } else if ("resultInventorySha256" in body || !diagnostics.length ||
      (outcome === "unknown" && !diagnostics.some(({ code }) => code === "outcome-unknown"))) invalid("/payload");
  return Object.freeze({ original, messageId, inReplyTo, ...fields, outcome, diagnostics: Object.freeze(diagnostics),
    ...(outcome === "applied" ? { resultInventorySha256: expected } : {}) });
}

/** Serialize and validate an explicitly supplied outcome; does not apply the request. */
export function makeEfficientCommitResult(
  request: ReturnType<typeof inspectEfficientCommitRequest>, messageId: string, maxMessageBytes: number,
  expectedResultSha256: string, receipt: Readonly<{
    outcome: "applied" | "not-applied" | "unknown";
    resultInventorySha256?: string;
    diagnostics: readonly Readonly<{ code: string; message: string; path?: string; pointer?: string }>[];
  }>,
): ByteSequence {
  const bytes = new TextEncoder().encode(JSON.stringify({
    protocol: "OSTF-Efficient-Exchange", protocolVersion: "1.0.0", operation: "commitResult",
    messageId, inReplyTo: request.messageId,
    payload: { ...receipt, transactionId: request.transactionId, proposalSha256: request.proposalSha256,
      idempotencyKey: request.idempotencyKey },
  }));
  return inspectEfficientCommitResult(bytes, maxMessageBytes, request, expectedResultSha256).original;
}
