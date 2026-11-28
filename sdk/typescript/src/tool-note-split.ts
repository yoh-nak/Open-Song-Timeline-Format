import { SdkError } from "./errors.js";
import { parseJson } from "./json.js";

export interface DraftSplitNote {
  readonly noteId: string;
  readonly startTick: number;
  readonly endTick: number;
}

export interface DraftNoteSplit {
  readonly noteId: string;
  readonly strokes: readonly { readonly startTick: number; readonly endTick: number; readonly velocity: number }[];
}

/** Assign host-provided IDs to a proposal at the same project revision. */
export function stageDraftNoteSplits(
  source: Uint8Array, selectedNotes: readonly DraftSplitNote[], expectedRevision: number, currentRevision: number,
  reservedIds: readonly string[], newNoteIds: readonly string[],
) {
  if (![expectedRevision, currentRevision].every(revision => Number.isSafeInteger(revision) && revision >= 0)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected nonnegative safe revisions.");
  }
  if (expectedRevision !== currentRevision) throw new SdkError("SDK.STALE_ARTIFACT", "Note split selection revision changed.");
  const groups = parseDraftNoteSplits(source, selectedNotes).filter(group => group.strokes.length > 0);
  const needed = groups.reduce((total, group) => total + group.strokes.length - 1, 0);
  if (newNoteIds.length !== needed) throw new SdkError("SDK.INVALID_ARGUMENT", "Incorrect number of new Note IDs.");
  const occupied = new Set([...reservedIds, ...selectedNotes.map(note => note.noteId)]);
  for (const id of newNoteIds) {
    if (typeof id !== "string" || !/^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}(?![\s\S])/u.test(id) || occupied.has(id)) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Invalid or occupied new Note ID.");
    }
    occupied.add(id);
  }
  let next = 0;
  return Object.freeze(groups.map(group => Object.freeze({ sourceNoteId: group.noteId,
    notes: Object.freeze(group.strokes.map((stroke, index) =>
      Object.freeze({ ...stroke, noteId: index === 0 ? group.noteId : newNoteIds[next++]! }))) })));
}

/** Check proposed strokes against the host's snapshot of selected Note intervals. */
export function parseDraftNoteSplits(source: Uint8Array, selectedNotes: readonly DraftSplitNote[]): readonly DraftNoteSplit[] {
  if (source.byteLength > 65536) throw new SdkError("SDK.RESOURCE_LIMIT", "Note split proposal exceeds 65536 bytes.");
  const selected = new Map<string, DraftSplitNote>();
  for (const note of selectedNotes) {
    if (typeof note.noteId !== "string" || !note.noteId || selected.has(note.noteId) ||
        !Number.isSafeInteger(note.startTick) || !Number.isSafeInteger(note.endTick) ||
        note.startTick < 0 || note.endTick <= note.startTick) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Invalid or duplicate selected Note interval.");
    }
    selected.set(note.noteId, note);
  }
  const groups = parseJson(source, "round-trip");
  if (!Array.isArray(groups)) throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a Note split array.");
  const seen = new Set<string>();
  return Object.freeze(groups.map(row => {
    if (!row || typeof row !== "object" || Object.keys(row).length !== 2 ||
        typeof row.noteId !== "string" || !Array.isArray(row.strokes) || seen.has(row.noteId)) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid or duplicate Note split group.");
    }
    const note = selected.get(row.noteId);
    if (!note) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Note split is outside the selection.");
    seen.add(row.noteId);
    let cursor = note.startTick;
    const strokes = row.strokes.map((stroke: { startTick: number; endTick: number; velocity: number }) => {
      if (!stroke || typeof stroke !== "object" || Object.keys(stroke).length !== 3 ||
          !Number.isSafeInteger(stroke.startTick) || !Number.isSafeInteger(stroke.endTick) ||
          stroke.startTick < cursor || stroke.endTick <= stroke.startTick || stroke.endTick > note.endTick ||
          !Number.isInteger(stroke.velocity) || stroke.velocity < 1 || stroke.velocity > 127) {
        throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid or overlapping Note split stroke.");
      }
      cursor = stroke.endTick;
      return Object.freeze({ startTick: stroke.startTick, endTick: stroke.endTick, velocity: stroke.velocity });
    });
    return Object.freeze({ noteId: row.noteId, strokes: Object.freeze(strokes) });
  }));
}
