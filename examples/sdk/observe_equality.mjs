import { readFile } from "node:fs/promises";
import { inspectOstfp, recordPackagedEqualityObservation } from "../../sdk/typescript/dist/index.js";

const source = await readFile(new URL("../../reference/ostf-5.4.0/examples/09-reproducibility.ostfp", import.meta.url));
const project = await inspectOstfp(source, {maxArchiveBytes: 100000, maxExpandedBytes: 100000, maxMembers: 25});
const result = await recordPackagedEqualityObservation(project, "different-stored-bytes", {
  observationId: "measured.bytes", environmentId: "local.comparison", observer: "OSTF example 09 comparison",
  operatingSystem: process.platform, architecture: process.arch,
}, 61);
const report = JSON.parse(Buffer.from(project.readMember(result.path).copyBytes()));
report.environments.push(result.environment);
report.observations.push(result.observation);
console.log(JSON.stringify(report, null, 2));
