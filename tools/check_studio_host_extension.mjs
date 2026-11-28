import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { readFile, stat } from "node:fs/promises";
import { resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { inspectOstfpProductionHostExtension, SdkError } from "../sdk/typescript/dist/index.js";

const [project, python] = process.argv.slice(2);
if (!project || !python || process.argv.length !== 4) {
  console.error("Usage: node tools/check_studio_host_extension.mjs PROJECT.ostfp PYTHON");
  process.exit(2);
}

const limits = { maxArchiveBytes: 64 * 1024 * 1024, maxExpandedBytes: 128 * 1024 * 1024, maxMembers: 4096 };
assert.ok((await stat(project)).size <= limits.maxArchiveBytes, "Archive exceeds verification limit");
const source = await readFile(project);
let observation;
try {
  const extension = await inspectOstfpProductionHostExtension(source, limits, "org.ostf.studio", "1.0");
  if (extension) {
    assert.deepEqual(Buffer.from(extension.original.copyBytes()), source);
    const tools = extension.data?.globalTools;
    observation = { status: "present", inspectionScope: extension.inspectionScope, documentPath: extension.documentPath,
      productionSha256: (await extension.production.identify()).sha256,
      globalToolCount: Array.isArray(tools) ? tools.length : null };
  } else {
    observation = { status: "absent" };
  }
} catch (error) {
  if (!(error instanceof SdkError)) throw error;
  observation = { status: "rejected", code: error.diagnostic.code };
}

const result = spawnSync(resolve(python), ["-I", "-c", `
import json
import sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import OstfpLimits, SdkError, inspect_ostfp_production_host_extension
limits = OstfpLimits(max_archive_bytes=64*1024*1024, max_expanded_bytes=128*1024*1024, max_members=4096)
source = sys.stdin.buffer.read(limits.max_archive_bytes + 1)
try:
    extension = inspect_ostfp_production_host_extension(source, limits, "org.ostf.studio", "1.0")
except SdkError as error:
    observation = {"status": "rejected", "code": error.diagnostic.code}
else:
    if extension is None:
        observation = {"status": "absent"}
    else:
        assert extension.original.copy_bytes() == source
        tools = extension.data.get("globalTools") if isinstance(extension.data, dict) else None
        observation = {"status": "present", "inspectionScope": extension.inspection_scope, "documentPath": extension.document_path,
                       "productionSha256": extension.production.identify().sha256,
                       "globalToolCount": len(tools) if isinstance(tools, list) else None}
print(json.dumps(observation))
`, fileURLToPath(new URL("../sdk/python/src", import.meta.url))], { input: source, encoding: "utf8", timeout: 30000 });
assert.equal(result.status, 0, result.error?.message ?? result.stderr);
assert.deepEqual(JSON.parse(result.stdout), observation, "SDK observations differ");
console.log(JSON.stringify(observation));
if (observation.status !== "present") process.exitCode = 1;
