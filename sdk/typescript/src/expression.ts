import { SdkError } from "./errors.js";
import { parseJson } from "./json.js";
import { inspectOstfpHostInventory } from "./ostfp-host-inventory.js";
import type { CoreReadVersion } from "./core.js";
import type { OstfpInspection } from "./package.js";

type Row = Record<string, unknown>;
function invalid(message: string): never { throw new SdkError("SDK.INVALID_STRUCTURE", message); }
function row(value: unknown): Row {
  if (!value || typeof value !== "object" || Array.isArray(value)) invalid("Expected an Expression object.");
  return value as Row;
}
function rows(value: unknown): Row[] {
  if (!Array.isArray(value)) invalid("Expected an Expression array.");
  return value.map(row);
}
function one(values: Row[], id: unknown) {
  if (typeof id !== "string" || !id) invalid("Expected an Expression ID.");
  const matches = values.filter(item => item.id === id);
  if (!matches.length) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Missing Expression ID: " + id);
  if (matches.length > 1) invalid("Duplicate Expression ID: " + id);
  return matches[0]!;
}
const normalized = new Set(["energy", "tension", "brightness", "warmth", "density", "complexity", "legato",
  "breathiness", "clarity", "space-width", "freedom"]);
const physical = new Map<string, readonly [string, number, number, number?]>([
  ["onset-offset-ms", ["milliseconds", -1000, 1000, 0]], ["gate-ratio", ["ratio", 0.01, 16, 1]],
  ["onsets-per-quarter", ["events-per-quarter", 0, 64]],
]);
function tick(value: unknown): value is number { return typeof value === "number" && Number.isSafeInteger(value) && value >= 0; }

/** Sample one bound lane on its source clock, before destination selection or interpretation. */
export async function sampleExpressionSourceLane(project: OstfpInspection<CoreReadVersion>, laneId: string, atTick: number, maxPoints: number) {
  if (typeof laneId !== "string" || !laneId || !tick(atTick) || !tick(maxPoints)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a lane ID, Source Tick and nonnegative point limit.");
  }
  const inventory = await inspectOstfpHostInventory(project);
  const descriptor = inventory.documents.find(doc => doc.role === "expression");
  if (!descriptor) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "No active Expression document.");
  if (descriptor.family !== "OSTF-Musical-Expression" || !["1.0.0", "1.1.0"].includes(descriptor.version)) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Unsupported Expression version.");
  }
  const document = row(parseJson(project.readMember(descriptor.path).copyBytes()));
  if (document.extensions !== undefined && Object.keys(row(document.extensions)).length) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expression extensions require interpretation review.");
  }
  const lane = one(rows(document.lanes), laneId);
  const ref = row(lane.dimension), vocabs = rows(document.vocabularies), vocab = one(vocabs, ref.vocabularyId);
  const dimensionId = ref.dimensionId;
  if (vocab.namespace !== "urn:ostf:expression:basic:1" || vocab.version !== "1.0.0" || typeof dimensionId !== "string") {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected an inline basic Expression dimension.");
  }
  if (vocabs.some(other => other !== vocab && other.namespace === vocab.namespace && other.version === vocab.version)) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Vocabulary aliases require definition comparison.");
  }
  const dimension = one(rows(vocab.dimensions), dimensionId);
  if (vocab.resourceId !== undefined || dimension.calibrationResourceId !== undefined) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Referenced vocabulary or calibration requires separate interpretation.");
  }
  const relative = normalized.has(dimensionId);
  const scale = relative ? ["normalized", 0, 1, 0.5] as const : physical.get(dimensionId);
  if (!scale) throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Unsupported basic Expression dimension.");
  const [unit, min, max, neutral] = scale;
  if (dimension.quantity !== (relative ? "relative-intent" : "physical-target") || dimension.unit !== unit ||
      dimension.minimum !== min || dimension.maximum !== max || dimension.neutral !== neutral) invalid("Conflicting basic dimension scale.");
  const scope = row(lane.scope), range = row(scope.range);
  const target = row(scope.target);
  if (target.kind === "entities") {
    if (!Array.isArray(target.refs) || !target.refs.length) invalid("Expected a nonempty Expression target.");
    for (const ref of target.refs) {
      const entity = row(ref);
      if (typeof entity.domain !== "string" || typeof entity.type !== "string" || typeof entity.id !== "string") {
        invalid("Invalid Expression target reference.");
      }
    }
  } else if (target.kind !== "song" || "refs" in target) invalid("Invalid Expression target.");
  if (range.kind !== "source-ticks") throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a Source Tick lane.");
  const start = range.startTick, length = range.durationTicks;
  const score = row(parseJson(project.score.original.copyBytes()));
  const duration = row(score.timeline).duration;
  if (!tick(start) || !tick(length) || !length || !tick(start + length) ||
      (duration !== undefined && (!tick(duration) || start + length > duration))) invalid("Invalid Expression Source Tick range.");
  if (lane.interpolation !== "step" && lane.interpolation !== "linear") invalid("Invalid lane interpolation.");
  if (!Array.isArray(lane.points) || !lane.points.length) invalid("Expected lane points.");
  if (lane.points.length > maxPoints) throw new SdkError("SDK.RESOURCE_LIMIT", "Expression lane exceeds its point budget.");
  let previousTick = -1, previousValue = 0, value: number | null = null;
  for (const item of lane.points) {
    const point = row(item), x = point.atTick, y = point.value;
    if (!tick(x) || x <= previousTick || (previousTick === -1 && x !== start) || x > start + length ||
        typeof y !== "number" || !Number.isFinite(y) || y < min || y > max) invalid("Invalid Expression lane point.");
    if (x <= atTick) value = y;
    else if (previousTick <= atTick && previousTick >= 0 && lane.interpolation === "linear") {
      value = previousValue + (y - previousValue) * (atTick - previousTick) / (x - previousTick);
    }
    previousTick = x;
    previousValue = y;
  }
  if (atTick < start || atTick >= start + length) value = null;
  return { archiveIdentity: inventory.identity, expressionSha256: descriptor.sha256, path: descriptor.path, laneId,
    namespace: vocab.namespace, vocabularyVersion: vocab.version, dimensionId, unit, atTick, value, target };
}
