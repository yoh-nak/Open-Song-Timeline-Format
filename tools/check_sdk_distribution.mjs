import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import { cp, mkdir, mkdtemp, readFile, readdir, writeFile } from "node:fs/promises";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { verifyPublicSchemaLayout } from "./check_public_schema_layout.mjs";

const [compilerArgument, pythonArgument, pipZipapp, schemas, ajv] = process.argv.slice(2);
if (!compilerArgument || !pythonArgument || process.argv.length > 7 || Boolean(schemas) !== Boolean(ajv)) {
  console.error("Usage: node tools/check_sdk_distribution.mjs TSC_JS PYTHON [PIP_ZIPAPP [SCHEMA_DIRECTORY AJV_2020_MODULE_PATH]]");
  process.exit(2);
}
const root = fileURLToPath(new URL("../", import.meta.url));
const typescript = join(root, "sdk", "typescript");
const pythonSource = join(root, "sdk", "python");
const compiler = resolve(compilerArgument);
const python = resolve(pythonArgument);
const metadata = JSON.parse(await readFile(join(typescript, "package.json"), "utf8"));
const pythonProject = join(pythonSource, "pyproject.toml");
const npmCli = process.env.npm_execpath || join(dirname(process.execPath), "node_modules", "npm", "bin", "npm-cli.js");
const env = { ...process.env, npm_config_offline: "true", PIP_NO_INDEX: "1", PIP_DISABLE_PIP_VERSION_CHECK: "1" };
const processTimeoutMs = Number(process.env.OSTF_DISTRIBUTION_TIMEOUT_MS ?? 180000);
assert.ok(Number.isInteger(processTimeoutMs) && processTimeoutMs > 0 && processTimeoutMs <= 2147483647,
  "OSTF_DISTRIBUTION_TIMEOUT_MS must be a positive 32-bit integer in milliseconds");

function run(executable, args) {
  const result = spawnSync(executable, args, { cwd: root, env, encoding: "utf8", timeout: processTimeoutMs });
  if (result.error?.code === "ETIMEDOUT") {
    throw new Error(`Timed out after ${processTimeoutMs} ms: ${[executable, ...args].join(" ")}\n${result.stdout}${result.stderr}`,
      { cause: result.error });
  }
  if (result.error) throw result.error;
  if (result.status !== 0) throw new Error(`${executable} failed (${result.status})\n${result.stdout}${result.stderr}`);
  return result.stdout.trim();
}
function observeSourceCheckout() {
  const git = args => spawnSync("git", ["--no-optional-locks", ...args], {
    cwd: root, encoding: "utf8", timeout: 10000,
  });
  const head = git(["rev-parse", "--verify", "HEAD"]);
  const commit = head.stdout?.trim();
  if (head.status !== 0 || !/^(?:[a-f0-9]{40}|[a-f0-9]{64})$/u.test(commit ?? "")) return null;
  const status = git(["status", "--porcelain=v1", "--untracked-files=normal"]);
  if (status.status !== 0) return null;
  return { commit, clean: status.stdout.trim() === "" };
}
const sourceCheckoutStarted = observeSourceCheckout();

const npm = args => process.platform === "win32" || process.env.npm_execpath
  ? run(process.execPath, [npmCli, ...args]) : run("npm", args);
const pip = args => run(python, [...(pipZipapp ? [resolve(pipZipapp)] : ["-m", "pip"]), ...args]);
const typescriptVersion = run(process.execPath, [compiler, "--version"]).replace(/^Version /u, "");
assert.equal(typescriptVersion, metadata.devDependencies.typescript, "Expected the pinned TypeScript compiler");
const pythonVersion = run(python, ["--version"]);
const setuptoolsVersion = run(python, ["-I", "-c",
  "import importlib.metadata as m, sys, tomllib; from pathlib import Path; v=m.version('setuptools'); assert tomllib.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))['build-system']['requires'] == ['setuptools=='+v]; print(v)",
  pythonProject]);

const artifacts = join(root, "artifacts");
await mkdir(artifacts, { recursive: true });
const work = await mkdtemp(join(artifacts, "sdk-distribution-"));
env.npm_config_cache = join(work, "npm-cache");
env.PIP_CACHE_DIR = join(work, "pip-cache");
let validatedSchemas;
let schemaCatalog;
let testedDraftWireVersions;
if (schemas) {
  validatedSchemas = join(work, "draft-schemas");
  await cp(resolve(schemas), validatedSchemas, { recursive: true, force: false, errorOnExist: true });
  const generatedSchemas = join(work, "draft-schemas-current");
  run(process.execPath, [join(root, "tools", "build_native_draft_schemas.mjs"), generatedSchemas]);
  const currentFiles = await identifySchemaFiles(generatedSchemas);
  const suppliedFiles = await identifySchemaFiles(validatedSchemas);
  const currentByName = new Map(currentFiles.map(file => [file.filename, file]));
  const suppliedByName = new Map(suppliedFiles.map(file => [file.filename, file]));
  const names = new Set([...currentByName.keys(), ...suppliedByName.keys()]);
  const mismatches = [...names].filter(name => {
    const current = currentByName.get(name);
    const supplied = suppliedByName.get(name);
    return current?.sha256 !== supplied?.sha256 || current?.byteLength !== supplied?.byteLength;
  });
  if (mismatches.length) {
    throw new Error("Draft schema bundle differs from this checkout. Regenerate it with tools/build_native_draft_schemas.mjs. Files: " +
      mismatches.join(", "));
  }
  schemaCatalog = join(work, "schema-audit.json");
  console.log(run(process.execPath, [join(root, "tools", "check_conformance_inventory.mjs"), validatedSchemas, schemaCatalog]));
}

const staging = join(work, "npm-stage");
const npmTarget = join(work, "npm-consumer");
const pythonTarget = join(work, "python-site");
await Promise.all([staging, npmTarget, pythonTarget].map(path => mkdir(path)));
for (const file of ["package.json", ...metadata.files.filter(path => path !== "dist")]) {
  await cp(join(typescript, file), join(staging, file), { recursive: true });
}
console.log(run(process.execPath, [compiler, "-p", join(typescript, "tsconfig.json"), "--outDir", join(staging, "dist")])
  || `TypeScript ${typescriptVersion}: build passed`);
const [archive] = JSON.parse(npm(["pack", staging, "--pack-destination", work, "--ignore-scripts", "--json"]));
const tarball = join(work, archive.filename);
npm(["install", "--prefix", npmTarget, "--offline", "--ignore-scripts", "--no-save", "--no-audit", "--no-fund", tarball]);
pip(["wheel", "--no-build-isolation", "--no-deps", "--no-index", "--wheel-dir", work, pythonSource]);
const [wheelFile] = (await readdir(work)).filter(path => path.endsWith(".whl"));
assert.ok(wheelFile, "Python build did not emit a wheel");
const wheel = join(work, wheelFile);
pip(["install", "--no-index", "--no-deps", "--target", pythonTarget, wheel]);
const installed = join(npmTarget, "node_modules", metadata.name);
console.log(run(process.execPath, [join(root, "tools", "check_lite_note_window.mjs"), join(installed, "dist", "index.js")]));
console.log(run(python, ["-I", join(root, "tools", "check_lite_note_window.py"), pythonTarget]));
console.log(run(process.execPath, [join(root, "tools", "check_core_note_window.mjs"), join(installed, "dist", "index.js")]));
console.log(run(python, ["-I", join(root, "tools", "check_core_note_window.py"), pythonTarget]));
console.log(run(process.execPath, [join(root, "tools", "check_core_visit_note_window.mjs"), join(installed, "dist", "index.js")]));
console.log(run(python, ["-I", join(root, "tools", "check_core_visit_note_window.py"), pythonTarget]));
console.log(run(process.execPath, [join(root, "tools", "check_core_lyric_window.mjs"), join(installed, "dist", "index.js")]));
console.log(run(python, ["-I", join(root, "tools", "check_core_lyric_window.py"), pythonTarget]));
console.log(run(process.execPath, [join(root, "tools", "check_core_phoneme_window.mjs"), join(installed, "dist", "index.js")]));
console.log(run(python, ["-I", join(root, "tools", "check_core_phoneme_window.py"), pythonTarget]));
console.log(run(process.execPath, [join(root, "tools", "check_core_midi_event_window.mjs"), join(installed, "dist", "index.js")]));
console.log(run(python, ["-I", join(root, "tools", "check_core_midi_event_window.py"), pythonTarget]));
const installedHardClip = {
  javascript: run(process.execPath, [join(root, "tools", "check_serial_hard_clip.mjs"), join(installed, "dist", "index.js")]),
  python: run(python, ["-I", join(root, "tools", "check_serial_hard_clip.py"), pythonTarget]),
};
console.log(installedHardClip.javascript);
console.log(installedHardClip.python);
const clipExamples = join(root, "examples", "sdk");
const liteProjectionDir = join(npmTarget, "lite-projection");
await cp(join(clipExamples, "lite-projection"), liteProjectionDir, { recursive: true });
run(process.execPath, [compiler, "--strict", "--noEmit", "--module", "NodeNext", "--target", "ES2022",
  join(liteProjectionDir, "list-omissions.mts")]);
const projectionReports = [
  JSON.parse(run(process.execPath, [join(liteProjectionDir, "inspect.mjs")])),
  JSON.parse(run(python, ["-I", "-c", "import runpy,sys; sys.path.insert(0,sys.argv[1]); runpy.run_path(sys.argv[2])",
    pythonTarget, join(liteProjectionDir, "inspect.py")])),
];
assert.deepEqual(projectionReports[0], projectionReports[1]);
const refusedProjection = projectionReports[0];
assert.equal(refusedProjection.status, "rejected");
assert.equal(refusedProjection.policy, "allow-loss");
assert.deepEqual(refusedProjection.losses.map(row => row.pointer), ["/song/languages"]);
assert.ok(!Object.hasOwn(refusedProjection, "output"));
assert.equal(refusedProjection.source.sha256, createHash("sha256").update(await readFile(join(liteProjectionDir, "rehearsal.ostf"))).digest("hex"));
const wrapperExamples = [
  JSON.parse(run(process.execPath, [join(liteProjectionDir, "project.mjs")])),
  JSON.parse(run(python, ["-I", "-c", "import runpy,sys; sys.path.insert(0,sys.argv[1]); runpy.run_path(sys.argv[2])",
    pythonTarget, join(liteProjectionDir, "project.py")])),
];
const [jsChart, pyChart] = wrapperExamples.map(({ liteJson }) => JSON.parse(liteJson));
assert.deepEqual(jsChart, pyChart);
assert.deepEqual(jsChart.sections[0].chords, ["Am", "F", "C", "G"]);
const commonReports = wrapperExamples.map(({ liteJson, report }) => {
  const { output, ...common } = report;
  assert.deepEqual(output, { uri: "four-bars.ostfl", mediaType: "application/json",
    byteLength: Buffer.byteLength(liteJson), sha256: createHash("sha256").update(liteJson).digest("hex") });
  return common;
});
assert.deepEqual(commonReports[0], commonReports[1]);
const completed = commonReports[0];
assert.equal(completed.status, "completed");
assert.equal(completed.policy, "allow-loss");
assert.deepEqual(completed.losses.map(row => [row.documentPath, row.pointer]), [
  ["music/rehearsal.ostf", "/song/subtitle"], ["music/rehearsal.ostf", "/song/languages"],
]);
assert.equal(completed.source.sha256, createHash("sha256").update(await readFile(join(liteProjectionDir, "rehearsal.ostfp"))).digest("hex"));
console.log("PASS installed Lite package projection and standalone refusal examples");
const pcmDepthDir = join(npmTarget, "pcm-depth");
await cp(join(clipExamples, "pcm-depth"), pcmDepthDir, { recursive: true });
const pcmDepthExamples = {
  javascript: run(process.execPath, [join(pcmDepthDir, "compare.mjs")]),
  python: run(python, ["-I", "-c", "import runpy,sys; sys.path.insert(0,sys.argv[1]); runpy.run_path(sys.argv[2])",
    pythonTarget, join(pcmDepthDir, "compare.py")]),
};
for (const value of Object.values(pcmDepthExamples)) assert.equal(value, "unmet 2 1");
const packagedPcmDepthExamples = {
  javascript: run(process.execPath, [join(pcmDepthDir, "compare-project.mjs")]),
  python: run(python, ["-I", "-c", "import runpy,sys; sys.path.insert(0,sys.argv[1]); runpy.run_path(sys.argv[2])",
    pythonTarget, join(pcmDepthDir, "compare-project.py")]),
};
for (const value of Object.values(packagedPcmDepthExamples)) assert.equal(value, "subject unmet 2 1");
console.log("PASS installed mixed-depth PCM examples: one 24-bit step in two stereo frames");
for (const file of ["render-hard-clip.mjs", "serial-hard-clip.ostfp", "render-tanh.mjs", "serial-tanh.ostfp"]) {
  await cp(join(clipExamples, file), join(npmTarget, file));
}
const sampleOutput = "0.625 -0.625";
installedHardClip.javascriptExample = run(process.execPath, [join(npmTarget, "render-hard-clip.mjs")]);
assert.equal(installedHardClip.javascriptExample, sampleOutput);
installedHardClip.pythonExample = run(python, ["-I", "-c", "import runpy,sys; sys.path.insert(0,sys.argv[1]); runpy.run_path(sys.argv[2])",
  pythonTarget, join(clipExamples, "render-hard-clip.py")]);
assert.equal(installedHardClip.pythonExample, sampleOutput);
const tanhExamples = {
  javascript: run(process.execPath, [join(npmTarget, "render-tanh.mjs")]),
  python: run(python, ["-I", "-c", "import runpy,sys; sys.path.insert(0,sys.argv[1]); runpy.run_path(sys.argv[2])",
    pythonTarget, join(clipExamples, "render-tanh.py")]),
};
for (const output of Object.values(tanhExamples)) assert.equal(output, "0.761594 -0.761594");
console.log("PASS static tanh PCM examples in both installed SDKs");
const tanhMeasurement = JSON.parse(run(python, ["-I", join(root, "tools", "measure_serial_tanh.py"),
  process.execPath, join(installed, "dist", "index.js"), pythonTarget]));
console.log("PASS measured tanh transfer curve (maximum absolute errors):",
  tanhMeasurement.javascript.maxAbsoluteError, tanhMeasurement.python.maxAbsoluteError);
const standaloneResources = {
  migrationJavascript: run(process.execPath, [join(root, "tools", "check_supplied_core_migration.mjs"), join(installed, "dist", "index.js")]),
  migrationPython: run(python, ["-I", join(root, "tools", "check_supplied_core_migration.py"), pythonTarget]),
  javascript: run(process.execPath, [join(root, "tools", "check_core_supplied_resource.mjs"), join(installed, "dist", "index.js")]),
  python: run(python, ["-I", join(root, "tools", "check_core_supplied_resource.py"), pythonTarget]),
  recording: run(python, ["-I", join(root, "tools", "check_standalone_recording.py"), process.execPath, npmTarget, pythonTarget]),
};
for (const result of Object.values(standaloneResources)) console.log(result);
console.log(run(python, ["-I", join(root, "tools", "check_production_wave_binding.py"), process.execPath,
  join(installed, "dist", "index.js"), pythonTarget]));
const exchangePeers = run(python, ["-I", join(root, "tools", "check_exchange_peer_transfer.py"), process.execPath, npmTarget, pythonTarget]);
console.log(exchangePeers);
const { describeCapabilities } = await import(pathToFileURL(join(installed, "dist", "index.js")));
const pythonProfile = run(python, ["-I", "-c", [
  "import base64,sys,tomllib", "from pathlib import Path", "from importlib import metadata",
  "sys.path.insert(0,sys.argv[1])",
  "from ostf_sdk import __version__, SDK_VERSION, describe_capabilities",
  "project = tomllib.loads(Path(sys.argv[2]).read_text(encoding='utf-8'))",
  "assert metadata.version(project['project']['name']) == __version__ == project['project']['version']",
  "assert SDK_VERSION == project['tool']['ostf-development']['sdk-semantic-version'] == sys.argv[3]",
  "print(base64.b64encode(describe_capabilities()).decode('ascii'))",
].join("\n"), pythonTarget, pythonProject, metadata.version]);
const implementationProfiles = {};
const installedDeclarations = [];
for (const [binding, bytes] of [["typescript", describeCapabilities()], ["python", Buffer.from(pythonProfile, "base64")]]) {
  const profile = JSON.parse(new TextDecoder("utf-8", { fatal: true }).decode(bytes));
  assert.equal(profile.implementation.id, "org.ostf.sdk." + binding);
  assert.equal(profile.implementation.version, metadata.version);
  assert.ok(profile.claims.some(claim => claim.id === "wave-pcm-comparison"), "Missing signed 16/24-bit WAVE comparison declaration");
  for (const [id, family, version] of [
    ["core-song-metadata-to-lite", "OSTF", "5.4.0"],
    ["project-song-metadata-to-lite", "OSTFP", "1.4.0"],
  ]) {
    const declaration = profile.claims.find(claim => claim.id === id);
    assert.deepEqual(declaration.families, [{ family, versions: [version] }]);
    assert.deepEqual(declaration.featureIds, ["org.ostf.sdk." + id + ".v1"]);
    assert.deepEqual(declaration.actions, ["convert"]);
    assert.equal(declaration.scope, "bounded");
    assert.deepEqual(profile.offers.find(offer => offer.id === id).claimIds, [id]);
  }
  installedDeclarations.push({claims: profile.claims, offers: profile.offers, dependencies: profile.dependencies});
  const filename = binding + "-implementation-profile.json";
  const path = join(work, filename);
  await writeFile(path, bytes, { flag: "wx" });
  implementationProfiles[binding] = { filename, ...await identify(path) };
}
assert.deepEqual(installedDeclarations[0], installedDeclarations[1], "Installed SDK offers disagree on scope");
const nativeInputs = Object.entries({
  probe: env.OSTF_VST3_PROBE, fixture: env.OSTF_VST3_FIXTURE,
}).filter(([, path]) => path);
const identifyNativeInputs = async () =>
  Object.fromEntries(await Promise.all(nativeInputs.map(async ([role, path]) => [role, await identify(resolve(path))])));
const nativeToolInputs = await identifyNativeInputs();
console.log("Checking isolated npm and wheel CLI entry points...");
const result = run(process.execPath, [join(root, "tools", "check_installed_sdk_clis.mjs"), installed, python, pythonTarget]);
assert.deepEqual(await identifyNativeInputs(), nativeToolInputs, "Native tool test inputs changed during verification");
for (const label of ["npm", "Python"]) {
  assert.ok(result.split(/\r?\n/u).includes(label + ": verified peer mixed-depth PCM audit (stereo versus mono)"));
  assert.ok(result.split(/\r?\n/u).includes(label + ": prepared session route, absence and invalid snapshot verified"),
    "Missing installed prepared session CLI evidence for " + label);
}
const cliLogName = "installed-cli.log";
const cliLogPath = join(work, cliLogName);
await writeFile(cliLogPath, result + "\n");
console.log(result);
const historyExample = JSON.parse(run(process.execPath, [
  join(root, "examples", "sdk", "generation_from_history.mjs"), join(installed, "dist", "index.js"),
]));
assert.equal(historyExample.changedNoteCount, 1);
assert.deepEqual(historyExample.archivedExpressionReportPaths, ["expression.json"]);
console.log("PASS Generation history example using installed npm package");
const roundtripExample = join(root, "examples", "sdk", "candidate_migration_roundtrip.mjs");
const roundtripInput = join(root, "reference", "ostf-5.4.0", "examples", "04-portable-dsp.ostfp");
const roundtrip = run(process.execPath, [roundtripExample, roundtripInput, join(installed, "dist", "index.js")]);
assert.equal(JSON.parse(roundtrip).restoration.historyId, "source");
console.log("PASS candidate migration round-trip example using installed npm package");
const sessionCheckpointLog = run(process.execPath, [
  join(root, "tools", "check_installed_session_checkpoint.mjs"), installed, python, pythonTarget,
]);
const sessionCheckpoint = JSON.parse(sessionCheckpointLog);
assert.equal(sessionCheckpoint.reorderedLifecycleDelivery, "passed");
const sessionCheckpointLogName = "installed-session-checkpoint.json";
await writeFile(join(work, sessionCheckpointLogName), sessionCheckpointLog + "\n");
console.log("PASS fixed session checkpoint exchange using both installed SDKs");

env.OSTF_TEST_INSTALLED_NPM = installed;
env.OSTF_TEST_INSTALLED_PYTHON = pythonTarget;
run(process.execPath, ["--test", join(typescript, "tests", "music-generation.test.mjs")]);
run(python, ["-I", join(pythonSource, "tests", "test_music_generation.py")]);
const phraseSequenceFiles = [
  "phrase-two-bars.ostf", "phrase-two-bars-waltz.ostf", "phrase-two-bars-six-eight.ostf",
  "phrase-routing.ostfp", "phrase-routing-waltz.ostfp", "offline-phrase.mjs", "offline-phrase.py",
  "composition-four-bars.ostf", "composition-four-bars-six-eight.ostf", "composition-with-intro.ostf",
  "composition-mixed-meter.ostf",
  "offline-phrase-sequence.mjs", "offline-phrase-sequence.py",
  "compose-offline.mjs", "compose-offline.py", "test_offline_phrase_sequence.py",
];
for (const file of phraseSequenceFiles) await cp(join(root, "examples", "sdk", file), join(npmTarget, file));
env.OSTF_TEST_NODE = process.execPath;
run(python, ["-I", join(npmTarget, "test_offline_phrase_sequence.py")]);
console.log("PASS offline Harmony and Phrase composition using both installed SDKs");
const installedTests = ["Production send IDs identify a send across the entire mixer",
  "strict Lite collapse reports actual output and bounded source-only refusals",
  "openProject reads both editions and retains the exact Score or archive",
  "packageScore creates a fresh project around the exact standalone Score",
  "Implementation Profile evidence preserves the exact report and distinguishes record types",
  "strict OSTFP collapse identifies the archive and reports separate document findings",
  "allow-loss projection records each explicitly omitted field and preserves original bytes",
  "Lite reports use the selected file locations at invocation",
  "practice chart preserves the first note timing and empty lyric phrase",
  "Lite filenames identify user locations while content selects the format",
  "SDK declares its bounded standalone Lite offer in a fresh profile",
  "offer selection keeps features, dependencies and actions inside a coherent offer",
  "authorized blob range replies reproduce fixed Efficient Exchange transfers",
  "closed full-project inventories retain every member and its original identity",
  "history-free snapshot inventories bind every active musical owner",
  "musical projections preserve shared bytes and omit only identified history",
  "candidate Source and Performance Tick durations use their own clocks and exact decimal limits",
  "candidate Source Frame duration uses the bound production audio clock",
  "authoring an Efficient Exchange proposal binds both closed snapshots and checks the declared edit",
  "Expression lane samples retain the declared source clock and bound vocabulary",
  "Expression velocity reports compute proposals and preserve unresolved conflicts",
  "bound equality claims yield fresh measured Reproducibility observations",
  "static tanh renders the declared transfer curve and stops at the first failing frame",
  "serial hard clip checks parameter limits and retains the first numerical failure",
  "serial biquad follows ordered float64 arithmetic and preserves complete frames",
  "serial inline FIR preserves tap order, channel history and execution bounds",
  "serial resource FIR uses only the explicit binary64 package binding",
  "serial WAV FIR decodes a pinned Production audio window per channel",
  "serial PCM24 FIR preserves signed width and matches equivalent PCM16",
  "serial PCM32 FIR preserves signed width and matches equivalent PCM",
  "serial Float32 FIR reads only finite samples in the selected WAV window",
  "serial PCM8 FIR removes unsigned bias and honors RIFF padding",
  "serial sample-peak limiter links channels and preserves complete frames",
  "serial compressor handles linked detection, knees and independent times",
  "serial Portable DSP renders stereo gains, reset delays, tail and partial output"];
const installedLog = run(process.execPath, ["--test", "--test-name-pattern", `^(${installedTests.join("|")})$`,
  join(typescript, "tests", "bytes.test.mjs")]);
for (const name of installedTests) assert.ok(installedLog.includes(name), "Missing installed SDK test: " + name);
run(python, ["-I", join(pythonSource, "tests", "test_bytes.py"),
  "MixerRoutingTests.test_send_ids_identify_a_send_across_the_entire_mixer",
  "ByteContractTests.test_open_project_selects_the_edition_and_preserves_original_bytes",
  "ByteContractTests.test_package_score_creates_a_fresh_project_with_exact_score_bytes",
  "ByteContractTests.test_describe_sdk_capabilities", "ByteContractTests.test_selects_only_one_coherent_offer",
  "ByteContractTests.test_candidate_decimal_clocks",
  "ByteContractTests.test_candidate_source_frame_clock",
  "ByteContractTests.test_author_efficient_proposal",
  "ByteContractTests.test_expression_source_lane",
  "ByteContractTests.test_interpret_expression_velocity",
  "ByteContractTests.test_record_equality_observation",
  "ByteContractTests.test_implementation_profile_evidence_resolves_exact_report_records",
  "ByteContractTests.test_render_portable_dsp_serial",
  "ByteContractTests.test_serial_hard_clip_parameters",
  "ByteContractTests.test_serial_biquad",
  "ByteContractTests.test_serial_inline_fir",
  "ByteContractTests.test_serial_resource_fir",
  "ByteContractTests.test_serial_wav_fir",
  "ByteContractTests.test_serial_pcm24_fir",
  "ByteContractTests.test_serial_pcm32_fir",
  "ByteContractTests.test_serial_float32_fir",
  "ByteContractTests.test_serial_pcm8_fir",
  "ByteContractTests.test_serial_limiter",
  "ByteContractTests.test_serial_compressor",
  "ByteContractTests.test_serial_tanh",
  "EfficientBlobTests.test_authorized_blob_range",
  "EfficientBlobTests.test_full_project_inventory",
  "EfficientBlobTests.test_musical_snapshot_inventory",
  "EfficientBlobTests.test_musical_snapshot_projection",
  "LiteConversionTests.test_practice_chart_cli_round_trip",
  "LiteFilenameTests.test_filenames_preserve_identity_and_content_selects_format",
  "LiteCollapseReportTests.test_strict_report_and_bounded_refusals",
  "LiteWrapperAndProjectionTests.test_wrapper_reports_archive_identity_and_separate_document_findings"]);
console.log("PASS strict Core and OSTFP Lite refusal reports against isolated npm and wheel");
console.log("PASS capability snapshots and coherent offer selection against isolated npm and wheel");
console.log(run(process.execPath, ["--test", join(typescript, "tests", "tool-negotiation.test.mjs")]));
run(python, ["-I", "-m", "unittest", "discover", "-s", join(pythonSource, "tests"), "-p", "test_tool_negotiation.py"]);
console.log("PASS OSTF Tools editing tests against both installed SDKs");
env.OSTF_TEST_PYTHON = python;
const audioModelLog = run(process.execPath, ["--test",
  "--test-name-pattern", "^draft Audio Model checks bound source identity and frame limits$",
  join(typescript, "tests", "bytes.test.mjs")]);
assert.ok(audioModelLog.includes("Audio Model CLI verified both STFT diagnostics, deferred Render and input preservation"),
  "Missing installed Audio Model audit CLI evidence");
const audioModelLogName = "installed-audio-model.log";
const audioModelLogPath = join(work, audioModelLogName);
await writeFile(audioModelLogPath, audioModelLog + "\n");
console.log(audioModelLog);
console.log("PASS candidate Render migration and replay against both installed converter CLIs");
console.log(run(process.execPath, ["--test",
  "--test-name-pattern", "^Special Tracks resolves scoped lyrics, vocal and chorus targets$",
  join(typescript, "tests", "bytes.test.mjs")]));
console.log("PASS candidate vocal references and PCM round trip against both installed SDKs");

let candidateSchemaFiles;
let candidateRoundTripFixture;
let candidatePublicLayoutCatalog;
let candidatePublicLayoutReplay;
let candidateConformanceLog;
if (validatedSchemas) {
  console.log(run(process.execPath, [join(root, "tools", "check_native_draft_schemas.mjs"), validatedSchemas,
    resolve(ajv), python, installed, pythonTarget]));
  const { wireVersions } = JSON.parse(await readFile(schemaCatalog, "utf8"));
  assert.ok(wireVersions, "Missing draft wire versions in the audited catalog");
  testedDraftWireVersions = wireVersions;
  const candidateSchemas = join(work, "candidate-schemas");
  console.log(run(process.execPath, [join(root, "tools", "build_native_draft_schemas.mjs"), candidateSchemas, "--candidate-rebind"]));
  candidateSchemaFiles = await identifySchemaFiles(candidateSchemas);
  const publicLayout = join(work, "candidate-public-layout");
  console.log(run(process.execPath, [join(root, "tools", "build_native_draft_schemas.mjs"), publicLayout, "--candidate-public-layout"]));
  console.log("Checking candidate schemas and packaged normative sources...");
  const candidateOutput = run(process.execPath, [join(root, "tools", "check_native_candidate_schemas.mjs"), candidateSchemas,
    resolve(ajv), python, installed, pythonTarget, publicLayout]);
  console.log(candidateOutput);
  const logName = "candidate-conformance.log";
  const logPath = join(work, logName);
  await writeFile(logPath, candidateOutput + "\n", { flag: "wx" });
  candidateConformanceLog = { filename: logName, ...await identify(logPath) };
  assert.deepEqual(await identifySchemaFiles(candidateSchemas), candidateSchemaFiles, "Candidate schema snapshot changed during the checks");
  const publicLayoutCheck = run(process.execPath, [join(root, "tools", "check_public_schema_layout.mjs"), publicLayout, resolve(ajv)]);
  assert.match(publicLayoutCheck, /^Verified and compiled [1-9]\d* staged public layout schemas\.$/u,
    "The public schema layout compiler must report its result");
  console.log(publicLayoutCheck);
  candidatePublicLayoutCatalog = await identify(join(publicLayout, "public-schema-catalog.json"));
  const replayLayout = join(work, "candidate-public-layout-replay");
  run(process.execPath, [join(root, "tools", "build_native_draft_schemas.mjs"), replayLayout, "--candidate-public-layout"]);
  const replayCatalog = await readFile(join(replayLayout, "public-schema-catalog.json"));
  assert.deepEqual(replayCatalog, await readFile(join(publicLayout, "public-schema-catalog.json")),
    "Candidate public layout catalog must regenerate with exact bytes");
  await verifyPublicSchemaLayout(replayLayout, replayCatalog, { matchCheckout: true });
  candidatePublicLayoutReplay = candidatePublicLayoutCatalog;
  console.log("Verified byte-identical regeneration of the candidate public layout and normative sources.");
  console.log("Checking installed SDK Score and OSTFP round trips...");
  const acceptance = join(work, "candidate-roundtrip-fixture");
  console.log(run(process.execPath, [join(root, "examples", "sdk", "prepare_candidate_roundtrip_fixture.mjs"),
    acceptance, join(installed, "dist", "index.js")]));
  const expected = JSON.parse(await readFile(join(acceptance, "expected.json"), "utf8"));
  const archive = await identify(join(acceptance, "portable-dsp.candidate.ostfp"));
  assert.deepEqual(expected.candidate, { filename: "portable-dsp.candidate.ostfp", ...archive });
  const standaloneScore = await identify(join(acceptance, "portable-dsp.candidate.ostf"));
  assert.deepEqual(expected.standaloneScore, { filename: "portable-dsp.candidate.ostf", ...standaloneScore });
  const expectedPath = join(acceptance, "expected.json");
  const converter = join(installed, "bin", "ostf-convert.mjs");
  const checker = join(root, "examples", "sdk", "check_candidate_score_roundtrip.mjs");
  const title = "Candidate SDK round-trip control";
  const editedPackage = join(work, "candidate-control.ostfp");
  const editedScore = join(work, "candidate-control.ostf");
  run(process.execPath, [converter, "set-candidate-score-title", join(acceptance, expected.candidate.filename), title, editedPackage]);
  run(process.execPath, [converter, "set-candidate-core-title", join(acceptance, expected.standaloneScore.filename), title, editedScore]);
  const sdkEntry = join(installed, "dist", "index.js");
  const packageCheck = JSON.parse(run(process.execPath, [checker, expectedPath, editedPackage, title, sdkEntry]));
  const scoreCheck = JSON.parse(run(process.execPath, [checker, expectedPath, editedScore, title, sdkEntry]));
  assert.deepEqual(packageCheck.restoredSource, expected.restoredSource);
  assert.deepEqual(packageCheck.score, scoreCheck.saved);
  const subtitle = "受入確認の副題";
  const subtitledPackage = join(work, "candidate-control-subtitle.ostfp");
  const subtitledScore = join(work, "candidate-control-subtitle.ostf");
  run(process.execPath, [converter, "set-candidate-score-subtitle", editedPackage, subtitle, subtitledPackage]);
  run(process.execPath, [converter, "set-candidate-core-subtitle", editedScore, subtitle, subtitledScore]);
  const checkSubtitle = path => JSON.parse(run(process.execPath,
    [checker, expectedPath, path, title, sdkEntry, "--subtitle", subtitle]));
  const packageSubtitleCheck = checkSubtitle(subtitledPackage);
  const scoreSubtitleCheck = checkSubtitle(subtitledScore);
  assert.equal(packageSubtitleCheck.subtitle, subtitle);
  assert.equal(scoreSubtitleCheck.subtitle, subtitle);
  assert.deepEqual(packageSubtitleCheck.restoredSource, expected.restoredSource);
  assert.deepEqual(packageSubtitleCheck.score, scoreSubtitleCheck.saved);
  const subtitleOnlyPackage = join(work, "candidate-control-subtitle-only.ostfp");
  const subtitleOnlyScore = join(work, "candidate-control-subtitle-only.ostf");
  const originalScore = join(acceptance, expected.standaloneScore.filename);
  const originalTitle = JSON.parse(await readFile(originalScore, "utf8")).song.title;
  run(process.execPath, [converter, "set-candidate-score-subtitle", join(acceptance, expected.candidate.filename), subtitle, subtitleOnlyPackage]);
  run(process.execPath, [converter, "set-candidate-core-subtitle", originalScore, subtitle, subtitleOnlyScore]);
  const checkSubtitleOnly = path => JSON.parse(run(process.execPath,
    [checker, expectedPath, path, originalTitle, sdkEntry, "--subtitle", subtitle]));
  const packageSubtitleOnlyCheck = checkSubtitleOnly(subtitleOnlyPackage);
  const scoreSubtitleOnlyCheck = checkSubtitleOnly(subtitleOnlyScore);
  assert.deepEqual(packageSubtitleOnlyCheck.restoredSource, expected.restoredSource);
  assert.deepEqual(packageSubtitleOnlyCheck.score, scoreSubtitleOnlyCheck.saved);
  const publicSchemas = await verifyPublicSchemaLayout(publicLayout);
  const { default: Ajv2020 } = await import(pathToFileURL(resolve(ajv)));
  const validator = new Ajv2020({ strict: false, validateFormats: false });
  for (const { schema } of publicSchemas.values()) validator.addSchema(schema);
  const { namespace } = JSON.parse(await readFile(join(publicLayout, "public-schema-catalog.json")));
  const { ByteSequence, inspectNativeOstfpCandidate } = await import(pathToFileURL(sdkEntry));
  const { writeStoredOstfp } = await import(pathToFileURL(join(installed, "dist", "zip.js")));
  const { limits } = await import(pathToFileURL(join(installed, "bin", "cli-input.mjs")));
  const validate = (name, bytes, label) => {
    const check = validator.getSchema(new URL(`${name}.schema.json`, namespace).href);
    assert.ok(check, `Missing public schema: ${name}`);
    assert.ok(check(JSON.parse(Buffer.from(bytes))), `${label}: ${validator.errorsText(check.errors)}`);
  };
  for (const [packagePath, scorePath] of [
    [join(acceptance, expected.candidate.filename), join(acceptance, expected.standaloneScore.filename)],
    [editedPackage, editedScore],
    [subtitledPackage, subtitledScore],
    [subtitleOnlyPackage, subtitleOnlyScore],
  ]) {
    validate("core", await readFile(scorePath), scorePath);
    const project = await inspectNativeOstfpCandidate(await readFile(packagePath), limits);
    const manifestBytes = project.readMember("manifest.json").copyBytes();
    validate("ostfp-manifest", manifestBytes, packagePath);
    validate("core", project.score.original.copyBytes(), `${packagePath}: Score`);
    const manifest = JSON.parse(Buffer.from(manifestBytes));
    const documentSchemas = { productionSession: "production", dsp: "portable-dsp" };
    // Optional supplements are already inspected by the candidate reader.
    const activeDocuments = manifest.documents.filter(({ role }) => role !== "supplement");
    assert.deepEqual(activeDocuments.map(({ role }) => role).sort(), Object.keys(documentSchemas).sort());
    for (const { role, path } of activeDocuments) {
      validate(documentSchemas[role], project.readMember(path).copyBytes(), `${packagePath}: ${path}`);
    }
  }
  const edited = await inspectNativeOstfpCandidate(await readFile(editedPackage), limits);
  const readJson = path => JSON.parse(Buffer.from(edited.readMember(path).copyBytes()));
  const originalManifest = readJson("manifest.json");
  const productionPath = originalManifest.documents.find(({ role }) => role === "productionSession").path;
  const dspPath = originalManifest.documents.find(({ role }) => role === "dsp").path;
  const encode = value => ByteSequence.capture(Buffer.from(JSON.stringify(value)), limits.maxExpandedBytes);
  const production = readJson(productionPath);
  production.channels[0].gainDb -= 1;
  const changedProduction = encode(production);
  const changedDsp = encode({ ...readJson(dspPath), productionSha256: (await changedProduction.identify()).sha256 });
  const replacements = new Map([[productionPath, changedProduction], [dspPath, changedDsp]]);
  const changedManifest = structuredClone(originalManifest);
  for (const document of changedManifest.documents) {
    const replacement = replacements.get(document.path);
    if (replacement) document.sha256 = (await replacement.identify()).sha256;
  }
  const corePaths = new Set(["mimetype", "manifest.json", edited.scorePath]);
  for (const [name, manifest, members, diagnostic] of [
    ["manifest", { ...originalManifest, title: "Unexpected package title" }, new Map(), /Preserved Manifest outside rebound digests/u],
    ["production", changedManifest, replacements, /Preserved companion outside rebound digests/u],
  ]) {
    const trailing = edited.memberPaths.filter(path => !corePaths.has(path)).map(path => [path, members.get(path) ?? edited.readMember(path)]);
    const invalidEdit = writeStoredOstfp(edited.scorePath, edited.readMember("mimetype"), encode(manifest), edited.score.original, trailing, limits);
    await inspectNativeOstfpCandidate(invalidEdit.copyBytes(), limits);
    const path = join(work, `candidate-rejected-${name}.ostfp`);
    await writeFile(path, invalidEdit.copyBytes(), { flag: "wx" });
    const rejected = spawnSync(process.execPath, [checker, expectedPath, path, title, sdkEntry],
      { cwd: root, env, encoding: "utf8", timeout: processTimeoutMs });
    assert.equal(rejected.status, 1, rejected.error?.message ?? rejected.stderr);
    assert.match(rejected.stderr, diagnostic);
  }
  console.log("PASS Candidate round-trip checker on SDK-generated standalone and packaged Scores");
  candidateRoundTripFixture = { archive, standaloneScore, expected: await identify(expectedPath),
    sdkControlChecks: "passed", sdkSubtitleControlChecks: "passed", sdkSubtitleOnlyControlChecks: "passed",
    sdkUnexpectedChangesRejected: "passed", publicSchemaChecks: "passed" };
}

async function identify(path) {
  const contents = await readFile(path);
  return { byteLength: contents.byteLength, sha256: createHash("sha256").update(contents).digest("hex") };
}
async function identifySchemaFiles(directory) {
  const names = (await readdir(directory)).sort();
  return Promise.all(names.map(async filename => ({ filename, ...await identify(join(directory, filename)) })));
}
const verification = {
  distributionReportVersion: 2,
  sdkVersion: metadata.version,
  implementationProfiles,
  sourceCheckout: { started: sourceCheckoutStarted, finished: observeSourceCheckout() },
  nodeVersion: process.version, typescriptVersion, pythonVersion, setuptoolsVersion,
  npmArchive: await identify(tarball), pythonWheel: await identify(wheel), installedCliSmoke: "passed",
  standaloneResources, installedExchangePeers: exchangePeers, installedHardClip, tanhExamples, tanhMeasurement, pcmDepthExamples, packagedPcmDepthExamples, refusedProjection,
  installedCliLog: { filename: cliLogName, ...await identify(cliLogPath) },
  installedPreparedSessionRouteCli: "passed",
  nativeToolInputs,
  installedToolsEditingTests: "passed",
  installedStrictLiteReports: "passed",
  installedCandidateRenderCliChecks: "passed",
  installedAudioModelLog: { filename: audioModelLogName, ...await identify(audioModelLogPath) },
  installedGenerationHistoryExample: historyExample,
  installedSessionCheckpointInterop: sessionCheckpoint,
  installedSessionCheckpointLog: { filename: sessionCheckpointLogName,
    ...await identify(join(work, sessionCheckpointLogName)) },
  installedDraftSchemaAndSdkChecks: validatedSchemas ? "passed" : "not-run",
  installedCandidateSchemaAndSdkChecks: validatedSchemas ? "passed" : "not-run",
  candidateSchemaFiles: candidateSchemaFiles ?? null,
  candidatePublicLayoutCatalog: candidatePublicLayoutCatalog ?? null,
  candidatePublicLayoutReplay: candidatePublicLayoutReplay ?? null,
  candidateConformanceLog: candidateConformanceLog ?? null,
  candidateRoundTripFixture: candidateRoundTripFixture ?? null,
  testedDraftWireVersions: testedDraftWireVersions ?? null,
  draftSchemaCatalog: schemaCatalog ? { filename: "schema-audit.json", ...await identify(schemaCatalog) } : null,
};
await writeFile(join(work, "verification.json"), JSON.stringify(verification, null, 2) + "\n");
console.log(work);
