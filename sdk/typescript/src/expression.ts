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

async function boundExpression(project: OstfpInspection<CoreReadVersion>) {
  const inventory = await inspectOstfpHostInventory(project);
  const descriptor = inventory.documents.find(doc => doc.role === "expression");
  if (!descriptor) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "No active Expression document.");
  if (descriptor.family !== "OSTF-Musical-Expression" || !["1.0.0", "1.1.0"].includes(descriptor.version)) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Unsupported Expression version.");
  }
  const document = row(parseJson(project.readMember(descriptor.path).copyBytes(), "round-trip"));
  if (document.extensions !== undefined && Object.keys(row(document.extensions)).length) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expression extensions require interpretation review.");
  }
  const score = row(parseJson(project.score.original.copyBytes()));
  return { document, score, inventory, descriptor };
}

type Context = Awaited<ReturnType<typeof boundExpression>>;

/** Sample one bound lane on its source clock, before destination selection or interpretation. */
export async function sampleExpressionSourceLane(project: OstfpInspection<CoreReadVersion>, laneId: string, atTick: number, maxPoints: number) {
  if (typeof laneId !== "string" || !laneId || !tick(atTick) || !tick(maxPoints)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a lane ID, Source Tick and nonnegative point limit.");
  }
  const context = await boundExpression(project);
  return sampleLane(context, one(rows(context.document.lanes), laneId), atTick, maxPoints);
}

/** Verify authored lanes whose clocks and targets are fixed by the unchanged Score. */
export async function checkScoreScopedExpressionForVisitEdit(project: OstfpInspection<CoreReadVersion>, maxChecks: number) {
  const context = await boundExpression(project);
  const lanes = rows(context.document.lanes);
  const tracks = rows(context.score.tracks);
  const vocabularies = rows(context.document.vocabularies);
  const vocabularyChecks = vocabularies.reduce((count, vocabulary) => count + rows(vocabulary.dimensions).length + 1, 0);
  const trackCounts = new Map<unknown, number>();
  const usedLaneIds = new Set<string>();
  let remaining = maxChecks - tracks.length;
  for (const track of tracks) trackCounts.set(track.id, (trackCounts.get(track.id) ?? 0) + 1);
  for (const lane of lanes) {
    if (!stableId(lane.id) || usedLaneIds.has(lane.id)) invalid("Invalid or duplicate Expression lane ID.");
    usedLaneIds.add(lane.id);
    const scope = row(lane.scope), target = row(scope.target), range = row(scope.range);
    const refs = target.kind === "song" ? [] : rows(target.refs);
    const laneFields = ["id", "dimension", "scope", "adherence", "priority", "weight", "interpolation", "points", "instruction", "tags"];
    if (Object.keys(lane).some(key => !laneFields.includes(key)) || Object.keys(scope).length !== 2 ||
        Object.keys(range).length !== 3 || range.kind !== "source-ticks" ||
        (target.kind === "song" ? Object.keys(target).length !== 1 : target.kind !== "entities" || Object.keys(target).length !== 2) ||
        refs.some(ref => Object.keys(ref).length !== 3 || ref.domain !== "core" || ref.type !== "track" || trackCounts.get(ref.id) !== 1)) {
      unsupported("Visit Comp edits require Expression lanes on Source Ticks that target the song or existing Core Tracks.");
    }
    remaining -= 1 + refs.length + vocabularyChecks;
    if (remaining < 0) throw new SdkError("SDK.RESOURCE_LIMIT", "Expression Visit dependency check limit exceeded.");
    sampleLane(context, lane, 0, remaining);
    remaining -= (lane.points as unknown[]).length;
  }
}

function sampleLane({document, score, inventory, descriptor}: Context, lane: Row, atTick: number, maxPoints: number) {
  const laneId = lane.id as string;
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

type InputLane = { id: string; value: number; required: boolean; priority: number; weight: number };
function numeric(value: unknown): value is number { return typeof value === "number" && Number.isFinite(value); }
function unsupported(message: string): never { throw new SdkError("SDK.UNSUPPORTED_FORMAT", message); }
function stableId(value: unknown): value is string {
  return typeof value === "string" && /^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$/u.test(value) && !/[\r\n\u2028\u2029]/u.test(value);
}
function mapVelocity(mapping: Row, input: number): number | string {
  const knots = rows(mapping.knots).map(k => {
    if (!numeric(k.input) || !numeric(k.output)) invalid("Expected finite Expression knots.");
    return { x: k.input, y: k.output };
  });
  if (knots.length < 2 || knots.some((k, i) => i > 0 && k.x <= knots[i - 1]!.x)) invalid("Invalid Expression knot order.");
  if (!["step", "linear"].includes(String(mapping.interpolation)) ||
      !["reject", "clamp"].includes(String(mapping.outsideDomain))) invalid("Unknown Expression mapping rule.");
  if (mapping.rounding !== "nearest-ties-to-even") return "domain-violation";
  const first = knots[0]!, last = knots[knots.length - 1]!;
  if ((input < first.x || input > last.x) && mapping.outsideDomain === "reject") return "outside-mapping-domain";
  let y = last.y;
  if (input <= first.x) y = first.y;
  else if (input < last.x) {
    const right = knots.findIndex(k => k.x >= input), a = knots[right - 1]!, b = knots[right]!;
    y = input === b.x ? b.y : mapping.interpolation === "step" ? a.y : a.y + (b.y - a.y) * (input - a.x) / (b.x - a.x);
  }
  const lower = Math.floor(y);
  const velocity = y - lower === 0.5 ? lower + Math.abs(lower % 2) : Math.round(y);
  return Number.isInteger(velocity) && velocity >= 1 && velocity <= 127 ? velocity : "domain-violation";
}

export type ExpressionVelocityReview = Readonly<{
  archiveSha256: string; trackId: string; clipId: string; noteId: string; atTick: number; velocity: number;
}>;

/** Evaluate a single source-clock velocity mapping with a host review of the bound constraints. */
export async function interpretExpressionVelocity(project: OstfpInspection<CoreReadVersion>, interpretationId: string,
  reportId: string, maxPoints: number, permits: (review: ExpressionVelocityReview) => boolean) {
  if (!stableId(interpretationId) || !stableId(reportId) || !tick(maxPoints) || typeof permits !== "function") {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected interpretation and report IDs, a point limit and a host review.");
  }
  const context = await boundExpression(project);
  const { document, score, inventory, descriptor } = context;
  if (rows(document.reports ?? []).some(r => r.id === reportId)) invalid("Expression report ID already exists.");
  const plan = one(rows(document.interpretations), interpretationId), mappings = rows(plan.mappings);
  if (mappings.length !== 1) unsupported("Expected a single velocity mapping.");
  const mapping = mappings[0]!, destination = row(mapping.destination), entity = row(destination.entity);
  if (destination.parameter !== "note-velocity" || entity.domain !== "core" || entity.type !== "note") unsupported("Expected a Core note-velocity destination.");
  const at = mapping.atTick, clipId = entity.ownerId, noteId = entity.id;
  if (!tick(at) || !stableId(mapping.id) || !stableId(clipId) || !stableId(noteId)) invalid("Invalid note mapping identity or tick.");
  function result(reason: string | null, lanes: InputLane[], value?: number) {
    const evaluation = { mappingId: mapping.id as string, status: reason === null ? "proposed" : "unresolved",
      contributingLaneIds: lanes.map(l => l.id), reasonCodes: reason === null ? [] : [reason], ...(value === undefined ? {} : {value}) };
    return { archiveIdentity: inventory.identity, expressionSha256: descriptor.sha256,
      report: {id: reportId, interpretationId, basis: "implementation-report", evaluations: [evaluation]} };
  }
  const tracks = rows(score.tracks), trackIds = new Set(tracks.map(t => t.id));
  if (trackIds.size !== tracks.length || !tracks.every(t => stableId(t.id))) invalid("Invalid or ambiguous Score track IDs.");
  const owners = tracks.flatMap(track => rows(track.clips ?? []).filter(clip => clip.id === clipId).map(clip => ({track, clip})));
  if (owners.length !== 1) return result("missing-target", []);
  const {track, clip} = owners[0]!, notes = rows(clip.notes ?? []).filter(n => n.id === noteId);
  if (notes.length !== 1) return result("missing-target", []);
  const note = notes[0]!;
  if (!tick(clip.start) || !tick(note.start) || !tick(clip.start + note.start)) invalid("Invalid Core Note onset.");
  if (clip.start + note.start !== at) return result("scope-mismatch", []);
  const ids = plan.sourceLaneIds;
  if (!Array.isArray(ids) || !ids.length || !ids.every(stableId) || new Set(ids).size !== ids.length) invalid("Invalid sourceLaneIds.");
  if (ids.length > 16) throw new SdkError("SDK.RESOURCE_LIMIT", "At most sixteen selected lanes are supported.");
  const dimension = row(mapping.dimension), active: InputLane[] = [], lanes = rows(document.lanes);
  // Aliases and cross-dimension plans require separate vocabulary comparison.
  let remaining = maxPoints;
  for (const id of ids) {
    const lane = one(lanes, id), ref = row(lane.dimension);
    if (ref.vocabularyId !== dimension.vocabularyId || ref.dimensionId !== dimension.dimensionId) unsupported("Expected one dimension for all selected lanes.");
    const sample = sampleLane(context, lane, at, remaining);
    remaining -= (lane.points as unknown[]).length;
    const target = sample.target;
    let contains = target.kind === "song";
    if (!contains) for (const ref of rows(target.refs)) {
      if (ref.domain !== "core" || ref.type !== "track" || "ownerId" in ref) unsupported("Expected a song or Core Track selector.");
      if (!trackIds.has(ref.id)) return result("missing-target", []);
      if (ref.id === track.id) contains = true;
    }
    if (lane.adherence !== "required" && lane.adherence !== "preferred" || !tick(lane.priority) || lane.priority > 10000 ||
        lane.weight !== undefined && (!numeric(lane.weight) || lane.weight <= 0)) invalid("Invalid Expression lane precedence.");
    if (contains && sample.value !== null) active.push({id, value: sample.value, required: lane.adherence === "required",
      priority: lane.priority, weight: lane.weight ?? 1});
  }
  if (!active.length) return result("no-active-lane", []);
  const required = active.filter(l => l.required);
  let contributors = required.length ? required : active, conflict = "conflicting-required";
  if (!["highest-priority", "reject-conflict", "weighted-average"].includes(String(plan.resolutionPolicy))) invalid("Invalid resolution policy.");
  if (!required.length) {
    if (plan.resolutionPolicy === "highest-priority") {
      const top = Math.max(...active.map(l => l.priority));
      contributors = active.filter(l => l.priority === top);
    }
    conflict = plan.resolutionPolicy === "highest-priority" ? "priority-tie" : "conflicting-values";
  }
  let input = contributors[0]!.value;
  if (contributors.some(l => l.value !== input)) {
    if (required.length || plan.resolutionPolicy !== "weighted-average") return result(conflict, contributors);
    const scale = Math.max(...contributors.map(l => l.weight));
    let sum = 0, weights = 0;
    for (const lane of contributors) {
      const weight = lane.weight / scale;
      weights += weight;
      sum += weight * lane.value;
    }
    input = sum / weights;
  }
  const velocity = mapVelocity(mapping, input);
  if (typeof velocity === "string") return result(velocity, contributors);
  if (!stableId(track.id)) invalid("Invalid Score track ID.");
  if (permits({archiveSha256: inventory.identity.sha256, trackId: track.id, clipId, noteId, atTick: at, velocity}) !== true) {
    return result("protected-or-strict-constraint", contributors);
  }
  return result(null, contributors, velocity);
}
