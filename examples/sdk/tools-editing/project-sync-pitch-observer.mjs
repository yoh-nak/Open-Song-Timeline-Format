// SPDX-License-Identifier: MIT
// A pitch-only Tool client implemented without importing the OSTF SDK.
import { createInterface } from "node:readline";

let subscriptionId;
let minimum;
let snapshot;
const revision = value => Number.isSafeInteger(value) && value > 0;
const identifier = value => typeof value === "string" && value.length > 0;
const pitchView = value => value && typeof value === "object" && Object.keys(value).length === 1
  && Number.isInteger(value.pitch) && value.pitch >= 0 && value.pitch <= 127;

function exchange({ type, message }) {
  if (type === "disconnect") {
    subscriptionId = minimum = snapshot = undefined;
    return { accepted: true, snapshot: null };
  }
  const { subscriptionId: id, projectRevision, view } = message ?? {};
  const valid = identifier(id) && revision(projectRevision);
  const value = { subscriptionId: id, projectRevision, view };
  if (type === "attach" && subscriptionId === undefined && valid && pitchView(view)) {
    subscriptionId = id;
    minimum = projectRevision;
    snapshot = value;
    return { accepted: true, snapshot };
  }
  if (type === "notice" && valid && id === subscriptionId && projectRevision > minimum) {
    minimum = projectRevision;
    snapshot = undefined;
    return { accepted: true, snapshot: null, request: { subscriptionId, projectRevision: minimum } };
  }
  if (type === "reply" && valid && id === subscriptionId && snapshot === undefined
      && projectRevision >= minimum && pitchView(view)) {
    minimum = projectRevision;
    snapshot = value;
    return { accepted: true, snapshot };
  }
  return { accepted: false, snapshot: snapshot ?? null };
}

for await (const line of createInterface({ input: process.stdin, crlfDelay: Infinity })) {
  const result = exchange(JSON.parse(line));
  process.stdout.write(JSON.stringify(result) + "\n");
}
