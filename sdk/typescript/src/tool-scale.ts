import { SdkError } from "./errors.js";
import { ByteSequence, type ArtifactIdentity } from "./index.js";
import { inspectCoreVersion } from "./core.js";
import { appendValidatedArrayMembers, parseJson } from "./json.js";
import { copyDraftToolProposal, draftToolProposalByteLimit } from "./tool-negotiation.js";

export interface DraftScaleAddition {
  readonly id: string;
  readonly start: number;
  readonly duration: number;
  readonly tonic: { readonly step: string; readonly alter: number };
  readonly intervals: readonly number[];
}

export interface DraftScalePlacement {
  readonly id: string;
  readonly start: number;
  readonly duration: number;
}

function overlapping(rows: unknown[], kind: string, startTick: number, endTick: number) {
  const ids = new Set<string>();
  return rows.filter((row): row is Record<string, unknown> & DraftScalePlacement => {
    const placement = row as Partial<DraftScalePlacement> | null;
    if (!placement || typeof placement.id !== "string" || !placement.id || ids.has(placement.id) ||
        typeof placement.start !== "number" || !Number.isSafeInteger(placement.start) || placement.start < 0 ||
        typeof placement.duration !== "number" || !Number.isSafeInteger(placement.duration) ||
        placement.duration <= 0 || placement.duration > Number.MAX_SAFE_INTEGER - placement.start) {
      throw new SdkError("SDK.INVALID_STRUCTURE", `Invalid or ambiguous ${kind} placement.`);
    }
    ids.add(placement.id);
    return placement.start < endTick && startTick < placement.start + placement.duration;
  });
}

function checkFreshScaleIds(root: unknown, additions: readonly DraftScaleAddition[]) {
  // Reserve Core IDs and references without interpreting opaque extension payloads.
  const proposed = new Set(additions.map(row => row.id));
  const pending = [root];
  while (pending.length) {
    const value = pending.pop();
    if (!value || typeof value !== "object") continue;
    const row = value as Record<string, unknown>;
    if (typeof row.id === "string" && proposed.has(row.id)) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Scale ID already used in the Score.");
    }
    for (const [key, child] of Object.entries(row)) {
      if (key !== "extensions" && child && typeof child === "object") pending.push(child);
    }
  }
}

export function readDraftScaleContext(source: Uint8Array, maxByteLength: number, startTick: number, endTick: number) {
  if (!Number.isSafeInteger(startTick) || !Number.isSafeInteger(endTick) || startTick < 0 || endTick <= startTick) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a nonempty score tick range.");
  }
  const original = ByteSequence.capture(source, maxByteLength);
  const value = parseJson(original.copyBytes()) as {
    version?: unknown;
    harmony: { chords: unknown[]; scales: unknown[] };
  } | null;
  const version = value?.version;
  if (version !== "5.4.0" && version !== "6.0.0-draft.1" && version !== "6.0.0") {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected OSTF Core 5.4.0, 6.0.0-draft.1 or 6.0.0.");
  }
  const { ppq } = inspectCoreVersion(original, value, version);
  return { original, ppq, startTick, endTick, chords: overlapping(value!.harmony.chords, "Chord", startTick, endTick),
    scales: overlapping(value!.harmony.scales, "Scale", startTick, endTick) };
}

/** Encode only the public revision 1 request fields for IScaleProposal. */
export function encodeDraftScaleContext(context: ReturnType<typeof readDraftScaleContext>): Uint8Array {
  const { ppq, startTick, endTick, chords, scales } = context;
  const payload = new TextEncoder().encode(JSON.stringify({ ppq, startTick, endTick, chords, scales }));
  if (payload.byteLength > 65536) throw new SdkError("SDK.RESOURCE_LIMIT", "Scale context exceeds 65536 bytes.");
  return payload;
}

/** Build a standalone Score with only the selected Scale array extended. */
export async function writeDraftCoreScaleAdditions(
  source: Uint8Array, expectedIdentity: ArtifactIdentity, maxByteLength: number,
  startTick: number, endTick: number, proposal: Uint8Array,
) {
  const original = ByteSequence.capture(source, maxByteLength);
  const { sha256, byteLength } = expectedIdentity;
  const request = copyDraftToolProposal(proposal);
  const identity = await original.identify();
  if (identity.sha256 !== sha256 || identity.byteLength !== byteLength) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Core bytes changed since the Scale selection.");
  }
  const bytes = original.copyBytes();
  const value = parseJson(bytes) as { version?: unknown; harmony?: { chords: unknown[]; scales?: DraftScalePlacement[] } } | null;
  const version = value?.version;
  if (version !== "5.4.0" && version !== "6.0.0-draft.1" && version !== "6.0.0") {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected OSTF Core 5.4.0, 6.0.0-draft.1 or 6.0.0.");
  }
  inspectCoreVersion(original, value, version);
  const existing = value?.harmony?.scales;
  if (!Array.isArray(existing) || existing.some(row => !row || typeof row.id !== "string")) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected existing Scale placements.");
  }
  const additions = checkScalePlacements(parseDraftScaleAdditions(request, startTick, endTick), existing);
  overlapping(value!.harmony!.chords, "Chord", startTick, endTick);
  checkFreshScaleIds(value, additions);
  const output = appendValidatedArrayMembers(bytes, ["harmony", "scales"], additions, maxByteLength);
  return Object.freeze({ original, output, inspection: inspectCoreVersion(output, parseJson(output.copyBytes()), version) });
}

/** Stage additions against the host's current revision and existing Scale placements. */
export function stageDraftScaleAdditions(
  source: Uint8Array, startTick: number, endTick: number, expectedRevision: number, currentRevision: number,
  existing: readonly DraftScalePlacement[],
): readonly DraftScaleAddition[] {
  if (![expectedRevision, currentRevision].every(value => Number.isSafeInteger(value) && value >= 0)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected nonnegative safe revisions.");
  }
  if (expectedRevision !== currentRevision) throw new SdkError("SDK.STALE_ARTIFACT", "Scale selection revision changed.");
  return checkScalePlacements(parseDraftScaleAdditions(source, startTick, endTick), existing);
}

function checkScalePlacements(additions: readonly DraftScaleAddition[], existing: readonly DraftScalePlacement[]) {
  if (!Array.isArray(existing)) throw new SdkError("SDK.INVALID_STRUCTURE", "Expected existing Scale placements.");
  const existingIds = new Set<string>();
  for (const row of existing) {
    if (!row || typeof row.id !== "string" || !row.id || existingIds.has(row.id)) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid or ambiguous existing Scale ID.");
    }
    existingIds.add(row.id);
  }
  const placements = [
    ...existing.map(row => ({ row, added: false })),
    ...additions.map(row => ({ row, added: true })),
  ];
  for (const { row, added } of placements) {
    if (!Number.isSafeInteger(row.start) || row.start < 0 || !Number.isSafeInteger(row.duration) ||
        row.duration <= 0 || row.duration > Number.MAX_SAFE_INTEGER - row.start) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid existing Scale placement.");
    }
    if (added && existingIds.has(row.id)) throw new SdkError("SDK.INVALID_STRUCTURE", "Scale ID already exists.");
  }
  placements.sort((a, b) => a.row.start - b.row.start);
  let existingEnd = 0;
  let additionEnd = 0;
  for (const { row, added } of placements) {
    if (row.start < additionEnd || (added && row.start < existingEnd)) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Scale addition overlaps another Scale.");
    }
    const end = row.start + row.duration;
    if (added) additionEnd = end;
    else existingEnd = Math.max(existingEnd, end);
  }
  return additions;
}

/** Decode additions for a host-owned half-open score tick range. */
export function parseDraftScaleAdditions(source: Uint8Array, startTick: number, endTick: number): readonly DraftScaleAddition[] {
  if (!Number.isSafeInteger(startTick) || !Number.isSafeInteger(endTick) || startTick < 0 || endTick <= startTick) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a nonempty score tick range.");
  }
  if (source.byteLength > draftToolProposalByteLimit) throw new SdkError("SDK.RESOURCE_LIMIT", "Scale proposal exceeds 65536 bytes.");
  const rows = parseJson(source, "round-trip");
  if (!Array.isArray(rows) || !rows.length) throw new SdkError("SDK.INVALID_STRUCTURE", "Expected scale additions.");
  const ids = new Set<string>();
  return Object.freeze(rows.map(row => {
    const tonic = row?.tonic;
    if (!row || typeof row !== "object" || Object.keys(row).length !== 5 ||
        typeof row.id !== "string" || !/^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}(?![\s\S])/u.test(row.id) || ids.has(row.id) ||
        !Number.isSafeInteger(row.start) || !Number.isSafeInteger(row.duration) ||
        row.start < startTick || row.duration <= 0 || row.duration > endTick - row.start ||
        !tonic || typeof tonic !== "object" || Object.keys(tonic).length !== 2 ||
        typeof tonic.step !== "string" || tonic.step.length !== 1 || !/^[A-G]$/u.test(tonic.step) ||
        !Number.isInteger(tonic.alter) || Math.abs(tonic.alter) > 2 ||
        !Array.isArray(row.intervals) || !row.intervals.includes(0) ||
        !row.intervals.every((value: unknown) => typeof value === "number" && Number.isInteger(value) && value >= 0 && value <= 11) ||
        new Set(row.intervals).size !== row.intervals.length) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid scale addition or write range.");
    }
    ids.add(row.id);
    return Object.freeze({ id: row.id, start: row.start, duration: row.duration,
      tonic: Object.freeze({ step: tonic.step, alter: tonic.alter }), intervals: Object.freeze([...row.intervals]) });
  }));
}
