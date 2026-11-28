import { SdkError } from "./errors.js";
import { equalJson, parseJson } from "./json.js";
import { inspectNativeOstfpDraft, type OstfpInspection } from "./package.js";
import { ByteSequence, type ArtifactIdentity, type OstfpLimits } from "./index.js";

type Row = Record<string, unknown>;

/** Validate one authored fallback replacement and return the captured candidate for host commit. */
export async function verifyDraftDspFallbackReplacement(
  source: Uint8Array, expected: ArtifactIdentity, candidate: Uint8Array, limits: OstfpLimits, alternativeId: string,
) {
  const expectedIdentity = { ...expected };
  const bounds = { ...limits };
  const proposed = ByteSequence.capture(candidate, bounds.maxArchiveBytes);
  const base = await inspectNativeOstfpDraft(source, bounds);
  const baseIdentity = await base.original.identify();
  if (!equalJson(baseIdentity, expectedIdentity)) throw new SdkError("SDK.STALE_ARTIFACT", "Fallback replacement base has changed.");
  const result = await inspectNativeOstfpDraft(proposed.copyBytes(), bounds);
  const outside = (): never => {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Candidate changes data outside the Portable DSP fallback replacement scope.");
  };
  const read = (project: OstfpInspection<"6.0.0-draft.1">, path: string) =>
    parseJson(project.readMember(path).copyBytes(), "round-trip") as Row;
  const rows = (value: unknown) => (value ?? []) as Row[];
  const before = read(base, "manifest.json"), after = read(result, "manifest.json");
  const document = (role: string) => rows(before.documents).find(row => row.role === role);
  const productionPath = document("productionSession")?.path, dspPath = document("dsp")?.path;
  if (typeof productionPath !== "string" || typeof dspPath !== "string") return outside();
  const oldProduction = read(base, productionPath), production = read(result, productionPath);
  const oldDsp = read(base, dspPath), dsp = read(result, dspPath);
  const old = rows(oldDsp.renderAlternatives).find(row => row.id === alternativeId);
  const next = rows(dsp.renderAlternatives).find(row => row.id === alternativeId);
  const oldId = old?.audioAssetId, newId = next?.audioAssetId;
  if (!next || typeof oldId !== "string" || typeof newId !== "string" || newId === oldId || !Array.isArray(old?.regionIds) ||
      old.regionIds.length === 0 || rows(oldProduction.assets).some(row => row.id === newId)) return outside();
  const regionIds = new Set(old.regionIds);
  for (const row of rows(production.audioRegions)) {
    if (!regionIds.has(row.id)) continue;
    if (row.sourceAssetId !== newId) return outside();
    row.sourceAssetId = oldId;
  }
  const addedAsset = rows(production.assets).find(row => row.id === newId);
  const previousAsset = rows(oldProduction.assets).find(row => row.id === oldId);
  if (!addedAsset || !previousAsset || !["mediaType", "sampleRateHz", "frameCount", "audioChannels", "byteLength"]
      .every(key => equalJson(addedAsset[key], previousAsset[key]))) return outside();
  rows(production.assets).splice(rows(production.assets).indexOf(addedAsset), 1);
  next.audioAssetId = oldId;
  dsp.productionSha256 = oldDsp.productionSha256;
  if (!equalJson(production, oldProduction) || !equalJson(dsp, oldDsp)) return outside();

  const binding = rows(after.bindings).find(row => row.documentPath === productionPath &&
    row.resourceKind === "productionAsset" && row.resourceId === newId);
  const asset = rows(after.assets).find(row => row.id === binding?.assetId);
  if (!binding || !asset || typeof asset.path !== "string" || base.memberPaths.includes(asset.path) ||
      rows(before.assets).some(row => row.id === asset.id)) return outside();
  rows(after.bindings).splice(rows(after.bindings).indexOf(binding), 1);
  rows(after.assets).splice(rows(after.assets).indexOf(asset), 1);
  for (const row of rows(after.documents)) {
    if (row.path === productionPath || row.path === dspPath) {
      row.sha256 = rows(before.documents).find(item => item.path === row.path)?.sha256;
    }
  }
  if (!equalJson(before, after) || result.memberPaths.length !== base.memberPaths.length + 1) return outside();
  for (const path of base.memberPaths) {
    if (!result.memberPaths.includes(path)) return outside();
    if (path === "manifest.json" || path === productionPath || path === dspPath) continue;
    if (!equalJson(await base.readMember(path).identify(), await result.readMember(path).identify())) return outside();
  }
  const previousIdentity = await base.resolveResource(productionPath, "productionAsset", oldId).identify();
  const outputIdentity = await result.resolveResource(productionPath, "productionAsset", newId).identify();
  if (equalJson(previousIdentity, outputIdentity)) return outside();
  return Object.freeze({ baseIdentity, alternativeId, previousAssetId: oldId, assetId: newId, outputIdentity, output: result.original });
}
