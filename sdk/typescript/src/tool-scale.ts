import { SdkError } from "./errors.js";
import { parseJson } from "./json.js";

export interface DraftScaleAddition {
  readonly id: string;
  readonly start: number;
  readonly duration: number;
  readonly tonic: { readonly step: string; readonly alter: number };
  readonly intervals: readonly number[];
}

/** Decode additions for a host-owned half-open score tick range. */
export function parseDraftScaleAdditions(source: Uint8Array, startTick: number, endTick: number): readonly DraftScaleAddition[] {
  if (!Number.isSafeInteger(startTick) || !Number.isSafeInteger(endTick) || startTick < 0 || endTick <= startTick) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a nonempty score tick range.");
  }
  if (source.byteLength > 65536) throw new SdkError("SDK.RESOURCE_LIMIT", "Scale proposal exceeds 65536 bytes.");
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
