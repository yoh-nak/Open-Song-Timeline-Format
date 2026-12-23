import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";
import { test } from "node:test";
import { sdkModule } from "./reference-sdk.mjs";
const { encodeDraftToolProposalRequest } = await import(sdkModule("index.js"));
import { ReferenceParameterHost, operation, target } from "./plugin-parameter-host.mjs";

function setup(baseInput = {}) {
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
      baseRevision: 1, catalogRevision: 1, before: 35, after: 25, unit: "percent", ...baseInput, ...changes,
    })));
  return { host, proposal, parameter, controls, backend };
}

test("plays the shared request and receipt vectors", () => {
  const fixture = JSON.parse(readFileSync(new URL("plugin-parameter-vectors.json", import.meta.url), "utf8"));
  const { host, proposal, controls } = setup(fixture.input);
  const requests = createHash("sha256");
  for (const [index, step] of fixture.steps.entries()) {
    Object.assign(controls, step.controls);
    let observed;
    if (step.action === "catalog") {
      const { revision, catalogRevision, parameters } = host.catalog();
      observed = { ids: parameters.map(({ id }) => id), revision, catalogRevision, value: parameters[0].value };
    } else if (step.action === "proposal") {
      const request = proposal(step.change);
      requests.update(request).update("\n");
      observed = host.proposal(request, step.confirm);
    } else {
      assert.equal(step.action, "undo");
      observed = host.undo(step.confirm);
    }
    assert.deepEqual(observed, step.expected, `step ${index + 1}`);
  }
  assert.equal(requests.digest("hex"), fixture.requestStreamSha256);
});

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

test("uncertain Apply and Undo never produce a successful receipt or a retry", () => {
  for (const undo of [false, true]) {
    for (const response of [null, {}, { status: "applied" }, { status: "applied", value: 24 }]) {
      const { host, proposal, backend } = setup();
      if (undo) assert.equal(host.proposal(proposal(), true).status, "applied");
      let writes = 0;
      backend.compareAndSet = () => { writes++; return response; };
      const result = undo ? host.undo(true) : host.proposal(proposal(), true);
      assert.equal(result.status, "reopen-required");
      assert.equal(host.catalog(), null);
      assert.equal(host.proposal(proposal(), true).status, "reopen-required");
      assert.equal(host.undo(true).status, "no-undo");
      assert.equal(writes, 1);
    }
  }
});
