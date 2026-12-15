// SPDX-License-Identifier: MIT
import { createInterface } from "node:readline";

let subscription;
let minimum;
let note;

function exchange({ type, message }) {
  const { subscriptionId, projectRevision, view } = message ?? {};
  if (type === "disconnect") {
    subscription = minimum = note = undefined;
    return { accepted: true };
  }
  if (type === "describe") {
    return { revisions: [1], operations: [
      { operation: "edit-note-velocity", target: "note-selection", requiredHostFeatures: ["edit-transaction"] },
    ] };
  }
  if (type === "propose") {
    if (!note || message.subscriptionId !== subscription || message.baseRevision !== minimum
        || message.operation !== "edit-note-velocity" || message.noteId !== note.id) {
      return { accepted: false };
    }
    return {
      subscriptionId: subscription, baseRevision: minimum, operation: message.operation,
      proposalId: message.proposalId, changes: [{ noteId: note.id, before: note.velocity, after: 75 }],
    };
  }
  if (typeof subscriptionId !== "string" || !subscriptionId || !Number.isSafeInteger(projectRevision)
      || projectRevision < 1) return { accepted: false };
  if (type === "notice" && subscriptionId === subscription && projectRevision > minimum) {
    minimum = projectRevision;
    note = undefined;
    return { accepted: true, request: { subscriptionId, projectRevision } };
  }
  const opening = type === "attach" && subscription === undefined;
  const refreshing = type === "reply" && subscriptionId === subscription && note === undefined
    && projectRevision >= minimum;
  const selected = view?.notes?.[0];
  if ((opening || refreshing) && Array.isArray(view?.notes) && view.notes.length === 1
      && selected && typeof selected.id === "string" && Number.isInteger(selected.velocity)
      && selected.velocity >= 1 && selected.velocity <= 127) {
    subscription = subscriptionId;
    minimum = projectRevision;
    note = selected;
    return { accepted: true, revision: minimum, velocity: note.velocity };
  }
  return { accepted: false };
}

for await (const line of createInterface({ input: process.stdin, crlfDelay: Infinity })) {
  process.stdout.write(JSON.stringify(exchange(JSON.parse(line))) + "\n");
}
