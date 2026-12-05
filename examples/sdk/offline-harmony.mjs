import { readFile } from "node:fs/promises";
import { generateHarmony, materializeHarmonyCandidate, materializeOstfpHarmonyCandidate,
  packageScore, openProject } from "ostf-sdk-development";

const minor = process.argv.includes("--minor");
const endings = [["--dominant-ending", "dominant"], ["--plagal-ending", "plagal"]]
  .filter(([option]) => process.argv.includes(option));
if (endings.length > 1) throw new Error("Choose one Harmony ending.");
const request = {id: "cadence", key: minor ? "A" : "C", startTick: 0,
  ...(minor ? {mode: "minor"} : {}),
  ...(endings.length ? {ending: endings[0][1]} : {})};
const maxBytes = 65536;
const limits = {maxArchiveBytes: maxBytes, maxExpandedBytes: maxBytes, maxMembers: 8};

async function prepareProject() {
  if (process.argv.includes("--existing-project")) {
    const archive = await readFile(new URL("./harmony-routing.ostfp", import.meta.url));
    const project = await openProject(archive, limits);
    const proposal = await generateHarmony(project.score.original.copyBytes(), request, maxBytes);
    return materializeOstfpHarmonyCandidate(archive, await project.original.identify(), limits, request, proposal);
  }
  const input = await readFile(new URL("./empty-score.ostf", import.meta.url));
  const proposal = await generateHarmony(input, request, maxBytes);
  const reviewed = await materializeHarmonyCandidate(input, request, proposal, maxBytes);
  const project = await packageScore(reviewed.output.copyBytes(), limits, "harmony-review", "Harmony review");
  return project.original;
}

const reopened = await openProject((await prepareProject()).copyBytes(), limits);
const score = JSON.parse(new TextDecoder().decode(reopened.score.original.copyBytes()));
console.table(score.harmony.chords.map(({label, start, duration}) => ({label, start, duration})));
