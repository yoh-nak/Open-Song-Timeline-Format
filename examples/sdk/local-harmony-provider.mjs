// SPDX-License-Identifier: MIT
import { execFile } from "node:child_process";
import { randomUUID } from "node:crypto";
import { readFile } from "node:fs/promises";
import { fileURLToPath } from "node:url";
import { parseArgs } from "node:util";
import { generateHarmony, materializeHarmonyCandidate } from "ostf-sdk-development";

const {positionals, values} = parseArgs({
  allowPositionals: true,
  options: {seed: {type: "string"}, waltz: {type: "boolean"}, "six-eight": {type: "boolean"},
    "meter-context": {type: "boolean"}, "harmonic-minor": {type: "boolean"}},
});
const [executable, script = fileURLToPath(new URL("./local-harmony-worker.py", import.meta.url))] = positionals;
if (!executable || positionals.length > 2) {
  console.error("Usage: node local-harmony-provider.mjs PYTHON_EXECUTABLE [WORKER_PATH] [--seed UINT32] [--waltz | --six-eight] [--meter-context] [--harmonic-minor]");
  process.exit(2);
}
if (values.seed !== undefined && !/^\d+$/u.test(values.seed)) throw new Error("Seed must be an unsigned integer.");
if (values.waltz && values["six-eight"]) throw new Error("Choose one meter for the source Score.");

const wireLimit = 4096;
const timeout = 3000;

function exchange(message) {
  const bytes = Buffer.from(JSON.stringify(message));
  if (bytes.length > wireLimit) throw new Error("Harmony provider request exceeds its byte limit.");
  return new Promise((resolve, reject) => {
    const env = process.platform === "win32" && process.env.SystemRoot ? {SystemRoot: process.env.SystemRoot} : {};
    const child = execFile(executable, ["-I", "-B", script], {
      env, encoding: "buffer", maxBuffer: wireLimit, timeout, windowsHide: true,
    }, (error, output) => {
      if (error) {
        reject(new Error("Local Harmony worker failed, timed out or exceeded its output limit."));
      } else {
        resolve(output);
      }
    });
    child.stdin.on("error", reject);
    child.stdin.end(bytes);
  });
}

async function provider({key, mode, ending, ppq, startTick, ticksPerBar, meter, seed}) {
  const requestId = randomUUID();
  const version = values["meter-context"] ? 2 : 1;
  const context = {key, mode: mode ?? "major", ending: ending ?? null, ppq, startTick, ticksPerBar,
    ...(version === 2 ? {meter} : {}),
    ...(seed === undefined ? {} : {seed})};
  const reply = JSON.parse(new TextDecoder("utf-8", {fatal: true}).decode(await exchange({
    version, operation: "harmony-degrees", requestId, context,
  })));
  if (reply?.version !== version || reply.requestId !== requestId || Object.keys(reply).length !== 3 ||
      !reply.result || typeof reply.result !== "object" || Object.keys(reply.result).length !== 3 ||
      !Array.isArray(reply.result.degrees)) {
    throw new Error("Unexpected Harmony worker reply.");
  }
  return reply.result;
}

let source = await readFile(new URL("./empty-score.ostf", import.meta.url));
if (values.waltz || values["six-eight"]) {
  const score = JSON.parse(source);
  Object.assign(score.timeline.meterChanges[0], values["six-eight"] ? {numerator: 6, denominator: 8} : {numerator: 3});
  source = Buffer.from(JSON.stringify(score));
}
const harmonicMinor = values["harmonic-minor"];
const request = {id: "review-local", key: harmonicMinor ? "A" : "C", startTick: 0, ending: "dominant",
  ...(harmonicMinor ? {mode: "harmonic-minor"} : {}),
  ...(values.seed === undefined ? {} : {seed: Number(values.seed)})};
const limit = 65536;
const candidate = await generateHarmony(source, request, limit, provider);
const reviewed = await materializeHarmonyCandidate(source, request, candidate, limit);
const score = JSON.parse(new TextDecoder().decode(reviewed.output.copyBytes()));
console.log(JSON.stringify({
  engine: candidate.provider.engineId,
  ...(request.seed === undefined ? {} : {seed: request.seed}),
  ...(harmonicMinor ? {mode: request.mode} : {}),
  ...(request.seed !== undefined || harmonicMinor ? {engineVersion: candidate.provider.engineVersion} : {}),
  scoreSha256: (await reviewed.output.identify()).sha256,
  chords: score.harmony.chords.map(({label, start}) => ({label, start})),
}));
