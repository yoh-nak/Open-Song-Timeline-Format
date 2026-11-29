import { createHash } from "node:crypto";
import { writeFileSync } from "node:fs";
import { join } from "node:path";
import { deflateRawSync } from "node:zlib";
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

function writeDescriptorFixtures(bytes) {
  const original = Buffer.from(bytes);
  const central = original.readUInt32LE(original.length - 6);
  let last = central;
  const records = [];
  for (let at = central; at < original.length - 22;) {
    last = at;
    at += 46 + original.readUInt16LE(at + 28);
    records.push(original.subarray(last, at));
  }
  for (const signed of [false, true]) {
    const header = Buffer.from(original.subarray(0, central));
    const tail = Buffer.from(original.subarray(central));
    const entry = last - central;
    const local = tail.readUInt32LE(entry + 42);
    header.writeUInt16LE(header.readUInt16LE(local + 6) | 8, local + 6);
    header.fill(0, local + 14, local + 26);
    tail.writeUInt16LE(tail.readUInt16LE(entry + 8) | 8, entry + 8);
    const fields = tail.subarray(entry + 16, entry + 28);
    const prefix = signed ? Buffer.from([0x50, 0x4b, 0x07, 0x08]) : Buffer.alloc(0);
    tail.writeUInt32LE(central + prefix.length + fields.length, tail.length - 6);
    const label = signed ? "signed" : "unsigned";
    writeFileSync(join(output, `ostfp-score-binding-descriptor-${label}.ostfp`), Buffer.concat([header, prefix, fields, tail]));
    if (signed) {
      const invalid = Buffer.from(fields);
      invalid[4] ^= 1;
      writeFileSync(join(output, "ostfp-descriptor-wrong-size.ostfp"), Buffer.concat([header, prefix, invalid, tail]));
      const packed = deflateRawSync(asset);
      const data = central - asset.length;
      header.writeUInt16LE(8, local + 8);
      tail.writeUInt16LE(8, entry + 10);
      fields.writeUInt32LE(packed.length, 4);
      tail.writeUInt32LE(data + packed.length + prefix.length + fields.length, tail.length - 6);
      const reordered = [tail.subarray(entry, tail.length - 22), ...records.slice(0, -1).reverse()];
      writeFileSync(join(output, "ostfp-score-binding-descriptor-deflate.ostfp"),
        Buffer.concat([header.subarray(0, data), packed, prefix, fields, ...reordered, tail.subarray(-22)]));
    }
  }
}

function writeZip64Fixtures(bytes) {
  const original = Buffer.from(bytes);
  const end = original.length - 22;
  const central = original.readUInt32LE(end + 16);
  let last = central;
  for (let at = central; at < end;) {
    last = at;
    at += 46 + original.readUInt16LE(at + 28);
  }
  const local = original.readUInt32LE(last + 42);
  const data = central - asset.length;
  const wide = values => {
    const extra = Buffer.alloc(4 + 8 * values.length);
    extra.writeUInt16LE(1);
    extra.writeUInt16LE(extra.length - 4, 2);
    values.forEach((value, index) => extra.writeBigUInt64LE(BigInt(value), 4 + 8 * index));
    return extra;
  };
  const localExtra = wide([asset.length, asset.length]);
  const centralExtra = wide([asset.length, asset.length, local]);
  const localHeaders = Buffer.from(original.subarray(0, data));
  localHeaders.fill(0xff, local + 18, local + 26);
  localHeaders.writeUInt16LE(localExtra.length, local + 28);
  const entries = Buffer.from(original.subarray(central, end));
  const entry = last - central;
  entries.fill(0xff, entry + 20, entry + 28);
  entries.writeUInt16LE(centralExtra.length, entry + 30);
  entries.writeUInt32LE(0xffffffff, entry + 42);
  const record = Buffer.alloc(56);
  record.writeUInt32LE(0x06064b50);
  record.writeBigUInt64LE(44n, 4);
  const count = BigInt(original.readUInt16LE(end + 10));
  record.writeBigUInt64LE(count, 24);
  record.writeBigUInt64LE(count, 32);
  record.writeBigUInt64LE(BigInt(entries.length + centralExtra.length), 40);
  record.writeBigUInt64LE(BigInt(central + localExtra.length), 48);
  const locator = Buffer.alloc(20);
  locator.writeUInt32LE(0x07064b50);
  locator.writeBigUInt64LE(BigInt(end + localExtra.length + centralExtra.length), 8);
  locator.writeUInt32LE(1, 16);
  const eocd = Buffer.from(original.subarray(end));
  eocd.fill(0xff, 8, 20);
  const write = (name, descriptorBytes = Buffer.alloc(0)) => writeFileSync(join(output, name),
    Buffer.concat([localHeaders, localExtra, asset, descriptorBytes, entries, centralExtra, record, locator, eocd]));
  write("ostfp-score-binding-zip64.ostfp");
  locator[8] ^= 1;
  write("ostfp-zip64-invalid-locator.ostfp");
  locator[8] ^= 1;

  for (const signed of [false, true]) {
    const signatureBytes = signed ? 4 : 0;
    const fields = Buffer.alloc(20 + signatureBytes);
    if (signed) fields.writeUInt32LE(0x08074b50);
    fields.writeUInt32LE(entries.readUInt32LE(entry + 16), signatureBytes);
    fields.writeBigUInt64LE(BigInt(asset.length), signatureBytes + 4);
    fields.writeBigUInt64LE(BigInt(asset.length), signatureBytes + 12);
    localHeaders.writeUInt16LE(localHeaders.readUInt16LE(local + 6) | 8, local + 6);
    localHeaders.writeUInt32LE(0, local + 14);
    localExtra.fill(0, 4);
    entries.writeUInt16LE(entries.readUInt16LE(entry + 8) | 8, entry + 8);
    record.writeBigUInt64LE(BigInt(central + localExtra.length + fields.length), 48);
    locator.writeBigUInt64LE(BigInt(end + localExtra.length + fields.length + centralExtra.length), 8);
    write(`ostfp-score-binding-zip64-descriptor-${signed ? "signed" : "unsigned"}.ostfp`, fields);
    if (signed) {
      fields.writeBigUInt64LE((1n << 32n) + BigInt(asset.length), signatureBytes + 4);
      write("ostfp-zip64-descriptor-invalid-size.ostfp", fields);
    }
  }
}

// Minimal Score registry fixtures for the scoped C++ reader.
for (const [name, resources] of [
  ["valid", [resource]],
  ["wrong-digest", [{ ...resource, sha256: "0".repeat(64) }]],
  ["missing", []],
  ["duplicate", [resource, resource]],
  ["wrong-kind", [{ ...resource, kind: "coefficients" }]],
  ["missing-uri", [{ ...resource, uri: undefined }]],
  ["wrong-score-version", [resource]],
]) {
  const score = json({ format: "OSTF", version: name === "wrong-score-version" ? "5.4.0" : "6.0.0", resources });
  const manifest = json({ packageFormat: "OSTFP", packageVersion: "2.0.0",
    score: { format: "OSTF", version: "6.0.0", path: "score.ostf", sha256: sha256(score) },
    documents: [], assets: [descriptor],
    bindings: [{ documentPath: "score.ostf", resourceKind: "coreResource", resourceId: "sample", assetId: "asset" }],
  });
  const archive = writeStoredOstfp("score.ostf", capture(Buffer.from("application/vnd.ostf-project+zip")),
    capture(manifest), capture(score), [[descriptor.path, capture(asset)]], limits);
  writeFileSync(join(output, `ostfp-score-binding-${name}.ostfp`), archive.copyBytes());
  if (name === "valid") {
    writeDescriptorFixtures(archive.copyBytes());
    writeZip64Fixtures(archive.copyBytes());
    for (const [label, paths] of [
      ["japanese", ["assets/音声.txt"]],
      ["fold-collision", ["assets/Straße.txt", "assets/STRASSE.txt"]],
    ]) {
      const assets = paths.map((path, index) => ({ ...descriptor, path, id: "asset-" + index }));
      const unicodeManifest = json({ packageFormat: "OSTFP", packageVersion: "2.0.0",
        score: { format: "OSTF", version: "6.0.0", path: "score.ostf", sha256: sha256(score) },
        documents: [], assets,
        bindings: [{ documentPath: "score.ostf", resourceKind: "coreResource", resourceId: "sample", assetId: "asset-0" }],
      });
      const unicodeArchive = writeStoredOstfp("score.ostf", capture(Buffer.from("application/vnd.ostf-project+zip")),
        capture(unicodeManifest), capture(score), paths.map(path => [path, capture(asset)]), limits);
      writeFileSync(join(output, `ostfp-unicode-${label}.ostfp`), unicodeArchive.copyBytes());
    }
  }
}

for (const [role, family, profileVersion, resourceKind, kind, baseline, variant] of [
  ["expression", "OSTF-Musical-Expression", "1.1.0", "expressionResource", "mapping", false],
  ["expression", "OSTF-Musical-Expression", "1.1.0", "expressionResource", "mapping", false, "wrong-pin"],
  ["expression", "OSTF-Musical-Expression", "1.0.0", "expressionResource", "mapping", true, "baseline"],
  ["generation", "OSTF-Generative-Music", "1.1.0", "generationResource", "evidence", true],
  ["reproducibility", "OSTF-Reproducibility", "1.0.0", "reproducibilityResource", "source", true],
  ...["chain", "bound-chain", "diamond", "wrong-dependency-digest", "missing", "duplicate", "cycle"].map(variant =>
    ["reproducibility", "OSTF-Reproducibility", "1.0.0", "reproducibilityResource", "source", true, variant]),
]) {
  const version = baseline ? "5.4.0" : "6.0.0";
  const score = json({ format: "OSTF", version, document: { id: "score", revisionId: "rev" }, resources: [] });
  const path = `${role}.json`;
  const resources = [{ ...resource, kind }];
  const boundIds = ["sample"];
  if (role === "reproducibility" && variant) {
    resources[0].dependencies = variant === "missing" ? ["unknown"] :
      variant === "duplicate" ? ["origin", "origin"] : ["origin"];
    resources.push({ ...resource, kind, id: "origin", dependencies: variant === "cycle" ? ["sample"] : [] });
    if (["bound-chain", "diamond", "wrong-dependency-digest"].includes(variant)) boundIds.push("origin");
    if (variant === "wrong-dependency-digest") resources[1].sha256 = "0".repeat(64);
    if (variant === "diamond") {
      resources[0].dependencies = ["left", "right"];
      for (const id of ["left", "right"]) {
        resources.push({ ...resource, kind, id, dependencies: ["origin"] });
        boundIds.push(id);
      }
    }
  }
  const document = json({ profile: family, profileVersion, resources,
    score: { formatVersion: version, sha256: variant === "wrong-pin" ? "0".repeat(64) : sha256(score),
      documentId: "score", revisionId: "rev" },
  });
  const manifest = json({ packageFormat: "OSTFP", packageVersion: baseline ? "1.4.0" : "2.0.0",
    score: { format: "OSTF", version, path: "score.ostf", sha256: sha256(score) },
    documents: [{ id: role, path, role, family, version: profileVersion, sha256: sha256(document) }],
    assets: [descriptor], bindings: boundIds.map(resourceId =>
      ({ documentPath: path, resourceKind, resourceId, assetId: "asset" })),
  });
  const archive = writeStoredOstfp("score.ostf", capture(Buffer.from("application/vnd.ostf-project+zip")),
    capture(manifest), capture(score), [[path, capture(document)], [descriptor.path, capture(asset)]], limits);
  const name = variant ? `${role}-${variant}` : role;
  writeFileSync(join(output, `ostfp-binding-${name}.ostfp`), archive.copyBytes());
}

for (const stale of [false, true]) {
  const score = json({ format: "OSTF", version: "6.0.0", resources: [] });
  const subject = { packageFormat: "OSTFP", packageVersion: "2.0.0",
    score: { format: "OSTF", version: "6.0.0", path: "score.ostf", sha256: sha256(score) },
    documents: [], assets: [descriptor], bindings: [] };
  const family = "OSTF-Package-Evidence";
  const documents = [];
  const members = [[descriptor.path, capture(asset)]];
  for (const [role, kind] of [["generation", "generation-context"], ["reproducibility", "reproducibility-claim"]]) {
    const path = `${role}.json`;
    const document = { profile: family, profileVersion: "0.1.0", kind, id: role,
      subject: stale && role === "reproducibility" ? { ...subject, packageFormat: "stale" } : subject,
      ...(role === "reproducibility" ? { assertion: "unknown" } : {}),
    };
    const evidence = Buffer.from(JSON.stringify(document).replace(
      `"sizeBytes":${asset.length}`, `"sizeBytes":${asset.length}.0`));
    documents.push({ id: role, path, role, family, version: "0.1.0", sha256: sha256(evidence) });
    members.push([path, capture(evidence)]);
  }
  const manifest = json({ ...subject, documents });
  const archive = writeStoredOstfp("score.ostf", capture(Buffer.from("application/vnd.ostf-project+zip")),
    capture(manifest), capture(score), members, limits);
  writeFileSync(join(output, `ostfp-evidence-${stale ? "stale" : "valid"}.ostfp`), archive.copyBytes());
}
