import { link, mkdtemp, open, rmdir, stat, unlink, writeFile } from "node:fs/promises";
import { dirname, join } from "node:path";
import { SdkError } from "../dist/index.js";

export const limits = { maxArchiveBytes: 16 * 1024 * 1024, maxExpandedBytes: 64 * 1024 * 1024, maxMembers: 1000 };

export async function writeNew(destination, bytes) {
  const staging = await mkdtemp(join(dirname(destination), ".ostf-output-"));
  const temporary = join(staging, "artifact");
  try {
    await writeFile(temporary, bytes, { flag: "wx" });
    await link(temporary, destination);
  } finally {
    try {
      await unlink(temporary);
    } catch (error) {
      if (error?.code !== "ENOENT") throw error;
    } finally {
      await rmdir(staging);
    }
  }
}

export async function readBounded(path, maxBytes = limits.maxArchiveBytes) {
  if (!(await stat(path)).isFile()) throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a regular file.");
  const file = await open(path, "r");
  try {
    const info = await file.stat();
    if (!info.isFile()) throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a regular file.");
    if (info.size > maxBytes) throw new SdkError("SDK.RESOURCE_LIMIT", "Input exceeds the byte limit.");
    const chunks = [];
    let size = 0;
    while (true) {
      const buffer = Buffer.alloc(Math.min(64 * 1024, maxBytes - size + 1));
      const { bytesRead } = await file.read(buffer);
      if (bytesRead === 0) break;
      size += bytesRead;
      if (size > maxBytes) throw new SdkError("SDK.RESOURCE_LIMIT", "Input exceeds the byte limit.");
      chunks.push(buffer.subarray(0, bytesRead));
    }
    return Buffer.concat(chunks, size);
  } finally {
    await file.close();
  }
}

