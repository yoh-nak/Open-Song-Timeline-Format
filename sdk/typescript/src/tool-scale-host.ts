import { SdkError } from "./errors.js";
import { ByteSequence } from "./index.js";
import { inspectNativeOstfpCandidate, inspectOstfp, writeOstfpScaleAdditions } from "./package.js";
import { readDraftScaleContext } from "./tool-scale.js";
import type { OstfpLimits } from "./zip.js";

type ScaleSelection = Readonly<ReturnType<typeof readDraftScaleContext> & { revision: number }>;

/** In-memory host for one OSTFP document. The caller owns durable storage. */
export class DraftOstfpScaleHost {
  #archive: ByteSequence;
  #limits: Readonly<OstfpLimits>;
  #candidate: boolean;
  #revision = 0;
  #selections = new WeakSet<ScaleSelection>();
  #staged = new WeakMap<object, { revision: number; archive: ByteSequence }>();
  #undo: ByteSequence[] = [];

  constructor(source: Uint8Array, limits: OstfpLimits, options: { readonly candidate?: boolean } = {}) {
    this.#candidate = options.candidate === true;
    this.#limits = Object.freeze({ ...limits });
    this.#archive = ByteSequence.capture(source, limits.maxArchiveBytes);
  }

  snapshot() {
    return { revision: this.#revision, archive: this.#archive };
  }

  async select(startTick: number, endTick: number): Promise<ScaleSelection> {
    const { revision, archive } = this.snapshot();
    const inspect = this.#candidate ? inspectNativeOstfpCandidate : inspectOstfp;
    const project = await inspect(archive.copyBytes(), this.#limits);
    const selection = Object.freeze({
      ...readDraftScaleContext(project.score.original.copyBytes(), this.#limits.maxExpandedBytes, startTick, endTick),
      revision,
    });
    this.#requireRevision(revision);
    this.#selections.add(selection);
    return selection;
  }

  async stage(selection: ScaleSelection, proposal: Uint8Array): Promise<object> {
    if (!this.#selections.has(selection)) throw new SdkError("SDK.INVALID_ARGUMENT", "Selection belongs to another host.");
    this.#requireRevision(selection.revision);
    const source = this.#archive;
    const payload = ByteSequence.capture(proposal, 65536);
    const archive = await writeOstfpScaleAdditions(source.copyBytes(), await source.identify(), this.#limits,
      selection.startTick, selection.endTick, payload.copyBytes(), { candidate: this.#candidate });
    this.#requireRevision(selection.revision);
    const transaction = Object.freeze({});
    this.#staged.set(transaction, { revision: selection.revision, archive });
    return transaction;
  }

  commit(transaction: object) {
    const staged = this.#staged.get(transaction);
    if (!staged) throw new SdkError("SDK.INVALID_ARGUMENT", "Unknown or already consumed transaction.");
    this.#staged.delete(transaction);
    this.#requireRevision(staged.revision);
    this.#undo.push(this.#archive);
    this.#archive = staged.archive;
    this.#revision++;
    return this.snapshot();
  }

  discard(transaction: object): boolean {
    return this.#staged.delete(transaction);
  }

  undo() {
    const archive = this.#undo.pop();
    if (!archive) throw new SdkError("SDK.INVALID_ARGUMENT", "No committed edit to undo.");
    this.#archive = archive;
    this.#revision++;
    return this.snapshot();
  }

  #requireRevision(revision: number) {
    if (revision !== this.#revision) throw new SdkError("SDK.STALE_ARTIFACT", "Scale edit base revision has changed.");
  }
}
