// SPDX-License-Identifier: MIT
import { createHash } from "node:crypto";
import { createReadStream } from "node:fs";
import { link, mkdtemp, rmdir, unlink, writeFile } from "node:fs/promises";
import { dirname, join } from "node:path";
import { parseArgs } from "node:util";
import { sdkModule } from "./tools-editing/reference-sdk.mjs";

const { SDK_VERSION } = await import(sdkModule("index.js"));

function digest(bytes) {
  return createHash("sha256").update(bytes).digest("hex");
}

function identity(bytes) {
  return { sha256: digest(bytes), byteLength: bytes.length };
}

function asciiJson(value) {
  if (value !== null && typeof value === "object") {
    const keys = Object.keys(value).sort((left, right) => Buffer.compare(Buffer.from(left), Buffer.from(right)));
    return "{" + keys.map(key => asciiJson(key) + ":" + asciiJson(value[key])).join(",") + "}";
  }
  return JSON.stringify(value).replace(/[\u007f-\uffff]/g, character =>
    "\\u" + character.charCodeAt(0).toString(16).padStart(4, "0"));
}

function diagnostic(code, targetId, pointer, cause) {
  return Object.assign(new Error(cause), { code, targetId, pointer });
}

async function readInput(path, limit, targetId, pointer) {
  const chunks = [];
  try {
    for await (const chunk of createReadStream(path, { end: limit })) chunks.push(chunk);
  } catch {
    throw diagnostic("SDK.UNRESOLVED_RESOURCE", targetId, pointer, "The selected input could not be read.");
  }
  const bytes = Buffer.concat(chunks);
  if (bytes.length > limit) {
    throw diagnostic("SDK.RESOURCE_LIMIT", targetId, pointer, "The selected input exceeds the receiver's byte limit.");
  }
  return bytes;
}

async function optionalIdentity(path, targetId, pointer) {
  return path === undefined ? null : identity(await readInput(path, 4096, targetId, pointer));
}

async function assetIdentities(entries) {
  const assets = Object.create(null);
  let remaining = 2_000_000;
  for (const entry of entries) {
    const delimiter = entry.indexOf("=");
    const id = entry.slice(0, delimiter);
    if (delimiter <= 0 || delimiter === entry.length - 1 || Object.hasOwn(assets, id)) {
      throw diagnostic("HANDOFF_INVALID_ARGUMENT", "delivery", "/assessment/externalAssets",
                       "Pass one --external-asset ID=FILE per supplied asset.");
    }
    if (Object.keys(assets).length === 32) {
      throw diagnostic("SDK.RESOURCE_LIMIT", id, "/assessment/externalAssets", "Too many supplied assets.");
    }
    const pointer = "/assessment/externalAssets/" + id.replaceAll("~", "~0").replaceAll("/", "~1");
    const bytes = await readInput(entry.slice(delimiter + 1), remaining, id, pointer);
    remaining -= bytes.length;
    assets[id] = identity(bytes);
  }
  return assets;
}

async function commit(destination, payload) {
  let stage;
  let staged;
  let cleanupPending = false;
  try {
    stage = await mkdtemp(join(dirname(destination), ".ostf-delivery-"));
    staged = join(stage, "payload");
    await writeFile(staged, payload, { flag: "wx" });
    await link(staged, destination);
  } catch (error) {
    if (error.code === "EEXIST") {
      throw diagnostic("HANDOFF_OUTPUT_EXISTS", "delivery", "/output", "The destination already exists.");
    }
    throw diagnostic("HANDOFF_OUTPUT_UNAVAILABLE", "delivery", "/output",
                     "The destination could not atomically accept a new file.");
  } finally {
    if (stage !== undefined) {
      try {
        await unlink(staged).catch(error => { if (error.code !== "ENOENT") throw error; });
        await rmdir(stage);
      } catch {
        cleanupPending = true;
      }
    }
  }
  return cleanupPending;
}

async function main() {
  const { values, positionals } = parseArgs({
    allowPositionals: true,
    options: {
      inventory: { type: "string" },
      "external-preset": { type: "string" },
      "external-asset": { type: "string", multiple: true },
      "native-automation-map": { type: "string" },
      operation: { type: "string" },
      "expected-assessment-sha256": { type: "string" },
      "expected-archive-sha256": { type: "string" },
      output: { type: "string" },
    },
  });
  const [archive, receipt, prepared] = positionals;
  const operation = values.operation ?? "retained-audio";
  if (positionals.length !== 3 || !values.inventory || !values.output ||
      !/^[a-f0-9]{64}$/u.test(values["expected-assessment-sha256"] ?? "") ||
      !["retained-audio", "native-state"].includes(operation) ||
      (operation !== "native-state" && values["native-automation-map"] !== undefined)) {
    throw diagnostic("HANDOFF_INVALID_ARGUMENT", "delivery", "",
                     "Supply the archive, receipt, prepared payload, inventory, approved digest and new destination.");
  }
  const archivePin = values["expected-archive-sha256"];
  let archiveIdentity;
  if (archivePin !== undefined) {
    if (!/^[a-f0-9]{64}$/u.test(archivePin)) {
      throw diagnostic("HANDOFF_INVALID_ARGUMENT", "archive", "/originalIdentity/sha256",
                       "Supply a lowercase SHA-256 digest from the earlier archive assessment.");
    }
    archiveIdentity = identity(await readInput(archive, 2_000_000, "archive", "/assessment/archive"));
    if (archiveIdentity.sha256 !== archivePin) {
      throw diagnostic("SDK.STALE_ARTIFACT", "archive", "/originalIdentity/sha256",
                       "The archive changed since the previous assessment.");
    }
  }
  const payload = await readInput(prepared, 2_000_000, "payload", "/assessment/payload");
  const record = {
    format: "OSTF-RetainedEffectDelivery-1",
    sdkVersion: SDK_VERSION,
    operation,
    archive: archiveIdentity ?? identity(await readInput(archive, 2_000_000, "archive", "/assessment/archive")),
    receipt: identity(await readInput(receipt, 65_536, "receipt", "/assessment/receipt")),
    inventory: identity(await readInput(values.inventory, 65_536, "inventory", "/assessment/inventory")),
    preset: await optionalIdentity(values["external-preset"], "preset", "/assessment/preset"),
    externalAssets: await assetIdentities(values["external-asset"] ?? []),
    automationMapping: await optionalIdentity(values["native-automation-map"], "automationMapping", "/assessment/automationMapping"),
    payload: identity(payload),
  };
  const sha256 = digest(asciiJson(record));
  if (sha256 !== values["expected-assessment-sha256"]) {
    throw diagnostic("SDK.STALE_ARTIFACT", "delivery", "/assessment/sha256",
                     "The checked delivery changed since the previous assessment.");
  }
  const cleanupPending = await commit(values.output, payload);
  console.log(JSON.stringify({ status: "delivered", assessment: { ...record, sha256 }, cleanupPending }));
}

try {
  await main();
} catch (error) {
  console.log(JSON.stringify({
    status: "refused",
    code: error.targetId === undefined ? "HANDOFF_INVALID_ARGUMENT" : error.code,
    targetId: error.targetId ?? "delivery",
    pointer: error.pointer ?? "",
    cause: error.message,
  }));
  process.exitCode = 1;
}
