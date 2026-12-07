import { readFile } from "node:fs/promises";
import { parseArgs } from "node:util";
import { generateHarmony, materializeHarmonyCandidate, materializeOstfpHarmonyCandidate,
  packageScore, openProject } from "ostf-sdk-development";

const {values} = parseArgs({options: {
  minor: {type: "boolean"},
  "harmonic-minor": {type: "boolean"},
  "dominant-ending": {type: "boolean"},
  "plagal-ending": {type: "boolean"},
  "existing-project": {type: "boolean"},
  waltz: {type: "boolean"},
  "six-eight": {type: "boolean"},
  "mixed-meter": {type: "boolean"},
  seed: {type: "string"},
}});
if (values.minor && values["harmonic-minor"]) throw new Error("Choose one minor scale.");
const mode = values["harmonic-minor"] ? "harmonic-minor" : values.minor ? "minor" : undefined;
const endings = [["dominant-ending", "dominant"], ["plagal-ending", "plagal"]]
  .filter(([option]) => values[option]);
if (endings.length > 1) throw new Error("Choose one Harmony ending.");
const meterOptions = [values.waltz, values["six-eight"], values["mixed-meter"]].filter(Boolean);
if (meterOptions.length > 1) throw new Error("Choose one meter example.");
if (meterOptions.length && values["existing-project"]) {
  throw new Error("Meter options use the standalone example.");
}
if (values.seed !== undefined && !/^\d+$/u.test(values.seed)) throw new Error("Seed must be an unsigned integer.");
const request = {id: "cadence", key: mode ? "A" : "C", startTick: values["mixed-meter"] ? 1920 : 0,
  ...(mode ? {mode} : {}),
  ...(endings.length ? {ending: endings[0][1]} : {}),
  ...(values.seed === undefined ? {} : {seed: Number(values.seed)})};
const maxBytes = 65536;
const limits = {maxArchiveBytes: maxBytes, maxExpandedBytes: maxBytes, maxMembers: 8};

async function prepareProject() {
  if (values["existing-project"]) {
    const archive = await readFile(new URL("./harmony-routing.ostfp", import.meta.url));
    const project = await openProject(archive, limits);
    const proposal = await generateHarmony(project.score.original.copyBytes(), request, maxBytes);
    return materializeOstfpHarmonyCandidate(archive, await project.original.identify(), limits, request, proposal);
  }
  let input = await readFile(new URL("./empty-score.ostf", import.meta.url));
  if (meterOptions.length) {
    const score = JSON.parse(input);
    if (values["mixed-meter"]) {
      score.ppq = 480;
      score.timeline.meterChanges.push({at: 1920, numerator: 6, denominator: 8}, {at: 7680, numerator: 3, denominator: 4});
    } else {
      const meter = score.timeline.meterChanges[0];
      meter.numerator = values["six-eight"] ? 6 : 3;
      meter.denominator = values["six-eight"] ? 8 : 4;
    }
    input = Buffer.from(JSON.stringify(score));
  }
  const proposal = await generateHarmony(input, request, maxBytes);
  const reviewed = await materializeHarmonyCandidate(input, request, proposal, maxBytes);
  const project = await packageScore(reviewed.output.copyBytes(), limits, "harmony-review", "Harmony review");
  return project.original;
}

const reopened = await openProject((await prepareProject()).copyBytes(), limits);
const score = JSON.parse(new TextDecoder().decode(reopened.score.original.copyBytes()));
console.table(score.harmony.chords.map(({label, start, duration}) => ({label, start, duration})));
