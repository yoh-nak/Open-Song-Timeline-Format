// Compare a file selected by the host with the recording declared in a standalone score.
import { createReadStream } from "node:fs";
import { buffer } from "node:stream/consumers";
import { identifyBytes, inspectNativeCoreCandidate } from "ostf-sdk-development";

const [scorePath, resourceId, audioPath] = process.argv.slice(2);
if (!scorePath || !resourceId || !audioPath) {
  throw new Error("Usage: node check-recording.mjs SCORE RESOURCE_ID RECORDING");
}
const scoreLimit = 1024 * 1024;
const audioLimit = 16 * 1024 * 1024;
// The inclusive end reads one extra byte so the SDK can detect an oversized file.
const scoreBytes = await buffer(createReadStream(scorePath, { end: scoreLimit }));
const score = inspectNativeCoreCandidate(scoreBytes, scoreLimit);
const resources = JSON.parse(new TextDecoder().decode(score.original.copyBytes())).resources;
const selected = resources.filter(resource => resource.id === resourceId);
if (selected.length !== 1 || selected[0].kind !== "audio") {
  throw new Error("Expected one audio resource with the selected ID.");
}
const recording = selected[0];
const audioBytes = await buffer(createReadStream(audioPath, { end: audioLimit }));
const actual = await identifyBytes(audioBytes, audioLimit);
let status = "unpinned";
if (recording.sha256 !== undefined) status = recording.sha256 === actual.sha256 ? "match" : "mismatch";
console.log(JSON.stringify({ uri: recording.uri, status, bytes: actual.byteLength, sha256: actual.sha256 }));
if (status === "mismatch") process.exitCode = 1;
