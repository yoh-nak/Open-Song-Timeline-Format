import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import { cp, mkdir, mkdtemp, readFile, readdir, writeFile } from "node:fs/promises";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { verifyPublicSchemaLayout } from "./check_public_schema_layout.mjs";
import { liteOutcomeFiles, verifyLiteConversionOutcomes } from "./verify_lite_conversion_outcomes.mjs";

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
const { musicXmlConversion } = JSON.parse(await readFile(join(root, "sdk", "SCOPE.json"), "utf8"));
const tempoFeature = musicXmlConversion.operations.openingTempo.implementationProfileFeatureId;
assert.ok(tempoFeature, "Missing the MusicXML opening tempo feature in SDK scope");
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
const runtimePlatform = {
  node: { platform: process.platform, architecture: process.arch },
  python: JSON.parse(run(python, ["-I", "-c", [
    "import json, platform, struct, sys, sysconfig",
    "architecture = sysconfig.get_platform() if sys.platform == 'win32' else platform.machine()",
    "print(json.dumps({'platform': sys.platform, 'architecture': architecture, 'pointerBits': struct.calcsize('P') * 8}))",
  ].join("\n")])),
};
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
const npmLock = JSON.parse(await readFile(join(typescript, "package-lock.json"), "utf8"));
const runtimeArchiveDirectory = join(work, "npm-runtime-dependencies");
await mkdir(runtimeArchiveDirectory);
const runtimeArchives = [];
for (const [path, entry] of Object.entries(npmLock.packages)) {
  if (!path.startsWith("node_modules/") || entry.dev) continue;
  const dependency = join(typescript, path);
  const dependencyMetadata = JSON.parse(await readFile(join(dependency, "package.json"), "utf8"));
  assert.equal(dependencyMetadata.version, entry.version, "Install npm dependencies from the SDK lockfile first");
  const [packed] = JSON.parse(npm(["pack", dependency, "--pack-destination", runtimeArchiveDirectory,
    "--ignore-scripts", "--json"]));
  runtimeArchives.push(join(runtimeArchiveDirectory, packed.filename));
}
npm(["install", "--prefix", npmTarget, "--offline", "--ignore-scripts", "--no-save", "--no-audit", "--no-fund",
  tarball, ...runtimeArchives]);
pip(["wheel", "--no-build-isolation", "--no-deps", "--no-index", "--wheel-dir", work, pythonSource]);
const [wheelFile] = (await readdir(work)).filter(path => path.endsWith(".whl"));
assert.ok(wheelFile, "Python build did not emit a wheel");
const wheel = join(work, wheelFile);
run(python, ["-I", join(root, "tools", "inspect_sdk_package_metadata.py"),
  "--verify-install-instructions", tarball, wheel]);
const distributionNotices = JSON.parse(run(python, ["-I", join(root, "tools", "inspect_sdk_package_metadata.py"),
  "--verify-distribution-notices", tarball, wheel]));
console.log("Verified SDK distribution licenses and third-party notices.");
pip(["install", "--no-index", "--no-deps", "--target", pythonTarget, wheel]);
const installed = join(npmTarget, "node_modules", metadata.name);
console.log(run(process.execPath, [join(root, "tools", "check_installed_sdk_api_groups.mjs"),
  compiler, python, npmTarget, pythonTarget]));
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
for (const file of ["render-inline-fir.mjs", "serial-inline-fir.ostfp"]) {
  await cp(join(clipExamples, file), join(npmTarget, file));
}
const firOutputs = [
  run(process.execPath, [join(npmTarget, "render-inline-fir.mjs")]),
  run(python, ["-I", "-c", "import runpy,sys; sys.path.insert(0,sys.argv.pop(1)); runpy.run_path(sys.argv.pop(1))",
    pythonTarget, join(clipExamples, "render-inline-fir.py")]),
];
for (const output of firOutputs) assert.deepEqual(JSON.parse(output), [0.5, 0.25, -0.125]);
console.log("PASS installed Rendering imports reproduce the FIR impulse response");
const musicXmlExamples = join(clipExamples, "musicxml-playback");
const tempoTypeExample = join(npmTarget, "tempo-conversion.types.mts");
await cp(join(musicXmlExamples, "tempo-conversion.types.mts"), tempoTypeExample);
run(process.execPath, [compiler, "--strict", "--exactOptionalPropertyTypes", "--noEmit", "--module", "NodeNext",
  "--target", "ES2022", tempoTypeExample]);
const tempoCaseLogName = "musicxml-tempo-conversion-cases.json";
const tempoCases = join(work, tempoCaseLogName);
const repeatCaseLogName = "musicxml-repeat-conversion-cases.json";
const repeatCases = join(work, repeatCaseLogName);
console.log(run(process.execPath, [join(root, "tools", "check_installed_musicxml.mjs"),
  installed, python, pythonTarget, work]));
console.log(run(process.execPath, [join(root, "tools", "check_musicxml_tempo_range.mjs"),
  installed, python, pythonTarget]));
run(python, ["-I", "-c",
  "import runpy, sys; sys.path.insert(0, sys.argv[1]); sys.argv = sys.argv[2:]; runpy.run_path(sys.argv[0], run_name='__main__')",
  pythonTarget, join(root, "sdk", "python", "tests", "test_musicxml_export.py")]);
console.log("PASS installed Python MusicXML import/export, piano and note gate replay");
console.log(run(process.execPath, [join(root, "tools", "check_notation_melody.mjs"),
  installed, python, pythonTarget]));
console.log(run(process.execPath, [join(root, "tools", "check_notation_voices.mjs"),
  installed, python, pythonTarget]));
console.log(run(process.execPath, [join(root, "tools", "check_serial_dsp.mjs"),
  installed, python, pythonTarget]));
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
const liteOutcomeLogs = {
  javascript: run(process.execPath, [join(liteProjectionDir, "result.mjs")]),
  python: run(python, ["-I", "-c", "import runpy,sys; sys.path.insert(0,sys.argv[1]); runpy.run_path(sys.argv[2])",
    pythonTarget, join(liteProjectionDir, "result.py")]),
};
verifyLiteConversionOutcomes(JSON.parse(liteOutcomeLogs.javascript), JSON.parse(liteOutcomeLogs.python),
  await readFile(join(liteProjectionDir, "rehearsal.ostf")), await readFile(join(liteProjectionDir, "rehearsal.ostfp")));
const installedLiteOutcomeLogs = {};
for (const [language, filename] of Object.entries(liteOutcomeFiles)) {
  const path = join(work, filename);
  await writeFile(path, liteOutcomeLogs[language] + "\n");
  installedLiteOutcomeLogs[language] = { filename, ...await identify(path) };
}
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
const instrumentRecallLogName = "installed-instrument-recall.json";
const instrumentRecallLog = join(work, instrumentRecallLogName);
const instrumentRecall = run(python, ["-I", "-B", join(root, "tools", "check_instrument_recall_acceptance.py"),
  process.execPath, installed, pythonTarget, work, metadata.version]);
await writeFile(instrumentRecallLog, instrumentRecall);
console.log("Verified synthetic independent-host instrument recall with the installed SDKs.");
const { describeCapabilities, checkImplementationOffer } = await import(pathToFileURL(join(installed, "dist", "index.js")));
const installedNpm = JSON.parse(await readFile(join(installed, "package.json"), "utf8"));
assert.equal(installedNpm.name, metadata.name, "Installed npm package name");
assert.equal(installedNpm.version, metadata.version, "Installed npm package version");
const installedPython = JSON.parse(run(python, ["-I", "-c", [
  "import base64,json,sys,tomllib", "from pathlib import Path", "from importlib import metadata",
  "sys.path.insert(0,sys.argv[1])",
  "import ostf_sdk",
  "from ostf_sdk import __version__, SDK_VERSION, check_implementation_offer, describe_capabilities",
  "project = tomllib.loads(Path(sys.argv[2]).read_text(encoding='utf-8'))",
  "distribution = metadata.distribution(project['project']['name'])",
  "target = Path(sys.argv[1]).resolve()",
  "assert Path(ostf_sdk.__file__).resolve().is_relative_to(target)",
  "assert Path(distribution.locate_file('')).resolve() == target",
  "assert distribution.version == __version__ == project['project']['version']",
  "assert SDK_VERSION == project['tool']['ostf-development']['sdk-semantic-version'] == sys.argv[3]",
  "assert callable(ostf_sdk.stage_core_midi_event_values)",
  "profile = describe_capabilities()",
  "requirement = {'module': 'notation', 'action': 'convert', 'family': 'MusicXML', 'version': '4.0', 'featureIds': [sys.argv[4]]}",
  "checked = check_implementation_offer(profile, len(profile), 'musicxml-opening-tempo', {'requirements': [requirement], 'limits': {'maxProjectBytes': 8388608}})",
  "assert checked['status'] == 'unknown' and any(f['code'] == 'bounded-claim-scope' for f in checked['findings'])",
  "oversized = check_implementation_offer(profile, len(profile), 'musicxml-opening-tempo', {'requirements': [requirement], 'limits': {'maxProjectBytes': 8388609}})",
  "assert oversized['status'] == 'unsupported' and any(f['code'] == 'limit-not-met' for f in oversized['findings'])",
  "print(json.dumps({'name': distribution.metadata['Name'], 'version': distribution.version,",
  "                  'profile': base64.b64encode(profile).decode('ascii')}))",
].join("\n"), pythonTarget, pythonProject, metadata.version, tempoFeature]));
const implementationProfiles = {};
const installedDeclarations = [];
for (const [binding, bytes] of [["typescript", describeCapabilities()], ["python", Buffer.from(installedPython.profile, "base64")]]) {
  const profile = JSON.parse(new TextDecoder("utf-8", { fatal: true }).decode(bytes));
  assert.equal(profile.implementation.id, "org.ostf.sdk." + binding);
  assert.equal(profile.implementation.version, metadata.version);
  assert.ok(profile.claims.some(claim => claim.id === "wave-pcm-comparison"), "Missing signed 16/24-bit WAVE comparison declaration");
  const tempoOfferId = "musicxml-opening-tempo";
  const tempo = profile.claims.find(claim => claim.id === tempoOfferId);
  assert.equal(tempo.module, "notation");
  assert.equal(tempo.scope, "bounded");
  assert.deepEqual(tempo.actions, ["convert"]);
  assert.deepEqual(tempo.families, [{ family: "MusicXML", versions: ["4.0"] }, { family: "OSTF", versions: ["6.0.0"] }]);
  assert.deepEqual(tempo.featureIds, [tempoFeature]);
  assert.deepEqual(tempo.limits, { maxProjectBytes: 8388608 });
  assert.match(tempo.limitations[0], /Uncompressed UTF-8 score-partwise MusicXML up to 1048576 bytes/u);
  assert.deepEqual(profile.offers.find(offer => offer.id === tempoOfferId).claimIds, [tempoOfferId]);
  const requirements = [{ module: "notation", action: "convert", family: "MusicXML", version: "4.0", featureIds: [tempoFeature] }];
  const checked = checkImplementationOffer(bytes, bytes.length, tempoOfferId, { requirements });
  assert.equal(checked.status, "unknown");
  assert.ok(checked.findings.some(finding => finding.code === "bounded-claim-scope"));
  const oversized = checkImplementationOffer(bytes, bytes.length, tempoOfferId,
    { requirements, limits: { maxProjectBytes: 8388609 } });
  assert.equal(oversized.status, "unsupported");
  assert.ok(oversized.findings.some(finding => finding.code === "limit-not-met"));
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
// The piano-roll staging preview is exported only by the Python wheel.
const [shared, pythonDeclarations] = installedDeclarations;
const expectedPython = structuredClone(shared);
const stagingId = "core-midi-value-staging";
const claimIndex = shared.claims.findIndex(row => row.id === "core-source-frame-positions");
const offerIndex = shared.offers.findIndex(row => row.id === "core-source-frame-positions");
assert.ok(claimIndex >= 0 && offerIndex >= 0);
assert.ok(!shared.claims.some(row => row.id === stagingId));
assert.ok(!shared.offers.some(row => row.id === stagingId));
expectedPython.claims.splice(claimIndex, 0, {
  id: stagingId, module: "midi", moduleVersion: "1.0.0", actions: ["edit"],
  families: [{ family: "OSTF", versions: ["6.0.0"] }],
  featureIds: ["org.ostf.sdk.core-midi-value-staging.v1"], scope: "bounded",
  limitations: ["Preview: stage CC, Program Change, pitch bend or pressure values for up to 1024 selected existing events in one standalone clip. Host reviews, commits and owns Undo."],
  dependencyIds: [], basis: "self-declared", evidence: [],
});
expectedPython.offers.splice(offerIndex, 0, { id: stagingId, claimIds: [stagingId], dependencyIds: [] });
assert.deepEqual(pythonDeclarations, expectedPython, "Unexpected installed SDK capability difference");
console.log("PASS installed MusicXML opening tempo offer and bounded matching in both SDKs");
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
assert.deepEqual(sessionCheckpoint.sqliteInterruptedWriters, {
  typescriptToPython: "passed", pythonToTypeScript: "passed",
}, "Installed SQLite checkpoint recovery after writer exit");
const sessionCheckpointLogName = "installed-session-checkpoint.json";
await writeFile(join(work, sessionCheckpointLogName), sessionCheckpointLog + "\n");
console.log("PASS fixed session checkpoint exchange using both installed SDKs");

env.OSTF_TEST_INSTALLED_NPM = installed;
env.OSTF_TEST_INSTALLED_PYTHON = pythonTarget;
const syncExample = join(root, "examples", "sdk", "tools-editing");
const jsSync = run(process.execPath, [join(syncExample, "project-sync.mjs")]);
const pythonSync = run(python, ["-B", join(syncExample, "project_sync.py")]);
const syncReport = JSON.parse(jsSync);
assert.deepEqual(syncReport, JSON.parse(pythonSync), "Installed Project Sync edit and Undo outcomes");
assert.deepEqual(syncReport.grantReplacement, {
  revision: 3, retiredWrite: "SDK.STALE_ARTIFACT", readOnlyWrite: "SDK.INVALID_ARGUMENT", redoRevision: 4,
}, "Installed Project Sync grant replacement and preserved Redo");
console.log("PASS installed Project Sync grant replacement and preserved history");
run(process.execPath, ["--test", join(typescript, "tests", "music-generation.test.mjs")]);
run(python, ["-I", join(pythonSource, "tests", "test_music_generation.py")]);
const phraseSequenceFiles = [
  "phrase-two-bars.ostf", "phrase-two-bars-waltz.ostf", "phrase-two-bars-six-eight.ostf",
  "phrase-clips.ostf", "phrase-routing.ostfp", "phrase-routing-waltz.ostfp", "offline-phrase.mjs", "offline-phrase.py",
  "composition-four-bars.ostf", "composition-four-bars-six-eight.ostf", "composition-with-intro.ostf",
  "composition-mixed-meter.ostf",
  "offline-phrase-sequence.mjs", "offline-phrase-sequence.py",
  "compose-offline.mjs", "compose-offline.py", "test_offline_phrase_sequence.py",
];
for (const file of phraseSequenceFiles) await cp(join(root, "examples", "sdk", file), join(npmTarget, file));
const phraseImports = [
  run(process.execPath, [join(npmTarget, "offline-phrase.mjs"), "--waltz"]),
  run(python, ["-I", "-c", "import runpy,sys; sys.path.insert(0,sys.argv[1]); sys.argv=sys.argv[2:]; runpy.run_path(sys.argv[0])",
    pythonTarget, join(npmTarget, "offline-phrase.py"), "--waltz"]),
];
for (const output of phraseImports) {
  assert.deepEqual(output.split(/\r?\n/u), ["lead 1440 3", "bass 1440 2", "drums 1440 9"]);
}
console.log("PASS installed Generation imports create and materialize the same three-part phrase");
env.OSTF_TEST_NODE = process.execPath;
console.log(run(python, ["-B", join(root, "examples", "sdk", "tools-editing", "check_opaque_plugin_state.py")]));
run(python, ["-I", join(npmTarget, "test_offline_phrase_sequence.py")]);
console.log("PASS offline Harmony and Phrase composition using both installed SDKs");
const installedTests = ["Production send IDs identify a send across the entire mixer",
  "candidate MIDI Take Group diagnostics preserve the Score and enforce the work budget",
  "strict Lite collapse reports actual output and bounded source-only refusals",
  "openProject reads both editions and retains the exact Score or archive",
  "packageScore creates a fresh project around the exact standalone Score",
  "candidate Score metadata edits retain exact opaque Manifest decimals",
  "OSTFP host inventory and supplied assets tolerate exact opaque Manifest decimals",
  "Implementation Profile evidence preserves the exact report and distinguishes record types",
  "strict OSTFP collapse identifies the archive and reports separate document findings",
  "installed Lite conversion and package validation enforce edition and precision boundaries",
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
  "Core source frames use original decimal tempo and round ties to even",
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
  "ByteContractTests.test_ostfp_inspection_accepts_published_constructor_arguments",
  "ByteContractTests.test_open_project_selects_the_edition_and_preserves_original_bytes",
  "ByteContractTests.test_candidate_midi_take_selection",
  "ByteContractTests.test_package_score_creates_a_fresh_project_with_exact_score_bytes",
  "CandidateMetadataPrecisionTests.test_candidate_score_metadata_edits_retain_exact_opaque_manifest_decimals",
  "HostInventoryPrecisionTests.test_host_inventory_and_supplied_assets_tolerate_exact_opaque_manifest_decimals",
  "ByteContractTests.test_describe_sdk_capabilities", "ByteContractTests.test_selects_only_one_coherent_offer",
  "ByteContractTests.test_candidate_decimal_clocks",
  "ByteContractTests.test_candidate_source_frame_clock",
  "ByteContractTests.test_core_source_frames_keep_decimal_tempo_and_round_ties_to_even",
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
  "LiteWrapperAndProjectionTests.test_wrapper_reports_archive_identity_and_separate_document_findings",
  "LiteWrapperAndProjectionTests.test_conversion_and_validation_edition_and_precision_boundaries"]);
console.log("PASS Lite conversion reports and edition and precision boundaries against isolated npm and wheel");
console.log("PASS capability snapshots and coherent offer selection against isolated npm and wheel");
for (const feature of ["negotiation", "parameter-catalog", "global-batch"]) {
  console.log(run(process.execPath, ["--test", join(typescript, "tests", "tool-" + feature + ".test.mjs")]));
  run(python, ["-I", "-m", "unittest", "discover", "-s", join(pythonSource, "tests"),
    "-p", "test_tool_" + feature.replaceAll("-", "_") + ".py"]);
}
run(python, ["-B", join(syncExample, "test_preflight_project_edit.py"),
  "ProjectEditPreflightTests.test_reference_host_commits_reviewed_recovery_reopens_and_undoes"]);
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
  const musicXmlOutcomes = JSON.parse(await readFile(tempoCases, "utf8"));
  const savedTempo = musicXmlOutcomes.find(row => row.case === "reuse-saved-playback-tempo");
  assert.ok(savedTempo, "Missing MusicXML case with a saved opening tempo");
  validate("core", Buffer.from(savedTempo.baseBytes, "base64"), savedTempo.case + " input");
  for (const { case: label, candidateBytes } of musicXmlOutcomes) {
    if (candidateBytes !== null) validate("core", Buffer.from(candidateBytes, "base64"), label + " output");
  }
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
  installedPackages: {
    typescript: { name: installedNpm.name, version: installedNpm.version },
    python: { name: installedPython.name, version: installedPython.version },
  },
  implementationProfiles,
  sourceCheckout: { started: sourceCheckoutStarted, finished: observeSourceCheckout() },
  runtimePlatform,
  nodeVersion: process.version, typescriptVersion, pythonVersion, setuptoolsVersion,
  npmArchive: await identify(tarball), pythonWheel: await identify(wheel), installedCliSmoke: "passed",
  distributionNotices,
  standaloneResources, installedExchangePeers: exchangePeers, installedHardClip, tanhExamples, tanhMeasurement, pcmDepthExamples, packagedPcmDepthExamples, refusedProjection,
  installedCliLog: { filename: cliLogName, ...await identify(cliLogPath) },
  installedPreparedSessionRouteCli: "passed",
  nativeToolInputs,
  installedToolsEditingTests: "passed",
  installedReviewedOstfpEditing: "passed",
  installedInstrumentRecall: { filename: instrumentRecallLogName, ...await identify(instrumentRecallLog) },
  installedStrictLiteReports: "passed",
  installedLiteOutcomeLogs,
  installedMusicXmlTempoCases: { filename: tempoCaseLogName, ...await identify(tempoCases) },
  installedMusicXmlRepeatCases: { filename: repeatCaseLogName, ...await identify(repeatCases) },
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
