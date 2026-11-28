import { SdkError } from "./errors.js";
import type { ByteSequence } from "./index.js";
import { matchesMigrationHistoryMember } from "./conversion.js";
import { decodeZipPath, zipPathKey } from "./zip-path.js";

const idPattern = /^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$(?![\s\S])/u;
const digestPattern = /^[0-9a-f]{64}$(?![\s\S])/u;
const kinds = new Set(["core", "project", "generation-message", "efficient-message"]);

function invalid(message: string): never {
  throw new SdkError("SDK.INVALID_MANIFEST", message);
}

function record(value: unknown): Record<string, unknown> {
  if (!value || typeof value !== "object" || Array.isArray(value)) invalid("Expected a history or migration object.");
  return value as Record<string, unknown>;
}

/** Validate native history fields against bounded ZIP members and previously resolved active paths. */
export async function validateNativeOstfpHistory(
  manifest: unknown, members: ReadonlyMap<string, ByteSequence>, activePaths: readonly string[],
) {
  const root = record(manifest);
  if (root.packageFormat !== "OSTFP" || (root.packageVersion !== "2.0.0-draft.1" && root.packageVersion !== "2.0.0")) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected draft or candidate OSTFP Manifest.");
  }
  const history = Object.hasOwn(root, "history") ? root.history : [];
  if (!Array.isArray(history) || history.length > members.size) invalid("Invalid history member list.");
  const paths = new Set(["mimetype", "manifest.json", ...activePaths].map(zipPathKey));
  const ids = new Map<string, string>();
  const encoder = new TextEncoder();
  const entries = [];
  for (const [index, value] of history.entries()) {
    const { id, path, kind, formatVersion, sha256, byteLength } = record(value);
    const location = `/history/${index}`;
    if (Object.keys(value).length !== 6 || typeof id !== "string" || !idPattern.test(id) ||
        typeof path !== "string" || path.endsWith("/") || decodeZipPath(encoder.encode(path), 0x800) !== path ||
        typeof kind !== "string" || !kinds.has(kind) || typeof formatVersion !== "string" || !formatVersion ||
        typeof sha256 !== "string" || !digestPattern.test(sha256) ||
        typeof byteLength !== "number" || !Number.isSafeInteger(byteLength) || byteLength < 1) {
      invalid(`Invalid history entry at ${location}.`);
    }
    const key = zipPathKey(path);
    if (ids.has(id) || paths.has(key)) invalid(`Duplicate history ID or member path at ${location}.`);
    const member = members.get(path);
    if (!member || member.byteLength !== byteLength || !await matchesMigrationHistoryMember(member, { sha256, byteLength })) {
      invalid(`Missing history member or identity mismatch at ${location}.`);
    }
    ids.set(id, kind);
    paths.add(key);
    entries.push(Object.freeze({ id, path, kind, formatVersion, sha256, byteLength }));
  }
  let sourceHistoryId: string | null = null;
  if (Object.hasOwn(root, "migration")) {
    const migration = record(root.migration);
    const source = migration.sourceHistoryId;
    if (Object.keys(migration).length !== 1 || typeof source !== "string" || ids.get(source) !== "project") {
      invalid("/migration/sourceHistoryId must identify a project history entry.");
    }
    sourceHistoryId = source;
  }
  return Object.freeze({ entries: Object.freeze(entries), sourceHistoryId });
}
