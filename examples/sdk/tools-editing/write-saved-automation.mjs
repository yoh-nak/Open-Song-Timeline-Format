import assert from "node:assert/strict";
import { readFile, writeFile } from "node:fs/promises";
import { sdkModule } from "./reference-sdk.mjs";
const {
  insertOstfpDeviceAutomationPoint, inspectEditionOstfp, removeOstfpDeviceAutomationPoint,
  replaceOstfpDeviceAutomationPoint,
} = await import(sdkModule("index.js"));

const [sourcePath, outputPath, linearPath, insertPath, removePath] = process.argv.slice(2);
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
if (insertPath) {
  const inserted = await insertOstfpDeviceAutomationPoint(source, identity, limits, lane, 2, 0.125);
  const tail = await insertOstfpDeviceAutomationPoint(source, identity, limits, lane, 8, 0.5);
  const tailProject = await inspectEditionOstfp(tail.copyBytes(), limits);
  const end = tailProject.inspectProductionAutomation(8).find(row => row.laneId === lane);
  assert.ok(end?.source === "point" && end.value === 0.5);
  await assert.rejects(insertOstfpDeviceAutomationPoint(source, identity, limits, lane, 4, 0.25),
    error => error.diagnostic.code === "SDK.INVALID_ARGUMENT");
  await assert.rejects(insertOstfpDeviceAutomationPoint(inserted.copyBytes(), identity, limits, lane, 3, 0.25),
    error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
  await assert.rejects(insertOstfpDeviceAutomationPoint(linear, await linearProject.original.identify(), limits, lane, 2, 0.125),
    error => error.diagnostic.code === "SDK.UNSUPPORTED_FORMAT");
  await writeFile(insertPath, inserted.copyBytes(), { flag: "wx" });
}
if (removePath) {
  const remove = async (archive, tick) =>
    removeOstfpDeviceAutomationPoint(archive.copyBytes(), await archive.identify(), limits, lane, tick);
  const removed = await remove(project.original, 1);
  const opened = await inspectEditionOstfp(removed.copyBytes(), limits);
  const held = opened.inspectProductionAutomation(1).find(row => row.laneId === lane);
  assert.ok(held?.source === "held" && held.value === 1);
  const head = await remove(project.original, 0);
  const headProject = await inspectEditionOstfp(head.copyBytes(), limits);
  assert.equal(headProject.inspectProductionAutomation(0).find(row => row.laneId === lane).source, "unresolved-baseline");
  const tail = await remove(head, 6);
  const single = await remove(tail, 4);
  await assert.rejects(remove(single, 1), error => error.diagnostic.code === "SDK.INVALID_ARGUMENT");
  await assert.rejects(remove(project.original, 2), error => error.diagnostic.code === "SDK.UNRESOLVED_RESOURCE");
  await assert.rejects(removeOstfpDeviceAutomationPoint(removed.copyBytes(), identity, limits, lane, 4),
    error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
  await writeFile(removePath, removed.copyBytes(), { flag: "wx" });
}
