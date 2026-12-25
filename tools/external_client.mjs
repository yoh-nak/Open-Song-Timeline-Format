// Run from the checkout root. Supply the Python executable as the first argument.
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { readFileSync } from "node:fs";

function call(op, args = {}) {
  const child = spawnSync(process.argv[2] ?? "python", ["tools/external_session.py"], {
    input: JSON.stringify({ protocol: "ostf-local/1", op, args }),
    encoding: "utf8", timeout: 15000, maxBuffer: 4 << 20,
  });
  if (child.error) throw child.error;
  assert.equal(child.status, 0, child.stderr || child.stdout);
  const response = JSON.parse(child.stdout);
  assert.equal(response.protocol, "ostf-local/1");
  return response;
}

const info = call("describe");
assert.equal(info.operations["device.receive"].api, "osc-receiver/1");
// Construct the OSC note independently. Drop sequence 2 and send heartbeat 3.
const note = Buffer.from("/ostf/1/note\0\0\0\0,iiii\0\0\0", "ascii");
const beat = Buffer.from("/ostf/1/beat\0\0\0\0,ii\0", "ascii");
function message(header, ...values) {
  const args = Buffer.alloc(4 * values.length);
  values.forEach((value, i) => args.writeInt32BE(value, 4 * i));
  return Buffer.concat([header, args]).toString("hex");
}
const trace = call("device.receive", { epoch: 1, frames: [
  { atMs: 10, osc: message(note, 1, 1, 60, 90) },
  { atMs: 20, osc: message(beat, 1, 3) },
] });
assert.deepEqual(trace.journal.map(row => row.outcome), ["note", "gap"]);
assert.equal(trace.journal[1].packets[0].midi, "803c00");
assert.equal(trace.journal[1].armed, false);
assert.equal(info.operations["device.ensemble"].api, "osc-ensemble/1");
const onset = { atMs: 10, osc: message(note, 1, 1, 60, 90) };
const ensemble = call("device.ensemble", { devices: [
  { id: "left", epoch: 1, frames: [onset, { atMs: 30, osc: message(beat, 1, 3) }] },
  { id: "right", epoch: 1, frames: [onset, { atMs: 40, osc: message(beat, 1, 2) }] },
], stopAtMs: 50 });
assert.deepEqual(ensemble.journal.map(r => [r.deviceId, r.outcome, r.active]), [
  ["left", "note", [60]], ["right", "note", [60]], ["left", "gap", []],
  ["right", "heartbeat", [60]], ["right", "group-stop", []],
]);
assert.equal(info.operations["device.align"].api, "osc-clock/1");
const alignment = call("device.align", { devices: [
  { id: "left", epoch: 1, anchors: [
    { hostUs: 0, localUs: 20000 }, { hostUs: 500000, localUs: 520100 },
    { hostUs: 1000000, localUs: 1020200 },
  ], frames: [{ localUs: 120020, osc: onset.osc, cue: "attack" }] },
  { id: "right", epoch: 1, anchors: [
    { hostUs: 0, localUs: 10000 }, { hostUs: 500000, localUs: 509950 },
    { hostUs: 1000000, localUs: 1009900 },
  ], frames: [{ localUs: 109990, osc: onset.osc, cue: "attack" }] },
] });
assert.deepEqual(alignment.cues.attack,
  { matched: true, rawUs: 10030, offsetOnlyUs: 30, alignedUs: 0 });
assert.ok(info.operations["project.create"].available);
const lite = readFileSync("examples/sdk/note-window/phrase.ostfl").toString("base64");
const result = call("project.create", { lite, projectId: "example", title: "Across the bar" });
assert.equal(Buffer.from(result.candidate, "base64").subarray(0, 2).toString(), "PK");
console.log(info.sdk, result.scoreSha256);
