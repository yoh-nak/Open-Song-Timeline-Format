import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const [format, archive, expectedSha256, assetId, acquiredFile, sdkEntry] = process.argv.slice(2);
if (!["candidate", "baseline"].includes(format) || !archive || !/^[a-f0-9]{64}$/u.test(expectedSha256 ?? "") ||
    !assetId || !acquiredFile || process.argv.length > 8) {
  console.error("Usage: node examples/sdk/check_host_external_asset.mjs candidate|baseline FILE.ostfp ARCHIVE_SHA256 ASSET_ID ACQUIRED_FILE [SDK_ENTRY]");
  process.exit(2);
}

const sdkUrl = sdkEntry ? pathToFileURL(resolve(sdkEntry)) : new URL("../../sdk/typescript/dist/index.js", import.meta.url);
const sdk = await import(sdkUrl.href);
const { limits, readBounded } = await import(new URL("../bin/cli-input.mjs", sdkUrl).href);
const inspect = format === "candidate" ? sdk.inspectNativeOstfpCandidate : sdk.inspectOstfp;
const project = await inspect(await readBounded(archive), limits);
const archiveIdentity = await project.original.identify();
if (archiveIdentity.sha256 !== expectedSha256) {
  console.error(JSON.stringify({ code: "SDK.STALE_ARTIFACT", message: "The package changed since the host selected the external asset." }));
  process.exit(1);
}

// The host has already authorized and acquired this local copy.
const maxAssetBytes = 8 * 1024 * 1024;
const supplied = await sdk.inspectSuppliedOstfpExternalAsset(project, assetId, await readBounded(acquiredFile, maxAssetBytes), maxAssetBytes);
console.log(JSON.stringify({
  archiveIdentity: supplied.archiveIdentity,
  assetId: supplied.assetId,
  identity: supplied.identity,
  declaredSha256: supplied.declaredSha256,
}));
