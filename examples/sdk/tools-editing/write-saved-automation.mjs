import assert from "node:assert/strict";
import { readFile, writeFile } from "node:fs/promises";
import { inspectEditionOstfp, replaceOstfpDeviceAutomationPoint } from "../../../sdk/typescript/dist/index.js";

const [sourcePath, outputPath, linearPath] = process.argv.slice(2);
const limits = { maxArchiveBytes: 1_000_000, maxMembers: 16, maxExpandedBytes: 1_000_000 };
const source = await readFile(sourcePath);
const project = await inspectEditionOstfp(source, limits);
const identity = await project.original.identify();
const lane = "vst3-gain-lane";
const write = (archive, expected, laneId, tick, value) =>
  replaceOstfpDeviceAutomationPoint(archive, expected, limits, laneId, tick, value);
const edited = await write(source, identity, lane, 4, 0.125);
assert.deepEqual(Buffer.from((await write(source, identity, lane, 4, 0.25)).copyBytes()), source);
await assert.rejects(write(edited.copyBytes(), identity, lane, 4, 0.25),
  error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
await assert.rejects(write(source, identity, lane, 3, 0.125),
  error => error.diagnostic.code === "SDK.UNRESOLVED_RESOURCE");
await assert.rejects(write(source, identity, lane, 4, true),
  error => error.diagnostic.code === "SDK.INVALID_ARGUMENT");
const linear = await readFile(linearPath);
const linearProject = await inspectEditionOstfp(linear, limits);
await assert.rejects(write(linear, await linearProject.original.identify(), lane, 4, 0.125),
  error => error.diagnostic.code === "SDK.UNSUPPORTED_FORMAT");
await writeFile(outputPath, edited.copyBytes(), { flag: "wx" });
