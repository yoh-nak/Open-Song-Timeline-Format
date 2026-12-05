import { type ArtifactIdentity } from "./index.js";
import { SdkError } from "./errors.js";
import { appendValidatedArrayMembers, equalJson } from "./json.js";
import { prepareClipGenerationScope, type ClipGenerationRequest } from "./melody-generation.js";
import { inspectEditionCore } from "./validation.js";

export interface RhythmGenerationRequest extends ClipGenerationRequest {
  readonly kitId: string;
  readonly kickSlotId: string;
  readonly snareSlotId: string;
  readonly hatSlotId: string;
}

export interface RhythmGenerationContext {
  readonly baseIdentity: Readonly<ArtifactIdentity>;
  readonly trackId: string;
  readonly clipId: string;
  readonly startTick: number;
  readonly clipStartTick: number;
  readonly ppq: number;
  readonly kitId: string;
  /** Kick, snare, closed hat in this order. */
  readonly slotIds: readonly [string, string, string];
  /** Present for 3/4. When both meter fields are absent, the bar is 4/4. */
  readonly beatsPerBar?: 3;
  /** A compound bar groups the six eighth-note steps as 3 + 3. */
  readonly meter?: "6/8";
}

export interface RhythmHit {
  /** Zero-based eighth-note position within the selected bar. */
  readonly step: number;
  readonly slotIndex: number;
}

export interface RhythmProviderResult {
  readonly engineId: string;
  readonly engineVersion: string;
  readonly hits: readonly RhythmHit[];
}

export type RhythmProvider = (context: RhythmGenerationContext) => RhythmProviderResult | Promise<RhythmProviderResult>;

export interface RhythmGeneratedNote {
  readonly id: string;
  readonly start: number;
  readonly duration: number;
  readonly soundSlotId: string;
  readonly velocity?: number;
}

export interface RhythmCandidate {
  readonly requestId: string;
  readonly context: RhythmGenerationContext;
  readonly provider: RhythmProviderResult;
  readonly notes: readonly RhythmGeneratedNote[];
}

const idPattern = /^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$(?![\s\S])/u;
const allowedFields = new Set(["id", "trackId", "clipId", "startTick", "velocity", "protectedRanges",
  "kitId", "kickSlotId", "snareSlotId", "hatSlotId"]);
const pattern = [[0, 0], [0, 2], [1, 2], [2, 1], [2, 2], [3, 2],
  [4, 0], [4, 2], [5, 2], [6, 1], [6, 2], [7, 2]] as const;
const compoundPattern = [[0, 0], [0, 2], [1, 2], [2, 2], [3, 1], [3, 2], [4, 2], [5, 2]] as const;

async function prepare(source: Uint8Array, request: RhythmGenerationRequest, maxByteLength: number,
  expected?: Readonly<ArtifactIdentity>) {
  if (!request) throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a Rhythm request.");
  const {kitId, kickSlotId, snareSlotId, hatSlotId} = request;
  const slotIds = Object.freeze([kickSlotId, snareSlotId, hatSlotId] as const);
  if (![kitId, ...slotIds].every(id => typeof id === "string" && idPattern.test(id)) || new Set(slotIds).size !== 3) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a Kit ID and three distinct Sound Slot IDs.");
  }
  const scope = await prepareClipGenerationScope(source, request, maxByteLength, "Rhythm", () => 0, expected, allowedFields);
  if (scope.context.ppq % 4 !== 0) throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Rhythm requires exact sixteenth-note ticks.");
  if (scope.track.drumKitId !== kitId) {
    throw new SdkError("SDK.UNRESOLVED_RESOURCE", "The requested Drum Kit is not assigned to the Track.");
  }
  const kits = scope.root.drumKits === undefined ? [] : scope.root.drumKits;
  if (!Array.isArray(kits) || kits.some(kit => !kit || typeof kit !== "object" || Array.isArray(kit))) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a list of Drum Kits.");
  }
  const matched = kits.filter(kit => kit.id === kitId);
  if (matched.length === 0) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "The Track's Drum Kit does not resolve.");
  if (matched.length > 1) throw new SdkError("SDK.INVALID_STRUCTURE", "The assigned Drum Kit ID is duplicated.");
  const members: unknown = matched[0].soundSlotIds;
  if (typeof matched[0].name !== "string" || !Array.isArray(members) ||
      !members.every(id => typeof id === "string" && idPattern.test(id)) || new Set(members).size !== members.length) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Drum Kit membership.");
  }
  const declared = new Set((scope.root.soundSlots as {id: string}[]).map(slot => slot.id));
  if (members.some(id => !declared.has(id)) || slotIds.some(id => !members.includes(id))) {
    throw new SdkError("SDK.UNRESOLVED_RESOURCE", "The Rhythm slots must belong to the selected Drum Kit.");
  }
  for (const clip of scope.track.clips as {notes: {soundSlotId?: string}[]}[]) {
    if (clip.notes.some(note => !members.includes(note.soundSlotId))) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "An authored Drum Track Note is outside its Drum Kit.");
    }
  }
  const meter = scope.compoundMeter ? {meter: "6/8" as const} : scope.beats === 3 ? {beatsPerBar: 3 as const} : {};
  return {...scope, context: Object.freeze({...scope.context, kitId, slotIds, ...meter})};
}

function candidateFrom(scope: Awaited<ReturnType<typeof prepare>>, value: RhythmProviderResult): RhythmCandidate {
  const steps = scope.beats * 2;
  if (!value || typeof value.engineId !== "string" || !idPattern.test(value.engineId) ||
      typeof value.engineVersion !== "string" || !idPattern.test(value.engineVersion) ||
      !Array.isArray(value.hits) || value.hits.length < 1 || value.hits.length > steps * 3) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Rhythm provider result.");
  }
  const used = new Set<number>();
  const hits = Array.from(value.hits, hit => {
    if (!hit || !Number.isInteger(hit.step) || hit.step < 0 || hit.step >= steps ||
        !Number.isInteger(hit.slotIndex) || hit.slotIndex < 0 || hit.slotIndex >= 3 ||
        Object.keys(hit).length !== 2 || used.has(hit.step * 3 + hit.slotIndex)) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Expected distinct Rhythm hits on the selected bar grid and slots.");
    }
    used.add(hit.step * 3 + hit.slotIndex);
    return Object.freeze({step: hit.step, slotIndex: hit.slotIndex});
  }).sort((a, b) => a.step - b.step || a.slotIndex - b.slotIndex);
  const {context, velocity} = scope;
  const offset = context.startTick - context.clipStartTick;
  const notes = hits.map(({step, slotIndex}, index) => {
    const id = `${scope.id}.note.${index + 1}`;
    if (scope.authoredIds.has(id)) throw new SdkError("SDK.INVALID_ARGUMENT", "A generated Note ID already exists.");
    return Object.freeze({id, start: offset + step * (context.ppq / 2), duration: context.ppq / 4,
      soundSlotId: context.slotIds[slotIndex]!, ...(velocity === undefined ? {} : {velocity})});
  });
  const provider = Object.freeze({engineId: value.engineId, engineVersion: value.engineVersion, hits: Object.freeze(hits)});
  return Object.freeze({requestId: scope.id, context, provider, notes: Object.freeze(notes)});
}

/** Propose a one-bar Rhythm for three explicit Drum Kit slots. */
export async function generateRhythm(source: Uint8Array, request: RhythmGenerationRequest, maxByteLength: number,
  provider?: RhythmProvider): Promise<RhythmCandidate> {
  const scope = await prepare(source, request, maxByteLength);
  const hits = scope.compoundMeter ? compoundPattern : pattern.filter(([step]) => step < scope.beats * 2);
  const choice = provider ? await provider(scope.context) : {
    engineId: scope.compoundMeter ? "org.ostf.rhythm.compound" : "org.ostf.rhythm.backbeat", engineVersion: "1",
    hits: hits.map(([step, slotIndex]) => ({step, slotIndex})),
  };
  return candidateFrom(scope, choice);
}

export async function verifyRhythmCandidate(source: Uint8Array, request: RhythmGenerationRequest,
  candidate: RhythmCandidate, maxByteLength: number) {
  const identity = candidate?.context?.baseIdentity;
  if (!identity) throw new SdkError("SDK.STALE_ARTIFACT", "Core bytes changed since Rhythm generation.");
  const scope = await prepare(source, request, maxByteLength, identity);
  const expected = candidateFrom(scope, candidate.provider);
  if (!equalJson(candidate, expected)) throw new SdkError("SDK.INVALID_STRUCTURE", "Rhythm candidate exceeds its authorized change.");
  const path = ["tracks", scope.trackIndex, "clips", scope.clipIndex, "notes"];
  return {original: scope.original, input: scope.input, path, candidate: expected};
}

/** Verify the Rhythm candidate and return a separate Core with its selected Clip edited. */
export async function materializeRhythmCandidate(source: Uint8Array, request: RhythmGenerationRequest,
  candidate: RhythmCandidate, maxByteLength: number) {
  const edit = await verifyRhythmCandidate(source, request, candidate, maxByteLength);
  const output = appendValidatedArrayMembers(edit.input, edit.path, edit.candidate.notes, maxByteLength);
  return Object.freeze({original: edit.original, output, inspection: inspectEditionCore(output), candidate: edit.candidate});
}
