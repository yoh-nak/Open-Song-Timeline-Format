import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFile } from "node:fs/promises";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const { describeCapabilities, inspectSuppliedCoreResource } = await import(pathToFileURL(resolve(process.argv[2])));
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
