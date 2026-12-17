// SPDX-License-Identifier: MIT
import { createHash } from "node:crypto";
import { createReadStream } from "node:fs";

export function digest(bytes) {
  return createHash("sha256").update(bytes).digest("hex");
}

export function identity(bytes) {
  return { sha256: digest(bytes), byteLength: bytes.length };
}

export function asciiJson(value) {
  if (Array.isArray(value)) return "[" + value.map(asciiJson).join(",") + "]";
  if (value !== null && typeof value === "object") {
    const keys = Object.keys(value).sort((left, right) => Buffer.compare(Buffer.from(left), Buffer.from(right)));
    return "{" + keys.map(key => asciiJson(key) + ":" + asciiJson(value[key])).join(",") + "}";
  }
  return JSON.stringify(value).replace(/[\u007f-\uffff]/g, character =>
    "\\u" + character.charCodeAt(0).toString(16).padStart(4, "0"));
}

export function diagnostic(code, targetId, pointer, cause) {
  return Object.assign(new Error(cause), { code, targetId, pointer });
}

export async function readInput(path, limit, targetId, pointer) {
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

export async function captureAssets(entries) {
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
