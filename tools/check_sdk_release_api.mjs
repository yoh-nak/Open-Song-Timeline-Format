import assert from "node:assert/strict";
import { execFileSync, spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import { mkdir, mkdtemp, readFile, readdir, rm, symlink, writeFile } from "node:fs/promises";
import { tmpdir } from "node:os";
import { basename, dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { readTypeScriptExports } from "./read_typescript_export_declarations.mjs";
import { buildStabilityApiInventory } from "./sdk_stability_api_inventory.mjs";

const [compiler, python, receiptPath, assetDirectory, npmPackage, pythonSite, releasedNpmPackage, distributionDirectory, ...rest] = process.argv.slice(2);
if (!pythonSite || rest.length) {
  console.error("Usage: node tools/check_sdk_release_api.mjs TYPESCRIPT_JS PYTHON RELEASE_RECEIPT ASSETS INSTALLED_NPM_PACKAGE INSTALLED_PYTHON_SITE [RELEASED_INSTALLED_NPM_PACKAGE [CANDIDATE_DISTRIBUTION_DIRECTORY]]");
  process.exit(2);
}

const ts = (await import(pathToFileURL(resolve(compiler)))).default;
const receipt = JSON.parse(await readFile(receiptPath, "utf8"));
const packageInspector = fileURLToPath(new URL("./inspect_sdk_package_metadata.py", import.meta.url));
const { sdkOneStabilityProposal } = JSON.parse(await readFile(new URL("../sdk/SCOPE.json", import.meta.url)));
const stabilityBaseline = JSON.parse(await readFile(new URL("../" + sdkOneStabilityProposal.baselineReceipt, import.meta.url)));
const stability = receipt.sdkVersion === stabilityBaseline.sdkVersion && receipt.sourceCommit === stabilityBaseline.sourceCommit
  ? sdkOneStabilityProposal : undefined;

async function releasedAsset(suffix) {
  const matches = Object.keys(receipt.assets).filter(name => name.endsWith(suffix));
  assert.equal(matches.length, 1, "Expected one released " + suffix + " in the receipt");
  const [name] = matches;
  assert.equal(basename(name), name, "Invalid receipt asset name");
  const bytes = await readFile(join(assetDirectory, name));
  const { byteLength, sha256 } = receipt.assets[name];
  assert.equal(bytes.length, byteLength, "Released asset size: " + name);
  assert.equal(createHash("sha256").update(bytes).digest("hex"), sha256, "Released asset SHA-256: " + name);
  return { name, bytes };
}

async function identifyCandidateDistribution(directory, installedNpm, installedPython) {
  const report = JSON.parse(await readFile(join(directory, "verification.json")));
  const source = report.sourceCheckout?.finished;
  assert.match(source?.commit ?? "", /^(?:[a-f0-9]{40}|[a-f0-9]{64})$/u, "Candidate distribution commit");
  assert.deepEqual(source, { commit: source.commit, clean: true }, "Candidate distribution source checkout");
  assert.deepEqual(report.sourceCheckout.started, source, "Candidate distribution checkout changed during build");
  const files = await readdir(directory);
  const archives = [".tgz", ".whl"].map(extension => {
    const matches = files.filter(file => file.endsWith(extension));
    assert.equal(matches.length, 1, "Candidate distribution must contain one " + extension);
    return resolve(directory, matches[0]);
  });
  const identity = JSON.parse(execFileSync(resolve(python), ["-I", packageInspector, "--verify-installed",
    ...archives, installedNpm, resolve(installedPython)], { encoding: "utf8", timeout: 30000 }));
  assert.deepEqual(identity, { npmArchive: report.npmArchive, pythonWheel: report.pythonWheel },
    "Candidate installations differ from the distribution report");
  return { sourceCommit: source.commit, ...identity };
}

function readPythonSurface(location, version, groupNames) {
  const entries = JSON.parse(execFileSync(resolve(python), ["-I", "-S", "-c", [
    "import importlib, importlib.util, inspect, json, sys",
    "from pathlib import Path",
    "location = Path(sys.argv[1]).resolve()",
    "sys.path.insert(0, str(location))",
    "import ostf_sdk",
    "assert Path(ostf_sdk.__file__).resolve().is_relative_to(location)",
    "assert ostf_sdk.__version__ == sys.argv[2], 'Python SDK version differs from the expected version'",
    "assert len(set(ostf_sdk.__all__)) == len(ostf_sdk.__all__)",
    "package_module = sys.modules.get('ostf_sdk._package')",
    "absent = getattr(package_module, '_ABSENT', inspect.Parameter.empty)",
    "def stable_default(value):",
    "    if absent is not inspect.Parameter.empty and value is absent:",
    "        return ['sdkSentinel', 'ostf_sdk._package._ABSENT']",
    "    if type(value) in (type(None), bool, int, float, str, bytes):",
    "        return [type(value).__name__, repr(value)]",
    "    if type(value) is tuple:",
    "        items = [stable_default(item) for item in value]",
    "        if all(item is not None for item in items):",
    "            return ['tuple', items]",
    "    return None",
    "def parameters(value, *, skip_receiver=False):",
    "    try:",
    "        signature = inspect.signature(value)",
    "    except (TypeError, ValueError):",
    "        return None",
    "    params = list(signature.parameters.values())",
    "    if skip_receiver and params and params[0].kind in (inspect.Parameter.POSITIONAL_ONLY, inspect.Parameter.POSITIONAL_OR_KEYWORD):",
    "        params = params[1:]",
    "    return [{'name': p.name, 'kind': p.kind.name, 'required': p.default is p.empty,",
    "             'stableDefault': stable_default(p.default)}",
    "            for p in params]",
    "def public_methods(module):",
    "    methods = {}",
    "    for name in module.__all__:",
    "        value = getattr(module, name)",
    "        if not inspect.isclass(value):",
    "            continue",
    "        members = {key: member for base in reversed(value.__mro__) for key, member in vars(base).items()}",
    "        for key, member in members.items():",
    "            if key.startswith('_'):",
    "                continue",
    "            if isinstance(member, (staticmethod, classmethod)):",
    "                function = member.__func__",
    "                kind = 'static' if isinstance(member, staticmethod) else 'class'",
    "            else:",
    "                function, kind = member, 'instance'",
    "            if inspect.isfunction(function) and (function.__module__ or '').split('.')[0] == 'ostf_sdk':",
    "                qualified = f'{module.__name__}.{name}.{key}'",
    "                methods[qualified] = {'kind': kind, 'parameters': parameters(function, skip_receiver=kind != 'static')}",
    "    return methods",
    "root = {name: parameters(getattr(ostf_sdk, name)) for name in ostf_sdk.__all__}",
    "groups = {}",
    "methods = public_methods(ostf_sdk)",
    "for name in sys.argv[3:]:",
    "    qualified = 'ostf_sdk.' + name",
    "    if importlib.util.find_spec(qualified) is None:",
    "        continue",
    "    group = importlib.import_module(qualified)",
    "    assert Path(group.__file__).resolve().is_relative_to(location), qualified",
    "    assert len(set(group.__all__)) == len(group.__all__), qualified",
    "    groups[name] = {key: parameters(getattr(group, key)) for key in group.__all__}",
    "    methods.update(public_methods(group))",
    "print(json.dumps({'root': root, 'groups': groups, 'methods': methods}))",
  ].join("\n"), resolve(location), version, ...groupNames], { encoding: "utf8", timeout: 30000 }));
  assert.ok(Object.keys(entries.root).length, "Expected Python public names");
  return entries;
}

function checkPythonParameters(before, after) {
  const isPositional = p => p.kind === "POSITIONAL_ONLY" || p.kind === "POSITIONAL_OR_KEYWORD";
  let checked = 0;
  let defaultsChecked = 0;
  const unverifiedDefaults = [];
  const uninspectable = [];
  const changed = [];
  for (const [name, previous] of Object.entries(before)) {
    if (!Object.hasOwn(after, name)) continue;
    if (previous === null) {
      uninspectable.push(name);
      continue;
    }
    checked++;
    const next = after[name];
    if (next === null) {
      changed.push(name + ": signature unavailable");
      continue;
    }
    const nextPositionals = next.filter(isPositional);
    const nextByName = new Map(next.map(p => [p.name, p]));
    const matched = new Set();
    let position = 0;
    for (const old of previous) {
      const current = isPositional(old) ? nextPositionals[position++]
        : old.kind === "KEYWORD_ONLY" ? nextByName.get(old.name)
          : next.find(p => p.kind === old.kind);
      const sameName = old.kind === "POSITIONAL_OR_KEYWORD" || old.kind === "KEYWORD_ONLY";
      if (!current || current.kind !== old.kind || (sameName && current.name !== old.name) ||
          (!old.required && current.required)) {
        changed.push(name + ": changed or missing parameter " + old.name);
        continue;
      }
      matched.add(current);
      if (!old.required) {
        const parameter = name + "." + old.name;
        if (old.stableDefault === null) {
          unverifiedDefaults.push(parameter);
        } else {
          defaultsChecked++;
          if (JSON.stringify(old.stableDefault) !== JSON.stringify(current.stableDefault)) {
            changed.push(name + ": changed default for " + old.name);
          }
        }
      }
    }
    if (previous.some(p => p.kind === "VAR_POSITIONAL") && nextPositionals.length > position) {
      changed.push(name + ": added a positional parameter before *args");
    }
    for (const current of next) {
      if (!matched.has(current) && current.required &&
          (isPositional(current) || current.kind === "KEYWORD_ONLY")) {
        changed.push(name + ": new required parameter " + current.name);
      }
    }
  }
  assert.equal(changed.length, 0, "Changed released Python call signatures:\n" + changed.join("\n"));
  return { checked, defaultsChecked, uninspectable: uninspectable.sort(), unverifiedDefaults: unverifiedDefaults.sort() };
}

function checkPythonMethods(before, after) {
  const changed = Object.entries(before).filter(([name, method]) => after[name]?.kind !== method.kind);
  assert.equal(changed.length, 0, "Changed or missing released Python methods:\n" + changed.map(([name]) => name).join("\n"));
  const parameterMap = methods => Object.fromEntries(Object.entries(methods).map(([name, method]) => [name, method.parameters]));
  return checkPythonParameters(parameterMap(before), parameterMap(after));
}

async function readTypeScriptDeclarations(directory) {
  const paths = (await readdir(directory, { recursive: true }))
    .map(path => path.replaceAll("\\", "/"))
    .filter(path => /\.d\.(?:ts|mts|cts)$/u.test(path) && !path.startsWith("node_modules/"))
    .sort();
  assert.ok(paths.length, "Expected shipped TypeScript declarations: " + directory);
  const entries = await Promise.all(paths.map(async path => {
    const source = (await readFile(join(directory, path), "utf8")).replaceAll("\r\n", "\n");
    return [path, createHash("sha256").update(source).digest("hex")];
  }));
  return new Map(entries);
}

async function compareTypeScriptDeclarations(released, candidate) {
  const [before, after] = await Promise.all(
    [released, candidate].map(readTypeScriptDeclarations),
  );
  return {
    releasedFiles: before.size,
    unchangedFiles: [...before].filter(([path, hash]) => after.get(path) === hash).length,
    changed: [...before.keys()].filter(path => after.has(path) && before.get(path) !== after.get(path)),
    removed: [...before.keys()].filter(path => !after.has(path)),
    added: [...after.keys()].filter(path => !before.has(path)),
  };
}

async function compileTypeScriptFixture(directory, label, filename) {
  const fixture = await readFile(new URL("./fixtures/" + filename, import.meta.url), "utf8");
  const input = join(directory, filename);
  await writeFile(input, fixture);
  const options = {
    strict: true, exactOptionalPropertyTypes: true,
    module: ts.ModuleKind.NodeNext, target: ts.ScriptTarget.ES2022,
  };
  const program = ts.createProgram([input], options);
  const diagnostics = ts.getPreEmitDiagnostics(program);
  assert.equal(diagnostics.length, 0, label + " TypeScript consumer:\n" +
    diagnostics.map(diagnostic => ts.flattenDiagnosticMessageText(diagnostic.messageText, "\n")).join("\n"));
  assert.equal(program.emit().emitSkipped, false, label + " TypeScript consumer emit");
  return import(pathToFileURL(input.replace(/\.mts$/u, ".mjs")));
}

async function checkTypeScriptConsumer(work, label, packageDirectory, packageName, { score, project, baseline }) {
  const directory = join(work, label);
  const installed = join(directory, "node_modules", packageName);
  await mkdir(dirname(installed), { recursive: true });
  await symlink(packageDirectory, installed, process.platform === "win32" ? "junction" : "dir");
  const { readScoreAndProject, editPackagedNote } =
    await compileTypeScriptFixture(directory, label, "released-core-consumer.mts");
  const { retainedScore, ...pitches } = await readScoreAndProject(score, project);
  assert.deepEqual(Buffer.from(retainedScore), score, label + " packaged Score bytes");
  assert.deepEqual(pitches, { score: [69], project: [69], repackaged: [69] }, label + " Core note window");
  const { originalArchive, retainedArchive, editedArchive, editedScore, ...velocityEdit } = await editPackagedNote(baseline);
  assert.deepEqual(originalArchive, retainedArchive, label + " original archive bytes after edit");
  const inputText = baseline.toString("utf8");
  assert.equal(inputText.split('"velocity": 80').length, 2, "Expected one velocity edit in the baseline fixture");
  assert.deepEqual(Buffer.from(editedScore), Buffer.from(inputText.replace('"velocity": 80', '"velocity": 96')),
    label + " edited Score bytes");
  assert.deepEqual(velocityEdit, {
    originalVelocity: 80, editedVelocity: 96, refusalCodes: ["SDK.STALE_ARTIFACT", "SDK.STALE_ARTIFACT"],
  }, label + " scoped velocity edit and stale revision checks");
  const checkpointPath = join(directory, "checkpoint.mjs");
  await writeFile(checkpointPath, await readFile(new URL("./fixtures/released-checkpoint-consumer.mjs", import.meta.url)));
  return {
    directory,
    report: { ...pitches, velocityEdit },
    checkpoint: await import(pathToFileURL(checkpointPath)),
    checkpointPath,
    originalArchive, editedArchive, editedScore,
  };
}

async function checkGroupedTypeScriptConsumers(released, candidate) {
  const [xmlBytes, scoreBytes] = await Promise.all(["two-endings.musicxml", "tempo-placement.ostf"]
    .map(name => readFile(new URL("../examples/sdk/musicxml-playback/" + name, import.meta.url))));
  const xml = Buffer.from(xmlBytes.toString("utf8").replace('tempo="135"', 'tempo="108.125"'));
  const document = JSON.parse(scoreBytes);
  document.timeline.tempoChanges = [];
  document.notation.marks = [];
  const score = Buffer.from(JSON.stringify(document));
  const run = async (label, { directory }) => {
    const { reviewOpeningTempo } = await compileTypeScriptFixture(directory, label, "released-grouped-consumer.mts");
    const { staged, revisedScore, packagedScore, ...result } = await reviewOpeningTempo(xml, score);
    assert.deepEqual(revisedScore, staged, label + " Tool view preserves staged Score");
    assert.deepEqual(packagedScore, staged, label + " packaged Score preserves staged bytes");
    assert.deepEqual(result, { bpm: "108.125", revision: 2, noteIds: ["first-note"] }, label + " grouped consumer");
    return {
      scoreDocument: JSON.parse(Buffer.from(staged).toString("utf8")),
      report: { ...result, scoreSha256: createHash("sha256").update(staged).digest("hex") },
    };
  };
  const previous = await run("released grouped", released);
  const next = await run("candidate grouped", candidate);
  assert.deepEqual(next.scoreDocument, previous.scoreDocument, "The grouped consumer changed the staged Score content");
  return { released: previous.report, candidate: next.report };
}

async function checkNodeCheckpoint(checkpoint, { stage, path, namespace, originalArchive, editedArchive, editedScore }) {
  const maxBytes = 65536;
  const limits = { maxArchiveBytes: maxBytes, maxExpandedBytes: maxBytes, maxMembers: 16 };
  const saved = revision => ({ state: "saved", revision });
  const editReceipt = saved("2");
  const original = checkpoint.ByteSequence.capture(originalArchive, maxBytes);
  const edited = checkpoint.ByteSequence.capture(editedArchive, maxBytes);
  const store = new checkpoint.SqliteEfficientCheckpointStorage(path, maxBytes);
  try {
    if (stage === "publish") {
      await checkpoint.saveEdit(store, namespace, original, edited);
    } else if (stage === "restore") {
      const row = await store.read(namespace);
      assert.equal(row?.revision, "2");
      assert.deepEqual(row.bytes.copyBytes(), editedArchive);
      const project = await checkpoint.inspectOstfp(row.bytes.copyBytes(), limits);
      assert.deepEqual(project.score.original.copyBytes(), editedScore);
      assert.deepEqual(await store.readSaveReceipt(namespace, "1", await edited.identify(), "edit"), editReceipt,
        "Receipt after reopening with the other SDK");
      assert.deepEqual(await store.replace(namespace, "1", original, "stale"), { state: "conflict" });
      assert.deepEqual(await store.replace(namespace, row.revision, original, "restore"), saved("3"));
    } else {
      assert.equal(stage, "confirm");
      assert.deepEqual(await store.replace(namespace, "1", edited, "edit"), editReceipt);
      const row = await store.read(namespace);
      assert.equal(row?.revision, "3");
      assert.deepEqual(row.bytes.copyBytes(), originalArchive);
    }
  } finally {
    store.close();
  }
}

function checkpointInput({ path, namespace, originalArchive, editedArchive, editedScore }) {
  const encode = bytes => Buffer.from(bytes).toString("base64");
  return JSON.stringify({
    path, namespace, originalArchive: encode(originalArchive), editedArchive: encode(editedArchive), editedScore: encode(editedScore),
  });
}

function checkInterruptedCheckpoint(executable, args, request) {
  const result = spawnSync(executable, args, {
    input: checkpointInput(request), encoding: "utf8", timeout: 30000,
  });
  if (result.error) throw result.error;
  assert.equal(result.status, 73, "Expected exit after commit and before replying: " + result.stderr);
  assert.equal(result.stdout, "", "The interrupted writer sent a response");
}

function checkPythonCheckpoint(location, request) {
  const fixture = fileURLToPath(new URL("./fixtures/released-checkpoint-consumer.py", import.meta.url));
  const { stage, path, namespace } = request;
  const args = ["-B", "-I", "-S", fixture, resolve(location), stage, path, namespace];
  if (stage === "publish-interrupted") checkInterruptedCheckpoint(resolve(python), args, request);
  else execFileSync(resolve(python), args, { input: checkpointInput(request), timeout: 30000 });
}

async function checkCheckpointHandoff(path, writer, reader, { originalArchive, editedArchive, editedScore }, interrupted = false) {
  const request = { path, namespace: "released-score-edit", originalArchive, editedArchive, editedScore };
  await writer({ ...request, stage: interrupted ? "publish-interrupted" : "publish" });
  await reader({ ...request, stage: "restore" });
  await writer({ ...request, stage: "confirm" });
  return { reopenedRevision: "2", restoredRevision: "3", staleWrite: "conflict", replayedReceiptRevision: "2" };
}

const missing = [];
const surfaces = {};

function compare(label, before, after) {
  const candidate = new Set(after);
  const released = new Set(before);
  const removed = before.filter(name => !candidate.has(name)).sort();
  if (removed.length) missing.push(label + ": " + removed.join(", "));
  surfaces[label] = {
    released: released.size,
    retained: released.size - removed.length,
    added: after.filter(name => !released.has(name)).sort(),
  };
}

const [npm, wheel] = await Promise.all([releasedAsset(".tgz"), releasedAsset(".whl")]);
const work = await mkdtemp(join(tmpdir(), "ostf-released-api-"));
try {
  const tar = join(work, npm.name);
  const wheelPath = join(work, wheel.name);
  await Promise.all([writeFile(tar, npm.bytes), writeFile(wheelPath, wheel.bytes)]);
  execFileSync(resolve(python), ["-I", "-c",
    "import sys, tarfile\nwith tarfile.open(sys.argv[1]) as archive: archive.extractall(sys.argv[2], filter='data')",
    tar, work], { timeout: 30000 });
  const extractedPackage = join(work, "package");
  const beforePackage = releasedNpmPackage ? resolve(releasedNpmPackage) : extractedPackage;
  const afterPackage = resolve(npmPackage);
  const manifest = location => readFile(join(location, "package.json"), "utf8").then(JSON.parse);
  const [before, after] = await Promise.all([manifest(extractedPackage), manifest(afterPackage)]);
  assert.equal(before.version, receipt.sdkVersion, "Released npm version");
  assert.equal(after.name, before.name, "Installed npm package name");
  const candidateDistribution = distributionDirectory &&
    await identifyCandidateDistribution(resolve(distributionDirectory), afterPackage, pythonSite);
  if (releasedNpmPackage) {
    execFileSync(resolve(python), ["-I", packageInspector, "--verify-installed-npm", tar, beforePackage], { timeout: 30000 });
  } else {
    assert.equal(Object.keys(before.dependencies ?? {}).length, 0,
      "Install the released npm archive with its dependencies and supply RELEASED_INSTALLED_NPM_PACKAGE");
  }
  const typeScriptDeclarations = await compareTypeScriptDeclarations(extractedPackage, afterPackage);
  const typeScriptExportDeclarations = {};
  const releasedTypeScript = {};
  const candidateTypeScript = {};

  compare("npm entry points", Object.keys(before.exports), Object.keys(after.exports));
  for (const [entry, oldTarget] of Object.entries(before.exports)) {
    if (!Object.hasOwn(after.exports, entry)) continue;
    const runtimePath = target => typeof target === "string" ? target : target.import;
    const typesPath = target => typeof target === "string" ? target : target.types;
    const load = async (directory, target) => Object.keys(await import(pathToFileURL(resolve(directory, runtimePath(target)))));
    const [oldNames, newNames] = await Promise.all([load(beforePackage, oldTarget), load(afterPackage, after.exports[entry])]);
    compare("JavaScript " + entry, oldNames, newNames);
    const previousTypes = readTypeScriptExports(ts, resolve(beforePackage, typesPath(oldTarget)), beforePackage);
    const candidateTypes = readTypeScriptExports(ts, resolve(afterPackage, typesPath(after.exports[entry])), afterPackage);
    releasedTypeScript[entry] = previousTypes;
    candidateTypeScript[entry] = candidateTypes;
    compare("TypeScript " + entry, [...previousTypes.keys()], [...candidateTypes.keys()]);
    const retained = [...previousTypes].filter(([name]) => candidateTypes.has(name));
    const changed = retained.filter(([name, previous]) => candidateTypes.get(name).digest !== previous.digest)
      .map(([name, previous]) => {
        const candidate = candidateTypes.get(name);
        return { name, previousSha256: previous.digest, candidateSha256: candidate.digest,
          kind: previous.direct === candidate.direct ? "referenced-type" : "direct-declaration" };
      });
    const added = [...candidateTypes].filter(([name]) => !previousTypes.has(name))
      .map(([name, value]) => ({ name, candidateSha256: value.digest }));
    typeScriptExportDeclarations[entry] = { checked: retained.length, changed, added };
  }
  const groupNames = Object.keys(before.exports).filter(entry => /^\.\/[a-z]+(?:-[a-z]+)*$/u.test(entry))
    .map(entry => entry.slice(2).replaceAll("-", "_"));
  const releasedPython = readPythonSurface(wheelPath, receipt.sdkVersion, groupNames);
  const candidatePython = readPythonSurface(pythonSite, after.version, groupNames);
  compare("Python ostf_sdk", Object.keys(releasedPython.root), Object.keys(candidatePython.root));
  for (const [group, names] of Object.entries(releasedPython.groups)) {
    compare("Python ostf_sdk." + group, Object.keys(names), Object.keys(candidatePython.groups[group] ?? {}));
  }
  assert.equal(missing.length, 0, "Missing released SDK APIs:\n" + missing.join("\n"));
  const pythonCallSignatures = checkPythonParameters(releasedPython.root, candidatePython.root);
  const pythonMethodCallSignatures = checkPythonMethods(releasedPython.methods, candidatePython.methods);
  const pythonGroupCallSignatures = Object.fromEntries(Object.entries(releasedPython.groups).map(([group, names]) => [
    group, checkPythonParameters(names, candidatePython.groups[group]),
  ]));
  const stabilityApiInventory = stability &&
    buildStabilityApiInventory(stability, releasedTypeScript, candidateTypeScript, releasedPython, candidatePython);
  const [score, project, baseline] = await Promise.all([
    "../examples/6.0/a-path-into-the-chorus.ostf",
    "../examples/6.0/a-path-into-the-chorus.ostfp",
    "../examples/5.4/02-expanded-song.ostf",
  ].map(path => readFile(new URL(path, import.meta.url))));
  const inputs = { score, project, baseline };
  const released = await checkTypeScriptConsumer(work, "released-consumer", beforePackage, before.name, inputs);
  const candidate = await checkTypeScriptConsumer(work, "candidate-consumer", afterPackage, after.name, inputs);
  const typeScriptConsumer = { released: released.report, candidate: candidate.report };
  const groupedEntries = ["./core", "./conversion", "./tools", "./validation"];
  const groupedTypeScriptConsumer = groupedEntries.every(entry => Object.hasOwn(before.exports, entry))
    ? await checkGroupedTypeScriptConsumers(released, candidate) : null;
  const nodePeer = consumer => request => request.stage === "publish-interrupted"
    ? checkInterruptedCheckpoint(process.execPath, [consumer.checkpointPath], request)
    : checkNodeCheckpoint(consumer.checkpoint, request);
  const releasedNode = nodePeer(released);
  const candidateNode = nodePeer(candidate);
  const releasedWheel = request => checkPythonCheckpoint(wheelPath, request);
  const candidateWheel = request => checkPythonCheckpoint(pythonSite, request);
  const checkpointHandoff = {
    releasedToCandidate: await checkCheckpointHandoff(join(work, "released.sqlite"), releasedNode, candidateNode, released),
    candidateToReleased: await checkCheckpointHandoff(join(work, "candidate.sqlite"), candidateNode, releasedNode, candidate),
    releasedNpmToCandidateWheel: await checkCheckpointHandoff(join(work, "npm-wheel.sqlite"), releasedNode, candidateWheel, released),
    candidateWheelToReleasedNpm: await checkCheckpointHandoff(join(work, "wheel-npm.sqlite"), candidateWheel, releasedNode, released),
    releasedWheelToCandidateNpm: await checkCheckpointHandoff(join(work, "released-wheel.sqlite"), releasedWheel, candidateNode, candidate),
    candidateNpmToReleasedWheel: await checkCheckpointHandoff(join(work, "released-npm.sqlite"), candidateNode, releasedWheel, candidate),
  };
  const interruptedCheckpointHandoff = {
    releasedNpmToCandidateWheel: await checkCheckpointHandoff(join(work, "interrupted-npm-wheel.sqlite"),
      releasedNode, candidateWheel, released, true),
    candidateWheelToReleasedNpm: await checkCheckpointHandoff(join(work, "interrupted-wheel-npm.sqlite"),
      candidateWheel, releasedNode, released, true),
    releasedWheelToCandidateNpm: await checkCheckpointHandoff(join(work, "interrupted-released-wheel.sqlite"),
      releasedWheel, candidateNode, candidate, true),
    candidateNpmToReleasedWheel: await checkCheckpointHandoff(join(work, "interrupted-released-npm.sqlite"),
      candidateNode, releasedWheel, candidate, true),
  };
  console.log(JSON.stringify({ released: receipt.sdkVersion, sourceCommit: receipt.sourceCommit,
    candidateNpmVersion: after.version, surfaces, typeScriptDeclarations, typeScriptExportDeclarations,
    typeScriptExportDeclarationAlgorithm: "package-type-references-v1",
    pythonCallSignatures, pythonGroupCallSignatures, stabilityApiInventory,
    pythonMethodCallSignatures,
    typeScriptConsumer,
    groupedTypeScriptConsumer, candidateDistribution,
    checkpointHandoff, interruptedCheckpointHandoff }, null, 2));
} finally {
  await rm(work, { recursive: true, force: true });
}
