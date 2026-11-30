import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const { describeCapabilities, readLiteNoteWindow, checkImplementationOffer } = await import(pathToFileURL(resolve(process.argv[2])));
const requirement = { module: "lite", action: "read", family: "OSTF-Lite", version: "1.0.0",
  featureIds: ["org.ostf.sdk.lite-note-window.v1"] };
const profile = describeCapabilities();
const assess = family => checkImplementationOffer(profile, profile.length, "lite-note-window",
  { requirements: [{ ...requirement, family }] });
assert.deepEqual(assess("OSTF-Lite").findings.map(f => f.code), ["bounded-claim-scope", "feature-semantics-unchecked"]);
assert.equal(assess("OSTF").status, "unsupported");
const path = new URL("../sdk/fixtures/lite-note-window.json", import.meta.url);
const { cases, rows, source } = JSON.parse(await readFile(path, "utf8"));
const original = await readFile(new URL(source, path));
for (const item of cases) {
  const bytes = item.input ? Buffer.from(JSON.stringify(item.input)) : Buffer.from(original);
  const snapshot = Buffer.from(bytes);
  const read = () => readLiteNoteWindow(bytes, ...item.range, item.bytes ?? bytes.length, item.events ?? 7);
  if (item.error) {
    assert.throws(read, err => err.diagnostic?.code === item.error);
  } else {
    const expected = item.rows.map(i => {
      const [id, clipId, startTick, endTick, pitch, velocity] = rows[i];
      return { id, clipId, startTick, endTick, pitch, ...(velocity === null ? {} : { velocity }) };
    });
    assert.deepEqual(read(), expected);
  }
  assert.deepEqual(bytes, snapshot);
}
console.log("JavaScript: " + cases.length + " Lite note-window cases passed");
