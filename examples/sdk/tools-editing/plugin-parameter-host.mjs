import { sdkModule } from "./reference-sdk.mjs";
const { parseDraftToolProposalRequest } = await import(sdkModule("index.js"));

export const operation = "set-plugin-parameter";
export const target = "plugin-parameter";

// One open project and one already loaded plug-in. The backend simulates a
// synchronous native compare-and-set with exact readback for one parameter.
export class ReferenceParameterHost {
  #revision = 1;
  #closed = false;
  #undo;
  #projectId;
  #instanceId;
  #backend;
  #allows;

  constructor(projectId, instanceId, backend, allows) {
    this.#projectId = projectId;
    this.#instanceId = instanceId;
    this.#backend = backend;
    this.#allows = allows;
  }

  catalog() {
    if (this.#closed) return null;
    const snapshot = this.#backend.snapshot();
    return {
      projectId: this.#projectId,
      instanceId: this.#instanceId,
      revision: this.#revision,
      catalogRevision: snapshot.catalogRevision,
      parameters: snapshot.parameters.filter(({ id }) => this.#allows("read", id)),
    };
  }

  #write(input, confirm) {
    if (this.#closed) return { status: "reopen-required" };
    if (input.projectId !== this.#projectId || input.instanceId !== this.#instanceId) return { status: "wrong-target" };
    if (!this.#allows("read", input.parameterId) || !this.#allows("write", input.parameterId)) {
      return { status: "denied" };
    }
    if (input.baseRevision !== this.#revision) return { status: "stale" };
    const { catalogRevision, parameters } = this.#backend.snapshot();
    if (input.catalogRevision !== catalogRevision) return { status: "catalog-changed" };
    const parameter = parameters.find(({ id }) => id === input.parameterId);
    if (!parameter?.writable) return { status: "unsupported" };
    if (input.unit !== parameter.unit || !Number.isFinite(input.before) || !Number.isFinite(input.after) ||
        input.after < parameter.minimum || input.after > parameter.maximum) return { status: "invalid-value" };
    if (parameter.value !== input.before) return { status: "stale" };
    if (input.before === input.after) return { status: "unchanged" };
    if (!confirm) return { status: "checked", before: input.before, after: input.after, unit: input.unit };

    // The backend compares the same catalog and native value when it writes.
    // A backend with delayed or uncertain readback requires a different contract.
    const result = this.#backend.compareAndSet(catalogRevision, input.parameterId, input.before, input.after);
    if (typeof result?.status !== "string" ||
        (result.status === "applied" && result.value !== input.after)) {
      this.#closed = true;
      this.#undo = undefined;
      return { status: "reopen-required" };
    }
    if (result.status !== "applied") return result;
    this.#revision++;
    return { status: "applied", revision: this.#revision, value: result.value };
  }

  proposal(bytes, confirmed = false) {
    const request = parseDraftToolProposalRequest(bytes);
    const { input } = request;
    if (request.revision !== 1 || request.operation !== operation || request.target !== target ||
        !input || typeof input !== "object" || Array.isArray(input) || Object.keys(input).length !== 8 ||
        ![input.projectId, input.instanceId, input.parameterId, input.unit]
          .every(value => typeof value === "string" && value.length > 0) ||
        ![input.baseRevision, input.catalogRevision].every(value => Number.isSafeInteger(value) && value > 0) ||
        !Number.isFinite(input.before) || !Number.isFinite(input.after)) {
      return { status: "invalid-proposal" };
    }
    const result = this.#write(input, confirmed === true);
    if (result.status === "applied") {
      this.#undo = { ...input, baseRevision: result.revision, before: result.value, after: input.before };
    }
    return result;
  }

  undo(confirmed = false) {
    if (!this.#undo) return { status: "no-undo" };
    const result = this.#write(this.#undo, confirmed === true);
    if (result.status === "applied") this.#undo = undefined;
    return result;
  }
}
