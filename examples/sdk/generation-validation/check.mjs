// SPDX-License-Identifier: MIT
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {pathToFileURL} from "node:url";
import test from "node:test";

const sdk = await import(process.env.OSTF_VALIDATION_ENTRY
  ? pathToFileURL(process.env.OSTF_VALIDATION_ENTRY).href : "../../../sdk/typescript/dist/index.js");
const read = name => readFileSync(new URL("../../5.4/"+name, import.meta.url));
const encode = value => Buffer.from(JSON.stringify(value));
const limit = 100_000;
const limits = {maxArchiveBytes:1_000_000, maxExpandedBytes:1_000_000, maxMembers:100};

test("Generation Exchange candidate diagnostic contract", async () => {
  const submit = await sdk.inspectGenerationSubmitBinding(
    read("11-generation-submit.json"),limit,limit,read("10-generative-portable-project.ostfp"),
    limits,"resources/request.json");
  const {messages} = JSON.parse(read("13-generation-exchange.json")).scenarios[0];
  const message = op => messages.find(m => m.operation === op);
  const {job} = sdk.inspectGenerationSubmission(encode(message("submission")),limit,submit);
  const publication = message("candidate");
  const inspect = () => sdk.inspectGenerationCandidateBinding(
    encode(publication),limit,submit,job.jobId,read("12-generation-candidate.ostfp"),limits);
  const binding = await inspect();
  const original = binding.original.copyBytes();
  assert.deepEqual(sdk.validateGenerationCandidate(binding), []);
  const cases = JSON.parse(readFileSync(new URL("cases.json",import.meta.url)));
  assert.equal(cases.length,16);
  for (const {name,patch:p,expected} of cases) {
    const [first,output] = binding.outputSelections;
    const [resource,other] = binding.resourceBindings;
    const sample = {...binding, missingRequiredOutputIds:p.missing ?? [],
      baseContextStatus:p.base ?? "match", activeContextStatus:p.active ?? "match",
      resourceBindings:[resource,{...other,status:p.resource ?? "bound"}],
      outputSelections:[first,{...output, required:p.required ?? true, completeRequired:p.complete ?? true,
        status:p.status ?? "resolved", coverageStatus:p.coverage ?? "corroborated",
        audioDependencies:(p.audio ?? []).map(status => ({status})),
        scoreDependencies:(p.score ?? []).map(status => ({target:{status}}))}]};
    const before = JSON.stringify(sample);
    const actual = sdk.validateGenerationCandidate(sample);
    assert(Object.isFrozen(actual) && actual.every(Object.isFrozen));
    assert.deepEqual(actual, expected, name);
    assert.deepEqual(sdk.validateGenerationCandidate(sample), expected, name);
    assert.equal(JSON.stringify(sample), before, name);
  }
  assert.deepEqual(binding.original.copyBytes(),original);
  for (const [key,value,code] of [["publishedAtSequence",0,"SDK.INVALID_STRUCTURE"],
    ["jobId","another-job","SDK.STALE_ARTIFACT"], ["requestSha256","0".repeat(64),"SDK.STALE_ARTIFACT"]]) {
    const prior = publication.payload[key];
    publication.payload[key] = value;
    await assert.rejects(inspect, error => error.diagnostic.code === code);
    publication.payload[key] = prior;
  }
  publication.payload.candidate.outputs.pop();
  await assert.rejects(inspect, error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
});
