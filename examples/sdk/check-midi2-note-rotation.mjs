// SPDX-License-Identifier: MIT
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import { readFile } from "node:fs/promises";
import { join } from "node:path";
import { sdkModule } from "./tools-editing/reference-sdk.mjs";

const sdk = await import(sdkModule("index.js"));
const directory = process.argv[2];
const receiver = process.argv[3];
assert.ok(directory, "Pass the directory produced by check-midi2-note-rotation.py.");
const read = name => readFile(join(directory, name));
const { cases } = JSON.parse(await read("report.json"));
const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 8 };
const expected = new Map([
  ["one-index", { code: "UMP_INDEX_CAPACITY", targetId: "second-a", sourceTick: 2 }],
  ["missing-reset", { code: "UMP_ROUTE_UNCONFIRMED", targetId: "lead" }],
  ["shared-channel", { code: "UMP_ROUTE_UNCONFIRMED", targetId: "lead" }],
  ["late-pressure", { code: "UMP_PRESSURE_TARGET_INACTIVE", targetId: "first-pressure", sourceTick: 6 }],
]);

function receive(packets, gates, event) {
  const notes = new Map(gates.map(gate => [gate.note.id, gate.note]));
  const played = new Set();
  const active = new Map();
  const initialized = new Set();
  const velocities = new Map([[64, 0x8000], [96, 0xc104], [70, 0x8c30]]);
  let tick = -1;
  let pressureSeen = false;
  let reused = false;
  for (const { sourceTick, noteId, words: [header, value] } of packets) {
    assert.ok(sourceTick >= tick);
    tick = sourceTick;
    assert.equal(header >>> 24, 0x44);
    assert.equal((header >>> 16) & 15, 2);
    const index = (header >>> 8) & 255;
    const field = header & 255;
    const note = notes.get(noteId);
    assert.ok(note && index < 2);
    switch ((header >>> 20) & 15) {
      case 15:
        assert.deepEqual([field, value, tick], [3, 0, note.startTick]);
        assert.ok(!active.has(index) && !initialized.has(index));
        initialized.add(index);
        if (noteId === "third-a") {
          assert.equal(index, 1);
          assert.deepEqual(active.get(0), { noteId: "first-a", pressure: 0xc1041041 });
          reused = true;
        }
        break;
      case 9:
        assert.deepEqual([field, value >>> 16, value & 0xffff, tick],
          [3, velocities.get(note.velocity), note.pitch * 512, note.startTick]);
        assert.ok(initialized.delete(index) && !played.has(noteId) && !active.has(index));
        active.set(index, { noteId, pressure: 0 });
        played.add(noteId);
        break;
      case 10:
        assert.deepEqual([field, value, tick, noteId], [0, 0xc1041041, event.startTick, event.targetNoteId]);
        assert.equal(value >>> 25, event.value);
        assert.equal(active.get(index).noteId, noteId);
        assert.deepEqual(active.get(1), { noteId: "second-a", pressure: 0 });
        assert.ok(!pressureSeen);
        active.get(index).pressure = value;
        pressureSeen = true;
        break;
      case 8:
        assert.deepEqual([field, value, tick, active.get(index).noteId], [0, 0x80000000, note.endTick, noteId]);
        if (noteId === "third-a") assert.equal(active.get(index).pressure, 0);
        active.delete(index);
        break;
      default:
        assert.fail("Unexpected UMP opcode");
    }
  }
  assert.equal(played.size, notes.size);
  assert.ok(pressureSeen && reused && active.size === 0 && initialized.size === 0);
}

async function verifyNative(path, score, packets, gates, event) {
  const rate = 48_000;
  const stretch = 256;
  const ticks = [...new Set(packets.map(packet => packet.sourceTick))];
  const positions = sdk.readCoreSourceFramePositions(score, ticks, rate, score.length, 2000);
  const frames = new Map(positions.map(pos => [pos.sourceTick, pos.sampleFrame * stretch]));
  const input = packets.map(({ sourceTick, words }) =>
    [frames.get(sourceTick), ...words.map(word => word.toString(16))].join(" "));
  const invoke = lines => spawnSync(path, [], { input: lines.join("\n") + "\n", encoding: "utf8", timeout: 20_000 });
  const rendered = invoke(input);
  assert.equal(rendered.status, 0, rendered.error?.message ?? rendered.stderr);
  const pcm = Float32Array.from(rendered.stdout.trim().split(/\s+/), Number);
  assert.equal(pcm.length, 2112);
  const velocity = new Map([[64, 0x8000], [96, 0xc104], [70, 0x8c30]]);
  let peakError = 0;
  for (let frame = 0; frame < pcm.length; frame++) {
    let expected = 0;
    for (const { note } of gates) {
      const start = frames.get(note.startTick);
      if (frame < start || frame >= frames.get(note.endTick)) continue;
      const hz = 440 * 2 ** ((note.pitch - 69) / 12);
      const pressure = note.id === event.targetNoteId && frame >= frames.get(event.startTick) ? 0xc1041041 / 0xffffffff : 1;
      expected += Math.sin(2 * Math.PI * hz * (frame - start) / rate) * velocity.get(note.velocity) / 65535 * pressure;
    }
    assert.ok(Number.isFinite(pcm[frame]));
    peakError = Math.max(peakError, Math.abs(pcm[frame] - expected));
  }
  assert.ok(peakError <= 2e-7, `Native PCM difference ${peakError}`);
  const missingReset = invoke(input.slice(1));
  assert.equal(missingReset.status, 1);
  assert.equal(missingReset.stdout, "");
  const wrongChannel = invoke([input[0].replace("44f2", "44f3"), ...input.slice(1)]);
  assert.equal(wrongChannel.status, 1);
  assert.equal(wrongChannel.stdout, "");
  const executable = await readFile(path);
  console.log(JSON.stringify({ sdkVersion: sdk.SDK_VERSION, platform: process.platform, architecture: process.arch,
    rate, frames: pcm.length, stretch, peakError, tolerance: 2e-7,
    receiverSha256: createHash("sha256").update(executable).digest("hex"),
    resetSilent: true, partitionsEqual: true, missingResetRefused: true, wrongChannelRefused: true }));
}

assert.deepEqual(cases.map(row => row.id), ["prepared", ...expected.keys()]);
for (const row of cases) {
  const late = row.id === "late-pressure";
  assert.equal(row.score, late ? "late" : "stacked");
  const bytes = await read(`${row.score}.ostfp`);
  const project = await sdk.inspectEditionOstfp(bytes, limits);
  assert.deepEqual(Buffer.from(project.original.copyBytes()), bytes);
  const score = project.score.original.copyBytes();
  assert.equal(row.scoreSha256, createHash("sha256").update(score).digest("hex"));
  assert.deepEqual(row.host, { group: 4, channel: 3, indexCount: row.id === "one-index" ? 1 : 2,
    pitchAttribute: true, perNoteManagement: row.id !== "missing-reset",
    polyPressure: true, dedicatedChannel: row.id !== "shared-channel" });
  const gates = sdk.readCoreVisitNoteWindow(score, "stacked-plan", 0, 8, score.length, 2000);
  const [event] = sdk.readCoreMidiEventWindow(score, "lead", "stacked", 0, 8, score.length, 2000);
  assert.equal(event.startTick, late ? 6 : 3);
  if (row.id === "prepared") {
    assert.equal(row.status, "prepared");
    assert.equal(row.packets.length, 10);
    assert.deepEqual(row.losses.map(({ code, targetId }) => ({ code, targetId })),
      [{ code: "UMP_SCORE_IDS_OMITTED", targetId: "lead" }]);
    receive(row.packets, gates, event);
    if (receiver) await verifyNative(receiver, score, row.packets, gates, event);
  } else {
    assert.equal(row.status, "refused");
    assert.deepEqual(row.packets, []);
    const { cause, ...diagnostic } = row.diagnostic;
    assert.ok(cause);
    assert.deepEqual(diagnostic, expected.get(row.id));
  }
}
if (!receiver) {
  console.log("Reopened the OSTFP and verified MIDI 2.0 pitch, pressure, Note Index reuse and four atomic refusals.");
}
