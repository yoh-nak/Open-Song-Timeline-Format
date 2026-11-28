import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";

const [input, executable = "ostf-validate", ...launcherArgs] = process.argv.slice(2);
if (!input) {
  console.error("Usage: node examples/sdk/candidate_host_inventory.mjs INPUT.ostfp [VALIDATOR_EXECUTABLE [LAUNCHER_ARG ...]]");
  process.exit(2);
}
const result = spawnSync(executable, [...launcherArgs, "--candidate-inventory", input], {
  encoding: "utf8",
  maxBuffer: 4 * 1024 * 1024,
  timeout: 30_000,
});
if (result.error) throw result.error;
let report;
try {
  report = JSON.parse(result.stdout);
} catch {
  console.error(JSON.stringify({ code: "HOST.INVALID_VALIDATOR_RESPONSE", status: result.status, signal: result.signal }));
  process.exit(1);
}
if (result.status !== 0 || report.error !== null) {
  console.error(JSON.stringify(report.error ?? { code: "HOST.VALIDATOR_FAILED" }));
  process.exit(result.status === 2 ? 2 : 1);
}
assert.equal(report.reportVersion, 1);
assert.equal(report.stage, "candidate-package");
const { candidatePackage, inventory } = report;
assert.equal(inventory.packageVersion, candidatePackage.packageVersion);
assert.deepEqual(inventory.identity, candidatePackage.archive);
assert.deepEqual(
  { path: inventory.score.path, version: inventory.score.version, sha256: inventory.score.sha256 },
  { path: candidatePackage.score.path, version: candidatePackage.score.version, sha256: candidatePackage.score.sha256 },
);

const history = inventory.history;
const source = history?.sourceHistoryId == null ? null
  : history.entries.find(entry => entry.id === history.sourceHistoryId);
assert.ok(source !== undefined, "The inventory did not contain its declared migration source");
console.log(JSON.stringify({
  packageVersion: inventory.packageVersion,
  scoreVersion: inventory.score.version,
  archive: inventory.identity,
  localBindingCount: inventory.bindings.length,
  unboundResources: inventory.unboundResources,
  unresolvedExternalAssetIds: inventory.unresolvedExternalAssetIds,
  requiredOpaqueDocumentPaths: inventory.requiredOpaqueDocumentPaths,
  migrationSource: source,
}, null, 2));
