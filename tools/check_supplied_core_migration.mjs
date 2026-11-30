import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFile } from "node:fs/promises";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const { describeCapabilities, migrateCoreWithSuppliedResources } = await import(pathToFileURL(resolve(process.argv[2])));
const root = new URL("../", import.meta.url);
const fixture = JSON.parse(await readFile(new URL("sdk/fixtures/standalone-media-migration.json", root)));
const baseline = JSON.parse(await readFile(new URL(fixture.source, root)));
const hash = b => createHash("sha256").update(b).digest("hex");
assert.ok(JSON.parse(new TextDecoder().decode(describeCapabilities())).offers.some(o => o.claimIds.includes("core-media-migration")));
for (const c of fixture.cases) {
  const score = { ...baseline, resources: c.rows, version: c.version ?? baseline.version,
    extensions: { "org.example.migration": { version: "5.4.0" } } };
  if (c.unresolvedSong) score.song = { ...score.song, primaryMelodyTrackId: "missing" };
  const original = Buffer.from(JSON.stringify(score, null, 2));
  const source = Buffer.from(original);
  const files = new Map(Object.entries(c.supplied).map(([id, hex]) => [id, Buffer.from(hex, "hex")]));
  const pending = migrateCoreWithSuppliedResources(source, files, c.scoreLimit ?? 65536, c.each ?? 64, c.total ?? 256);
  source.fill(0);
  for (const b of files.values()) b.fill(0);
  files.clear();
  if (c.error) {
    await assert.rejects(pending, e => e.diagnostic?.code === c.error, c.name);
    continue;
  }
  const { migration, resources } = await pending;
  const expected = Buffer.from(original.toString("utf8").replace('"version": "5.4.0"', '"version": "6.0.0"'));
  assert.deepEqual(Buffer.from(migration.original.copyBytes()), original, c.name);
  assert.deepEqual(Buffer.from(migration.output.copyBytes()), expected, c.name);
  assert.equal(migration.inspection.version, "6.0.0");
  assert.equal(migration.originalIdentity.sha256, hash(original));
  assert.equal(migration.outputIdentity.sha256, hash(expected));
  assert.deepEqual(resources.map(r => r.resourceId), c.rows.map(row => row.id), c.name);
  for (const [i, row] of resources.entries()) {
    const b = Buffer.from(c.supplied[row.resourceId], "hex");
    assert.deepEqual(Buffer.from(row.bytes.copyBytes()), b);
    assert.deepEqual([row.uri, row.declaredSha256, row.identity.sha256, row.identity.byteLength],
      [c.rows[i].uri, c.rows[i].sha256 ?? null, hash(b), b.length], c.name);
  }
}
const workshop = new URL("examples/sdk/workshop/", root);
const legacy = await readFile(new URL("daybreak-legacy.ostf", workshop));
const current = await readFile(new URL("daybreak-with-audio.ostf", workshop));
const take = await readFile(new URL("song/base.wav", workshop));
const files = new Map([["daybreak.preview", take]]);
assert.equal(legacy.length, current.length);
await assert.rejects(migrateCoreWithSuppliedResources(legacy, files, legacy.length - 1, take.length, take.length),
  e => e.diagnostic?.code === "SDK.RESOURCE_LIMIT");
const daybreak = await migrateCoreWithSuppliedResources(legacy, files, legacy.length, take.length, take.length);
assert.deepEqual(Buffer.from(daybreak.migration.output.copyBytes()), current);
assert.deepEqual(Buffer.from(daybreak.resources[0].bytes.copyBytes()), take);
assert.equal(daybreak.resources[0].uri, "song/base.wav");
console.log("Daybreak migration reproduced the distributed score and WAV.");
console.log("JavaScript standalone media migrations passed:", fixture.cases.length);
