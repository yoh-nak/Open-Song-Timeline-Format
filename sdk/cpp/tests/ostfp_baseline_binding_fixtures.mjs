import { createHash } from "node:crypto";
import { readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { ByteSequence } from "../../typescript/dist/index.js";
import { readZip, writeStoredOstfp } from "../../typescript/dist/zip.js";

const output = process.argv[2];
if (!output) throw new Error("Supply an existing output directory");
const lock = JSON.parse(readFileSync("baseline.lock.json", "utf8"));
const limits = { maxArchiveBytes: 32 * 1024 * 1024, maxExpandedBytes: 64 * 1024 * 1024, maxMembers: 1000 };
const read = bytes => readZip(ByteSequence.capture(bytes, limits.maxArchiveBytes), limits);
const original = readFileSync(lock.archive);
if (createHash("sha256").update(original).digest("hex") !== lock.sha256) throw new Error("Baseline lock mismatch");
for (const { path, sha256, byteLength } of lock.members) {
  if (!path.endsWith(".ostfp")) continue;
  const project = readFileSync(join(lock.extractTo, path));
  if (project.length !== byteLength || createHash("sha256").update(project).digest("hex") !== sha256) {
    throw new Error(`Extracted baseline member does not match lock: ${path}`);
  }
  const members = await read(project);
  const mime = members.get("mimetype");
  const manifest = members.get("manifest.json");
  const scorePath = JSON.parse(Buffer.from(manifest.copyBytes()).toString("utf8")).score.path;
  const score = members.get(scorePath);
  const names = new Set(["mimetype", "manifest.json", scorePath]);
  const trailing = [...members].filter(([name]) => !names.has(name));
  const stored = writeStoredOstfp(scorePath, mime, manifest, score, trailing, limits);
  const repacked = await read(stored.copyBytes());
  if (repacked.size !== members.size) throw new Error(`Member count changed: ${path}`);
  for (const [name, member] of members) {
    if (!Buffer.from(member.copyBytes()).equals(repacked.get(name)?.copyBytes() ?? Buffer.alloc(0)) || !repacked.has(name)) {
      throw new Error(`Member bytes changed: ${path} / ${name}`);
    }
  }
  writeFileSync(join(output, "baseline-stored-" + path.split("/").at(-1)), stored.copyBytes());
}
