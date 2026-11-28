import { parseJson } from "./json.js";
import type { CoreReadVersion } from "./core.js";
import type { OstfpInspection } from "./package.js";

type Manifest = {
  packageVersion: string;
  score: { path: string; format: string; version: string; sha256: string };
  documents: { path: string; role: string; family: string; version: string; sha256: string; required?: boolean }[];
  assets: { id: string; path: string; purpose: string; mediaType: string; sha256: string; sizeBytes: number }[];
  externalAssets?: { id: string; uri: string; purpose: string; onMissing: "warn"; authorizationRequired: true; sha256?: string }[];
  bindings: { documentPath: string; resourceKind: string; resourceId: string; assetId: string }[];
};

/** Return the saved version combination and local binding targets of an inspected OSTFP. */
export async function inspectOstfpHostInventory(project: OstfpInspection<CoreReadVersion>) {
  const manifest = parseJson(project.readMember("manifest.json").copyBytes(), "round-trip") as Manifest;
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
