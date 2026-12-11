import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFile } from "node:fs/promises";
import { join } from "node:path";

const operations = {
  "project-byte-preservation": {
    "typescript-core-lite.log": /# pass 6\b/u,
    "python-core-lite.log": /Ran 10 tests/u,
  },
  "bounded-lite-conversion": {
    "typescript-core-lite.log": /strict OSTFP collapse identifies the archive/u,
    "python-core-lite.log": /test_explicit_metadata_projection/u,
  },
  "core-resource-migration": {
    "typescript-migration.log": /migrations passed: 22/u,
    "python-migration.log": /migrations passed: 22/u,
  },
  "musicxml-opening-tempo": { "musicxml.log": /PASS byte-identical installed MusicXML tempo evidence/u },
  "musicxml-repeat": { "musicxml.log": /PASS byte-identical installed MusicXML repeat evidence/u },
  "ostfp-diagnostics": {
    "validator.log": /npm: Validator \(baseline and candidate\)[\s\S]*Python: Validator \(baseline and candidate\)/u,
  },
  "serial-dsp-hard-clip": {
    "typescript-hard-clip.log": /8 cases across 2 DSP editions/u,
    "python-hard-clip.log": /8 cases across 2 DSP editions/u,
  },
  "wave-pcm-comparison": { "pcm.log": /^unmet 2 1\r?\nsubject unmet 2 1\r?\n$/u },
  "offline-phrase": { "phrase.log": /^lead 1440 3\r?\nbass 1440 2\r?\ndrums 1440 9\r?\n$/u },
};

function identity(bytes) {
  return { byteLength: bytes.length, sha256: createHash("sha256").update(bytes).digest("hex") };
}

export async function inspectSdkRuntimeFloor(directory, distributionBytes, runtimePlatform, stability) {
  const distribution = JSON.parse(distributionBytes);
  const musicXmlBytes = await readFile(join(directory, "musicxml", "runtime-floor-replay.json"));
  const musicXml = JSON.parse(musicXmlBytes);
  assert.equal(musicXml.nodeVersion, "v" + stability.runtimeFloors.node, "Runtime floor Node.js version");
  assert.equal(musicXml.pythonVersion, "Python " + stability.runtimeFloors.python, "Runtime floor Python version");
  assert.deepEqual(musicXml.distributionReport, identity(distributionBytes), "Runtime floor distribution report");
  assert.deepEqual(musicXml.installedArchives, {
    npmArchive: distribution.npmArchive, pythonWheel: distribution.pythonWheel,
  }, "Runtime floor archives differ from the distribution report");
  for (const [operation, field] of [["tempo", "installedMusicXmlTempoCases"], ["repeat", "installedMusicXmlRepeatCases"]]) {
    const filename = "musicxml-" + operation + "-conversion-cases.json";
    assert.deepEqual(distribution[field], {
      filename, ...identity(await readFile(join(directory, "musicxml", filename))),
    }, "Runtime floor MusicXML " + operation);
  }
  const { node, python } = runtimePlatform;
  assert.equal(node.platform, distribution.runtimePlatform.node.platform, "Runtime floor Node.js platform");
  assert.equal(node.architecture, distribution.runtimePlatform.node.architecture, "Runtime floor Node.js architecture");
  assert.equal(python.platform, distribution.runtimePlatform.python.platform, "Runtime floor Python platform");
  assert.equal(python.architecture, distribution.runtimePlatform.python.architecture, "Runtime floor Python architecture");
  assert.equal(python.pointerBits, distribution.runtimePlatform.python.pointerBits, "Runtime floor Python pointer bits");
  const apiLog = await readFile(join(directory, "api-groups.log"));
  assert.match(apiLog.toString("utf8"), /PASS all eight installed functional API groups/u);
  assert.deepEqual(Object.keys(operations).sort(), stability.operations.map(operation => operation.id).sort(),
    "Runtime floor scope and witness inventory differ");
  const witnesses = {};
  for (const [operation, logs] of Object.entries(operations)) {
    witnesses[operation] = {};
    for (const [filename, expected] of Object.entries(logs)) {
      const bytes = await readFile(join(directory, filename));
      assert.match(bytes.toString("utf8"), expected, "Missing result for " + operation + " in " + filename);
      if (operation === "musicxml-repeat" && stability.operations.find(row => row.id === operation)
        ?.typescript.includes("stageMusicXmlOstfpRepeat")) {
        assert.match(bytes.toString("utf8"), /PASS TypeScript MusicXML OSTFP repeat preview and exact staged ZIP bytes match Python/u);
        assert.match(bytes.toString("utf8"), /PASS TypeScript MusicXML OSTFP native recording windows, Visit phases and ZIP bytes match Python/u);
      }
      witnesses[operation][filename] = identity(bytes);
    }
  }
  return { reportVersion: 1, runtimePlatform, ...musicXml, musicXml: identity(musicXmlBytes),
    apiGroups: identity(apiLog), operations: witnesses };
}

export async function verifySdkRuntimeFloor(directory, distributionBytes, stability) {
  const bytes = await readFile(join(directory, "sdk-runtime-floor.json"));
  const report = JSON.parse(bytes);
  assert.deepEqual(report, await inspectSdkRuntimeFloor(directory, distributionBytes, report.runtimePlatform, stability),
    "Runtime floor evidence differs from its report");
  return { ...identity(bytes), nodeVersion: report.nodeVersion, pythonVersion: report.pythonVersion,
    operations: Object.keys(report.operations).length };
}
