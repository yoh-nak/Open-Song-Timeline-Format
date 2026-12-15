import { SdkError } from "./errors.js";
import { ByteSequence } from "./index.js";
import { appendValidatedArrayMembers, parseJson } from "./json.js";
import { readCoreNoteWindow } from "./validation.js";

/** A pitched Note with caller-assigned ID and integer Source Tick boundaries. */
export interface CoreNotePlacement {
  readonly id: string;
  readonly startTick: number;
  readonly endTickExclusive: number;
  readonly pitch: number;
}

/** Select an existing Clip and bind the edit to the exact reviewed Core bytes. */
export interface CoreNotePlacementOptions {
  readonly trackId: string;
  readonly clipId: string;
  readonly expectedSha256: string;
  readonly maxInputBytes: number;
  readonly maxChecks: number;
}

type StoredNote = { id: string; start: number; duration: number };
type Clip = { id: string; start: number; duration: number; enabled?: boolean; notes: StoredNote[] };
type Score = {
  tracks: { id: string; trackType: string; enabled?: boolean; clips?: Clip[] }[];
  timeline: { duration?: number };
  takeGroups?: { trackId: string }[];
};

/** Stage up to 64 nonoverlapping pitched Notes in one empty enabled melodic Clip. */
export async function stageCoreNotePlacements(source: Uint8Array, notes: readonly CoreNotePlacement[],
  options: CoreNotePlacementOptions): Promise<ByteSequence> {
  if (!options || typeof options !== "object") {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected Core Note placement options.");
  }
  const {trackId, clipId, expectedSha256, maxInputBytes, maxChecks} = options;
  if (!Array.isArray(notes) || notes.length === 0 || notes.length > 64 ||
      typeof trackId !== "string" || !trackId || typeof clipId !== "string" || !clipId ||
      typeof expectedSha256 !== "string" || !/^[0-9a-f]{64}$(?![\s\S])/u.test(expectedSha256)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a note batch, Track and Clip IDs, and a reviewed Core SHA-256.");
  }
  const requested = Array.from(notes, (note) => {
    if (!note || typeof note.id !== "string" || !/^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$(?![\s\S])/u.test(note.id) ||
        !Number.isSafeInteger(note.startTick) || !Number.isSafeInteger(note.endTickExclusive) ||
        !Number.isInteger(note.pitch) || note.pitch < 0 || note.pitch > 127) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a Note ID, integer Source Tick range and MIDI pitch.");
    }
    return {id: note.id, startTick: note.startTick, endTickExclusive: note.endTickExclusive, pitch: note.pitch};
  });
  const original = ByteSequence.capture(source, maxInputBytes);
  if ((await original.identify()).sha256 !== expectedSha256) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Core bytes differ from the reviewed score.");
  }
  const data = original.copyBytes();
  readCoreNoteWindow(data, 0, 0, maxInputBytes, maxChecks, trackId, clipId);
  const score = parseJson(data) as Score;
  const trackIndex = score.tracks.findIndex((row) => row.id === trackId);
  const track = score.tracks[trackIndex]!;
  const clips = track.clips!;
  const clipIndex = clips.findIndex((row) => row.id === clipId);
  const clip = clips[clipIndex]!;
  if (track.trackType !== "melodic" || track.enabled === false || clip.enabled === false || clip.notes.length ||
      score.takeGroups?.some((group) => group.trackId === trackId)) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected an enabled, empty Clip in an enabled melodic Track without Take Groups.");
  }
  const clipEnd = clip.start + clip.duration;
  const songEnd = "duration" in score.timeline ? score.timeline.duration : Number.MAX_SAFE_INTEGER;
  if (typeof songEnd !== "number" || !Number.isSafeInteger(songEnd) || songEnd < 0) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid timeline duration.");
  }
  const limit = Math.min(clipEnd, songEnd);
  const ids = new Set(score.tracks.flatMap((owner) => (owner.clips ?? [])
    .flatMap((row) => row.notes.map((note) => note.id))));
  const occupied = clips.flatMap((row) => row.notes.map((note) => ({
    onset: row.start + note.start, release: row.start + note.start + note.duration,
  }))).sort((a, b) => a.onset - b.onset);
  let previousEnd = clip.start;
  let existing = 0;
  const additions = requested.map(({id, startTick, endTickExclusive, pitch}) => {
    if (startTick < previousEnd || endTickExclusive <= startTick || endTickExclusive > limit) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected ordered, disjoint Notes within the selected Clip and score.");
    }
    if (ids.has(id)) throw new SdkError("SDK.INVALID_ARGUMENT", "A candidate Note ID is already in use.");
    while (existing < occupied.length && occupied[existing]!.onset < endTickExclusive) {
      if (occupied[existing]!.release > startTick) {
        throw new SdkError("SDK.INVALID_ARGUMENT", "A candidate overlaps a saved Note on the target Track.");
      }
      existing++;
    }
    ids.add(id);
    previousEnd = endTickExclusive;
    return {id, start: startTick - clip.start, duration: endTickExclusive - startTick, pitch};
  });
  const output = appendValidatedArrayMembers(data, ["tracks", trackIndex, "clips", clipIndex, "notes"],
    additions, maxInputBytes);
  readCoreNoteWindow(output.copyBytes(), clip.start, clipEnd, maxInputBytes, maxChecks, trackId, clipId);
  return output;
}
