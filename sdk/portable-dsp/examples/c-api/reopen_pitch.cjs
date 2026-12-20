// SPDX-License-Identifier: MIT
// A second host reopens a reviewed edit. Both hosts call the same Python renderer.
const fs = require("node:fs");
const path = require("node:path");
const { createHash } = require("node:crypto");
const { execFileSync } = require("node:child_process");

function digest(file) {
  return createHash("sha256").update(fs.readFileSync(file)).digest("hex");
}

function reopen(python, source, analysis, curve, receipt, destination) {
  const prior = JSON.parse(fs.readFileSync(receipt, "utf8"));
  function checkInputs() {
    if (prior.format !== "pitch-render-v1" || digest(source) !== prior.source.sha256 ||
        digest(analysis) !== prior.analysisSha256 || digest(curve) !== prior.curveSha256) {
      throw Error("stale session");
    }
  }
  checkInputs();
  const temp = fs.mkdtempSync(path.join(path.dirname(destination), ".pitch-"));
  const staged = path.join(temp, "render.wav");
  try {
    const result = JSON.parse(execFileSync(python, [
      "-B", "-E", "-s", "-S", path.join(__dirname, "pitch_session.py"),
      "render", source, analysis, curve, staged
    ], { encoding: "utf8" }));
    checkInputs();
    for (const field of ["analysisSha256", "curveSha256", "startFrame", "endFrameExclusive",
                         "outputFrames", "sampleRateHz", "latencyFrames", "tailFrames", "selectionSha256"]) {
      if (result[field] !== prior[field]) throw Error("render mismatch: " + field);
    }
    if (digest(staged) !== prior.wavSha256) throw Error("WAV mismatch");
    fs.linkSync(staged, destination);
    console.log(JSON.stringify({ verified: true, wavSha256: prior.wavSha256 }));
  } finally {
    if (fs.existsSync(staged)) fs.unlinkSync(staged);
    fs.rmdirSync(temp);
  }
}

if (process.argv.length !== 8) throw Error("python source analysis curve receipt new-output");
reopen(...process.argv.slice(2));
