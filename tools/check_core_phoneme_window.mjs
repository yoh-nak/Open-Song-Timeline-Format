import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const { readCorePhonemeWindow, describeCapabilities } = await import(pathToFileURL(resolve(process.argv[2])));
const fixture = JSON.parse(await readFile(new URL("../sdk/fixtures/core-phoneme-window.json", import.meta.url)));
const score = await readFile(new URL("../" + fixture.source, import.meta.url));
assert.ok(JSON.parse(new TextDecoder().decode(describeCapabilities())).offers.some(o => o.id === "core-phoneme-window"));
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
  const read = () => readCorePhonemeWindow(source, test.voice ?? "voice.lead", test.clip ?? "chorus", ...test.window, test.bytes ?? source.length, test.checks ?? 2000);
  if (test.error) assert.throws(read, e => e.diagnostic?.code === test.error, test.name);
  else {
    const result = read();
    assert.deepEqual(result.map(e => [e.id, e.unitId, e.noteId ?? null, e.alphabet, e.namespace ?? null,
      e.symbol, e.clipOffsetTick, e.startTick, e.endTick, e.order ?? null]), test.rows, test.name);
  }
  assert.deepEqual(source, original);
}
console.log(`JavaScript: ${fixture.cases.length} Core phoneme-window cases passed`);
