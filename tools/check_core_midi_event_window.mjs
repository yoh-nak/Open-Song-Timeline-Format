import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const { describeCapabilities, readCoreMidiEventWindow } = await import(pathToFileURL(resolve(process.argv[2])));
const root = new URL("../", import.meta.url);
const fixture = JSON.parse(await readFile(new URL("sdk/fixtures/core-midi-event-window.json", root)));
const score = JSON.parse(await readFile(new URL(fixture.source, root)));
const clip = score.tracks.find(t => t.id === fixture.trackId).clips.find(c => c.id === fixture.clipId);
const original = clip.midiEvents;
const profile = JSON.parse(new TextDecoder().decode(describeCapabilities()));
assert.ok(profile.claims.some(c => c.id === "core-midi-event-window" && c.module === "midi"));
assert.ok(profile.offers.some(o => o.claimIds.includes("core-midi-event-window")));

function run(test, events, range, expected, error) {
  clip.midiEvents = events;
  const bytes = Buffer.from(JSON.stringify(score));
  const before = Buffer.from(bytes);
  const read = () => readCoreMidiEventWindow(bytes, test.track ?? fixture.trackId, test.clip ?? fixture.clipId,
    ...range, test.bytes ?? bytes.length, test.checks ?? 2000);
  if (error) assert.throws(read, e => e.diagnostic?.code === error, test.name);
  else {
    const rows = read();
    assert.deepEqual(rows.map(row => [row.id, row.startTick]), expected, test.name);
    for (const { startTick, clipOffsetTick, ...payload } of rows) {
      assert.deepEqual({ ...payload, start: clipOffsetTick }, events.find(e => e.id === payload.id), test.name);
      assert.equal(startTick, clip.start + clipOffsetTick);
    }
  }
  assert.deepEqual(bytes, before);
}
for (const test of fixture.shapeCases) {
  const tick = clip.start + test.event.start;
  run(test, [test.event], [0, 8000], [[test.event.id, tick]], test.valid ? undefined : "SDK.INVALID_STRUCTURE");
}
for (const test of fixture.windows) run(test, test.events ?? original, test.range, test.points);
for (const test of fixture.diagnostics) {
  if (test.clipChoices) score.clipChoices = {};
  const events = test.duplicate ? [original[0], original[0]] : test.event ? [test.event] : original;
  run(test, events, test.window ?? [0, 8000], [], test.error);
  delete score.clipChoices;
}
console.log("JavaScript Core MIDI message cases passed:", fixture.shapeCases.length + fixture.windows.length + fixture.diagnostics.length);
