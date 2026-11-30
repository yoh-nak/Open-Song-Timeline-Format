import { readFile } from "node:fs/promises";
import { inspectSuppliedCoreResource } from "ostf-sdk-development";

const score = await readFile(new URL("daybreak-with-audio.ostf", import.meta.url));
const recording = await readFile(new URL("song/base.wav", import.meta.url));
const resource = await inspectSuppliedCoreResource(score, "daybreak.preview", recording, 65536, 400000);
console.log(resource.uri, resource.identity.byteLength, resource.declaredSha256 === null ? "unpinned" : "match");
