import assert from "node:assert/strict";
import { test } from "node:test";
import { encodeDraftToolProposalRequest } from "../../../sdk/typescript/dist/index.js";
import { ReferenceParameterHost, operation, target } from "./plugin-parameter-host.mjs";

function setup() {
  const parameter = { id: "wet", name: "Wet mix", semanticId: "reverb.wetMix",
    type: "number", unit: "percent", minimum: 0, maximum: 100, writable: true, value: 35 };
  const controls = { catalogRevision: 1, allowed: true, writable: true };
  const backend = {
    snapshot: () => ({
      catalogRevision: controls.catalogRevision,
      parameters: [{ ...parameter, writable: controls.writable }, { ...parameter, id: "private" }],
    }),
    compareAndSet(revision, id, before, after) {
      if (revision !== controls.catalogRevision) return { status: "catalog-changed" };
      if (id !== parameter.id || parameter.value !== before) return { status: "stale" };
      parameter.value = after;
      return { status: "applied", value: parameter.value };
    },
  };
  const host = new ReferenceParameterHost("song-session", "vocal-reverb", backend,
    (access, id) => id === "wet" && (access === "read" || controls.allowed));
  const capability = { revisions: [1], operations: [{ operation, target, requiredHostFeatures: ["parameter-edit"] }] };
  const proposal = (changes = {}) => encodeDraftToolProposalRequest(capability, capability, target,
    new Set(["parameter-edit"]), operation, new TextEncoder().encode(JSON.stringify({
      projectId: "song-session", instanceId: "vocal-reverb", parameterId: "wet",
      baseRevision: 1, catalogRevision: 1, before: 35, after: 25, unit: "percent", ...changes,
    })));
  return { host, proposal, parameter, controls };
}

test("lists the granted catalog and applies once with readback and Undo", () => {
  const { host, proposal } = setup();
  assert.deepEqual(host.catalog().parameters.map(({ id }) => id), ["wet"]);
  assert.deepEqual(host.proposal(proposal()), { status: "checked", before: 35, after: 25, unit: "percent" });
  assert.equal(host.catalog().parameters[0].value, 35);
  assert.deepEqual(host.proposal(proposal(), true), { status: "applied", revision: 2, value: 25 });
  assert.equal(host.catalog().parameters[0].value, 25);
  assert.equal(host.proposal(proposal(), true).status, "stale");
  assert.deepEqual(host.undo(true), { status: "applied", revision: 3, value: 35 });
  assert.equal(host.undo(true).status, "no-undo");
});

test("rejects other plug-in instances, inaccessible parameters, units and out-of-range values", () => {
  const { host, proposal, controls } = setup();
  for (const [changes, status] of [
    [{ instanceId: "guitar-reverb" }, "wrong-target"],
    [{ parameterId: "private" }, "denied"],
    [{ unit: "dB" }, "invalid-value"],
    [{ after: "25" }, "invalid-proposal"],
    [{ after: 101 }, "invalid-value"],
    [{ after: 35 }, "unchanged"],
  ]) assert.equal(host.proposal(proposal(changes), true).status, status);
  controls.writable = false;
  assert.equal(host.proposal(proposal(), true).status, "unsupported");
  assert.equal(host.catalog().revision, 1);
  assert.equal(host.catalog().parameters[0].value, 35);
});

test("rechecks grant, catalog and value after validation, and protects later edits from Undo", () => {
  const { host, proposal, parameter, controls } = setup();
  const bytes = proposal();
  assert.equal(host.proposal(bytes).status, "checked");
  controls.allowed = false;
  assert.equal(host.proposal(bytes, true).status, "denied");
  controls.allowed = true;
  controls.catalogRevision = 2;
  assert.equal(host.proposal(bytes, true).status, "catalog-changed");
  parameter.value = 40;
  assert.equal(host.proposal(proposal({ catalogRevision: 2 }), true).status, "stale");
  assert.equal(host.proposal(proposal({ catalogRevision: 2, before: 40 }), true).status, "applied");
  parameter.value = 33;
  assert.equal(host.undo(true).status, "stale");
  assert.equal(parameter.value, 33);
});
