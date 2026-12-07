import { type ArtifactIdentity } from "./index.js";
import { SdkError } from "./errors.js";
import { appendValidatedArrayMembers, equalJson } from "./json.js";
import { prepareClipNoteGeneration, type MelodyGeneratedNote, type MelodyGenerationRequest } from "./melody-generation.js";
import { inspectEditionCore } from "./validation.js";

export type BassGenerationRequest = MelodyGenerationRequest;
export type BassGeneratedNote = MelodyGeneratedNote;

export interface BassGenerationContext {
  readonly baseIdentity: Readonly<ArtifactIdentity>;
  readonly trackId: string;
  readonly clipId: string;
  readonly startTick: number;
  readonly clipStartTick: number;
  readonly ppq: number;
  /** Root and written fifth in the requested root's register. */
  readonly bassPitches: readonly [number, number];
  /** Two dotted-quarter beats in 6/8, or three quarter beats in 3/4. Omission means four quarter beats. */
  readonly beatsPerBar?: 2 | 3;
  readonly meter?: "6/8";
  /** Dotted-quarter duration in Source Ticks for 6/8. Otherwise use ppq. */
  readonly beatTicks?: number;
}

export interface BassProviderResult {
  readonly engineId: string;
  readonly engineVersion: string;
  /** One index into bassPitches for each note slot. Fixed 3/4 and 6/8 bars use two slots. */
  readonly pitchIndices: readonly number[];
}

export type BassProvider = (context: BassGenerationContext) => BassProviderResult | Promise<BassProviderResult>;

export interface BassCandidate {
  readonly requestId: string;
  readonly context: BassGenerationContext;
  readonly provider: BassProviderResult;
  readonly notes: readonly BassGeneratedNote[];
}

const idPattern = /^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$(?![\s\S])/u;
const gates = [[0, 2], [2, 1], [3, 1]] as const;
const compoundGates = [[0, 1], [1, 1]] as const;

async function prepare(source: Uint8Array, request: BassGenerationRequest, maxByteLength: number,
  expected?: Readonly<ArtifactIdentity>) {
  const scope = await prepareClipNoteGeneration(source, request, maxByteLength, "Bass",
    (quarterUnits, compound) => compound ? 2 : quarterUnits - 1, expected);
  const {chordPitches, ...selection} = scope.context;
  const bassPitches = Object.freeze([chordPitches[0]!, chordPitches[2]!] as const);
  return {...scope, context: Object.freeze({...selection, bassPitches})};
}

function candidateFrom(scope: Awaited<ReturnType<typeof prepare>>, value: BassProviderResult): BassCandidate {
  if (!value || typeof value.engineId !== "string" || !idPattern.test(value.engineId) ||
      typeof value.engineVersion !== "string" || !idPattern.test(value.engineVersion) ||
      !Array.isArray(value.pitchIndices) || value.pitchIndices.length !== scope.noteIds.length) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Bass provider result.");
  }
  const pitchIndices = Array.from(value.pitchIndices);
  if (!pitchIndices.every(index => index === 0 || index === 1)) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected one choice from the authorized root and fifth per Bass slot.");
  }
  const {context, velocity} = scope;
  const offset = context.startTick - context.clipStartTick;
  const beatTicks = context.beatTicks ?? context.ppq;
  const slotGates = context.meter === "6/8" ? compoundGates : gates.slice(0, scope.noteIds.length);
  const notes = slotGates.map(([start, duration], index) => Object.freeze({
    id: scope.noteIds[index]!, start: offset + start * beatTicks, duration: duration * beatTicks,
    pitch: context.bassPitches[pitchIndices[index]!]!, ...(velocity === undefined ? {} : {velocity}),
  }));
  const provider = Object.freeze({engineId: value.engineId, engineVersion: value.engineVersion,
    pitchIndices: Object.freeze(pitchIndices)});
  return Object.freeze({requestId: scope.id, context, provider, notes: Object.freeze(notes)});
}

/** Propose a root and fifth pattern in one empty Bass Clip in a 3/4, 4/4 or 6/8 bar. */
export async function generateBass(source: Uint8Array, request: BassGenerationRequest, maxByteLength: number,
  provider?: BassProvider): Promise<BassCandidate> {
  const scope = await prepare(source, request, maxByteLength);
  const choice = provider ? await provider(scope.context) :
    {engineId: scope.compoundMeter ? "org.ostf.bass.compound" : "org.ostf.bass.root-fifth",
      engineVersion: "1", pitchIndices: [0, 1, 0].slice(0, scope.noteIds.length)};
  return candidateFrom(scope, choice);
}

export async function verifyBassCandidate(source: Uint8Array, request: BassGenerationRequest,
  candidate: BassCandidate, maxByteLength: number) {
  const identity = candidate?.context?.baseIdentity;
  if (!identity) throw new SdkError("SDK.STALE_ARTIFACT", "Core bytes changed since Bass generation.");
  const scope = await prepare(source, request, maxByteLength, identity);
  const expected = candidateFrom(scope, candidate.provider);
  if (!equalJson(candidate, expected)) throw new SdkError("SDK.INVALID_STRUCTURE", "Bass candidate exceeds its authorized change.");
  const path = ["tracks", scope.trackIndex, "clips", scope.clipIndex, "notes"];
  return {original: scope.original, input: scope.input, path, candidate: expected};
}

/** Verify the candidate and return a separate Core with the selected Clip's Notes inserted. */
export async function materializeBassCandidate(source: Uint8Array, request: BassGenerationRequest,
  candidate: BassCandidate, maxByteLength: number) {
  const edit = await verifyBassCandidate(source, request, candidate, maxByteLength);
  const output = appendValidatedArrayMembers(edit.input, edit.path, edit.candidate.notes, maxByteLength);
  return Object.freeze({original: edit.original, output, inspection: inspectEditionCore(output), candidate: edit.candidate});
}
