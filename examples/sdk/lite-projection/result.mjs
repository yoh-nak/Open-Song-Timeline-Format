import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

import * as sdk from "ostf-sdk-development";
import * as conversion from "ostf-sdk-development/conversion";

for (const [name, declaration] of Object.entries(conversion)) {
  assert.equal(declaration, sdk[name], name);
}
const { convertCoreToLiteResult, convertOstfpToLiteResult } = conversion;

const original = readFileSync(new URL("rehearsal.ostf", import.meta.url));
const locations = { sourceUri: "rehearsal.ostf", outputUri: "four-bars.ostfl" };
const cases = [
  ["strict", original],
  ["partial", original, ["subtitle", "languages"]],
  ["insufficient-permission", original, ["subtitle"]],
];
const clean = JSON.parse(original.toString("utf8"));
delete clean.song.subtitle;
delete clean.song.languages;
cases.push(["complete", Buffer.from(JSON.stringify(clean))]);

const results = [];
for (const [example, input, omissions] of cases) {
  const result = await convertCoreToLiteResult(input, 65536, 16384, 512, locations, omissions);
  results.push({
    example, status: result.status, report: result.report,
    ...(result.candidate && { candidate: Buffer.from(result.candidate.copyBytes()).toString("utf8") }),
  });
}
const archive = readFileSync(new URL("rehearsal.ostfp", import.meta.url));
const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 3 };
const archiveLocations = { ...locations, sourceUri: "rehearsal.ostfp" };
for (const [example, wrapperId, omissions] of [
  ["ostfp-partial", "rehearsal", ["subtitle", "languages"]],
  ["ostfp-rejected", "different-project", ["subtitle"]],
  ["ostfp-wrapper-retained", null, undefined],
]) {
  const result = await convertOstfpToLiteResult(archive, limits, wrapperId, 16384, 512, archiveLocations, omissions);
  results.push({
    example, status: result.status, report: result.report,
    ...(result.candidate && { candidate: Buffer.from(result.candidate.copyBytes()).toString("utf8") }),
  });
}
console.log(JSON.stringify(results, null, 2));
