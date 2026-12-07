import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { inspectEditionOstfp } from "../../../sdk/typescript/dist/index.js";

const [archive, connectionId, deviceId, pluginId, portId, channels, expected] = process.argv.slice(2);
const limits = { maxArchiveBytes: 1_000_000, maxMembers: 16, maxExpandedBytes: 1_000_000 };
const project = await inspectEditionOstfp(await readFile(archive), limits);
const port = { deviceId, format: "vst3", pluginId, portId, channels: Number(channels) };
assert.equal(project.inspectNativeSidechainBinding(connectionId, port), expected);
assert.equal(project.inspectNativeSidechainBinding(connectionId, { ...port, portId: "vst3-input.0" }), "port-mismatch");
