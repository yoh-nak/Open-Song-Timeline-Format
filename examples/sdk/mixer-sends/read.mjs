import { readFile } from "node:fs/promises";
import { openProject } from "ostf-sdk-development";

const file = process.argv[2] ?? "examples/sdk/mixer-sends/two-sends.ostfp";
const bytes = await readFile(file);
const project = await openProject(bytes, {
  maxArchiveBytes: 4 * 1024 * 1024, maxMembers: 64, maxExpandedBytes: 8 * 1024 * 1024,
});
const routing = project.productionRouting;
if (!routing) throw new Error("Choose a project with a Production Session.");

for (const edge of routing.edges.filter(e => e.kind === "send")) {
  console.log(edge.id, edge.sourceChannelId, "->", edge.targetChannelId, edge.enabled ? "on" : "off");
}
for (const issue of routing.issues) console.error(issue.path, issue.code);
if (routing.issues.length) process.exitCode = 1;
