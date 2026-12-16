import { parseJson } from "./json.js";
import { ByteSequence } from "./index.js";
import { SdkError } from "./errors.js";
import type { CoreReadVersion } from "./core.js";
import type { OstfpInspection } from "./package.js";

type Manifest = {
  packageVersion: string;
  score: { path: string; format: string; version: string; sha256: string };
  documents: { id: string; path: string; role: string; family: string; version: string; sha256: string; required?: boolean }[];
  assets: { id: string; path: string; purpose: string; mediaType: string; sha256: string; sizeBytes: number }[];
  externalAssets?: { id: string; uri: string; purpose: string; onMissing: "warn" | "fail"; authorizationRequired: true; sha256?: string }[];
  bindings: { documentPath: string; resourceKind: string; resourceId: string; assetId: string }[];
};

/** Return the saved version combination and local binding targets of an inspected OSTFP. */
export async function inspectOstfpHostInventory(project: OstfpInspection<CoreReadVersion>) {
  const manifest = parseJson(project.readMember("manifest.json").copyBytes()) as Manifest;
  const assets = new Map(manifest.assets.map(asset => [asset.id, asset]));
  const bindings = manifest.bindings.map(binding => {
    const asset = assets.get(binding.assetId)!;
    return { ...binding, memberPath: asset.path, purpose: asset.purpose, mediaType: asset.mediaType,
      sha256: asset.sha256, byteLength: asset.sizeBytes };
  });
  return {
    identity: await project.original.identify(),
    packageVersion: manifest.packageVersion,
    score: manifest.score,
    documents: manifest.documents,
    assets: manifest.assets,
    bindings,
    externalAssets: manifest.externalAssets ?? [],
    unresolvedExternalAssetIds: project.unresolvedExternalAssetIds,
    unboundResources: project.unboundResources,
    requiredOpaqueDocumentPaths: project.requiredOpaqueDocumentPaths,
    ...(project.history == null ? {} : { history: project.history }),
  };
}

/** Check bytes supplied by a host after authorization, without fetching the URI. */
export async function inspectSuppliedOstfpExternalAsset(
  project: OstfpInspection<CoreReadVersion>, assetId: string, source: Uint8Array, maxByteLength: number,
) {
  const manifest = parseJson(project.readMember("manifest.json").copyBytes()) as Manifest;
  const assets = manifest.externalAssets ?? [];
  const index = assets.findIndex(asset => asset.id === assetId);
  const declaration = assets[index];
  if (!declaration) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Expected a declared external asset ID.", "/externalAssets");
  const bytes = ByteSequence.capture(source, maxByteLength);
  const identity = await bytes.identify();
  const declaredSha256 = declaration.sha256 ?? null;
  if (declaredSha256 !== null && identity.sha256 !== declaredSha256) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Supplied external asset does not match its declared SHA-256.",
      `/externalAssets/${index}/sha256`);
  }
  return Object.freeze({ assetId, archiveIdentity: await project.original.identify(), identity, declaredSha256, bytes });
}
