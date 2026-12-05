import { ByteSequence, type ArtifactIdentity } from "./index.js";
import { generateBass, verifyBassCandidate, type BassCandidate, type BassGenerationRequest, type BassProvider } from "./bass-generation.js";
import { SdkError } from "./errors.js";
import { appendValidatedArrayMembers, equalJson } from "./json.js";
import { generateMelody, verifyMelodyCandidate, type ClipGenerationRequest, type MelodyCandidate,
  type MelodyGenerationRequest, type MelodyProvider } from "./melody-generation.js";
import { generateRhythm, verifyRhythmCandidate, type RhythmCandidate, type RhythmGenerationRequest, type RhythmProvider } from "./rhythm-generation.js";
import { inspectEditionCore } from "./validation.js";

export interface PhraseGenerationRequest {
  readonly id: string;
  readonly melody: MelodyGenerationRequest;
  readonly bass: BassGenerationRequest;
  readonly rhythm: RhythmGenerationRequest;
}

export interface PhraseProviders {
  readonly melody?: MelodyProvider;
  readonly bass?: BassProvider;
  readonly rhythm?: RhythmProvider;
}

export interface PhraseCandidate {
  readonly requestId: string;
  readonly baseIdentity: Readonly<ArtifactIdentity>;
  readonly melody: MelodyCandidate;
  readonly bass: BassCandidate;
  readonly rhythm: RhythmCandidate;
}

const idPattern = /^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$(?![\s\S])/u;
const requestFields = new Set(["id", "melody", "bass", "rhythm"]);

function capturePart<T extends ClipGenerationRequest>(part: T): T {
  const copy = {...part};
  if (Array.isArray(copy.protectedRanges)) {
    return {...copy, protectedRanges: copy.protectedRanges.map(range => ({...range}))};
  }
  return copy;
}

function captureRequest(request: PhraseGenerationRequest): PhraseGenerationRequest {
  if (!request || typeof request.id !== "string" || !idPattern.test(request.id) ||
      !request.melody || !request.bass || !request.rhythm) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a Phrase ID and all three part requests.");
  }
  if (Object.keys(request).some(field => !requestFields.has(field))) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Unexpected Phrase request field.");
  }
  const snapshot = {id: request.id, melody: capturePart(request.melody),
    bass: capturePart(request.bass), rhythm: capturePart(request.rhythm)};
  const parts = Object.values({melody: snapshot.melody, bass: snapshot.bass, rhythm: snapshot.rhythm});
  if (new Set(parts.map(part => part.trackId)).size !== 3 ||
      new Set(parts.map(part => part.id)).size !== 3 ||
      parts.some(part => part.startTick !== snapshot.melody.startTick)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Phrase requires distinct Tracks and request IDs on the same bar.");
  }
  return snapshot;
}

/** Generate Melody, Bass and Rhythm candidates over one shared authored bar. */
export async function generatePhrase(source: Uint8Array, request: PhraseGenerationRequest, maxByteLength: number,
  providers?: PhraseProviders): Promise<PhraseCandidate> {
  const proposed = captureRequest(request);
  const {melody: melodyProvider, bass: bassProvider, rhythm: rhythmProvider} = providers ?? {};
  if ([melodyProvider, bassProvider, rhythmProvider].some(provider => provider !== undefined && typeof provider !== "function")) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected callable Phrase providers.");
  }
  const original = ByteSequence.capture(source, maxByteLength);
  const input = original.copyBytes();
  const baseIdentity = await original.identify();
  const melody = await generateMelody(input, proposed.melody, maxByteLength, melodyProvider);
  const bass = await generateBass(input, proposed.bass, maxByteLength, bassProvider);
  const rhythm = await generateRhythm(input, proposed.rhythm, maxByteLength, rhythmProvider);
  return Object.freeze({requestId: proposed.id, baseIdentity, melody, bass, rhythm});
}

/** Verify all three candidates against the original Core, then return one combined Core. */
export async function materializePhraseCandidate(source: Uint8Array, request: PhraseGenerationRequest,
  candidate: PhraseCandidate, maxByteLength: number) {
  const proposed = captureRequest(request);
  const original = ByteSequence.capture(source, maxByteLength);
  const input = original.copyBytes();
  const baseIdentity = await original.identify();
  if (!candidate || !equalJson(baseIdentity, candidate.baseIdentity)) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Core bytes changed since Phrase generation.");
  }
  const [melody, bass, rhythm] = await Promise.all([
    verifyMelodyCandidate(input, proposed.melody, candidate.melody, maxByteLength),
    verifyBassCandidate(input, proposed.bass, candidate.bass, maxByteLength),
    verifyRhythmCandidate(input, proposed.rhythm, candidate.rhythm, maxByteLength),
  ]);
  const verified = Object.freeze({requestId: proposed.id, baseIdentity, melody: melody.candidate,
    bass: bass.candidate, rhythm: rhythm.candidate});
  if (!equalJson(candidate, verified)) throw new SdkError("SDK.INVALID_STRUCTURE", "Phrase candidate exceeds its authorized change.");
  let output = original;
  for (const edit of [melody, bass, rhythm]) {
    output = appendValidatedArrayMembers(output.copyBytes(), edit.path, edit.candidate.notes, maxByteLength);
  }
  return Object.freeze({original, output, inspection: inspectEditionCore(output), candidate: verified});
}
