// SPDX-License-Identifier: MIT
import { execFile } from "node:child_process";
import { randomUUID } from "node:crypto";
import { readFile } from "node:fs/promises";
import { fileURLToPath } from "node:url";
import { generateHarmony, materializeHarmonyCandidate } from "ostf-sdk-development";

const [executable, script = fileURLToPath(new URL("./local-harmony-worker.py", import.meta.url))] =
  process.argv.slice(2);
if (!executable || process.argv.length > 4) {
  console.error("Usage: node local-harmony-provider.mjs PYTHON_EXECUTABLE [WORKER_PATH]");
  process.exit(2);
}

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

async function provider({key, mode, ending, ppq, startTick, ticksPerBar}) {
  const requestId = randomUUID();
  const context = {key, mode: mode ?? "major", ending: ending ?? null, ppq, startTick, ticksPerBar};
  const reply = JSON.parse(new TextDecoder("utf-8", {fatal: true}).decode(await exchange({
    version: 1, operation: "harmony-degrees", requestId, context,
  })));
  if (reply?.version !== 1 || reply.requestId !== requestId || Object.keys(reply).length !== 3 ||
      !reply.result || typeof reply.result !== "object" || Object.keys(reply.result).length !== 3 ||
      !Array.isArray(reply.result.degrees)) {
    throw new Error("Unexpected Harmony worker reply.");
  }
  return reply.result;
}

const source = await readFile(new URL("./empty-score.ostf", import.meta.url));
const request = {id: "review-local", key: "C", startTick: 0, ending: "dominant"};
const limit = 65536;
const candidate = await generateHarmony(source, request, limit, provider);
const reviewed = await materializeHarmonyCandidate(source, request, candidate, limit);
const score = JSON.parse(new TextDecoder().decode(reviewed.output.copyBytes()));
console.log(JSON.stringify({
  engine: candidate.provider.engineId,
  scoreSha256: (await reviewed.output.identify()).sha256,
  chords: score.harmony.chords.map(({label, start}) => ({label, start})),
}));
