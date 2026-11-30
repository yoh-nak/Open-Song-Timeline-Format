import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const { readCoreLyricWindow, describeCapabilities } = await import(pathToFileURL(resolve(process.argv[2])));
const fixture = JSON.parse(await readFile(new URL("../sdk/fixtures/core-lyric-window.json", import.meta.url)));
const score = await readFile(new URL("../" + fixture.source, import.meta.url));
assert.ok(JSON.parse(new TextDecoder().decode(describeCapabilities())).offers.some(o => o.id === "core-lyric-window"));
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
  const read = () => readCoreLyricWindow(source, test.track ?? "lead", ...test.window, test.bytes ?? source.length, test.checks ?? 2000);
  if (test.error) assert.throws(read, e => e.diagnostic?.code === test.error, test.name);
  else {
    const result = read();
    const units = test.units ?? fixture.alignment.unitIds;
    assert.deepEqual(result.notes.map(n => [n.id, n.startTick, n.endTick, n.pitch]),
      test.notes.map(id => fixture.rows.find(row => row[0] === id)), test.name);
    assert.deepEqual(result.alignments, test.groups ? [{...fixture.alignment, unitIds: units}] : [], test.name);
    assert.deepEqual(result.unitText, Object.fromEntries((test.groups ? units : []).map(id => [id, fixture.text[id]])), test.name);
  }
  assert.deepEqual(source, original);
}
console.log(`JavaScript: ${fixture.cases.length} Core lyric-window cases passed`);
