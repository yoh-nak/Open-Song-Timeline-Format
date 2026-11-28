import { SdkError } from "./errors.js";
import { ByteSequence, type ArtifactIdentity } from "./index.js";
import { inspectCoreVersion } from "./core.js";
import { parseJson, rewriteValidatedNoteVelocities } from "./json.js";
import { auditClipChoiceDependencies, auditCoreTakeGroups } from "./validation.js";

export interface DraftToolTake {
  readonly trackId: string;
  readonly clipId: string;
  readonly takeId: string;
  readonly notes: readonly {
    readonly id: string;
    readonly velocity?: number;
    readonly velocityDeviation?: number;
    readonly [field: string]: unknown;
  }[];
}

export interface DraftVelocityChange {
  readonly noteId: string;
  readonly before: number | null;
  readonly after: number;
}

export interface DraftClipVelocityEdit {
  readonly trackId: string;
  readonly clipId: string;
  readonly selectedNoteIds: readonly string[];
  readonly changes: readonly DraftVelocityChange[];
}

/** Prepare one candidate for distinct direct Clip owners on a pinned Score. */
export async function writeDraftCoreVelocityBatch(
  source: Uint8Array, expected: ArtifactIdentity, maxByteLength: number, edits: readonly DraftClipVelocityEdit[],
) {
  const original = ByteSequence.capture(source, maxByteLength);
  const actual = await original.identify();
  if (actual.sha256 !== expected.sha256 || actual.byteLength !== expected.byteLength) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Core bytes changed since the velocity selection.");
  }
  const [first, ...remaining] = edits;
  const owners = new Set(edits.map(edit => JSON.stringify([edit.trackId, edit.clipId])));
  if (!first || owners.size !== edits.length) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected one velocity edit per distinct Clip owner.");
  }
  let result = writeDraftCoreNoteVelocities(original.copyBytes(), maxByteLength,
    { trackId: first.trackId, clipId: first.clipId }, first.selectedNoteIds, first.changes);
  for (const { trackId, clipId, selectedNoteIds, changes } of remaining) {
    result = writeDraftCoreNoteVelocities(result.output.copyBytes(), maxByteLength, { trackId, clipId }, selectedNoteIds, changes);
  }
  return Object.freeze({ ...result, original });
}

export interface DraftVelocityScopeNote {
  readonly id: string;
  readonly startTick: number;
  readonly velocity?: number | null;
}

export interface DraftVelocityOwnerSpan {
  readonly startTick: number;
  readonly endTick: number;
  readonly trackId: string;
  readonly clipId: string;
  readonly takeId: string;
}

export type DraftVelocityCompRegion =
  | { readonly kind: "source"; readonly startTick: number; readonly durationTicks: number;
      readonly takeId: string; readonly clipId: string }
  | { readonly kind: "silence"; readonly startTick: number; readonly durationTicks: number };

/** Validate Core Take Groups before looking up a host-selected Comp. */
export function resolveDraftCoreVelocityCompSpans(
  source: Uint8Array, maxBytes: number, maxChecks: number, groupId: string, compId: string,
  startTick: number, endTick: number,
) {
  const { trackId, comp } = readDraftCoreComp(source, maxBytes, maxChecks, groupId, compId);
  return resolveDraftVelocityCompSpans(trackId, comp.compRegions, startTick, endTick);
}

/** Read the selected Comp's declared source-to-output Note links in order. */
export function inspectDraftCoreCompNoteLinks(
  source: Uint8Array, maxBytes: number, maxChecks: number, groupId: string, compId: string,
) {
  const { trackId, comp } = readDraftCoreComp(source, maxBytes, maxChecks, groupId, compId);
  const noteLinks = (comp.noteLinks ?? []).map(({ sourceNoteId, outputNoteId }) => Object.freeze({ sourceNoteId, outputNoteId }));
  return Object.freeze({ trackId, groupId, compId, noteLinks: Object.freeze(noteLinks) });
}

/** Locate explicitly selected Notes in the chosen Comp's authored output Clips. */
export function resolveDraftCoreCompOutputNotes(
  source: Uint8Array, maxBytes: number, maxChecks: number, groupId: string, compId: string, noteIds: readonly string[],
) {
  if (!noteIds.length || new Set(noteIds).size !== noteIds.length) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected unique Comp output Note IDs.");
  }
  const { root, trackId, comp } = readDraftCoreComp(source, maxBytes, maxChecks, groupId, compId);
  const tracks = root.tracks.filter(candidate => candidate?.id === trackId);
  if (tracks.length !== 1) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Missing or ambiguous Comp Track.");
  const output = new Set(comp.outputClipIds);
  const byId = new Map((tracks[0]!.clips ?? []).filter(clip => output.has(clip.id)).flatMap(clip =>
    (clip.notes ?? []).map(note => [note.id, { trackId, clipId: clip.id, noteId: note.id, velocity: note.velocity }] as const)));
  return Object.freeze(noteIds.map(id => {
    const note = byId.get(id);
    if (!note) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Note is outside the selected Comp output.");
    const { velocity, ...owner } = note;
    if (velocity !== undefined && !validVelocity(velocity)) throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid authored velocity.");
    return Object.freeze({ ...owner, before: velocity ?? null });
  }));
}

/** Prepare a velocity-only edit to the explicitly selected Comp's authored outputs. */
export async function writeDraftCoreCompOutputVelocities(
  source: Uint8Array, expected: ArtifactIdentity, maxBytes: number, maxChecks: number, groupId: string, compId: string,
  selectedNoteIds: readonly string[], changes: readonly DraftVelocityChange[],
) {
  const original = ByteSequence.capture(source, maxBytes);
  const bytes = original.copyBytes();
  const outputs = resolveDraftCoreCompOutputNotes(bytes, maxBytes, maxChecks, groupId, compId, selectedNoteIds);
  const byId = new Map(outputs.map(note => [note.noteId, note]));
  const edits = new Map<string, { trackId: string; clipId: string; selectedNoteIds: string[]; changes: DraftVelocityChange[] }>();
  for (const change of changes) {
    const owner = byId.get(change.noteId);
    if (!owner) throw new SdkError("SDK.INVALID_ARGUMENT", "Change is outside the selected Comp output Notes.");
    const { trackId, clipId } = owner;
    const edit = edits.get(clipId) ?? { trackId, clipId, selectedNoteIds: [], changes: [] };
    edit.selectedNoteIds.push(change.noteId);
    edit.changes.push(change);
    edits.set(clipId, edit);
  }
  return writeDraftCoreVelocityBatch(bytes, expected, maxBytes, [...edits.values()]);
}

function readDraftCoreComp(source: Uint8Array, maxBytes: number, maxChecks: number, groupId: string, compId: string) {
  if (!groupId || !compId) throw new SdkError("SDK.INVALID_ARGUMENT", "Expected Take Group and Comp IDs.");
  const original = ByteSequence.capture(source, maxBytes);
  const root = parseJson(original.copyBytes()) as (Record<string, unknown> & {
    tracks: { id: string; clips: { id: string; notes: { id: string; velocity?: number }[] }[] }[];
    takeGroups?: { id: string; trackId: string; comps: {
      id: string; compRegions: DraftVelocityCompRegion[]; outputClipIds: string[];
      noteLinks?: { sourceNoteId: string; outputNoteId: string }[];
    }[] }[];
  }) | null;
  if (!root || root.format !== "OSTF" || (root.version !== "5.2.0" && root.version !== "5.4.0")) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected OSTF Core 5.2.0 or 5.4.0 for Comp inspection.");
  }
  if (root.version === "5.4.0") inspectCoreVersion(original, root, "5.4.0");
  const issue = auditCoreTakeGroups(root, maxChecks)[0];
  if (issue) throw new SdkError("SDK.INVALID_STRUCTURE", `Core Take Group ${issue.code} at ${issue.pointer}.`);
  const group = root.takeGroups?.find(row => row.id === groupId);
  const comp = group?.comps.find(row => row.id === compId);
  if (!group || !comp) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Missing Core Take Group or Comp.");
  return { root, trackId: group.trackId, comp };
}

/** Project the host-selected Core Comp region list to editable ownership spans. */
export function resolveDraftVelocityCompSpans(
  trackId: string, regions: readonly DraftVelocityCompRegion[], startTick: number, endTick: number,
) {
  if (typeof trackId !== "string" || !trackId) throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a Comp Track ID.");
  const owners: DraftVelocityOwnerSpan[] = [];
  let previousEnd = 0;
  for (const region of regions) {
    const { startTick: start, durationTicks: duration } = region;
    if (!Number.isSafeInteger(start) || start < previousEnd || !Number.isSafeInteger(duration) ||
        duration < 1 || duration > Number.MAX_SAFE_INTEGER - start) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid or unordered Comp region.");
    }
    const end = start + duration;
    previousEnd = end;
    if (region.kind === "source") {
      owners.push({ trackId, clipId: region.clipId, takeId: region.takeId, startTick: start, endTick: end });
    } else if (region.kind !== "silence") {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Unknown Comp region kind.");
    }
  }
  return resolveDraftVelocityOwnerSpans(startTick, endTick, owners);
}

export interface DraftVelocityOwnerNotes extends Pick<DraftVelocityOwnerSpan, "trackId" | "clipId" | "takeId"> {
  readonly notes: readonly DraftVelocityScopeNote[];
  readonly selectedNoteIds?: readonly string[];
}

export interface DraftVelocityWriteTarget extends Pick<DraftVelocityOwnerSpan, "trackId" | "clipId" | "takeId"> {
  readonly targetTrackId: string;
  readonly targetClipId: string;
}

export interface DraftOwnedVelocityChange extends Pick<DraftVelocityOwnerSpan, "trackId" | "clipId" | "takeId"> {
  readonly change: DraftVelocityChange;
}

/** Bind validated host-owned candidates to explicit direct Score destinations. */
export function planDraftVelocityClipEdits(
  candidates: ReturnType<typeof resolveDraftVelocityOwnerNotes>, targets: readonly DraftVelocityWriteTarget[],
  proposals: readonly DraftOwnedVelocityChange[],
): readonly DraftClipVelocityEdit[] {
  const writable = new Map(targets.map(target => [velocityOwnerKey(target), target]));
  if (writable.size !== targets.length) throw new SdkError("SDK.INVALID_ARGUMENT", "Duplicate velocity write target.");
  const entries = candidates.flatMap(span => span.notes.map(note =>
    [JSON.stringify([velocityOwnerKey(span), note.noteId]), note] as const));
  const notes = new Map(entries);
  if (notes.size !== entries.length) throw new SdkError("SDK.INVALID_STRUCTURE", "Duplicate scoped Note.");
  const edits = new Map<string, { trackId: string; clipId: string; changes: DraftVelocityChange[]; ids: Set<string> }>();
  for (const proposal of proposals) {
    const owner = velocityOwnerKey(proposal);
    const target = writable.get(owner);
    const change = proposal.change;
    const note = notes.get(JSON.stringify([owner, change.noteId]));
    if (!target?.targetTrackId || !target.targetClipId || !note) {
      throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Missing writable Clip or scoped Note.");
    }
    if (note.before !== change.before) throw new SdkError("SDK.STALE_ARTIFACT", "Original velocity has changed.");
    if (!validVelocity(change.after)) throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid proposed velocity.");
    const trackId = target.targetTrackId;
    const clipId = target.targetClipId;
    const key = JSON.stringify([trackId, clipId]);
    const edit = edits.get(key) ?? { trackId, clipId, changes: [], ids: new Set<string>() };
    if (edit.ids.has(change.noteId)) throw new SdkError("SDK.INVALID_ARGUMENT", "Repeated destination Note.");
    edit.ids.add(change.noteId);
    edit.changes.push(Object.freeze({ ...change }));
    edits.set(key, edit);
  }
  return Object.freeze([...edits.values()].map(({ trackId, clipId, changes, ids }) =>
    Object.freeze({ trackId, clipId, changes: Object.freeze(changes), selectedNoteIds: Object.freeze([...ids]) })));
}

function velocityOwnerKey({ trackId, clipId, takeId }: Pick<DraftVelocityOwnerSpan, "trackId" | "clipId" | "takeId">) {
  return JSON.stringify([trackId, clipId, takeId]);
}

/** Resolve Note candidates for each adopted ownership interval. */
export function resolveDraftVelocityOwnerNotes(
  startTick: number, endTick: number, spans: readonly DraftVelocityOwnerSpan[],
  owners: readonly DraftVelocityOwnerNotes[], defaultVelocity: number,
) {
  const byOwner = new Map(owners.map(owner => [velocityOwnerKey(owner), owner]));
  if (byOwner.size !== owners.length) throw new SdkError("SDK.INVALID_STRUCTURE", "Duplicate Take note source.");
  return Object.freeze(resolveDraftVelocityOwnerSpans(startTick, endTick, spans).map(span => {
    const owner = byOwner.get(velocityOwnerKey(span));
    if (!owner) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Missing notes for adopted Take owner.");
    const notes = resolveDraftVelocityScope(owner.notes, span.startTick, span.endTick, defaultVelocity, owner.selectedNoteIds);
    return Object.freeze({ ...span, notes });
  }));
}

/** Partition an edit range using the host's adopted Take/Clip ownership. */
export function resolveDraftVelocityOwnerSpans(
  startTick: number, endTick: number, spans: readonly DraftVelocityOwnerSpan[],
): readonly DraftVelocityOwnerSpan[] {
  if (!Number.isSafeInteger(startTick) || startTick < 0 || !Number.isSafeInteger(endTick) || endTick <= startTick) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a nonempty velocity edit range.");
  }
  const clipped: DraftVelocityOwnerSpan[] = [];
  for (const span of spans) {
    if (!Number.isSafeInteger(span.startTick) || span.startTick < 0 || !Number.isSafeInteger(span.endTick) ||
        span.endTick <= span.startTick || ![span.trackId, span.clipId, span.takeId].every(id => typeof id === "string" && id.length > 0)) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid adopted Take ownership span.");
    }
    const start = Math.max(startTick, span.startTick);
    const end = Math.min(endTick, span.endTick);
    if (start < end) clipped.push({ trackId: span.trackId, clipId: span.clipId, takeId: span.takeId, startTick: start, endTick: end });
  }
  clipped.sort((a, b) => a.startTick - b.startTick);
  let cursor = startTick;
  for (const span of clipped) {
    if (span.startTick < cursor) throw new SdkError("SDK.INVALID_STRUCTURE", "Overlapping adopted Take ownership.");
    if (span.startTick > cursor) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Gap in adopted Take ownership.");
    cursor = span.endTick;
  }
  if (cursor !== endTick) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Gap in adopted Take ownership.");
  return Object.freeze(clipped.map(span => Object.freeze(span)));
}

/** Resolve a Core Chord or Section by ID in Score ticks. */
export function resolveDraftVelocityTargetRange(
  source: Uint8Array, maxByteLength: number, kind: "chord" | "section", id: string,
  bounds?: { readonly startTick: number; readonly endTick: number },
) {
  if ((kind !== "chord" && kind !== "section") || typeof id !== "string" || !id ||
      (bounds && (!Number.isSafeInteger(bounds.startTick) || !Number.isSafeInteger(bounds.endTick) ||
        bounds.startTick < 0 || bounds.endTick <= bounds.startTick))) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Invalid velocity target or bounds.");
  }
  const original = ByteSequence.capture(source, maxByteLength);
  const value = parseJson(original.copyBytes()) as {
    version?: unknown; harmony?: { chords?: unknown }; timeline?: { sections?: unknown };
  } | null;
  const version = value?.version;
  if (version !== "5.4.0" && version !== "6.0.0-draft.1") {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected OSTF Core 5.4.0 or 6.0.0-draft.1.");
  }
  inspectCoreVersion(original, value, version);
  const rows = kind === "chord" ? value?.harmony?.chords : value?.timeline?.sections;
  if (!Array.isArray(rows)) throw new SdkError("SDK.INVALID_STRUCTURE", "Missing velocity target collection.");
  const matches = rows.filter(row => row && typeof row === "object" && row.id === id);
  if (matches.length !== 1) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Missing or ambiguous velocity target.");
  const { start, duration } = matches[0];
  if (!Number.isSafeInteger(start) || start < 0 || !Number.isSafeInteger(duration) ||
      duration <= 0 || duration > Number.MAX_SAFE_INTEGER - start) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid velocity target tick range.");
  }
  const startTick = Math.max(start, bounds?.startTick ?? start);
  const endTick = Math.min(start + duration, bounds?.endTick ?? start + duration);
  return endTick > startTick ? Object.freeze({ startTick, endTick }) : null;
}

/** Resolve a host-supplied range in the active Take without materializing missing velocities. */
export function resolveDraftVelocityScope(
  notes: readonly DraftVelocityScopeNote[], startTick: number, endTick: number, defaultVelocity: number,
  selectedNoteIds?: readonly string[],
) {
  if (!Number.isSafeInteger(startTick) || startTick < 0 || !Number.isSafeInteger(endTick) ||
      endTick <= startTick || !validVelocity(defaultVelocity)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Invalid velocity scope range or default.");
  }
  const ids = new Set<string>();
  for (const note of notes) {
    if (typeof note.id !== "string" || !note.id || ids.has(note.id) ||
        !Number.isSafeInteger(note.startTick) || note.startTick < 0 ||
        (note.velocity != null && !validVelocity(note.velocity))) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid or duplicate Take note.");
    }
    ids.add(note.id);
  }
  const selected = selectedNoteIds && new Set(selectedNoteIds);
  if (selectedNoteIds && (selected?.size !== selectedNoteIds.length || selectedNoteIds.some(id => !ids.has(id)))) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Invalid or duplicate selected Note ID.");
  }
  return Object.freeze(notes.filter(note =>
    note.startTick >= startTick && note.startTick < endTick && (!selected || selected.has(note.id)))
    .map(note => Object.freeze({ noteId: note.id, startTick: note.startTick, before: note.velocity ?? null,
      effectiveVelocity: note.velocity ?? defaultVelocity })));
}

interface Selection {
  readonly revision: number;
  readonly noteIds: readonly string[];
}

function validVelocity(value: unknown): value is number {
  return typeof value === "number" && Number.isInteger(value) && value >= 1 && value <= 127;
}

/** Decode only the proposed changes. Selection and project identity belong to the host. */
export function parseDraftVelocityChanges(source: Uint8Array): readonly DraftVelocityChange[] {
  if (source.byteLength > 65536) throw new SdkError("SDK.RESOURCE_LIMIT", "Velocity proposal exceeds 65536 bytes.");
  const rows = parseJson(source, "round-trip");
  if (!Array.isArray(rows)) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a velocity change array.");
  }
  const ids = new Set<string>();
  return Object.freeze(rows.map(row => {
    if (!row || typeof row !== "object" || Array.isArray(row) || Object.keys(row).length !== 3 ||
        typeof row.noteId !== "string" || !row.noteId || ids.has(row.noteId) ||
        !(row.before === null || validVelocity(row.before)) || !validVelocity(row.after)) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid velocity change or duplicate Note ID.");
    }
    ids.add(row.noteId);
    return Object.freeze({ noteId: row.noteId, before: row.before, after: row.after });
  }));
}

/** In-memory host reference for one project instance and one editable Take. */
export class DraftVelocityHost {
  #revision = 0;
  #take: DraftToolTake;
  #undo: DraftToolTake[] = [];
  #selections = new WeakSet<Selection>();
  #staged = new WeakMap<object, { revision: number; result: DraftToolTake }>();

  constructor(take: DraftToolTake) {
    if (new Set(take.notes.map(note => note.id)).size !== take.notes.length) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Note IDs must be unique within the Take.");
    }
    this.#take = structuredClone(take);
  }

  snapshot() {
    return { revision: this.#revision, take: structuredClone(this.#take) };
  }

  select(noteIds: readonly string[]): Selection {
    const available = new Set(this.#take.notes.map(note => note.id));
    if (!noteIds.length || new Set(noteIds).size !== noteIds.length || noteIds.some(id => !available.has(id))) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected unique selected Note IDs in the Take.");
    }
    const selection = Object.freeze({ revision: this.#revision, noteIds: Object.freeze([...noteIds]) });
    this.#selections.add(selection);
    return selection;
  }

  stage(selection: Selection, changes: readonly DraftVelocityChange[]): object {
    if (!this.#selections.has(selection)) throw new SdkError("SDK.INVALID_ARGUMENT", "Selection belongs to another host.");
    if (selection.revision !== this.#revision) throw new SdkError("SDK.STALE_ARTIFACT", "Selection revision has changed.");
    const selected = new Set(selection.noteIds);
    const current = new Map(this.#take.notes.map(note => [note.id, note]));
    const updates = new Map<string, number>();
    if (!changes.length) throw new SdkError("SDK.INVALID_ARGUMENT", "Expected at least one velocity change.");
    for (const { noteId, before, after } of changes) {
      if (!selected.has(noteId) || updates.has(noteId)) {
        throw new SdkError("SDK.INVALID_ARGUMENT", "Change is outside selection or repeats a Note.");
      }
      const note = current.get(noteId)!;
      if ((note.velocity ?? null) !== before) throw new SdkError("SDK.STALE_ARTIFACT", "Original velocity has changed.");
      if (!validVelocity(after) || !validVelocity(after + (note.velocityDeviation ?? 0))) {
        throw new SdkError("SDK.INVALID_STRUCTURE", "Velocity or retained deviation endpoint is out of range.");
      }
      updates.set(noteId, after);
    }
    const result = { ...this.#take, notes: this.#take.notes.map(note =>
      updates.has(note.id) ? { ...note, velocity: updates.get(note.id)! } : note) };
    const transaction = Object.freeze({});
    this.#staged.set(transaction, { revision: this.#revision, result });
    return transaction;
  }

  commit(transaction: object) {
    const staged = this.#staged.get(transaction);
    if (!staged) throw new SdkError("SDK.INVALID_ARGUMENT", "Unknown or already consumed transaction.");
    this.#staged.delete(transaction);
    if (staged.revision !== this.#revision) throw new SdkError("SDK.STALE_ARTIFACT", "Transaction base revision has changed.");
    this.#undo.push(this.#take);
    this.#take = staged.result;
    this.#revision++;
    return this.snapshot();
  }

  discard(transaction: object): boolean {
    return this.#staged.delete(transaction);
  }

  undo() {
    const take = this.#undo.pop();
    if (!take) throw new SdkError("SDK.INVALID_ARGUMENT", "No committed edit to undo.");
    this.#take = take;
    this.#revision++;
    return this.snapshot();
  }
}

/** Prepare a standalone Core edit for explicitly selected direct Clip notes. */
export function writeDraftCoreNoteVelocities(
  source: Uint8Array, maxByteLength: number, target: Pick<DraftToolTake, "trackId" | "clipId">,
  selectedNoteIds: readonly string[], changes: readonly DraftVelocityChange[],
) {
  const original = ByteSequence.capture(source, maxByteLength);
  const bytes = original.copyBytes();
  const value = parseJson(bytes) as {
    version?: unknown;
    tracks: unknown[];
    extensions?: Record<string, { status?: unknown; dependencies?: { scope?: unknown; refs?: unknown } } | null>;
  } | null;
  const version = value?.version;
  if (version !== "5.4.0" && version !== "6.0.0-draft.1") {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected OSTF Core 5.4.0 or 6.0.0-draft.1.");
  }
  inspectCoreVersion(original, value, version);
  const uniqueIndex = (rows: unknown[], id: string) => {
    const indices = rows.flatMap((row, index) => row && typeof row === "object" && "id" in row && row.id === id ? [index] : []);
    if (indices.length !== 1) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Missing or ambiguous Clip owner.");
    return indices[0]!;
  };
  const trackIndex = uniqueIndex(value!.tracks, target.trackId);
  const track = value!.tracks[trackIndex] as { clips?: unknown };
  if (!Array.isArray(track.clips)) throw new SdkError("SDK.INVALID_STRUCTURE", "Expected Track clips.");
  const clipIndex = uniqueIndex(track.clips, target.clipId);
  const clip = track.clips[clipIndex] as { notes?: unknown };
  if (!Array.isArray(clip.notes) || clip.notes.some(note => !note || typeof note.id !== "string" || !note.id ||
      (note.velocity !== undefined && !validVelocity(note.velocity)) ||
      (note.velocityDeviation !== undefined && (!Number.isInteger(note.velocityDeviation) || note.velocity === undefined ||
        !validVelocity(note.velocity + note.velocityDeviation))))) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected valid direct Clip Note IDs and velocity fields.");
  }
  const notes = clip.notes as DraftToolTake["notes"];
  const host = new DraftVelocityHost({ ...target, takeId: target.clipId, notes });
  host.commit(host.stage(host.select(selectedNoteIds), changes));
  const byId = new Map(changes.map(change => [change.noteId, change]));
  const updates = new Map(notes.flatMap((note, index) => {
    const change = byId.get(note.id);
    return change ? [[index, change] as const] : [];
  }));
  const changedNotes = new Set(changes.filter(change => change.before !== change.after).map(change => change.noteId));
  if (changedNotes.size) {
    const changed = new Map([["note", changedNotes], ["clip", new Set([target.clipId])], ["track", new Set([target.trackId])]]);
    let checks = bytes.byteLength;
    const spend = () => {
      if (--checks < 0) throw new SdkError("SDK.RESOURCE_LIMIT", "Core extension dependency check limit exceeded.");
    };
    for (const [namespace, extension] of Object.entries(value?.extensions ?? {})) {
      if (extension?.status !== "current" || extension.dependencies?.scope === "none") continue;
      const pointer = `/extensions/${namespace.replaceAll("~", "~0").replaceAll("/", "~1")}`;
      const review = () => {
        throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Velocity edit requires review of a current Core extension dependency.", pointer);
      };
      if (extension.dependencies?.scope !== "objects") review();
      auditClipChoiceDependencies(value as Record<string, unknown>, extension, spend, review);
      const refs = extension.dependencies!.refs as { type: string; id: string }[];
      for (const { type, id } of refs) {
        if (changed.get(type)?.has(id) !== false) review();
      }
    }
  }
  const output = rewriteValidatedNoteVelocities(bytes, trackIndex, clipIndex, updates, maxByteLength);
  const inspection = inspectCoreVersion(output, parseJson(output.copyBytes()), version);
  return Object.freeze({ original, output, inspection });
}
