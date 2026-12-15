// SPDX-License-Identifier: MIT
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const [format, archive, expectedSha256, assetId, acquiredFile, ...tail] = process.argv.slice(2);
const sdkEntry = tail[0] !== "--asset" ? tail.shift() : undefined;
const files = new Map([[assetId, acquiredFile]]);
let validBatch = format === "edition" || tail.length === 0;
for (let index = 0; index < tail.length; index += 3) {
  const [flag, id, path] = tail.slice(index, index + 3);
  if (flag !== "--asset" || !id || !path || files.has(id)) {
    validBatch = false;
    break;
  }
  files.set(id, path);
}
if (!["edition", "candidate", "baseline"].includes(format) || !archive || !/^[a-f0-9]{64}$/u.test(expectedSha256 ?? "") ||
    !assetId || !acquiredFile || !validBatch) {
  console.error("Usage: node examples/sdk/check_host_external_asset.mjs edition|candidate|baseline FILE.ostfp ARCHIVE_SHA256 ASSET_ID ACQUIRED_FILE [SDK_ENTRY] [--asset ASSET_ID ACQUIRED_FILE ... (edition only)]");
  process.exit(2);
}

const sdkUrl = sdkEntry ? pathToFileURL(resolve(sdkEntry)) : new URL("../../sdk/typescript/dist/index.js", import.meta.url);
const sdk = await import(sdkUrl.href);
const { limits, readBounded } = await import(new URL("../bin/cli-input.mjs", sdkUrl).href);
const source = await readBounded(archive);
const archiveIdentity = await sdk.ByteSequence.capture(source, limits.maxArchiveBytes).identify();
if (archiveIdentity.sha256 !== expectedSha256) {
  console.error(JSON.stringify({ code: "SDK.STALE_ARTIFACT", message: "The package changed since the host selected the external asset." }));
  process.exit(1);
}

// The host has already authorized and acquired this local copy.
const maxAssetBytes = 8 * 1024 * 1024;
if (format === "edition") {
  const supplied = new Map();
  let remaining = maxAssetBytes;
  for (const [id, path] of files) {
    try {
      const bytes = await readBounded(path, remaining);
      supplied.set(id, bytes);
      remaining -= bytes.length;
    } catch (error) {
      console.error(JSON.stringify({
        code: error?.diagnostic?.code ?? "host-asset-read-failed",
        targetId: id,
        cause: error?.diagnostic?.message ?? "The host-supplied local file could not be read.",
      }));
      process.exit(1);
    }
  }
  const report = await sdk.preflightEditionOstfp(source, limits, supplied);
  console.log(JSON.stringify(report));
  process.exitCode = report.operations.read.status === "ready" ? 0 : 1;
} else {
  const inspect = format === "candidate" ? sdk.inspectNativeOstfpCandidate : sdk.inspectOstfp;
  const project = await inspect(source, limits);
  const supplied = await sdk.inspectSuppliedOstfpExternalAsset(project, assetId, await readBounded(acquiredFile, maxAssetBytes), maxAssetBytes);
  console.log(JSON.stringify({
    archiveIdentity: supplied.archiveIdentity,
    assetId: supplied.assetId,
    identity: supplied.identity,
    declaredSha256: supplied.declaredSha256,
  }));
}
