// SPDX-License-Identifier: MIT
import { createHash } from "node:crypto";
import { createReadStream } from "node:fs";
import { parseArgs } from "node:util";
import { publishNewOutput } from "./atomic-reference-output.mjs";
import { sdkModule } from "./tools-editing/reference-sdk.mjs";

const { SDK_VERSION } = await import(sdkModule("index.js"));
const { preflightEditionOstfp } = await import(sdkModule("validation-entry.js"));
const openingLimits = { maxArchiveBytes: 2_000_000, maxExpandedBytes: 2_000_000, maxMembers: 32 };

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

async function captureAssets(entries) {
  const assets = new Map();
  let remaining = 2_000_000;
  for (const entry of entries) {
    const delimiter = entry.indexOf("=");
    const id = entry.slice(0, delimiter);
    if (delimiter <= 0 || delimiter === entry.length - 1 || assets.has(id)) {
      throw diagnostic("HANDOFF_INVALID_ARGUMENT", "delivery", "/assessment/externalAssets",
                       "Pass one --external-asset ID=FILE per supplied asset.");
    }
    if (assets.size === 32) {
      throw diagnostic("SDK.RESOURCE_LIMIT", id, "/assessment/externalAssets", "Too many supplied assets.");
    }
    const pointer = "/assessment/externalAssets/" + id.replaceAll("~", "~0").replaceAll("/", "~1");
    const bytes = await readInput(entry.slice(delimiter + 1), remaining, id, pointer);
    remaining -= bytes.length;
    assets.set(id, bytes);
  }
  return assets;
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
      "python-publisher": { type: "string" },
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
  const pythonPublisher = values["python-publisher"];
  if (pythonPublisher !== undefined && (process.platform !== "win32" || !pythonPublisher)) {
    throw diagnostic("HANDOFF_INVALID_ARGUMENT", "delivery", "/output",
                     "An explicit Python publisher is supported only on Windows.");
  }
  const archivePin = values["expected-archive-sha256"];
  if (archivePin !== undefined && !/^[a-f0-9]{64}$/u.test(archivePin)) {
    throw diagnostic("HANDOFF_INVALID_ARGUMENT", "archive", "/originalIdentity/sha256",
                     "Supply a lowercase SHA-256 digest from the earlier archive assessment.");
  }
  const source = await readInput(archive, openingLimits.maxArchiveBytes, "archive", "/assessment/archive");
  const archiveIdentity = identity(source);
  if (archivePin !== undefined && archiveIdentity.sha256 !== archivePin) {
    throw diagnostic("SDK.STALE_ARTIFACT", "archive", "/originalIdentity/sha256",
                     "The archive changed since the previous assessment.");
  }
  const payload = await readInput(prepared, 2_000_000, "payload", "/assessment/payload");
  const receiptBytes = await readInput(receipt, 65_536, "receipt", "/assessment/receipt");
  const inventory = await readInput(values.inventory, 65_536, "inventory", "/assessment/inventory");
  const preset = values["external-preset"] === undefined ? null :
    await readInput(values["external-preset"], 4096, "preset", "/assessment/preset");
  const suppliedAssets = await captureAssets(values["external-asset"] ?? []);
  const record = {
    format: "OSTF-RetainedEffectDelivery-1",
    sdkVersion: SDK_VERSION,
    operation,
    archive: archiveIdentity,
    receipt: identity(receiptBytes),
    inventory: identity(inventory),
    preset: preset === null ? null : identity(preset),
    externalAssets: Object.fromEntries(Array.from(suppliedAssets, ([id, bytes]) => [id, identity(bytes)])),
    automationMapping: await optionalIdentity(values["native-automation-map"], "automationMapping", "/assessment/automationMapping"),
    payload: identity(payload),
  };
  const sha256 = digest(asciiJson(record));
  if (sha256 !== values["expected-assessment-sha256"]) {
    throw diagnostic("SDK.STALE_ARTIFACT", "delivery", "/assessment/sha256",
                     "The checked delivery changed since the previous assessment.");
  }
  if (preset !== null) {
    const presetId = JSON.parse(receiptBytes).subjects?.externalPreset?.id;
    if (typeof presetId !== "string" || !presetId || suppliedAssets.has(presetId)) {
      throw diagnostic("HANDOFF_INVALID_ARGUMENT", "preset", "/assessment/preset",
                       "Supply one authorized snapshot for the preset declared in the receipt.");
    }
    suppliedAssets.set(presetId, preset);
  }
  const opening = await preflightEditionOstfp(source, openingLimits, suppliedAssets, {
    expectedArchiveSha256: archiveIdentity.sha256,
  });
  const operationName = operation === "native-state" ? "read" : "preview";
  const operationCheck = opening.operations[operationName];
  if (operationCheck.status === "blocked") {
    const finding = opening.operations.read.status === "blocked" ? opening.findings[0] : undefined;
    const refusal = diagnostic(finding?.code ?? "HANDOFF_PREVIEW_BLOCKED", finding?.targetId ?? "delivery",
      finding?.pointer ?? ("/operations/" + operationName), finding?.cause ?? operationCheck.reason);
    refusal.memberPath = finding?.memberPath;
    throw refusal;
  }
  const published = await publishNewOutput(values.output, payload, { pythonPublisher });
  if (published.status === "refused") {
    console.log(JSON.stringify(published));
    process.exitCode = 1;
    return;
  }
  console.log(JSON.stringify({
    status: "delivered", assessment: { ...record, sha256 }, cleanupPending: published.cleanupPending,
    ...(opening.verifiedExternalAssets ? { verifiedExternalAssets: opening.verifiedExternalAssets } : {}),
  }));
}

try {
  await main();
} catch (error) {
  console.log(JSON.stringify({
    status: "refused",
    code: error.targetId === undefined ? "HANDOFF_INVALID_ARGUMENT" : error.code,
    targetId: error.targetId ?? "delivery",
    pointer: error.pointer ?? "",
    ...(error.memberPath ? { memberPath: error.memberPath } : {}),
    cause: error.message,
  }));
  process.exitCode = 1;
}
