import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { mkdir, readFile, readdir, writeFile } from "node:fs/promises";
import { join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const [npmPackage, python, pythonSite, output, reference, extra] = process.argv.slice(2);
if (!npmPackage || !python || !pythonSite || !output || extra !== undefined) {
  console.error("Usage: node tools/check_installed_musicxml.mjs NPM_PACKAGE PYTHON PYTHON_SITE OUTPUT_DIR [REFERENCE_DIR]");
  process.exit(2);
}

const examples = fileURLToPath(new URL("../examples/sdk/musicxml-playback/", import.meta.url));
const packageInspector = fileURLToPath(new URL("./inspect_sdk_package_metadata.py", import.meta.url));
const entry = resolve(npmPackage, "dist", "index.js");
const timeout = Number(process.env.OSTF_DISTRIBUTION_TIMEOUT_MS ?? 180000);
const run = (executable, args) => execFileSync(executable, args, { timeout, encoding: "utf8" }).trim();
const pythonRunner = [
  "import runpy, sys",
  "from pathlib import Path",
  "site = Path(sys.argv[1]).resolve()",
  "sys.path.insert(0, str(site))",
  "import ostf_sdk",
  "assert Path(ostf_sdk.__file__).resolve().is_relative_to(site), 'Expected the supplied installed SDK'",
  "sys.path.insert(1, sys.argv[2])",
  "runpy.run_path(sys.argv[3], run_name='__main__')",
].join("\n");

const referenceReport = reference === undefined ? undefined : await readFile(join(reference, "verification.json"));
let installedArchives;
if (referenceReport !== undefined) {
  const files = await readdir(reference);
  const archivePaths = [".tgz", ".whl"].map(extension => {
    const matches = files.filter(file => file.endsWith(extension));
    assert.equal(matches.length, 1, `Expected one ${extension} archive in the reference distribution`);
    return resolve(reference, matches[0]);
  });
  installedArchives = JSON.parse(run(resolve(python), ["-I", packageInspector, "--verify-installed", ...archivePaths,
    resolve(npmPackage), resolve(pythonSite)]));
  const { npmArchive, pythonWheel } = JSON.parse(referenceReport);
  assert.deepEqual(installedArchives, { npmArchive, pythonWheel }, "Installed replay archive identities differ from the distribution report");
  console.log("PASS installed SDK files match the recorded npm and wheel archives");
}

// Freeze the original 1.1.27 fixture results independently of both implementations.
// Keep new cases separate so a simultaneous regression cannot redefine the baseline.
const expectedDigest = {
  tempo: "d31e1f26cc8cdf5417743fa2fdb5090d8ce387290359c038f5a8b5bff982afec",
  repeat: "4c294e0869dc3413ffb4a24f99aa2e0e2a23c087189e44cd105b51606717cc06",
};
await mkdir(output, { recursive: true });
for (const operation of ["tempo", "repeat"]) {
  const name = `musicxml-${operation}-conversion-cases.json`;
  const evidence = Buffer.from(run(resolve(python), ["-I", "-c", pythonRunner,
    resolve(pythonSite), examples, join(examples, `emit_${operation}_conversion_cases.py`)]));
  const path = resolve(output, name);
  await writeFile(path, evidence, { flag: "wx" });
  console.log(run(process.execPath, [join(examples, `check_${operation}_conversion_cases.mjs`), entry, path]));
  assert.equal(createHash("sha256").update(evidence).digest("hex"), expectedDigest[operation],
    'MusicXML ' + operation + ' replay differs from SDK 1.1.27');
  if (reference !== undefined) {
    assert.ok(evidence.equals(await readFile(join(reference, name))), `MusicXML ${operation} evidence differs`);
    console.log(`PASS byte-identical installed MusicXML ${operation} evidence`);
  }
}
if (referenceReport !== undefined) {
  await writeFile(join(output, "runtime-floor-replay.json"), JSON.stringify({
    nodeVersion: process.version,
    pythonVersion: run(resolve(python), ["--version"]),
    installedArchives,
    distributionReport: {
      byteLength: referenceReport.byteLength,
      sha256: createHash("sha256").update(referenceReport).digest("hex"),
    },
  }, null, 2) + "\n", { flag: "wx" });
}
