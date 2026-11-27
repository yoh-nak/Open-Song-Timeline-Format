import { ByteSequence, SdkError } from "./index.js";
import { decodeZipPath, zipPathKey } from "./zip-path.js";

interface Entry {
  path: string;
  name: Uint8Array;
  key: string;
  directory: boolean;
  offset: number;
  method: number;
  flags: number;
  zip64Sizes: boolean;
  crc: number;
  packed: number;
  size: number;
}

export interface OstfpLimits {
  readonly maxArchiveBytes: number;
  readonly maxMembers: number;
  readonly maxExpandedBytes: number;
}

function invalid(): never {
  throw new SdkError("SDK.INVALID_PACKAGE_HEADER", "Inconsistent ZIP directory, local record or member CRC.");
}

function unsupported(): never {
  throw new SdkError("SDK.UNSUPPORTED_FORMAT", "ZIP feature or member path is outside the supported subset.");
}

export async function readZip(original: ByteSequence, limits: OstfpLimits): Promise<Map<string, ByteSequence>> {
  for (const limit of [limits.maxMembers, limits.maxExpandedBytes]) {
    if (!Number.isSafeInteger(limit) || limit < 0) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "ZIP limits must be non-negative safe integers.");
    }
  }
  const bytes = original.copyBytes();
  const view = new DataView(bytes.buffer);
  const u16 = (p: number) => view.getUint16(p, true);
  const u32 = (p: number) => view.getUint32(p, true);
  let tail = bytes.length - 22;
  const firstTail = Math.max(0, tail - 65535);
  while (tail >= firstTail && (u32(tail) !== 0x06054b50 || tail + 22 + u16(tail + 20) !== bytes.length)) tail--;
  if (tail < firstTail) invalid();

  let count = u16(tail + 10);
  let central = u32(tail + 16);
  let centralSize = u32(tail + 12);
  let centralEnd = tail;
  if (u16(tail + 4) !== 0 || u16(tail + 6) !== 0) unsupported();
  const diskCount = u16(tail + 8);
  const locator = tail - 20;
  if (locator >= 0 && central + centralSize !== tail && u32(locator) === 0x07064b50) {
    if (u32(locator + 4) !== 0 || u32(locator + 16) !== 1) unsupported();
    const record = readU64(view, locator + 8);
    if (record !== locator - 56 || record < 0 || u32(record) !== 0x06064b50) invalid();
    if (readU64(view, record + 4) !== 44 || u32(record + 16) !== 0 || u32(record + 20) !== 0) unsupported();
    const actualCount = readU64(view, record + 32);
    const actualSize = readU64(view, record + 40);
    const actualOffset = readU64(view, record + 48);
    if (readU64(view, record + 24) !== actualCount ||
        (diskCount !== 65535 && diskCount !== actualCount) ||
        (count !== 65535 && count !== actualCount) ||
        (centralSize !== 0xffffffff && centralSize !== actualSize) ||
        (central !== 0xffffffff && central !== actualOffset)) invalid();
    count = actualCount;
    central = actualOffset;
    centralSize = actualSize;
    centralEnd = record;
  } else if (diskCount !== count || count === 65535 || central === 0xffffffff || centralSize === 0xffffffff) {
    invalid();
  }
  if (count > limits.maxMembers) throw new SdkError("SDK.RESOURCE_LIMIT", "ZIP member limit exceeded.");
  if (count < 2 || central > centralEnd || centralSize !== centralEnd - central) invalid();

  const entries: Entry[] = [];
  const names = new Map<string, boolean>();
  let expanded = 0;
  let cursor = central;
  for (let i = 0; i < count; i++) {
    if (cursor + 46 > centralEnd || u32(cursor) !== 0x02014b50) invalid();
    const length = u16(cursor + 28);
    const end = cursor + 46 + length;
    const next = end + u16(cursor + 30) + u16(cursor + 32);
    if (next > centralEnd) invalid();
    const flags = u16(cursor + 8);
    const method = u16(cursor + 10);
    if ((flags & ~0x80e) !== 0 || (method !== 0 && method !== 8) || u16(cursor + 34) !== 0) unsupported();
    const rawSizes = [u32(cursor + 24), u32(cursor + 20), u32(cursor + 42)] as const;
    const [size, packed, offset] = zip64Fields(view, end, u16(cursor + 30), rawSizes);
    const zip64Sizes = rawSizes[0] === 0xffffffff || rawSizes[1] === 0xffffffff;
    const name = bytes.subarray(cursor + 46, end);
    if (name.length > 4097) unsupported();
    const path = decodeZipPath(name, flags);
    const directory = path.endsWith("/");
    const key = zipPathKey(directory ? path.slice(0, -1) : path);
    const attributes = u32(cursor + 38);
    const unixKind = (attributes >>> 16) & 0xf000;
    if ((unixKind !== 0 && unixKind !== (directory ? 0x4000 : 0x8000)) ||
        (!directory && (attributes & 0x10) !== 0)) unsupported();
    if (names.has(key) || (directory && (size !== 0 || key === "mimetype" || key === "manifest.json")) ||
        (method === 0 && packed !== size)) invalid();
    names.set(key, directory);
    if (size > limits.maxExpandedBytes - expanded) throw new SdkError("SDK.RESOURCE_LIMIT", "ZIP expanded byte limit exceeded.");
    expanded += size;
    entries.push({ path, name, key, directory, offset, method, flags, zip64Sizes, crc: u32(cursor + 16), packed, size });
    cursor = next;
  }
  if (cursor !== centralEnd) invalid();
  entries.sort((a, b) => a.offset - b.offset);
  const first = entries[0];
  if (first === undefined || first.path !== "mimetype" || first.method !== 0 || entries[1]?.path !== "manifest.json") invalid();

  // Validate every local record and its extent before allocating expanded data.
  cursor = 0;
  const ranges = entries.map((entry, index) => {
    const { offset, name, key, packed } = entry;
    if (offset !== cursor || offset + 30 > central || u32(offset) !== 0x04034b50) invalid();
    const nameLength = u16(offset + 26);
    const extra = u16(offset + 28);
    const nameEnd = offset + 30 + nameLength;
    const start = nameEnd + extra;
    const end = start + packed;
    const nextOffset = entries[index + 1]?.offset ?? central;
    if (end > nextOffset || nextOffset > central || nameLength !== name.length || u16(offset + 6) !== entry.flags ||
        u16(offset + 8) !== entry.method ||
        name.some((byte, i) => bytes[offset + 30 + i] !== byte)) invalid();
    for (let slash = key.indexOf("/"); slash >= 0; slash = key.indexOf("/", slash + 1)) {
      if (names.get(key.slice(0, slash)) === false) invalid();
    }
    const recordedCrc = u32(offset + 14);
    const rawPacked = u32(offset + 18);
    const rawSize = u32(offset + 22);
    const localZip64 = rawPacked === 0xffffffff || rawSize === 0xffffffff;
    if (localZip64 && (rawPacked !== 0xffffffff || rawSize !== 0xffffffff)) invalid();
    const [recordedSize, recordedPacked] = zip64Fields(view, nameEnd, extra, [rawSize, rawPacked]);
    if ((entry.flags & 8) === 0) {
      if (end !== nextOffset || recordedCrc !== entry.crc ||
          recordedPacked !== packed || recordedSize !== entry.size) invalid();
    } else {
      if (recordedCrc !== 0 || recordedPacked !== 0 || recordedSize !== 0) invalid();
      // The directory and physical order determine the descriptor extent. An
      // unsigned descriptor can itself have CRC 0x08074b50.
      const descriptorLength = nextOffset - end;
      const wide = localZip64 || entry.zip64Sizes;
      const length = wide ? 20 : 12;
      if (descriptorLength !== length && descriptorLength !== length + 4) invalid();
      const signed = descriptorLength === length + 4;
      if (signed && u32(end) !== 0x08074b50) invalid();
      const values = end + (signed ? 4 : 0);
      const descriptorPacked = wide ? readU64(view, values + 4) : u32(values + 4);
      const descriptorSize = wide ? readU64(view, values + 12) : u32(values + 8);
      if (u32(values) !== entry.crc || descriptorPacked !== packed || descriptorSize !== entry.size) invalid();
    }
    cursor = nextOffset;
    return { entry, start, end };
  });
  if (cursor !== central) invalid();

  const members = new Map<string, ByteSequence>();
  for (const { entry, start, end } of ranges) {
    const compressed = bytes.subarray(start, end);
    const payload = entry.method === 0 ? compressed : await inflate(compressed, entry.size);
    if (crc32(payload) !== entry.crc) invalid();
    if (!entry.directory) members.set(entry.path, ByteSequence.capture(payload, entry.size));
  }
  const mime = members.get("mimetype")!;
  if (new TextDecoder("utf-8", { ignoreBOM: true }).decode(mime.copyBytes()) !==
      "application/vnd.ostf-project+zip") invalid();
  return members;
}

function readU64(view: DataView, offset: number): number {
  const value = view.getBigUint64(offset, true);
  if (value > BigInt(Number.MAX_SAFE_INTEGER)) {
    throw new SdkError("SDK.RESOURCE_LIMIT", "ZIP64 value exceeds the supported integer range.");
  }
  return Number(value);
}

function zip64Fields<T extends readonly number[]>(view: DataView, offset: number, length: number, fields: T): {
  readonly [K in keyof T]: number;
} {
  const count = fields.filter((field) => field === 0xffffffff).length;
  if (length !== 0 && (length < 4 || view.getUint16(offset, true) !== 1)) unsupported();
  if (count === 0 ? length !== 0 :
      length !== 4 + count * 8 || view.getUint16(offset + 2, true) !== count * 8) invalid();
  let cursor = offset + 4;
  return fields.map((field) => {
    if (field !== 0xffffffff) return field;
    const value = readU64(view, cursor);
    cursor += 8;
    return value;
  }) as unknown as { readonly [K in keyof T]: number };
}

async function inflate(source: Uint8Array<ArrayBuffer>, size: number): Promise<Uint8Array<ArrayBuffer>> {
  let decoder: DecompressionStream;
  try {
    decoder = new DecompressionStream("deflate-raw");
  } catch {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Host raw Deflate decoder unavailable.");
  }
  const reader = new Blob([source]).stream().pipeThrough(decoder).getReader();
  const output = new Uint8Array(size);
  let offset = 0;
  try {
    while (true) {
      const part = await reader.read();
      if (part.done) break;
      if (part.value.length > size - offset) invalid();
      output.set(part.value, offset);
      offset += part.value.length;
    }
  } catch {
    void reader.cancel().catch(() => {});
    invalid();
  } finally {
    reader.releaseLock();
  }
  if (offset !== size) invalid();
  return output;
}

/** Encode the edited OSTFP and its trailing members as stored ZIP32. */
export function measureStoredOstfp(
  scorePath: string, mime: ByteSequence, manifest: ByteSequence, score: ByteSequence,
  trailingMembers: readonly (readonly [string, ByteSequence])[], limits: OstfpLimits,
) {
  const encoder = new TextEncoder();
  const members = [[encoder.encode("mimetype"), mime], [encoder.encode("manifest.json"), manifest],
    [encoder.encode(scorePath), score], ...trailingMembers.map(([path, bytes]) => [encoder.encode(path), bytes] as const)] as const;
  let expanded = 0;
  let localSize = 0;
  let centralSize = 0;
  for (const [name, member] of members) {
    expanded += member.byteLength;
    localSize += 30 + name.length + member.byteLength;
    centralSize += 46 + name.length;
  }
  const size = localSize + centralSize + 22;
  const exceedsLimits = members.length >= 65535 || members.length > limits.maxMembers ||
    expanded > limits.maxExpandedBytes || size > limits.maxArchiveBytes || size >= 0xffffffff;
  return { members, size, localSize, centralSize, exceedsLimits };
}

export function writeStoredOstfp(
  scorePath: string, mime: ByteSequence, manifest: ByteSequence, score: ByteSequence,
  trailingMembers: readonly (readonly [string, ByteSequence])[], limits: OstfpLimits,
): ByteSequence {
  const { members, size, localSize, centralSize, exceedsLimits } =
    measureStoredOstfp(scorePath, mime, manifest, score, trailingMembers, limits);
  if (exceedsLimits) {
    throw new SdkError("SDK.RESOURCE_LIMIT", "Edited OSTFP exceeds ZIP32 or archive limits.");
  }
  const bytes = new Uint8Array(size);
  const view = new DataView(bytes.buffer);
  const u16 = (p: number, v: number) => view.setUint16(p, v, true);
  const u32 = (p: number, v: number) => view.setUint32(p, v, true);
  let local = 0;
  let central = localSize;
  for (const [name, member] of members) {
    const payload = member.copyBytes();
    const crc = crc32(payload);
    u32(local, 0x04034b50);
    u16(local + 4, 20);
    u16(local + 6, 0x800);
    u16(local + 12, 33);
    u32(local + 14, crc);
    u32(local + 18, payload.length);
    u32(local + 22, payload.length);
    u16(local + 26, name.length);
    bytes.set(name, local + 30);
    bytes.set(payload, local + 30 + name.length);

    u32(central, 0x02014b50);
    u16(central + 4, 20);
    u16(central + 6, 20);
    u16(central + 8, 0x800);
    u16(central + 14, 33);
    u32(central + 16, crc);
    u32(central + 20, payload.length);
    u32(central + 24, payload.length);
    u16(central + 28, name.length);
    u32(central + 42, local);
    bytes.set(name, central + 46);
    local += 30 + name.length + payload.length;
    central += 46 + name.length;
  }
  u32(central, 0x06054b50);
  u16(central + 8, members.length);
  u16(central + 10, members.length);
  u32(central + 12, centralSize);
  u32(central + 16, localSize);
  return ByteSequence.capture(bytes, limits.maxArchiveBytes);
}

function crc32(source: Uint8Array): number {
  let crc = 0xffffffff;
  for (const byte of source) {
    crc ^= byte;
    for (let bit = 0; bit < 8; bit++) crc = (crc >>> 1) ^ (crc & 1 ? 0xedb88320 : 0);
  }
  return (crc ^ 0xffffffff) >>> 0;
}

