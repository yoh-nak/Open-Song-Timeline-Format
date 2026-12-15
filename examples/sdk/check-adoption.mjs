// SPDX-License-Identifier: MIT
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFile } from "node:fs/promises";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const installed = process.env.OSTF_TEST_INSTALLED_NPM;
const sdk = await import(installed
  ? pathToFileURL(resolve(installed, "dist/index.js"))
  : new URL("../../sdk/typescript/dist/index.js", import.meta.url));
const fixture = JSON.parse(await readFile(new URL("adoption-vectors.json", import.meta.url), "utf8"));
const {offerId, expectedStatus, expectedFinding, ...requirement} = fixture.profile;
const profile = sdk.describeCapabilities();
const result = sdk.selectOffer(profile, 1_000_000, {requirements: [requirement]});
const offer = result.assessments.find((row) => row.offerId === offerId);
assert.equal(offer?.status, expectedStatus);
assert.ok(offer.findings.some((item) => item.code === expectedFinding));
const offerRefusals = [
  ["moduleVersion", "9.0.0", "module-version-not-in-offer"],
  ["version", "9.0.0", "claim-not-in-offer"],
  ["action", "edit", "claim-not-in-offer"],
].map(([field, value, expected]) => {
  const result = sdk.selectOffer(profile, 1_000_000, {requirements: [{...requirement, [field]: value}]});
  const assessment = result.assessments.find((row) => row.offerId === offerId);
  assert.equal(result.selectedOfferId, null);
  assert.equal(assessment?.status, "unsupported");
  assert.ok(assessment.findings.some((finding) => finding.code === expected));
  return {requirementField: field, value, assessment};
});

const f64 = (values) => {
  const bytes = Buffer.alloc(values.length * 8);
  values.forEach((value, index) => bytes.writeDoubleLE(value, index * 8));
  return bytes;
};
const limits = {maxArchiveBytes: 1_000_000, maxExpandedBytes: 1_000_000, maxMembers: 25};
const dsp = fixture.offlineDsp;
const offlineDsp = [];
for (const row of dsp.cases) {
  const project = await sdk.inspectOstfp(await readFile(new URL(row.project, import.meta.url)), limits);
  const input = f64(row.channels === 2 ? dsp.input : dsp.input.filter((_, index) => index % 2 === 0));
  const expected = f64(row.output);
  const frames = row.output.length / row.channels;
  const options = {channels: row.channels, sampleRateHz: dsp.sampleRateHz, includeTail: row.includeTail,
    maxFrames: frames, maxNodeSamples: 64, maxDelaySamples: 8};
  const rendered = await sdk.renderPortableDspSerial(project, row.graphId, input, options);
  const output = Buffer.from(rendered.output.copyBytes());
  assert.equal(rendered.status, "complete", row.graphId);
  assert.equal(rendered.compensationFrames, row.compensationFrames, row.graphId);
  assert.deepEqual(output, expected, row.graphId);
  let refusal;
  await assert.rejects(sdk.renderPortableDspSerial(project, row.graphId, input, {...options, sampleRateHz: 44100}), error => {
    if (error.diagnostic?.code !== "SDK.INVALID_ARGUMENT") return false;
    refusal = {code: error.diagnostic.code, path: error.pointer ?? null, cause: error.diagnostic.message};
    return true;
  });
  offlineDsp.push({targetId: row.graphId, frames, outputSha256: createHash("sha256").update(output).digest("hex"),
    refusal});
}
async function checkOfferWorkflows(path) {
  const workflow = JSON.parse(await readFile(path, "utf8"));
  const source = Buffer.from(JSON.stringify(workflow.profile));
  const cases = [];
  for (const row of workflow.cases) {
    const request = {requirements: row.require.map((key) => workflow.requirements[key]), limits: row.limits ?? {}};
    const selection = sdk.selectOffer(source, 1_000_000, request);
    const assessment = sdk.checkImplementationOffer(source, 1_000_000, row.inspect, request);
    assert.equal(selection.selectedOfferId, row.selected, row.id);
    assert.equal(assessment.status, row.status, row.id);
    assert.deepEqual(assessment.findings, row.findings, row.id);
    for (const result of [selection, assessment]) {
      assert.deepEqual(Buffer.from(result.original.copyBytes()), source, row.id);
    }
    cases.push({id: row.id, selectedOfferId: selection.selectedOfferId, assessedOfferId: assessment.offer.id,
      status: assessment.status, findings: assessment.findings});
  }
  return {profileSha256: createHash("sha256").update(source).digest("hex"), cases};
}

const report = {version: 1, sdkVersion: sdk.SDK_VERSION, offer, offerRefusals, offlineDsp};
if (fixture.offerWorkflows) {
  report.offerWorkflows = await checkOfferWorkflows(new URL(fixture.offerWorkflows, import.meta.url));
}
console.log(JSON.stringify(report));
