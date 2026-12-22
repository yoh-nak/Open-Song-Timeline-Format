// SPDX-License-Identifier: MIT
import { rejects } from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { sdkModule } from "./tools-editing/reference-sdk.mjs";

const [fixturePath] = process.argv.slice(2);
const { entries, archives, invalid } = JSON.parse(await readFile(fixturePath, "utf8"));
const { assessOstfpNativeRestore } = await import(sdkModule("plugin-entry.js"));
const { inspectEditionOstfp } = await import(sdkModule("index.js"));
const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 8 };
const projects = new Map();
for (const [name, data] of Object.entries(archives)) {
  projects.set(name, await inspectEditionOstfp(Buffer.from(data, "base64"), limits));
}
const result = {};
for (const [name, { archive, request }] of Object.entries(entries)) {
  result[name] = await assessOstfpNativeRestore(projects.get(archive), request);
}
for (const [request, pointer] of invalid) {
  await rejects(assessOstfpNativeRestore(projects.get("original"), request),
    error => error.diagnostic?.code === "SDK.INVALID_ARGUMENT" && error.pointer === pointer);
}
console.log(JSON.stringify(result, null, 2));
