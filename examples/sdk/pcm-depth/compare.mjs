import { readFile } from "node:fs/promises";
import { recomputeImplementationObservationPcm } from "ostf-sdk-development/audio-analysis";

const read = name => readFile(new URL(name, import.meta.url));
const resources = new Map([
  ["subject", await read("take-24.wav")],
  ["reference", await read("reference-16.wav")],
]);
const result = await recomputeImplementationObservationPcm(
  await read("profile.json"), 8192, "read-measurement", 0,
  await read("report.json"), 8192, resources, 4096, 8192, 2,
);
console.log(result.computedStatus, result.comparedFrames, result.computedValue * 8388608);
