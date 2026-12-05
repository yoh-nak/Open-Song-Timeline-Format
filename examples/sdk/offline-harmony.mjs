import { readFile } from "node:fs/promises";
import { generateHarmony, materializeHarmonyCandidate, packageScore, openProject } from "ostf-sdk-development";

const input = await readFile(new URL("./empty-score.ostf", import.meta.url));
const request = {id: "cadence", key: "C", startTick: 0};
const maxBytes = 65536;
const limits = {maxArchiveBytes: maxBytes, maxExpandedBytes: maxBytes, maxMembers: 8};

const proposal = await generateHarmony(input, request, maxBytes);
const reviewed = await materializeHarmonyCandidate(input, request, proposal, maxBytes);
const project = await packageScore(reviewed.output.copyBytes(), limits, "harmony-review", "Harmony review");
const reopened = await openProject(project.original.copyBytes(), limits);
const score = JSON.parse(new TextDecoder().decode(reopened.score.original.copyBytes()));
console.table(score.harmony.chords.map(({label, start, duration}) => ({label, start, duration})));
