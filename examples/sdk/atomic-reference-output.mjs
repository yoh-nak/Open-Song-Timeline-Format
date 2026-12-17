// SPDX-License-Identifier: MIT
import { spawnSync } from "node:child_process";
import { link, lstat, mkdtemp, rmdir, unlink, writeFile } from "node:fs/promises";
import { dirname, join, resolve } from "node:path";

const WINDOWS_PUBLISH = [
  "import os, sys",
  "try:",
  "    os.rename(sys.argv[1], sys.argv[2])",
  "except FileExistsError:",
  "    sys.exit(3)",
].join("\n");

/** Publish a complete reference payload with no replacement of an existing destination. */
export async function publishNewOutput(destination, bytes, { pythonPublisher } = {}) {
  const path = resolve(destination);
  let stage;
  let staged;
  let refusal;
  let cleanupPending = false;
  try {
    stage = await mkdtemp(join(dirname(path), ".ostf-output-"));
    staged = join(stage, "payload");
    await writeFile(staged, bytes, { flag: "wx" });
    if (process.platform === "win32" && pythonPublisher) {
      // Windows os.rename refuses an existing destination. Both paths are on the same volume.
      const result = spawnSync(pythonPublisher, ["-I", "-B", "-c", WINDOWS_PUBLISH, staged, path],
        { timeout: 30_000, windowsHide: true });
      if (result.status === 3) {
        throw Object.assign(new Error("The destination already exists."), { code: "EEXIST" });
      }
      if (result.status !== 0) {
        // If the staging file moved, a lost helper reply cannot prove that publishing failed.
        try {
          await lstat(staged);
        } catch {
          throw Object.assign(new Error("The publisher did not confirm its result."), { code: "OUTPUT_UNCERTAIN" });
        }
        throw new Error("The publisher did not confirm its result.");
      }
    } else {
      await link(staged, path);
    }
  } catch (error) {
    const [code, cause] = error.code === "EEXIST"
      ? ["HANDOFF_OUTPUT_EXISTS", "The destination already exists."]
      : error.code === "OUTPUT_UNCERTAIN"
        ? ["HANDOFF_OUTPUT_UNCERTAIN", "Verify the destination bytes against the approved output before retrying."]
        : ["HANDOFF_OUTPUT_UNAVAILABLE", "The destination could not atomically accept a new file."];
    refusal = { status: "refused", code, targetId: "delivery", pointer: "/output", cause };
  } finally {
    if (stage !== undefined) {
      if (staged !== undefined) {
        try {
          await unlink(staged);
        } catch (error) {
          if (error.code !== "ENOENT") cleanupPending = true;
        }
      }
      try {
        await rmdir(stage);
      } catch {
        cleanupPending = true;
      }
    }
  }
  return refusal ? { ...refusal, ...(cleanupPending ? { cleanupPending } : {}) }
    : { status: "published", cleanupPending };
}
