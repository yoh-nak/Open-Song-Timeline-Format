import { createHash } from "node:crypto";
import { writeFileSync } from "node:fs";
import { join } from "node:path";
import { ByteSequence } from "../../typescript/dist/index.js";
import { writeStoredOstfp } from "../../typescript/dist/zip.js";

const output = process.argv[2];
if (!output) throw new Error("Supply an existing output directory");
const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 16 };
const capture = bytes => ByteSequence.capture(bytes, limits.maxArchiveBytes);
const sha256 = bytes => createHash("sha256").update(bytes).digest("hex");
const json = value => Buffer.from(JSON.stringify(value));
const asset = Buffer.from("score resource");
const descriptor = { id: "asset", path: "assets/sample.txt", purpose: "other",
  mediaType: "text/plain", sha256: sha256(asset), sizeBytes: asset.length };
const resource = { id: "sample", kind: "text", uri: "assets/sample.txt",
  mediaType: descriptor.mediaType, sha256: descriptor.sha256, byteLength: asset.length };

// Minimal Score registry fixtures for the scoped C++ reader.
for (const [name, resources] of [
  ["valid", [resource]],
  ["wrong-digest", [{ ...resource, sha256: "0".repeat(64) }]],
  ["missing", []],
  ["duplicate", [resource, resource]],
  ["wrong-kind", [{ ...resource, kind: "coefficients" }]],
  ["missing-uri", [{ ...resource, uri: undefined }]],
]) {
  const score = json({ format: "OSTF", version: "6.0.0", resources });
  const manifest = json({ packageFormat: "OSTFP", packageVersion: "2.0.0",
    score: { format: "OSTF", version: "6.0.0", path: "score.ostf", sha256: sha256(score) },
    documents: [], assets: [descriptor],
    bindings: [{ documentPath: "score.ostf", resourceKind: "coreResource", resourceId: "sample", assetId: "asset" }],
  });
  const archive = writeStoredOstfp("score.ostf", capture(Buffer.from("application/vnd.ostf-project+zip")),
    capture(manifest), capture(score), [[descriptor.path, capture(asset)]], limits);
  writeFileSync(join(output, `ostfp-score-binding-${name}.ostfp`), archive.copyBytes());
}

for (const [role, family, profileVersion, resourceKind, kind, baseline] of [
  ["expression", "OSTF-Musical-Expression", "1.1.0", "expressionResource", "mapping", false],
  ["generation", "OSTF-Generative-Music", "1.1.0", "generationResource", "evidence", true],
  ["reproducibility", "OSTF-Reproducibility", "1.0.0", "reproducibilityResource", "source", true],
]) {
  const version = baseline ? "5.4.0" : "6.0.0";
  const score = json({ format: "OSTF", version, resources: [] });
  const path = `${role}.json`;
  const document = json({ profile: family, profileVersion, resources: [{ ...resource, kind }] });
  const manifest = json({ packageFormat: "OSTFP", packageVersion: baseline ? "1.4.0" : "2.0.0",
    score: { format: "OSTF", version, path: "score.ostf", sha256: sha256(score) },
    documents: [{ path, role, family, version: profileVersion, sha256: sha256(document) }],
    assets: [descriptor], bindings: [{ documentPath: path, resourceKind, resourceId: "sample", assetId: "asset" }],
  });
  const archive = writeStoredOstfp("score.ostf", capture(Buffer.from("application/vnd.ostf-project+zip")),
    capture(manifest), capture(score), [[path, capture(document)], [descriptor.path, capture(asset)]], limits);
  writeFileSync(join(output, `ostfp-binding-${role}.ostfp`), archive.copyBytes());
}
