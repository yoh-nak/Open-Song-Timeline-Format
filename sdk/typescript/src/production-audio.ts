import { ByteSequence, SdkError, type ArtifactIdentity } from "./index.js";
import { appendValidatedArrayMembers, appendValidatedRootArrayMember, insertValidatedNestedString, parseJson, removeValidatedArrayMember, replaceValidatedArrayScalars, replaceValidatedNestedString } from "./json.js";
import { inspectPcmWave } from "./generation_exchange.js";
import { checkScoreScopedExpressionForVisitEdit } from "./expression.js";
import { checkDspForVisitEdit } from "./dsp-render.js";
import { audioMemberIssue, inspectEditionOstfp, type OpenedOstfp, type OstfpInspection } from "./package.js";
import { buildPackageEvidence, candidatePackageEvidenceFamily, type PackageEvidenceRole } from "./package-evidence.js";
import { writeStoredOstfp, type OstfpLimits } from "./zip.js";
import { zipPathKey } from "./zip-path.js";

export interface ProductionWaveEvidenceReview {
  readonly historyId: string;
  readonly historyPath: string;
  readonly newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>;
  readonly maxDocumentBytes: number;
}

type EvidenceDescriptor = { id: string; path: string; role: string; family: string; sha256: string };

async function checkpointProductionEvidence(
  project: OstfpInspection<"6.0.0">, manifest: ByteSequence, documents: EvidenceDescriptor[], review: ProductionWaveEvidenceReview,
  memberPath: string | undefined, limits: OstfpLimits,
) {
  const evidence = documents.filter(document => document.family === candidatePackageEvidenceFamily);
  const entries = Object.entries(review.newIds ?? {});
  const occupied = new Set(documents.map(document => document.id));
  if (!evidence.length || entries.length !== evidence.length || evidence.some(document => !Object.hasOwn(review.newIds, document.role))) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Supply one new ID for every active package evidence role.");
  }
  for (const [, id] of entries) {
    if (typeof id !== "string" || !id || occupied.has(id)) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Evidence IDs must be new and unique.");
    }
    occupied.add(id);
  }
  if (typeof review.historyId !== "string" || !review.historyId || typeof review.historyPath !== "string" || !review.historyPath
      || project.history?.entries.some(entry => entry.id === review.historyId)
      || project.memberPaths.some(path => zipPathKey(path) === zipPathKey(review.historyPath))
      || (memberPath !== undefined && zipPathKey(memberPath) === zipPathKey(review.historyPath))) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a new history ID and member path.");
  }
  const limit = limits.maxExpandedBytes;
  const sourceManifest = manifest.copyBytes();
  const descriptor = parseJson(sourceManifest, "round-trip") as Record<string, unknown>;
  const entry = { id: review.historyId, path: review.historyPath, kind: "project", formatVersion: "2.0.0",
    ...await project.original.identify() };
  let updated = descriptor.history === undefined
    ? insertValidatedNestedString(sourceManifest, null, "packageVersion", "history", [entry], limit)
    : appendValidatedRootArrayMember(sourceManifest, "history", entry, limit);
  const subject = parseJson(updated.copyBytes(), "round-trip") as Record<string, unknown>;
  const replacements = new Map<string, ByteSequence>();
  for (const document of evidence) {
    const index = documents.indexOf(document);
    const role = document.role as PackageEvidenceRole;
    const id = review.newIds[role]!;
    const content = buildPackageEvidence(subject, role, id);
    const bytes = ByteSequence.capture(new TextEncoder().encode(JSON.stringify(content)), review.maxDocumentBytes);
    updated = replaceValidatedNestedString(updated.copyBytes(), "documents", "id", id, limit, index);
    updated = replaceValidatedNestedString(updated.copyBytes(), "documents", "sha256", (await bytes.identify()).sha256, limit, index);
    replacements.set(document.path, bytes);
  }
  return { manifest: updated, replacements };
}

/** Stage a verified original PCM WAVE for an unbound Production audio source. */
export async function bindOstfpProductionWave(
  source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits,
  resourceId: string, assetId: string, memberPath: string, wav: Uint8Array, review?: ProductionWaveEvidenceReview,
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
    documents: EvidenceDescriptor[]; assets: { id: string; path?: string }[];
  };
  const productionCompanion = descriptor.documents.find(document => document.role === "productionSession");
  if (!productionCompanion
      || descriptor.documents.some(document => !["productionSession", "expression", "dsp"].includes(document.role)
        && !(review && document.family === candidatePackageEvidenceFamily))) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected Production with optional Expression or DSP companions.");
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
  const checkpoint = review && await checkpointProductionEvidence(project, withBinding, descriptor.documents, review, memberPath, limits);
  const reserved = new Set(["mimetype", "manifest.json", project.scorePath]);
  const trailing = project.memberPaths.filter(name => !reserved.has(name)).map(name =>
    [name, checkpoint ? checkpoint.replacements.get(name) ?? project.readMember(name) : project.readMember(name)] as const);
  trailing.push([memberPath, bytes]);
  if (review) trailing.push([review.historyPath, project.original]);
  const output = writeStoredOstfp(project.scorePath, project.readMember("mimetype"), checkpoint?.manifest ?? withBinding,
    project.score.original, trailing, limits);
  const reopened = await inspectEditionOstfp(output.copyBytes(), limits);
  reopened.resolveResource(path, "productionAsset", resourceId);
  return reopened.original;
}

/** Stage a source-frame crop of a bound native Audio Region in a reviewed OSTFP. */
export async function stageOstfpNativeAudioRegionCrop(
  source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, regionId: string,
  sourceStartFrame: number, sourceFrameCount: number, maxChecks: number, review?: ProductionWaveEvidenceReview,
): Promise<ByteSequence> {
  if (!Number.isSafeInteger(sourceStartFrame) || sourceStartFrame < 0 || !Number.isSafeInteger(sourceFrameCount)
      || sourceFrameCount <= 0 || !Number.isSafeInteger(sourceStartFrame + sourceFrameCount)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a positive safe source frame range.");
  }
  return stageNativeAudioRegionChange(source, expected, limits, regionId, { sourceStartFrame, sourceFrameCount }, maxChecks, review);
}

/** Stage a timeline move of a bound native Audio Region in a reviewed OSTFP. */
export async function stageOstfpNativeAudioRegionMove(
  source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, regionId: string,
  startTick: number, maxChecks: number, review?: ProductionWaveEvidenceReview,
): Promise<ByteSequence> {
  if (!Number.isSafeInteger(startTick) || startTick < 0) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative safe Source Tick.");
  }
  return stageNativeAudioRegionChange(source, expected, limits, regionId, { startTick }, maxChecks, review);
}

/** Stage a finite Visit override for an OSTFP with supported Production routing and companions. */
export async function stageOstfpAudioVisitCompSelection(
  source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, groupId: string, planId: string,
  visitId: string, compId: string | null, maxChecks: number, review?: ProductionWaveEvidenceReview,
): Promise<ByteSequence> {
  if (compId !== null && (typeof compId !== "string" || !compId.length)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a Comp ID or explicit silence.");
  }
  return stageAudioVisitCompChange(source, expected, limits, groupId, planId, visitId, maxChecks, compId, review);
}

/** Remove a finite Visit override so playback uses the saved Take Group selection. */
export function clearOstfpAudioVisitCompSelection(
  source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, groupId: string, planId: string,
  visitId: string, maxChecks: number, review?: ProductionWaveEvidenceReview,
): Promise<ByteSequence> {
  return stageAudioVisitCompChange(source, expected, limits, groupId, planId, visitId, maxChecks, undefined, review);
}

async function stageAudioVisitCompChange(
  source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, groupId: string, planId: string,
  visitId: string, maxChecks: number, compId: string | null | undefined, review?: ProductionWaveEvidenceReview,
): Promise<ByteSequence> {
  if (![groupId, planId, visitId].every(id => typeof id === "string" && id.length > 0)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected Take Group, Performance Plan and Visit IDs.");
  }
  const reviewed = { ...expected };
  const evidenceReview = review && { ...review, newIds: { ...review.newIds } };
  const project = await inspectEditionOstfp(source, limits);
  const identity = await project.original.identify();
  if (identity.sha256 !== reviewed.sha256 || identity.byteLength !== reviewed.byteLength) {
    throw new SdkError("SDK.STALE_ARTIFACT", "The reviewed OSTFP has changed.");
  }
  const manifest = project.readMember("manifest.json").copyBytes();
  const { documents } = parseJson(manifest) as { documents: EvidenceDescriptor[] };
  const indexOfProduction = documents.findIndex(document => document.role === "productionSession");
  if (indexOfProduction < 0 || documents.some((document, index) =>
    index !== indexOfProduction && document.role !== "expression" && document.role !== "dsp" &&
    !(evidenceReview && document.family === candidatePackageEvidenceFamily))) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Visit Comp selection requires supported Production documents and explicit review of active package evidence.");
  }
  const { path } = documents[indexOfProduction]!;
  const production = project.readMember(path).copyBytes();
  const data = parseJson(production, "round-trip") as {
    channels: { id: string; kind: string }[];
    devices?: Record<string, unknown>[];
    sidechainConnections?: unknown[];
    audioRegions?: Record<string, unknown>[];
    assets?: Record<string, unknown>[];
    automation?: { target: { kind: string; parameter: string; sendId?: string }; points: { value: unknown }[] }[];
    audioTakeGroups?: { id: string; activeCompId: string | null; comps: { id: string; outputAudioRegionIds: string[] }[];
      visitSelections?: { performancePlanId: string; visitId: string; compId: string | null }[] }[];
  };
  const fields = ["profile", "profileVersion", "score", "channels", "devices", "assets", "audioRegions", "audioTakeGroups", "notes",
    "sidechainConnections", "automation"];
  if (Object.keys(data).some(key => !fields.includes(key))) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Visit Comp selection requires Production without other editing dependencies.");
  }
  const issue = project.inspectAudioVisitOverrideDiagnostics(maxChecks, true)[0];
  if (issue) throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid saved Audio Take Group or Visit selection.", issue.pointer);
  if (data.automation !== undefined && (!Array.isArray(data.automation) || data.automation.some(lane => !Array.isArray(lane?.points)))) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected Production automation lanes with point arrays.");
  }
  const automation = data.automation ?? [];
  const count = automation.reduce((total, lane) => total + 1 + lane.points.length, 0);
  if (count > maxChecks) throw new SdkError("SDK.RESOURCE_LIMIT", "Visit automation check limit exceeded.");
  const lanes = automation.length ? project.inspectProductionAutomation(0) : [];
  const activatedSends = new Set(automation.flatMap(({ target, points }) =>
    target.kind === "send" && target.parameter === "enabled" && target.sendId && points.some(point => point.value === true)
      ? [target.sendId] : []));
  const { sourceGraphs, automationTargets, sendTargets } = checkVisitPortableEffectSlots(
    project, data.channels, data.devices ?? [], data.sidechainConnections?.length ?? 0, maxChecks, activatedSends);
  const regionTargets = new Set(lanes.filter(lane => lane.targetKind === "audioRegion").map(lane => lane.targetId));
  if (regionTargets.size) {
    const sourceRegions = new Set(project.playback?.regions
      .filter(region => regionTargets.has(region.id) && automationTargets.has(region.channelId) &&
        (region.selection === "ordinary" || region.selection === "muted")).map(region => region.id));
    if (sourceRegions.size !== regionTargets.size) {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Visit Region automation requires ordinary Audio Regions on detector source tracks.");
    }
    const nativeRegions: string[] = [];
    const assets = new Map((data.assets ?? []).map(asset => [asset.id as string, asset]));
    for (const [index, region] of (data.audioRegions ?? []).entries()) {
      if (!sourceRegions.has(region.id as string)) continue;
      if (region.playbackMode !== "fit") {
        nativeRegions.push(region.id as string);
        continue;
      }
      if (region.pitchPolicy !== "followRate") {
        throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Visit Region automation supports fit with followRate pitch policy.");
      }
      const issue = audioMemberIssue(region, assets, region.durationTicks as number);
      if (issue) {
        throw new SdkError("SDK.INVALID_STRUCTURE", "The fit Audio Region has an invalid fade or source range.",
          `/audioRegions/${index}/${issue.field}`);
      }
      project.resolveResource(path, "productionAsset", region.sourceAssetId as string);
    }
    project.inspectNativeAudioRegionPlacements(nativeRegions, maxChecks);
  }
  if (lanes.some(lane => {
    if (lane.targetKind === "audioRegion") return lane.parameter !== "gainDb" && lane.parameter !== "mute";
    if (lane.targetKind === "send") {
      return !sendTargets.has(lane.targetId) || (lane.parameter !== "gainDb" && lane.parameter !== "enabled");
    }
    return lane.targetKind !== "channel" || !automationTargets.has(lane.targetId) ||
      (lane.parameter !== "pan" && lane.parameter !== "gainDb" && lane.parameter !== "mute");
  })) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Visit Comp editing supports gain, pan, and mute automation on detector source channels, and gain or enabled automation on their Sends.");
  }
  const companions = await readProductionEditCompanionPins(project, documents, maxChecks, sourceGraphs);
  const selected = project.inspectAudioVisit(planId, visitId, maxChecks).groups.find(group => group.groupId === groupId);
  if (!selected) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "The Audio Take Group does not intersect the selected Visit.");
  const groups = data.audioTakeGroups!;
  const index = groups.findIndex(group => group.id === groupId);
  if (groups.some((group, otherIndex) => otherIndex !== index && group.id === groupId)) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "The Audio Take Group ID is ambiguous.");
  }
  const group = groups[index]!;
  const expectedSource = compId === undefined ? "saved" : "visit";
  const expectedComp = compId === undefined ? group.activeCompId : compId;
  const compIndex = group.comps.findIndex(comp => comp.id === expectedComp);
  const output = group.comps[compIndex];
  if (expectedComp !== null && !output) {
    throw new SdkError("SDK.UNRESOLVED_RESOURCE", "The Comp does not exist in the selected Audio Take Group.");
  }
  if (compId === undefined ? selected.source === "saved" : selected.source === "visit" && selected.compId === compId) {
    return project.original;
  }
  const limit = limits.maxExpandedBytes;
  const selection = { performancePlanId: planId, visitId, compId };
  const selectionPath = ["audioTakeGroups", index, "visitSelections"];
  const existing = group.visitSelections?.findIndex(row => row.performancePlanId === planId && row.visitId === visitId) ?? -1;
  let changed: ByteSequence;
  if (compId === undefined) {
    changed = removeValidatedArrayMember(production, selectionPath, existing, limit);
  } else if (group.visitSelections === undefined) {
    changed = insertValidatedNestedString(production, "audioTakeGroups", "id", "visitSelections", [selection], limit, index);
  } else if (existing < 0) {
    changed = appendValidatedArrayMembers(production, selectionPath, [selection], limit);
  } else {
    changed = replaceValidatedArrayScalars(production, selectionPath, "compId", new Map([[existing, compId]]), limit);
  }
  const reopened = await reopenProductionEdit(project, manifest, documents, indexOfProduction, changed, companions, limits, evidenceReview);
  const visit = reopened.inspectAudioVisit(planId, visitId, maxChecks);
  const actual = visit.groups.find(row => row.groupId === groupId);
  if (actual?.source !== expectedSource || actual.compId !== expectedComp) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "The staged Visit Comp selection could not be resolved.");
  }
  if (output) {
    const regionIds = new Set(output.outputAudioRegionIds);
    const assetIds = new Set(visit.slices.filter(row => regionIds.has(row.regionId)).map(row => row.assetId));
    for (const assetId of assetIds) {
      try {
        reopened.resolveResource(path, "productionAsset", assetId);
      } catch (error) {
        if (!(error instanceof SdkError) || error.diagnostic.code !== "SDK.UNRESOLVED_RESOURCE") throw error;
        throw new SdkError("SDK.UNRESOLVED_RESOURCE", `Selected Visit Comp needs audio asset ${assetId}.`,
          `/audioTakeGroups/${index}/comps/${compIndex}/outputAudioRegionIds`);
      }
    }
  }
  return reopened.original;
}

function checkVisitPortableEffectSlots(project: OpenedOstfp<"6.0.0">,
  channels: { id: string; kind: string }[],
  devices: Record<string, unknown>[], sidechainCount: number, maxChecks: number, activatedSends: ReadonlySet<string>) {
  const sourceGraphs = new Set<string>();
  const automationTargets = new Set<string>();
  const sendTargets = new Set<string>();
  if (!devices.length && !sidechainCount) return { sourceGraphs, automationTargets, sendTargets };
  const routing = project.productionRouting;
  if (routing?.cycleStatus !== "not-detected" || (sidechainCount && routing.issues.length)) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Visit Comp editing requires unambiguous Production routing.");
  }
  if (channels.length + devices.length + routing.edges.length + sidechainCount > maxChecks) {
    throw new SdkError("SDK.RESOURCE_LIMIT", "Visit device routing check limit exceeded.");
  }
  const fields = ["id", "role", "enabled", "bypass", "portableDspGraphId", "rendererSelection"];
  const audioTracks = new Set(channels.filter(channel => channel.kind === "audioTrack").map(channel => channel.id));
  const dependencies = new Map<unknown, OstfpInspection<"6.0.0">["portableDeviceDependencies"][number]>(
    project.portableDeviceDependencies.map(device => [device.deviceId, device]));
  const channelById = new Map(channels.map(channel => [channel.id, channel]));
  const incoming = new Map<string, Array<(typeof routing.edges)[number]>>();
  for (const edge of routing.edges) {
    if (edge.kind !== "sidechain" && !edge.enabled && !(edge.kind === "send" && activatedSends.has(edge.id!))) continue;
    const inputs = incoming.get(edge.targetChannelId) ?? [];
    inputs.push(edge);
    incoming.set(edge.targetChannelId, inputs);
  }
  let checkedSidechains = 0;
  for (const device of devices) {
    const dependency = dependencies.get(device.id);
    if (Object.keys(device).some(key => !fields.includes(key)) || device.role !== "effect" ||
        device.enabled !== true || device.rendererSelection !== "portable" || dependency?.status !== "mapped" ||
        dependency.routing?.slotStatus !== "mapped") {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Visit Comp editing supports enabled portable effects mapped to a unique compatible channel.");
    }
    if (dependency.routing.missingRequiredSidechainPortIds.length) {
      throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Visit Comp editing requires connected mandatory detector ports.");
    }
    for (const sidechain of dependency.routing.sidechains) {
      if (sidechain.status !== "mapped" && sidechain.status !== "disabled") {
        throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Visit editing requires a resolved, width-matched sidechain.");
      }
      const { sourceChannelId } = project.inspectProductionSidechain(sidechain.id);
      checkedSidechains++;
      const pending = [sourceChannelId];
      while (pending.length) {
        const channelId = pending.pop()!;
        if (automationTargets.has(channelId)) continue;
        const channel = channelById.get(channelId);
        const inputs = incoming.get(channelId) ?? [];
        const track = channel?.kind === "audioTrack" && inputs.length === 0;
        // The host maps channel widths on mixer links. Detector ports still require exact width.
        const bus = channel?.kind === "bus" && inputs.length >= 2 &&
          inputs.every(edge => edge.kind === "output" || edge.kind === "send");
        if (!track && !bus) {
          throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Visit sidechains require leaf Audio Tracks and Buses fed by at least two audio routes.");
        }
        automationTargets.add(channelId);
        for (const input of inputs) pending.push(input.sourceChannelId);
      }
    }
  }
  if (checkedSidechains !== sidechainCount) throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Visit Comp editing requires resolved sidechain destinations.");
  for (const edge of routing.edges) {
    if (edge.kind === "send" && automationTargets.has(edge.targetChannelId)) sendTargets.add(edge.id!);
  }
  for (const device of devices) {
    const dependency = dependencies.get(device.id);
    const channelId = dependency?.routing?.channelId ?? "";
    const detectorSource = automationTargets.has(channelId);
    if (!audioTracks.has(channelId) && !detectorSource) {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Visit Comp editing supports effects on Audio Tracks or detector Buses in the source path.");
    }
    if (dependency?.graphId && detectorSource) {
      sourceGraphs.add(dependency.graphId);
    }
  }
  return { sourceGraphs, automationTargets, sendTargets };
}

async function stageNativeAudioRegionChange(
  source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, regionId: string,
  change: { startTick: number } | { sourceStartFrame: number; sourceFrameCount: number },
  maxChecks: number, review?: ProductionWaveEvidenceReview,
): Promise<ByteSequence> {
  const project = await inspectEditionOstfp(source, limits);
  const original = await project.original.identify();
  if (original.sha256 !== expected?.sha256 || original.byteLength !== expected?.byteLength) {
    throw new SdkError("SDK.STALE_ARTIFACT", "The reviewed OSTFP has changed.");
  }
  const manifest = project.readMember("manifest.json");
  const { documents } = parseJson(manifest.copyBytes()) as { documents: EvidenceDescriptor[] };
  if (documents.some(document => !["productionSession", "expression", "dsp"].includes(document.role) &&
      !(review && document.family === candidatePackageEvidenceFamily))) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Native Audio Region edit needs supported companions and explicit review of any package evidence.");
  }
  const placement = project.inspectNativeAudioRegionPlacement(regionId, maxChecks);
  const duration = placement.end.sourceTick - placement.start.sourceTick;
  if ("startTick" in change && change.startTick > Number.MAX_SAFE_INTEGER - duration) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "The moved region end exceeds the safe Source Tick range.");
  }
  const production = project.readMember(placement.documentPath).copyBytes();
  const data = parseJson(production, "round-trip") as {
    audioRegions: Record<string, unknown>[]; assets: Record<string, unknown>[]; devices?: unknown[];
  };
  const fields = ["profile", "profileVersion", "score", "channels", "devices", "assets", "audioRegions", "notes"];
  if (Object.keys(data).some(key => !fields.includes(key)) || data.devices?.length) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Native Audio Region edit requires device-free Production without other editing dependencies.");
  }
  const index = data.audioRegions.findIndex(row => row.id === regionId);
  const region = data.audioRegions[index];
  const asset = data.assets.find(row => row.id === placement.sourceAssetId);
  if (!region || !asset) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "The saved Audio Region or its source could not be resolved.");
  const issue = audioMemberIssue(region, new Map([[placement.sourceAssetId, asset]]), duration);
  if (issue) throw new SdkError("SDK.INVALID_STRUCTURE", "The saved Audio Region has an invalid fade or source range.",
    `/audioRegions/${index}/${issue.field}`);
  const wave = inspectPcmWave(project.resolveResource(placement.documentPath, "productionAsset", placement.sourceAssetId));
  if (!wave || wave.sampleRate !== placement.sampleRateHz) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Native Audio Region edit requires a bound PCM WAVE at the saved sample rate.");
  }
  for (const [field, actual] of [["frameCount", wave.frameCount], ["audioChannels", wave.channels]] as const) {
    if (Object.hasOwn(asset, field) && asset[field] !== actual) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Saved Production audio layout differs from the bound PCM WAVE.",
        `/assets/${data.assets.indexOf(asset)}/${field}`);
    }
  }
  const { sourceStartFrame, sourceFrameCount } = "startTick" in change ? placement : change;
  if (sourceStartFrame + sourceFrameCount > wave.frameCount) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "The proposed crop exceeds its PCM WAVE.");
  }
  const companions = await readProductionEditCompanionPins(project, documents);
  const fieldsToChange = Object.entries(change).filter(([field, value]) => region[field] !== value);
  if (!fieldsToChange.length) return project.original;
  const limit = limits.maxExpandedBytes;
  let changed = ByteSequence.capture(production, limit);
  for (const [field, value] of fieldsToChange) {
    changed = replaceValidatedArrayScalars(changed.copyBytes(), "audioRegions", field, new Map([[index, value]]), limit);
  }
  const productionIndex = documents.findIndex(document => document.path === placement.documentPath);
  const reopened = await reopenProductionEdit(project, manifest.copyBytes(), documents, productionIndex, changed, companions, limits, review);
  reopened.inspectNativeAudioRegionPlacement(regionId, maxChecks);
  return reopened.original;
}

async function readProductionEditCompanionPins(project: OstfpInspection<"6.0.0">, documents: EvidenceDescriptor[],
  visitChecks?: number, sourceGraphs?: ReadonlySet<string>) {
  const pins: { path: string; bytes: ByteSequence; index: number }[] = [];
  const production = documents.find(document => document.role === "productionSession");
  for (const [index, document] of documents.entries()) {
    if (document.role !== "expression" && document.role !== "dsp") continue;
    const bytes = project.readMember(document.path);
    const value = parseJson(bytes.copyBytes(), "round-trip") as Record<string, unknown>;
    const common = ["profile", "profileVersion", "id", "score", "resources", "productionSha256"];
    const fields = document.role === "expression" ? ["vocabularies", "lanes"] : ["graphs"];
    if (Object.keys(value).some(key => !common.includes(key) && !fields.includes(key)) || fields.some(key => !Array.isArray(value[key]))) {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Production edit requires separate review of active companion content.");
    }
    if (fields.some(key => (value[key] as unknown[]).length > 0)) {
      if (visitChecks === undefined) {
        throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Production edit requires separate review of active companion content.");
      }
      if (document.role === "dsp") checkDspForVisitEdit(project, document.path, value, visitChecks, sourceGraphs, production);
      else if ((value.lanes as unknown[]).length) await checkScoreScopedExpressionForVisitEdit(project, visitChecks);
      else throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Production edit requires separate review of active companion content.");
    }
    if (value.productionSha256 !== undefined) pins.push({ path: document.path, bytes, index });
  }
  return pins;
}

async function reopenProductionEdit(
  project: OstfpInspection<"6.0.0">, manifest: Uint8Array, documents: EvidenceDescriptor[], productionIndex: number,
  changed: ByteSequence, companions: Awaited<ReturnType<typeof readProductionEditCompanionPins>>, limits: OstfpLimits,
  review?: ProductionWaveEvidenceReview,
) {
  const limit = limits.maxExpandedBytes;
  const productionDigest = (await changed.identify()).sha256;
  let updated = replaceValidatedNestedString(manifest, "documents", "sha256", productionDigest, limit, productionIndex);
  const replacements = new Map([[documents[productionIndex]!.path, changed]]);
  for (const companion of companions) {
    const rebound = replaceValidatedNestedString(companion.bytes.copyBytes(), null, "productionSha256", productionDigest, limit);
    replacements.set(companion.path, rebound);
    updated = replaceValidatedNestedString(updated.copyBytes(), "documents", "sha256", (await rebound.identify()).sha256, limit, companion.index);
  }
  const checkpoint = review && await checkpointProductionEvidence(project, updated, documents, review, undefined, limits);
  const reserved = new Set(["mimetype", "manifest.json", project.scorePath]);
  const members = project.memberPaths.filter(path => !reserved.has(path)).map(path =>
    [path, replacements.get(path) ?? checkpoint?.replacements.get(path) ?? project.readMember(path)] as const);
  if (review) members.push([review.historyPath, project.original]);
  const output = writeStoredOstfp(project.scorePath, project.readMember("mimetype"), checkpoint?.manifest ?? updated,
    project.score.original, members, limits);
  return inspectEditionOstfp(output.copyBytes(), limits);
}
