import { SdkError } from "./errors.js";
import { omitValidatedRootArrayItems, parseJson } from "./json.js";
import { closedMusicalSnapshotDocuments, inspectOstfp, isFixedTransferHistory } from "./package.js";
import { writeStoredOstfp, type OstfpLimits } from "./zip.js";

type Manifest = {
  documents: { path: string; role: string; family: string }[];
  assets: { id: string; path: string }[];
  bindings: { documentPath: string; assetId: string }[];
  metadata?: Record<string, unknown>;
};

function hasExtensionData(node: unknown): boolean {
  const pending = [node];
  while (pending.length) {
    const item = pending.pop();
    if (item === null || typeof item !== "object") continue;
    for (const [key, value] of Object.entries(item)) {
      if (key === "extensions" && (value === null || typeof value !== "object" ||
          Array.isArray(value) || Object.keys(value).length > 0)) return true;
      if (value !== null && typeof value === "object") pending.push(value);
    }
  }
  return false;
}

/** Project a fixed 5.4 OSTFP to an independent history-free Score and its musical dependencies. */
export async function projectOstfpMusicalSnapshot(source: Uint8Array, limits: OstfpLimits) {
  const parent = await inspectOstfp(source, limits);
  let manifestBytes = parent.readMember("manifest.json");
  const manifest = parseJson(manifestBytes.copyBytes()) as Manifest;
  const history = new Set<string>();
  for (const doc of manifest.documents) {
    if (isFixedTransferHistory(doc)) history.add(doc.path);
    else if (!["productionSession", "expression", "dsp"].includes(doc.role)) {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "A companion needs review before musical projection.");
    }
  }
  if (parent.unresolvedExternalAssetIds.length || parent.unboundResources.length ||
      parent.resourceUses.some(use => use.status !== "bound")) {
    throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Musical projection requires closed local input.");
  }
  if (!history.size) {
    closedMusicalSnapshotDocuments(parent);
    return Object.freeze({ original: parent.original, snapshot: parent, omittedMemberPaths: Object.freeze([] as string[]) });
  }
  const owners = [parent.scorePath, ...manifest.documents.filter(doc => !history.has(doc.path)).map(doc => doc.path)];
  if (Object.keys(manifest.metadata ?? {}).length || hasExtensionData(manifest) ||
      owners.some(path => hasExtensionData(parseJson(parent.readMember(path).copyBytes())))) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Metadata or extension dependencies need review before removing history.");
  }
  const bound = new Set(manifest.bindings.map(row => row.assetId));
  const music = new Set(manifest.bindings.filter(row => !history.has(row.documentPath)).map(row => row.assetId));
  const omitted = new Set(history);
  for (const asset of manifest.assets) {
    if (!bound.has(asset.id)) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "An asset has no identified owner.");
    if (!music.has(asset.id)) omitted.add(asset.path);
  }
  function removeRows(field: "documents" | "assets" | "bindings", indices: number[]) {
    if (indices.length) manifestBytes = omitValidatedRootArrayItems(manifestBytes.copyBytes(), field,
      new Set(indices), limits.maxExpandedBytes);
  }
  removeRows("documents", manifest.documents.flatMap((row, i) => history.has(row.path) ? [i] : []));
  removeRows("assets", manifest.assets.flatMap((row, i) => omitted.has(row.path) ? [i] : []));
  removeRows("bindings", manifest.bindings.flatMap((row, i) => history.has(row.documentPath) ? [i] : []));
  const trailing = [...manifest.documents, ...manifest.assets].filter(row => !omitted.has(row.path))
    .map(({ path }) => [path, parent.readMember(path)] as const);
  const output = writeStoredOstfp(parent.scorePath, parent.readMember("mimetype"),
    manifestBytes, parent.score.original, trailing, limits);
  const snapshot = await inspectOstfp(output.copyBytes(), limits);
  closedMusicalSnapshotDocuments(snapshot);
  return Object.freeze({ original: parent.original, snapshot,
    omittedMemberPaths: Object.freeze(parent.memberPaths.filter(path => omitted.has(path))) });
}
