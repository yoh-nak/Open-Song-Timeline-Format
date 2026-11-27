import { open, stat } from "node:fs/promises";
import { SdkError } from "../dist/index.js";

export const limits = { maxArchiveBytes: 16 * 1024 * 1024, maxExpandedBytes: 64 * 1024 * 1024, maxMembers: 1000 };

export async function readBounded(path) {
  if (!(await stat(path)).isFile()) throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a regular file.");
  const file = await open(path, "r");
  try {
    const info = await file.stat();
    if (!info.isFile()) throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a regular file.");
    if (info.size > limits.maxArchiveBytes) throw new SdkError("SDK.RESOURCE_LIMIT", "Input exceeds the archive byte limit.");
    const chunks = [];
    let size = 0;
    while (true) {
      const buffer = Buffer.alloc(Math.min(64 * 1024, limits.maxArchiveBytes - size + 1));
      const { bytesRead } = await file.read(buffer);
      if (bytesRead === 0) break;
      size += bytesRead;
      if (size > limits.maxArchiveBytes) throw new SdkError("SDK.RESOURCE_LIMIT", "Input exceeds the archive byte limit.");
      chunks.push(buffer.subarray(0, bytesRead));
    }
    return Buffer.concat(chunks, size);
  } finally {
    await file.close();
  }
}

