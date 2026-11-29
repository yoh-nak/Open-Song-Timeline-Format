import assert from "node:assert/strict";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";


const [input, expectedSha256, resourceId, subtitle, output, sdkEntry] = process.argv.slice(2);
if (!input || !/^[a-f0-9]{64}$/u.test(expectedSha256 ?? "") || !resourceId || subtitle === undefined ||
    !output || process.argv.length > 8) {
  console.error("Usage: node examples/sdk/edit_candidate_subtitle_with_local_asset.mjs INPUT.ostfp ARCHIVE_SHA256 RESOURCE_ID SUBTITLE OUTPUT.ostfp [SDK_ENTRY]");
  process.exit(2);
}

const sdkUrl = sdkEntry ? pathToFileURL(resolve(sdkEntry)) : new URL("../../sdk/typescript/dist/index.js", import.meta.url);
const sdk = await import(sdkUrl.href);
const { limits, readBounded, writeNew } = await import(new URL("../bin/cli-input.mjs", sdkUrl).href);
const original = await sdk.inspectNativeOstfpCandidate(await readBounded(input), limits);
const sourceIdentity = await original.original.identify();
if (sourceIdentity.sha256 !== expectedSha256) {
  console.error(JSON.stringify({ code: "SDK.STALE_ARTIFACT", message: "The candidate changed since the host selected the resource." }));
  process.exit(1);
}

const asset = original.resolveResource(original.scorePath, "coreResource", resourceId);
const edited = await sdk.setCandidateScoreSubtitle(original.original.copyBytes(), limits, subtitle);
const candidate = await sdk.inspectNativeOstfpCandidate(edited.output.copyBytes(), limits);
assert.deepEqual(candidate.resolveResource(candidate.scorePath, "coreResource", resourceId).copyBytes(), asset.copyBytes());
await writeNew(output, candidate.original.copyBytes());
const saved = await sdk.inspectNativeOstfpCandidate(await readBounded(output), limits);
const identity = await saved.original.identify();
assert.deepEqual(identity, await candidate.original.identify());
assert.equal(JSON.parse(Buffer.from(saved.score.original.copyBytes())).song.subtitle, subtitle);
const savedAsset = saved.resolveResource(saved.scorePath, "coreResource", resourceId);
assert.deepEqual(savedAsset.copyBytes(), asset.copyBytes());
console.log(JSON.stringify({ sourceIdentity, identity, resourceId, assetIdentity: await savedAsset.identify(), rebound: edited.rebound }));
