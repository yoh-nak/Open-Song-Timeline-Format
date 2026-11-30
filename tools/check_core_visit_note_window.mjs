import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const { readCoreVisitNoteWindow, describeCapabilities } = await import(pathToFileURL(resolve(process.argv[2])));
const fixture = JSON.parse(await readFile(new URL("../sdk/fixtures/core-visit-note-window.json", import.meta.url)));
const score = await readFile(new URL("../" + fixture.source, import.meta.url));
assert.ok(JSON.parse(new TextDecoder().decode(describeCapabilities())).offers.some(o => o.id === "core-visit-note-window"));
assert.ok(JSON.parse(new TextDecoder().decode(describeCapabilities())).offers.some(o => o.id === "core-visit-part-note-window"));
for (const test of fixture.cases) {
  const input = test.source ? await readFile(new URL("../" + test.source, import.meta.url)) : score;
  const data = JSON.parse(input);
  for (const [path, value] of Object.entries(test.patch ?? {})) {
    const parts = path.split("/");
    const key = parts.pop();
    parts.reduce((owner, step) => owner[step], data)[key] = value;
  }
  const source = Buffer.from(JSON.stringify(data));
  const original = Buffer.from(source);
  const read = () => readCoreVisitNoteWindow(source, test.plan ?? "repeat", ...test.window, test.bytes ?? source.length, test.checks ?? 2000);
  if (test.error) assert.throws(read, e => e.diagnostic?.code === test.error, test.name);
  else assert.deepEqual(read().map(({visitId,performanceStartTick,performanceEndTick,note:n}) => [visitId,performanceStartTick,performanceEndTick,n.trackId,n.clipId,n.id,n.startTick,n.endTick,n.pitch ?? null,n.soundSlotId ?? null,n.velocity ?? null,n.probability]), test.rows.map(i => fixture.rows[i]), test.name);
  assert.deepEqual(source, original);
}
console.log(`JavaScript: ${fixture.cases.length} Core Visit note-window cases passed`);
