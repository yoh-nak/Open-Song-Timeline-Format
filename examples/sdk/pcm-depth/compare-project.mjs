import { readFile } from "node:fs/promises";
import { inspectOstfp, recomputePackagedObservation } from "ostf-sdk-development";

const read = name => readFile(new URL(name, import.meta.url));
const profile = await read("profile.json");
const project = await inspectOstfp(await read("reference-project.ostfp"), {
  maxArchiveBytes: 16384, maxExpandedBytes: 16384, maxMembers: 5,
});
const suppliedTake = await read("take-24.wav");
const comparison = await recomputePackagedObservation(
  profile, 8192, "read-measurement", 0, project, "report.json",
  8192, 4096, 8192, 2, { externalResources: new Map([["subject", suppliedTake]]) },
);
console.log(comparison.externallySuppliedResourceIds.join(","),
  comparison.computedStatus, comparison.comparedFrames, comparison.computedValue * 8388608);
