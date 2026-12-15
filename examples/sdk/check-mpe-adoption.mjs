// SPDX-License-Identifier: MIT
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import { readFile } from "node:fs/promises";
import { join, resolve } from "node:path";
import { pathToFileURL } from "node:url";

const [directory, receiver] = process.argv.slice(2);
if (!directory) throw new Error("Pass the fixture directory created by check-mpe-adoption.py.");
const installed = process.env.OSTF_TEST_INSTALLED_NPM;
const sdk = await import(installed
  ? pathToFileURL(resolve(installed, "dist/index.js"))
  : new URL("../../sdk/typescript/dist/index.js", import.meta.url));
const fixture = JSON.parse(await readFile(new URL("mpe-adoption-vectors.json", import.meta.url)));
const evidence = JSON.parse(await readFile(join(directory, "report.json"), "utf8"));
const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 8 };

function replay(messages, host, gates, expression) {
  const active = new Map();
  const pressure = new Map();
  const notes = new Map(gates.map(gate => [gate.note.id, gate.note]));
  const played = new Set();
  const targeted = [];
  let previousTick = -1;
  for (const [tick, noteId, kind, bytes] of messages) {
    assert.ok(tick >= previousTick);
    previousTick = tick;
    const [status, first, second] = bytes;
    const member = (status & 15) + 1;
    assert.ok(host.members.includes(member));
    const note = notes.get(noteId);
    assert.ok(note);
    switch (status & 0xF0) {
      case 0x90:
        assert.equal(kind, "note-on");
        assert.equal(tick, note.startTick);
        assert.deepEqual([first, second], [note.pitch, note.velocity]);
        assert.equal(active.has(member), false);
        assert.equal(pressure.get(member), 0);
        assert.equal(played.has(noteId), false);
        active.set(member, noteId);
        played.add(noteId);
        break;
      case 0x80:
        assert.equal(kind, "note-off");
        assert.equal(tick, note.endTick);
        assert.deepEqual([first, second], [note.pitch, 0]);
        assert.equal(active.get(member), noteId);
        active.delete(member);
        // Inactive member controller state persists until reinitialized.
        break;
      case 0xD0:
        assert.equal(bytes.length, 2);
        if (active.has(member)) {
          assert.equal(kind, "pressure");
          assert.equal(active.get(member), noteId);
          assert.ok([...active].some(([other]) => other !== member && pressure.get(other) === 0));
          targeted.push([tick, noteId, first]);
        } else {
          assert.equal(kind, "initial-pressure");
          assert.equal(first, 0);
          assert.equal(tick, note.startTick);
        }
        pressure.set(member, first);
        break;
      default:
        throw new Error("Unexpected MIDI message in the fixture.");
    }
  }
  assert.deepEqual(targeted, expression.map(event => [event.startTick, event.targetNoteId, event.value]));
  assert.deepEqual(played, new Set(notes.keys()));
  assert.equal(active.size, 0);
}

async function verifyNative(path, score, messages, gates, expression) {
  const rate = 48_000;
  const stretch = 256;
  const ticks = [...new Set(messages.map(([tick]) => tick))];
  const positions = sdk.readCoreSourceFramePositions(score, ticks, rate, score.length, 2000);
  const frames = new Map(positions.map(pos => [pos.sourceTick, pos.sampleFrame * stretch]));
  const input = messages.map(([tick, , , bytes]) => [frames.get(tick), ...bytes]);
  const invoke = rows => spawnSync(path, [], {
    input: rows.map(row => row.join(" ")).join("\n") + "\n", encoding: "utf8", timeout: 20_000,
  });
  const rendered = invoke(input);
  assert.equal(rendered.status, 0, rendered.error?.message ?? rendered.stderr);
  const pcm = Float32Array.from(rendered.stdout.trim().split(/\s+/), Number);
  assert.equal(pcm.length, 2112);
  let peakError = 0;
  for (let frame = 0; frame < pcm.length; frame++) {
    let expected = 0;
    for (const { note } of gates) {
      const start = frames.get(note.startTick);
      if (frame < start || frame >= frames.get(note.endTick)) continue;
      const hz = 440 * 2 ** ((note.pitch - 69) / 12);
      const event = expression.find(item => item.targetNoteId === note.id && frame >= frames.get(item.startTick));
      const pressure = event ? event.value / 127 : 1;
      expected += Math.sin(2 * Math.PI * hz * (frame - start) / rate) * note.velocity / 127 * pressure;
    }
    assert.ok(Number.isFinite(pcm[frame]));
    peakError = Math.max(peakError, Math.abs(pcm[frame] - expected));
  }
  assert.ok(peakError <= 2e-7, `Native PCM difference ${peakError}`);
  const reuse = messages.findIndex(([, id, kind]) => id === "third-a" && kind === "initial-pressure");
  const off = messages.findIndex(([, id, kind]) => id === "first-a" && kind === "note-off");
  const wrongKey = input.map((row, index) => index === off ? [row[0], row[1], row[2] + 1, row[3]] : row);
  for (const malformed of [input.filter((_, index) => index !== reuse), wrongKey,
    [input[0].concat(0), ...input.slice(1)]]) {
    const refused = invoke(malformed);
    assert.equal(refused.status, 1, refused.error?.message ?? refused.stderr);
    assert.equal(refused.stdout, "");
  }
  console.log(JSON.stringify({ sdkVersion: sdk.SDK_VERSION, platform: process.platform, architecture: process.arch,
    rate, frames: pcm.length, stretch, peakError, tolerance: 2e-7,
    receiverSha256: createHash("sha256").update(await readFile(path)).digest("hex"),
    resetSilent: true, partitionsEqual: true, refusals: ["missing-pressure-reset", "wrong-key", "extra-byte"] }));
}

for (const vector of fixture.cases) {
  const archive = await readFile(join(directory, `${vector.id}.ostfp`));
  const project = await sdk.inspectEditionOstfp(archive, limits);
  const score = project.score.original.copyBytes();
  assert.deepEqual(Buffer.from(project.original.copyBytes()), archive);
  const result = evidence.cases.find(item => item.id === vector.id);
  assert.equal(result.scoreSha256, createHash("sha256").update(score).digest("hex"));
  assert.equal(result.status, vector.status);
  assert.deepEqual(result.messages, vector.messages ?? []);
  const gates = sdk.readCoreVisitNoteWindow(score, "stacked-plan", 0, 8, score.length, 2000);
  const events = sdk.readCoreMidiEventWindow(score, "lead", "stacked", 0, 8, score.length, 2000);
  if (result.status === "prepared") {
    replay(result.messages, vector.host, gates, events);
    if (receiver) await verifyNative(receiver, score, result.messages, gates, events);
    continue;
  }
  const { cause, ...diagnostic } = result.diagnostic;
  assert.ok(cause);
  assert.deepEqual(diagnostic, vector.diagnostic);
  switch (diagnostic.code) {
    case "MPE_MEMBER_CAPACITY": {
      const overlapping = gates.filter(({ note }) =>
        note.startTick <= diagnostic.sourceTick && diagnostic.sourceTick < note.endTick);
      assert.ok(overlapping.some(({ note }) => note.id === diagnostic.targetId));
      assert.ok(overlapping.length > vector.host.members.length);
      break;
    }
    case "MPE_PROFILE_UNCONFIRMED":
      assert.equal(vector.host, null);
      break;
    case "MPE_HOST_ZONE_INVALID":
      assert.ok(vector.host.members.some((member, index) => member !== vector.host.manager + index + 1));
      break;
    case "MPE_SAVED_ZONE_REQUIRES_MAPPING":
      assert.equal(JSON.parse(Buffer.from(score)).tracks[0].midi.mpe.zone, "upper");
      break;
    case "MPE_EXPRESSION_MAPPING_REQUIRED":
      assert.ok(events.some(event => event.id === diagnostic.targetId && event.type === "pitchBend"
        && event.startTick === diagnostic.sourceTick));
      break;
    case "MPE_PRESSURE_TARGET_INACTIVE": {
      const event = events.find(event => event.id === diagnostic.targetId);
      const target = gates.find(gate => gate.note.id === event.targetNoteId);
      assert.ok(target);
      assert.equal(event.startTick, diagnostic.sourceTick);
      assert.equal(target.note.endTick, diagnostic.sourceTick);
      break;
    }
    default:
      throw new Error("Unexpected diagnostic in the fixture.");
  }
}
if (!receiver) console.log("Replayed isolated note pressure and verified six refusals without transport output.");
