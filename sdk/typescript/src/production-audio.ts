import { ByteSequence, SdkError, type ArtifactIdentity } from "./index.js";
import { appendValidatedRootArrayMember, parseJson } from "./json.js";
import { inspectPcmWave } from "./generation_exchange.js";
import { inspectEditionOstfp } from "./package.js";
import { writeStoredOstfp, type OstfpLimits } from "./zip.js";
import { zipPathKey } from "./zip-path.js";

/** Stage a verified original PCM WAVE for an unbound Production audio source. */
export async function bindOstfpProductionWave(
  source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits,
  resourceId: string, assetId: string, memberPath: string, wav: Uint8Array,
): Promise<ByteSequence> {
  if (![resourceId, assetId, memberPath].every(value => typeof value === "string" && value.length)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a resource ID, package asset ID and member path.");
  }
  const bytes = ByteSequence.capture(wav, limits.maxExpandedBytes);
  const project = await inspectEditionOstfp(source, limits);
  const original = await project.original.identify();
  if (original.sha256 !== expected?.sha256 || original.byteLength !== expected.byteLength) {
    throw new SdkError("SDK.STALE_ARTIFACT", "The reviewed OSTFP has changed.");
  }
  const manifest = project.readMember("manifest.json");
  const descriptor = parseJson(manifest.copyBytes()) as {
    documents: { path: string; role: string }[]; assets: { id: string; path?: string }[]; history?: unknown;
  };
  const productionCompanion = descriptor.documents.find(document => document.role === "productionSession");
  if (!productionCompanion || "history" in descriptor
      || descriptor.documents.some(document => !["productionSession", "expression", "dsp"].includes(document.role))) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected Production with optional Expression or DSP companions and no package history.");
  }
  const { path } = productionCompanion;
  if (!project.unboundResources.some(row => row.documentPath === path && row.resourceKind === "productionAsset" && row.resourceId === resourceId)) {
    throw new SdkError("SDK.UNRESOLVED_RESOURCE", "The selected Production resource is not unbound.");
  }
  const key = zipPathKey(memberPath);
  if (project.memberPaths.some(name => zipPathKey(name) === key)
      || descriptor.assets.some(asset => asset.id === assetId || (asset.path !== undefined && zipPathKey(asset.path) === key))) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "The package asset ID or member path already exists.");
  }
  const production = parseJson(project.readMember(path).copyBytes()) as { assets: Record<string, unknown>[] };
  const saved = production.assets.find(asset => asset.id === resourceId);
  const supplied = await bytes.identify();
  const pcm = inspectPcmWave(bytes);
  if (!saved || saved.purpose !== "audioSource" || saved.mediaType !== "audio/wav"
      || saved.sha256 !== supplied.sha256 || saved.byteLength !== supplied.byteLength
      || !pcm || saved.audioChannels !== pcm.channels || saved.sampleRateHz !== pcm.sampleRate || saved.frameCount !== pcm.frameCount) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "The supplied PCM WAVE does not match the saved source identity and audio layout.");
  }
  const withAsset = appendValidatedRootArrayMember(manifest.copyBytes(), "assets",
    { id: assetId, path: memberPath, purpose: "audioSource", mediaType: "audio/wav", sha256: supplied.sha256,
      sizeBytes: supplied.byteLength }, limits.maxExpandedBytes);
  const withBinding = appendValidatedRootArrayMember(withAsset.copyBytes(), "bindings",
    { documentPath: path, resourceKind: "productionAsset", resourceId, assetId }, limits.maxExpandedBytes);
  const reserved = new Set(["mimetype", "manifest.json", project.scorePath]);
  const trailing = project.memberPaths.filter(name => !reserved.has(name)).map(name => [name, project.readMember(name)] as const);
  trailing.push([memberPath, bytes]);
  const output = writeStoredOstfp(project.scorePath, project.readMember("mimetype"), withBinding, project.score.original, trailing, limits);
  const reopened = await inspectEditionOstfp(output.copyBytes(), limits);
  reopened.resolveResource(path, "productionAsset", resourceId);
  return reopened.original;
}
