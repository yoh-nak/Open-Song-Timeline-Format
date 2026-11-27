import { rational } from "./core-references.js";
import { SdkError } from "./errors.js";
import { parseJson } from "./json.js";
import { inspectNativeOstfpDraft } from "./package.js";
import { inspectNativeCoreDraft } from "./validation.js";
import type { ByteSequence } from "./index.js";
import type { OstfpLimits } from "./zip.js";

export interface DraftTimeCoordinate {
  readonly numerator: number;
  readonly denominator: number;
}

type Fraction = readonly [bigint, bigint];
const compare = ([a, b]: Fraction, [c, d]: Fraction) => a * d - c * b;

function evaluate(score: ByteSequence, mapId: string, input: Fraction, packaged: boolean) {
  const model = (parseJson(score.copyBytes(), "round-trip") as { musicalModel?: {
    clocks: { id: string; role: string; unit: string }[];
    timeMaps: { id: string; status: string; fromClockId: string; toClockId: string; anchors: { source: unknown; target: unknown }[] }[];
  } }).musicalModel;
  const map = model?.timeMaps.find(item => item.id === mapId);
  if (!map) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Requested Time Map was not declared.");
  if (map.status !== "valid") throw new SdkError("SDK.STALE_ARTIFACT", "Requested Time Map is not valid.");
  if (!packaged && model?.clocks.some(clock => (clock.id === map.fromClockId || clock.id === map.toClockId) &&
      (clock.role === "audioAsset" || clock.unit === "sampleFrame"))) {
    throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Audio Time Map evaluation requires a bound OSTFP package.");
  }
  const anchors = map.anchors;
  const coordinate = (i: number, axis: "source" | "target") => rational(anchors[i]![axis], `/musicalModel/timeMaps/${mapId}/anchors/${i}/${axis}`, false);
  let left = 0, right = anchors.length - 1;
  if (compare(input, coordinate(left, "source")) < 0n || compare(input, coordinate(right, "source")) > 0n) {
    throw new SdkError("SDK.OUT_OF_BOUNDS", "Time Map coordinate falls outside its anchors.");
  }
  while (right - left > 1) {
    const mid = left + Math.floor((right - left) / 2);
    if (compare(input, coordinate(mid, "source")) < 0n) right = mid;
    else left = mid;
  }
  const x0 = coordinate(left, "source"), x1 = coordinate(right, "source");
  const y0 = coordinate(left, "target"), y1 = coordinate(right, "target");
  const tNum = compare(input, x0) * x1[1];
  const tDen = compare(x1, x0) * input[1];
  const numerator = y0[0] * y1[1] * tDen + tNum * compare(y1, y0);
  const denominator = y0[1] * y1[1] * tDen;
  let a = numerator < 0n ? -numerator : numerator, b = denominator;
  while (b) [a, b] = [b, a % b];
  return Object.freeze({ mapId, fromClockId: map.fromClockId, toClockId: map.toClockId,
    coordinate: Object.freeze({ numerator: numerator / a, denominator: denominator / a }) });
}

export function evaluateDraftCoreTimeMap(source: Uint8Array, maxByteLength: number, mapId: string, input: DraftTimeCoordinate) {
  const coordinate = rational(input, "/input", false);
  return evaluate(inspectNativeCoreDraft(source, maxByteLength).original, mapId, coordinate, false);
}

export async function evaluateDraftOstfpTimeMap(source: Uint8Array, limits: OstfpLimits, mapId: string, input: DraftTimeCoordinate) {
  const coordinate = rational(input, "/input", false);
  const project = await inspectNativeOstfpDraft(source, limits);
  return evaluate(project.score.original, mapId, coordinate, true);
}
