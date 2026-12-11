import assert from "node:assert/strict";
import { execFileSync, spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import { mkdir, mkdtemp, readFile, rm, symlink, writeFile } from "node:fs/promises";
import { tmpdir } from "node:os";
import { basename, dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const [compiler, python, receiptPath, assetDirectory, npmPackage, pythonSite, ...rest] = process.argv.slice(2);
if (!pythonSite || rest.length) {
  console.error("Usage: node tools/check_sdk_release_api.mjs TYPESCRIPT_JS PYTHON RELEASE_RECEIPT ASSETS INSTALLED_NPM_PACKAGE INSTALLED_PYTHON_SITE");
  process.exit(2);
}

const ts = (await import(pathToFileURL(resolve(compiler)))).default;
const receipt = JSON.parse(await readFile(receiptPath, "utf8"));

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

function readPythonSurface(location, version) {
  const entries = JSON.parse(execFileSync(resolve(python), ["-I", "-S", "-c", [
    "import inspect, json, sys",
    "from pathlib import Path",
    "location = Path(sys.argv[1]).resolve()",
    "sys.path.insert(0, str(location))",
    "import ostf_sdk",
    "assert Path(ostf_sdk.__file__).resolve().is_relative_to(location)",
    "assert ostf_sdk.__version__ == sys.argv[2], 'Python SDK version differs from the expected version'",
    "assert len(set(ostf_sdk.__all__)) == len(ostf_sdk.__all__)",
    "def parameters(value):",
    "    try:",
    "        signature = inspect.signature(value)",
    "    except (TypeError, ValueError):",
    "        return None",
    "    return [{'name': p.name, 'kind': p.kind.name, 'required': p.default is p.empty}",
    "            for p in signature.parameters.values()]",
    "print(json.dumps({name: parameters(getattr(ostf_sdk, name)) for name in ostf_sdk.__all__}))",
  ].join("\n"), resolve(location), version], { encoding: "utf8", timeout: 30000 }));
  assert.ok(Object.keys(entries).length, "Expected Python public names");
  return entries;
}

function checkPythonParameters(before, after) {
  const isPositional = p => p.kind === "POSITIONAL_ONLY" || p.kind === "POSITIONAL_OR_KEYWORD";
  let checked = 0;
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
  return { checked, uninspectable: uninspectable.sort() };
}

function readTypeScriptNames(file) {
  const program = ts.createProgram([file], {
    allowJs: true, noEmit: true, module: ts.ModuleKind.NodeNext, target: ts.ScriptTarget.ES2022,
  });
  const source = program.getSourceFile(file);
  assert.ok(source, "Missing installed declaration: " + file);
  const checker = program.getTypeChecker();
  const symbol = checker.getSymbolAtLocation(source);
  assert.ok(symbol, "Expected a TypeScript module: " + file);
  const names = checker.getExportsOfModule(symbol).map(entry => {
    const actual = entry.flags & ts.SymbolFlags.Alias ? checker.getAliasedSymbol(entry) : entry;
    assert.ok(actual.declarations?.length, "Unresolved installed declaration: " + file + " (" + entry.name + ")");
    return entry.name;
  });
  assert.ok(names.length, "Expected TypeScript public names: " + file);
  return names;
}

async function checkTypeScriptConsumer(work, label, packageDirectory, packageName, { score, project, baseline }) {
  const directory = join(work, label);
  const installed = join(directory, "node_modules", packageName);
  await mkdir(dirname(installed), { recursive: true });
  await symlink(packageDirectory, installed, process.platform === "win32" ? "junction" : "dir");
  const fixture = await readFile(new URL("./fixtures/released-core-consumer.mts", import.meta.url), "utf8");
  const input = join(directory, "consumer.mts");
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
  const output = join(directory, "consumer.mjs");
  const { readScoreAndProject, editPackagedNote } = await import(pathToFileURL(output));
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
    report: { ...pitches, velocityEdit },
    checkpoint: await import(pathToFileURL(checkpointPath)),
    checkpointPath,
    originalArchive, editedArchive, editedScore,
  };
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
  const beforePackage = join(work, "package");
  const afterPackage = resolve(npmPackage);
  const manifest = location => readFile(join(location, "package.json"), "utf8").then(JSON.parse);
  const [before, after] = await Promise.all([manifest(beforePackage), manifest(afterPackage)]);
  assert.equal(before.version, receipt.sdkVersion, "Released npm version");
  assert.equal(after.name, before.name, "Installed npm package name");

  compare("npm entry points", Object.keys(before.exports), Object.keys(after.exports));
  for (const [entry, oldTarget] of Object.entries(before.exports)) {
    if (!Object.hasOwn(after.exports, entry)) continue;
    const runtimePath = target => typeof target === "string" ? target : target.import;
    const typesPath = target => typeof target === "string" ? target : target.types;
    const load = async (directory, target) => Object.keys(await import(pathToFileURL(resolve(directory, runtimePath(target)))));
    const [oldNames, newNames] = await Promise.all([load(beforePackage, oldTarget), load(afterPackage, after.exports[entry])]);
    compare("JavaScript " + entry, oldNames, newNames);
    compare("TypeScript " + entry, readTypeScriptNames(resolve(beforePackage, typesPath(oldTarget))),
      readTypeScriptNames(resolve(afterPackage, typesPath(after.exports[entry]))));
  }
  const releasedPython = readPythonSurface(wheelPath, receipt.sdkVersion);
  const candidatePython = readPythonSurface(pythonSite, after.version);
  compare("Python ostf_sdk", Object.keys(releasedPython), Object.keys(candidatePython));
  assert.equal(missing.length, 0, "Missing released SDK APIs:\n" + missing.join("\n"));
  const pythonCallSignatures = checkPythonParameters(releasedPython, candidatePython);
  const [score, project, baseline] = await Promise.all([
    "../examples/6.0/a-path-into-the-chorus.ostf",
    "../examples/6.0/a-path-into-the-chorus.ostfp",
    "../examples/5.4/02-expanded-song.ostf",
  ].map(path => readFile(new URL(path, import.meta.url))));
  const inputs = { score, project, baseline };
  const released = await checkTypeScriptConsumer(work, "released-consumer", beforePackage, before.name, inputs);
  const candidate = await checkTypeScriptConsumer(work, "candidate-consumer", afterPackage, after.name, inputs);
  const typeScriptConsumer = { released: released.report, candidate: candidate.report };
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
    candidateNpmVersion: after.version, surfaces, pythonCallSignatures, typeScriptConsumer,
    checkpointHandoff, interruptedCheckpointHandoff }, null, 2));
} finally {
  await rm(work, { recursive: true, force: true });
}
