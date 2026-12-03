// Derive the offline capture windows from the TypeScript SDK's native Visit phases.
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFile } from "node:fs/promises";
import { join } from "node:path";
import { openProject } from "../../../sdk/typescript/dist/index.js";
import { inspectRecordingTimings } from "./native_recording_timing.mjs";

const directory = process.argv[2];
const sampleRate = Number(process.argv[3]);
const maximum = 16 * 1024 * 1024;
const limits = { maxArchiveBytes: maximum, maxExpandedBytes: maximum, maxMembers: 256 };

function frames(seconds, rate) {
  const [numerator, denominator = 1n] = seconds.split("/").map(BigInt);
  const scaled = numerator * BigInt(rate);
  assert.equal(scaled % denominator, 0n);
  return Number(scaled / denominator);
}

const stages = {};
for (const stage of ["seed", "peer", "saved", "undo", "redo"]) {
  const archive = await readFile(join(directory, stage + ".ostfp"));
  const project = await openProject(archive, limits);
  const entries = await inspectRecordingTimings(project, "mix/routing.json");
  assert.equal(entries.length, 2);
  const windows = Object.fromEntries(entries.map(({ region, timing }) => {
    assert.equal(region.sampleRateHz, sampleRate);
    assert.equal(timing.sourceEndFrame, String(region.sourceWindow[1]));
    return [region.channelId, [frames(timing.startSeconds, region.sampleRateHz),
      frames(timing.endSeconds, region.sampleRateHz)]];
  }));
  stages[stage] = { ostfpSha256: createHash("sha256").update(archive).digest("hex"), windows };
}
console.log(JSON.stringify(stages));
