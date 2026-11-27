import { SdkError } from "./errors.js";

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

interface Selection {
  readonly revision: number;
  readonly noteIds: readonly string[];
}

function validVelocity(value: number): boolean {
  return Number.isInteger(value) && value >= 1 && value <= 127;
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
