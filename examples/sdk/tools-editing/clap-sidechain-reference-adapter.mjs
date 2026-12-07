import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import { readFile, writeFile } from "node:fs/promises";
import { fileURLToPath } from "node:url";
import { inspectEditionOstfp, replaceOstfpPluginState } from "../../../sdk/typescript/dist/index.js";

const [probe, modulePath, operation, ...args] = process.argv.slice(2);
const limits = { maxArchiveBytes: 1_000_000, maxMembers: 16, maxExpandedBytes: 1_000_000 };
const replay = fileURLToPath(new URL("./replay-clap-sidechain.mjs", import.meta.url));

function run(executable, parameters, input) {
  const result = spawnSync(executable, parameters, { input, encoding: "utf8", timeout: 30_000 });
  if (result.error) throw result.error;
  if (result.status !== 0) throw new Error(`Reference host failed with exit code ${result.status}\n${result.stderr}`);
  return result.stdout;
}

if (operation === "save") {
  const [input, output, channel, device] = args;
  assert.equal(args.length, 4);
  const source = await readFile(input);
  const project = await inspectEditionOstfp(source, limits);
  const slot = project.inspectProductionDeviceChain(channel).find(item => item.deviceId === device);
  assert.ok(slot?.enabled && !slot.bypass && slot.plugin?.format === "clap" && slot.stateBytes);
  const state = Buffer.from(slot.stateBytes.copyBytes()).toString("hex");
  const commands = [`restore ${state}`, "read", "set 0 -18 -12", "set 1 4 2", "read", "state", "quit"];
  const lines = run(probe, [modulePath, "--sidechain-parameter-session"], commands.join("\n") + "\n").trimEnd().split(/\r?\n/);
  assert.equal(lines[0], `ready ${slot.plugin.pluginId}`);
  assert.deepEqual(lines.slice(4, 9), ["restored", "values -18 4", "value -12", "value 2", "values -12 2"]);
  assert.match(lines[9], /^state [0-9a-f]+$/);
  const updated = Buffer.from(lines[9].slice(6), "hex");
  const result = await replaceOstfpPluginState(source, await project.original.identify(), limits,
    channel, device, "clap", slot.plugin.pluginId, updated);
  await writeFile(output, result.copyBytes(), { flag: "wx" });
} else if (operation === "reopen") {
  const [saved, output, observation, channel, device] = args;
  assert.equal(args.length, 5);
  const result = JSON.parse(run(process.execPath, [replay, saved, probe, modulePath, channel, device, observation]));
  await writeFile(output, Buffer.from(result.pcm, "base64"), { flag: "wx" });
} else if (operation === "reopen-native") {
  const [saved, requestPath, output, observation] = args;
  assert.equal(args.length, 4);
  const request = JSON.parse(await readFile(requestPath, "utf8"));
  assert.equal(request.format, "OSTF-CLAP-Native-Reopen-1");
  assert.ok([44_100, 48_000].includes(request.sampleRate));
  assert.ok(Number.isSafeInteger(request.frames) && request.frames > 0 && request.frames <= request.sampleRate);
  assert.deepEqual([request.programLayout, request.detectorLayout], ["stereo-lr", "mono"]);
  const archive = await readFile(saved);
  assert.deepEqual(request.openedArchive, { byteLength: archive.length, sha256: createHash("sha256").update(archive).digest("hex") });
  const result = JSON.parse(run(process.execPath, [replay, saved, probe, modulePath, request.channelId, request.deviceId,
    observation, String(request.frames), String(request.sampleRate)]));
  await writeFile(output, Buffer.from(result.pcm, "base64"), { flag: "wx" });
} else {
  throw new Error("Expected save, reopen or reopen-native");
}
