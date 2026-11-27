import assert from "node:assert/strict";
import { readFile, truncate } from "node:fs/promises";
import { join } from "node:path";

export async function checkPcmAuditCliCases({ directory, store, runAudit, externalPairs, externalResources }) {
  const matrix = JSON.parse(await readFile(new URL("../sdk/fixtures/pcm-audit-cli-cases.json", import.meta.url)));
  const maxFile = await store("at-limit.bin", Buffer.alloc(0));
  const oversized = await store("over-limit.bin", Buffer.alloc(0));
  await truncate(maxFile, matrix.perFileBytes);
  await truncate(oversized, matrix.perFileBytes + 1);
  const modified = Buffer.from(externalResources.get(externalPairs[0]));
  modified[0] ^= 1;
  const changed = await store("modified.bin", modified);
  const overTotal = Array.from({ length: matrix.aggregateBytes / matrix.perFileBytes }, (_, i) => [`limit-${i}`, maxFile]).flat();
  const variants = {
    "missing-evidence": externalPairs.slice(2),
    "modified-evidence": [externalPairs[0], changed, ...externalPairs.slice(2)],
    "missing-file": [externalPairs[0], join(directory, "missing.bin"), ...externalPairs.slice(2)],
    "duplicate-id": [...externalPairs, ...externalPairs.slice(0, 2)],
    "per-file-limit": [externalPairs[0], oversized],
    "aggregate-limit": [...overTotal, externalPairs[0], externalPairs[1]],
  };
  for (const { id, exitCode, stage, code } of matrix.cases) {
    const result = runAudit(variants[id]);
    assert.equal(result.status, exitCode, `${id}: ${result.error?.message ?? (result.stderr || result.stdout)}`);
    const diagnostic = JSON.parse(result.stdout);
    assert.equal(diagnostic.stage, stage, id);
    assert.equal(diagnostic.error.code, code, id);
    assert.equal("auditVerification" in diagnostic, false, id);
  }
}
