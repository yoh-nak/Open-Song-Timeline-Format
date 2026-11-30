import { SdkError } from "./errors.js";
import { expandLiteBytes } from "./lite.js";

export interface LiteWindowNote {
  readonly id: string;
  readonly clipId: string;
  readonly startTick: number;
  readonly endTick: number;
  readonly pitch: number;
  readonly velocity?: number;
}

/** Read full note gates intersecting [startTick, endTick) in 960-PPQ song coordinates. */
export function readLiteNoteWindow(
  source: Uint8Array, startTick: number, endTick: number, maxInputBytes: number, maxEvents: number,
): LiteWindowNote[] {
  if (!Number.isSafeInteger(startTick) || !Number.isSafeInteger(endTick) || startTick < 0 || endTick < startTick) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected an ordered, nonnegative source-tick window.");
  }
  const { core } = expandLiteBytes(source, maxInputBytes, maxEvents);
  const result: LiteWindowNote[] = [];
  if (startTick === endTick) return result;
  for (const clip of core.tracks[0]?.clips ?? []) {
    if (clip.start >= endTick) break;
    if (clip.start + clip.duration <= startTick) continue;
    for (const note of clip.notes) {
      const start = clip.start + note.start;
      const end = start + note.duration;
      if (start < endTick && end > startTick) {
        result.push({ id: note.id, clipId: clip.id, startTick: start, endTick: end, pitch: note.pitch,
          ...(note.velocity === undefined ? {} : { velocity: note.velocity }) });
      }
    }
  }
  return result;
}
