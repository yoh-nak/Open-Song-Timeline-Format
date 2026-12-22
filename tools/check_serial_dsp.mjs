// SPDX-License-Identifier: MIT
// Run against compiled SDK roots or an installed npm package and Python site.
import assert from "node:assert/strict";
import {execFileSync} from "node:child_process";
import {createHash} from "node:crypto";
import {resolve} from "node:path";
import {fileURLToPath, pathToFileURL} from "node:url";

const [npm, python, site] = process.argv.slice(2);
const entry = file => import(pathToFileURL(resolve(npm, "dist", file)).href);
const sdk = await entry("index.js");
const {renderPortableDspSerial: render} = await entry("rendering-entry.js");
assert.equal(render, sdk.renderPortableDspSerial);
const worker = fileURLToPath(new URL("./check_serial_dsp.py", import.meta.url));
const cases = JSON.parse(execFileSync(python, ["-I", "-B", worker, site], {encoding:"utf8", maxBuffer:8<<20}));
const digest = bytes => createHash("sha256").update(bytes).digest("hex");
const totals = {complete:0, partial:0, rejected:0};
const fingerprint = createHash("sha256");
for (const [i, {vector:v, result:py}] of cases.entries()) {
  const label = i+" "+v.name+" "+v.graph;
  const raw = Buffer.from(v.archive, "base64"), input = Buffer.from(v.pcm, "base64");
  const project = await sdk.inspectOstfp(raw, {maxArchiveBytes:1000000, maxExpandedBytes:1000000, maxMembers:25});
  const opts = {...v.options};
  if (v.side) {
    const bytes = Buffer.alloc(v.side.length*8);
    v.side.forEach((x,j) => bytes.writeDoubleLE(x,j*8));
    opts.sidechain = {portId:"key", inputF64le:bytes};
  }
  let report;
  try {
    const pending = render(project, v.graph, input, opts);
    input.fill(0); // the async boundary must own the original PCM already
    const {output, ...metadata} = await pending;
    report = {...metadata, pcm:Buffer.from(output.copyBytes()).toString("base64")};
    const again = await render(project, v.graph, Buffer.from(v.pcm,"base64"), opts);
    assert.equal(Buffer.from(again.output.copyBytes()).toString("base64"), report.pcm, label);
  } catch (err) {
    if (!(err instanceof sdk.SdkError)) throw err;
    report = {error:[err.diagnostic.code, err.pointer ?? null]};
  }
  assert.equal(Buffer.from(project.original.copyBytes()).toString("base64"), v.archive);
  if (v.error) {
    assert.deepEqual(report, {error:v.error}, label);
    assert.deepEqual(py, report, label);
    totals.rejected++;
  } else {
    assert.ok(!report.error && !py.error, label+" "+JSON.stringify([report.error,py.error]));
    const {pcm, ...tsMeta} = report, {pcm:other, ...pyMeta} = py;
    assert.deepEqual(tsMeta, pyMeta, label);
    assert.equal(report.status, v.failure ? "partial" : "complete");
    assert.deepEqual(report.failure, v.failure);
    assert.equal(report.completedFrames*opts.channels, v.expected.length);
    assert.equal(report.inputIdentity.sha256, digest(Buffer.from(v.pcm,"base64")));
    assert.equal(report.archiveIdentity.sha256, digest(raw));
    if (v.side) assert.equal(report.sidechainIdentity.sha256, digest(opts.sidechain.inputF64le));
    assert.equal(report.graphId,v.graph);
    assert.equal(report.sampleRateHz,48000);
    assert.equal(report.channels,opts.channels);
    assert.equal(report.inputFrames,input.length/(8*opts.channels));
    if (v.name==="delay") {
      assert.equal(report.compensationFrames,1);
      assert.equal(report.requestedFrames, report.inputFrames+(opts.includeTail ? 2 : 0));
    }
    for (const bytes of [pcm,other].map(x=>Buffer.from(x,"base64"))) {
      assert.equal(bytes.length, v.expected.length*8, label);
      v.expected.forEach((wanted,j)=>{
        const got=bytes.readDoubleLE(8*j);
        const tolerance=["tanh","compressor","limiter"].includes(v.name) ? 1e-12 : 0;
        assert.ok(Number.isFinite(got) && Math.abs(got-wanted)<=tolerance && !Object.is(got,-0),
          label+" sample "+j+" expected "+wanted+" got "+got);
      });
    }
    totals[report.status]++;
  }
  fingerprint.update(JSON.stringify([report,py]));
}
console.log("Serial DSP", cases.length, totals, fingerprint.digest("hex"));
