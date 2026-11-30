import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFile } from "node:fs/promises";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const { describeCapabilities, inspectSuppliedCoreResource, inspectCoreMigrationSource, migrateCoreToNativeDraft } = await import(pathToFileURL(resolve(process.argv[2])));
const root = new URL("../", import.meta.url);
const fixture = JSON.parse(await readFile(new URL("sdk/fixtures/core-supplied-resource.json", root)));
const digest = bytes => createHash("sha256").update(bytes).digest("hex");
const profile = JSON.parse(new TextDecoder().decode(describeCapabilities()));
assert.ok(profile.offers.some(offer => offer.claimIds.includes("core-supplied-resource")));

for (const path of fixture.sources) {
  const score = JSON.parse(await readFile(new URL(path, root)));
  for (const c of fixture.cases) {
    const source = Buffer.from(JSON.stringify({ ...score, format: c.format ?? score.format,
      version: c.version ?? score.version, resources: c.rows }));
    const originalSource = Buffer.from(source);
    const data = Buffer.from(c.data ?? fixture.data, "hex");
    const originalData = Buffer.from(data);
    const pending = inspectSuppliedCoreResource(source, fixture.resourceId, data,
      c.scoreLimit ?? source.length, c.resourceLimit ?? data.length);
    source.fill(0);
    data.fill(0);
    if (c.error) {
      await assert.rejects(pending, error => error.diagnostic?.code === c.error, c.name);
    } else {
      const result = await pending;
      const row = c.rows.find(r => r.id === fixture.resourceId);
      assert.deepEqual([result.resourceId, result.kind, result.uri, result.declaredSha256],
        [row.id, row.kind, row.uri, row.sha256 ?? null], c.name);
      assert.deepEqual(result.identity, { sha256: digest(originalData), byteLength: originalData.length }, c.name);
      assert.deepEqual(result.scoreIdentity, { sha256: digest(originalSource), byteLength: originalSource.length }, c.name);
      assert.deepEqual(Buffer.from(result.bytes.copyBytes()), originalData, c.name);
    }
  }
}
console.log("JavaScript supplied Core resource cases passed:", fixture.sources.length * fixture.cases.length);

// Checking a take does not grant the existing score-only migration access to its bytes.
const baseline = JSON.parse(await readFile(new URL(fixture.sources[0], root)));
const wav = await readFile(new URL("examples/sdk/workshop/song/base.wav", root));
const saved = { id: "daybreak.preview", kind: "audio", uri: "song/base.wav" };
for (const pinned of [true, false]) {
  const declaration = pinned ? { ...saved, sha256: digest(wav) } : saved;
  const source = Buffer.from(JSON.stringify({ ...baseline, resources: [declaration] }));
  const preflight = await inspectCoreMigrationSource(source, 65536);
  assert.ok(preflight.blockers.some(b => b.code === "standalone-resource-unverified" && b.pointer === "/resources/0"));
  const checked = await inspectSuppliedCoreResource(source, saved.id, wav, 65536, wav.length);
  assert.equal(checked.declaredSha256, declaration.sha256 ?? null);
  await assert.rejects(migrateCoreToNativeDraft(source, 65536),
    e => e.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT" && e.diagnostic.message.includes("standalone-resource-unverified"));
  assert.deepEqual(Buffer.from(preflight.original.copyBytes()), source);
}
const noMedia = await migrateCoreToNativeDraft(Buffer.from(JSON.stringify(baseline)), 65536);
assert.equal(noMedia.inspection.version, "6.0.0-draft.1");
console.log("Standalone 5.4 score-only migration: pinned, unpinned, and resource-free cases passed.");
