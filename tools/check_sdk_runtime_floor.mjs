import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { copyFile, mkdir, mkdtemp, readFile, writeFile } from "node:fs/promises";
import { join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { inspectSdkRuntimeFloor } from "./verify_sdk_runtime_floor.mjs";

const args = process.argv.slice(2);
if (args.length !== 6 || args.some(argument => !argument)) {
  console.error("Usage: node tools/check_sdk_runtime_floor.mjs TSC PYTHON NPM_CONSUMER PYTHON_SITE DISTRIBUTION_EVIDENCE OUTPUT");
  process.exit(2);
}
const [compiler, python, consumer, site, distribution, output] = args.map(argument => resolve(argument));
const root = fileURLToPath(new URL("../", import.meta.url));
const tools = name => join(root, "tools", name);
const npm = join(consumer, "node_modules", "ostf-sdk-development");
const entry = join(npm, "dist", "index.js");
const node = process.execPath;
const timeout = Number(process.env.OSTF_DISTRIBUTION_TIMEOUT_MS ?? 180_000);
const env = { ...process.env, OSTF_TEST_INSTALLED_NPM: npm, OSTF_TEST_INSTALLED_PYTHON: site,
  OSTF_TEST_NODE: node, OSTF_TEST_PYTHON: python };
function run(executable, argv) {
  const result = spawnSync(executable, argv, { cwd: root, env, encoding: "utf8", timeout, maxBuffer: 16 * 1024 * 1024 });
  if (result.error) throw result.error;
  const log = result.stdout + result.stderr;
  assert.equal(result.status, 0, argv[0] + " failed:\n" + log);
  return log.trimEnd() + "\n";
}
async function log(filename, contents) {
  await writeFile(join(output, filename), contents, { flag: "wx" });
}

const { sdkOneStabilityProposal: stability } = JSON.parse(await readFile(join(root, "sdk", "SCOPE.json")));
const pythonRuntime = JSON.parse(run(python, ["-I", "-S", "-c",
  "import json, platform, struct, sys, sysconfig; architecture = sysconfig.get_platform() if sys.platform == 'win32' else platform.machine(); print(json.dumps(dict(version=platform.python_version(), platform=sys.platform, architecture=architecture, pointerBits=8 * struct.calcsize('P'))))"]));
assert.equal(process.version, "v" + stability.runtimeFloors.node, "Runtime floor Node.js version");
assert.equal(pythonRuntime.version, stability.runtimeFloors.python, "Runtime floor Python version");
const { version: pythonVersion, ...pythonPlatform } = pythonRuntime;
const runtimePlatform = { node: { platform: process.platform, architecture: process.arch }, python: pythonPlatform };
console.log("Checking installed SDK under Node " + process.version + " and Python " + pythonVersion);
const distributionBytes = await readFile(join(distribution, "verification.json"));
await mkdir(output);
await log("musicxml.log", run(node, [tools("check_installed_musicxml.mjs"), npm, python, site, join(output, "musicxml"), distribution]));
await log("api-groups.log", run(node, [tools("check_installed_sdk_api_groups.mjs"), compiler, python, consumer, site]));

const coreLiteJs = [
  "packageScore creates a fresh project", "openProject reads both editions", "strict Lite collapse reports",
  "strict OSTFP collapse identifies", "installed Lite conversion and package validation", "allow-loss projection records",
];
const coreLitePython = [
  "ByteContractTests.test_package_score_creates_a_fresh_project_with_exact_score_bytes",
  "ByteContractTests.test_open_project_selects_the_edition_and_preserves_original_bytes",
  "LiteConversionTests.test_practice_chart_cli_round_trip",
  "LiteConversionTests.test_shared_numeric_unicode_and_byte_boundary_expectations",
  "LiteConversionTests.test_unicode_15_zip_path_combining_and_casefold",
  "LiteCollapseReportTests.test_strict_report_and_bounded_refusals",
  "LiteWrapperAndProjectionTests.test_conversion_and_validation_edition_and_precision_boundaries",
  "LiteWrapperAndProjectionTests.test_core_to_lite_result_preserves_sdk_errors",
  "LiteWrapperAndProjectionTests.test_explicit_metadata_projection_reports_each_loss_and_preserves_source",
  "LiteWrapperAndProjectionTests.test_wrapper_reports_archive_identity_and_separate_document_findings",
];
await log("typescript-core-lite.log", run(node, ["--test", "--test-name-pattern=" + coreLiteJs.join("|"),
  "sdk/typescript/tests/bytes.test.mjs"]));
await log("python-core-lite.log", run(python, ["-I", "-B", join(root, "sdk", "python", "tests", "test_bytes.py"), "-v", ...coreLitePython]));
for (const [label, script] of [["migration", "check_supplied_core_migration"], ["hard-clip", "check_serial_hard_clip"]]) {
  await log("typescript-" + label + ".log", run(node, [tools(script + ".mjs"), entry]));
  await log("python-" + label + ".log", run(python, ["-I", "-B", tools(script + ".py"), site]));
}
console.log("Replaying installed Validator and Converter commands.");
await log("validator.log", run(node, [tools("check_installed_sdk_clis.mjs"), npm, python, site]));

// The examples use the same bare package imports as an external consumer.
const examples = join(root, "examples", "sdk");
const installedExamples = await mkdtemp(join(consumer, "runtime-floor-examples-"));
await mkdir(join(installedExamples, "pcm-depth"));
for (const name of [
  "pcm-depth/compare.mjs", "pcm-depth/compare.py", "pcm-depth/compare-project.mjs", "pcm-depth/compare-project.py",
  "pcm-depth/profile.json", "pcm-depth/report.json", "pcm-depth/reference-16.wav", "pcm-depth/take-24.wav",
  "pcm-depth/reference-project.ostfp", "offline-phrase.mjs", "offline-phrase.py", "phrase-clips.ostf",
]) {
  await copyFile(join(examples, name), join(installedExamples, name));
}
const pythonExample = "import runpy,sys; sys.path.insert(0,sys.argv.pop(1)); path=sys.argv.pop(1); runpy.run_path(path,run_name='__main__')";
function compareExample(stem, ...options) {
  const js = run(node, [join(installedExamples, stem + ".mjs"), ...options]).replaceAll("\r\n", "\n");
  const py = run(python, ["-I", "-B", "-c", pythonExample, site, join(installedExamples, stem + ".py"), ...options]).replaceAll("\r\n", "\n");
  assert.equal(js, py, stem + " output differs by language");
  return js;
}
await log("pcm.log", compareExample(join("pcm-depth", "compare")) + compareExample(join("pcm-depth", "compare-project")));
await log("phrase.log", compareExample("offline-phrase", "--waltz"));
const adoptionJs = run(node, [join(examples, "check-adoption.mjs")]);
const adoptionPy = run(python, ["-I", "-B", "-c", pythonExample, site, join(examples, "check-adoption.py")]);
assert.deepEqual(JSON.parse(adoptionJs), JSON.parse(adoptionPy), "SDK adoption observations differ by language");
await log("adoption-javascript.json", adoptionJs);
await log("adoption-python.json", adoptionPy);
const report = await inspectSdkRuntimeFloor(output, distributionBytes, runtimePlatform, stability);
await log("sdk-runtime-floor.json", JSON.stringify(report, null, 2) + "\n");
console.log("Verified " + Object.keys(report.operations).length + " operations at the runtime floors.");
