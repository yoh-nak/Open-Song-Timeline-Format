import { ByteSequence, SdkError } from "./index.js";
import { appendValidatedRootArrayMember, insertValidatedNestedString, omitValidatedRootArrayItems,
  parseJson, removeValidatedObjectField, replaceValidatedNestedString, replaceValidatedRootArrayMember } from "./json.js";
import { audioMemberIssue, captureExternalOstfpAssets, openDraftTrackFreezeArchive } from "./package.js";
import type { OstfpLimits } from "./zip.js";
import { writeStoredOstfp } from "./zip.js";
import { zipPathKey } from "./zip-path.js";
import { draftFreezeFrameCounter, inspectPcmWave } from "./generation_exchange.js";

type Fields = Record<string, unknown>;
type DraftFreezeArchive = Awaited<ReturnType<typeof openDraftTrackFreezeArchive>>;
const freezeFields = ["channelId", "renderAssetId", "endTick", "scoreSha256", "inputProjectSha256"];
const id = (value: unknown): value is string => typeof value === "string" && value.length > 0 && !/\s/u.test(value);
const sha256 = (value: unknown): value is string =>
  typeof value === "string" && value.length === 64 && /^[0-9a-f]+$/u.test(value);
const positiveInteger = (value: unknown): value is number =>
  typeof value === "number" && Number.isSafeInteger(value) && value > 0;

export interface DraftTrackFreezeRecordInspection {
  readonly channelId: string;
  readonly renderAssetId: string;
  readonly endTick: number;
  readonly scoreSha256: string;
  readonly inputProjectSha256: string;
  readonly issues: readonly (
    "missing-channel" | "ambiguous-channel" | "ineligible-channel" | "stale-score" |
    "missing-render-asset" | "ambiguous-render-asset" | "invalid-render-declaration" | "channel-count-mismatch"
  )[];
}

export interface DraftTrackFreezeInspection {
  readonly original: ByteSequence;
  readonly records: readonly DraftTrackFreezeRecordInspection[];
}

export interface DraftBoundTrackFreeze {
  readonly declaration: DraftTrackFreezeRecordInspection;
  readonly issues: readonly ("unbound-render" | "unsupported-pcm" | "pcm-declaration-mismatch" |
    "timing-unavailable" | "render-length-mismatch")[];
  readonly observedFrameCount: number | null;
  readonly expectedFrameCount: number | null;
}

export interface DraftOstfpTrackFreezeInspection {
  readonly original: ByteSequence;
  readonly productionPath: string;
  readonly records: readonly DraftBoundTrackFreeze[];
}

export interface DraftTrackFreezeRequest {
  readonly channelId: string;
  readonly renderAssetId: string;
  readonly endTick: number;
  readonly inputProjectSha256: string;
}

export interface DraftTrackFreezeStaging {
  readonly original: ByteSequence;
  readonly output: ByteSequence;
  readonly freeze: DraftBoundTrackFreeze;
}

export interface DraftTrackUnfreezeStaging {
  readonly original: ByteSequence;
  readonly output: ByteSequence;
  readonly removed: DraftTrackFreezeRecordInspection | null;
}

export interface DraftTrackUnfreezeAllStaging {
  readonly original: ByteSequence;
  readonly output: ByteSequence;
  readonly removed: readonly DraftTrackFreezeRecordInspection[];
}

function object(value: unknown): Fields | undefined {
  return value !== null && typeof value === "object" && !Array.isArray(value) ? value as Fields : undefined;
}

function indexDeclarations(value: unknown, field: string): Map<string, Fields[]> {
  if (!Array.isArray(value)) throw new SdkError("SDK.INVALID_STRUCTURE", `Expected Production ${field} array.`, "/" + field);
  const result = new Map<string, Fields[]>();
  for (const [index, item] of value.entries()) {
    const entry = object(item);
    if (!entry || !id(entry.id)) throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a declaration with an ID.", `/${field}/${index}`);
    const matches = result.get(entry.id);
    if (matches) matches.push(entry);
    else result.set(entry.id, [entry]);
  }
  return result;
}

/** Inspect saved draft freeze records against declared Production inputs and an independently known Score digest. */
export function inspectDraftTrackFreezes(
  source: Uint8Array, maxByteLength: number, activeScoreSha256: string,
): DraftTrackFreezeInspection {
  if (!sha256(activeScoreSha256)) throw new SdkError("SDK.INVALID_ARGUMENT", "Expected the active Score SHA-256.");
  const original = ByteSequence.capture(source, maxByteLength);
  const production = object(parseJson(original.copyBytes()));
  if (production?.profile !== "OSTF-Production-Session") {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a Production Session document.");
  }
  const freezes = production.trackFreezes;
  if (freezes === undefined) return Object.freeze({ original, records: Object.freeze([]) });
  if (!Array.isArray(freezes)) throw new SdkError("SDK.INVALID_STRUCTURE", "Expected trackFreezes array.", "/trackFreezes");
  if (!freezes.length) return Object.freeze({ original, records: Object.freeze([]) });

  const channels = indexDeclarations(production.channels, "channels");
  const assets = indexDeclarations(production.assets, "assets");
  const scoreSha = object(production.score)?.sha256;
  const seen = new Set<string>();
  const records = freezes.map((value, index): DraftTrackFreezeRecordInspection => {
    const pointer = `/trackFreezes/${index}`;
    const freeze = object(value);
    if (!freeze || Object.keys(freeze).length !== freezeFields.length || !freezeFields.every(field => Object.hasOwn(freeze, field))) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Unexpected fields in draft freeze record.", pointer);
    }
    const { channelId, renderAssetId, endTick, scoreSha256, inputProjectSha256 } = freeze;
    if (!id(channelId) || !id(renderAssetId) || !positiveInteger(endTick) ||
        !sha256(scoreSha256) || !sha256(inputProjectSha256)) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid draft freeze record fields.", pointer);
    }
    if (seen.has(channelId)) throw new SdkError("SDK.INVALID_STRUCTURE", "Duplicate freeze record for channel.", pointer + "/channelId");
    seen.add(channelId);
    const issues: DraftTrackFreezeRecordInspection["issues"][number][] = [];
    if (scoreSha256 !== activeScoreSha256 || scoreSha !== activeScoreSha256) issues.push("stale-score");
    const owners = channels.get(channelId) ?? [];
    const channel = owners[0];
    if (!channel) issues.push("missing-channel");
    else if (owners.length > 1) issues.push("ambiguous-channel");
    else if ((channel.kind !== "track" && channel.kind !== "audioTrack") || !positiveInteger(channel.audioChannels)) {
      issues.push("ineligible-channel");
    }
    const renders = assets.get(renderAssetId) ?? [];
    const asset = renders[0];
    if (!asset) issues.push("missing-render-asset");
    else if (renders.length > 1) issues.push("ambiguous-render-asset");
    else if (asset.purpose !== "audioSource" || !sha256(asset.sha256) || !positiveInteger(asset.audioChannels) ||
        !positiveInteger(asset.sampleRateHz) || !positiveInteger(asset.frameCount)) {
      issues.push("invalid-render-declaration");
    } else if (owners.length === 1 && positiveInteger(channel?.audioChannels) && asset.audioChannels !== channel.audioChannels) {
      issues.push("channel-count-mismatch");
    }
    return Object.freeze({ channelId, renderAssetId, endTick, scoreSha256, inputProjectSha256, issues: Object.freeze(issues) });
  });
  return Object.freeze({ original, records: Object.freeze(records) });
}

/** Check a freeze draft's embedded render and expected frame count without playing or rewriting the project. */
export async function inspectDraftOstfpTrackFreezes(
  source: Uint8Array, limits: OstfpLimits, externalAssets?: ReadonlyMap<string, Uint8Array>,
): Promise<DraftOstfpTrackFreezeInspection> {
  const supplied = captureExternalOstfpAssets(externalAssets, limits);
  return inspectOpenFreezeArchive(await openDraftTrackFreezeArchive(source, limits, supplied), limits);
}

async function inspectOpenFreezeArchive(project: DraftFreezeArchive, limits: OstfpLimits) {
  const manifest = parseJson(project.readMember("manifest.json").copyBytes()) as { documents: Fields[] };
  const descriptor = manifest.documents.find(document => document.role === "productionSession");
  if (!descriptor) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Expected a Production Session member.");
  const productionPath = descriptor.path as string;
  const original = project.readMember(productionPath);
  const activeScoreSha256 = (await project.score.original.identify()).sha256;
  const declarations = inspectDraftTrackFreezes(original.copyBytes(), limits.maxExpandedBytes, activeScoreSha256);
  const production = parseJson(original.copyBytes()) as Fields;
  const assets = declarations.records.length ? indexDeclarations(production.assets, "assets") : new Map<string, Fields[]>();
  let countFrames: ReturnType<typeof draftFreezeFrameCounter> | undefined;
  const records = declarations.records.map(declaration => {
    const issues: DraftBoundTrackFreeze["issues"][number][] = [];
    let observedFrameCount: number | null = null;
    let expectedFrameCount: number | null = null;
    if (declaration.issues.length === 0) {
      let bytes: ByteSequence | undefined;
      try {
        bytes = project.resolveResource(productionPath, "productionAsset", declaration.renderAssetId);
      } catch (error) {
        if (!(error instanceof SdkError) || error.diagnostic.code !== "SDK.UNRESOLVED_RESOURCE") throw error;
        issues.push("unbound-render");
      }
      if (bytes) {
        const pcm = inspectPcmWave(bytes);
        const asset = assets.get(declaration.renderAssetId)![0]!;
        if (!pcm) issues.push("unsupported-pcm");
        else {
          observedFrameCount = pcm.frameCount;
          if (asset.audioChannels !== pcm.channels || asset.sampleRateHz !== pcm.sampleRate ||
              asset.frameCount !== pcm.frameCount) issues.push("pcm-declaration-mismatch");
          try {
            countFrames ??= draftFreezeFrameCounter(project.score.original);
            expectedFrameCount = countFrames(declaration.endTick, pcm.sampleRate);
            if (observedFrameCount !== expectedFrameCount) issues.push("render-length-mismatch");
          } catch (error) {
            if (!(error instanceof SdkError) || !["SDK.UNRESOLVED_RESOURCE", "SDK.INVALID_STRUCTURE",
              "SDK.NUMBER_RANGE"].includes(error.diagnostic.code)) throw error;
            issues.push("timing-unavailable");
          }
        }
      }
    }
    return Object.freeze({ declaration, issues: Object.freeze(issues), observedFrameCount, expectedFrameCount });
  });
  return Object.freeze({ original: project.original, productionPath, records: Object.freeze(records) });
}

/** Stage an externally rendered PCM WAVE as an explicit draft freeze. The host owns conditional persistence. */
export async function stageDraftTrackFreeze(
  source: Uint8Array, limits: OstfpLimits, request: DraftTrackFreezeRequest, render: Uint8Array,
  externalAssets?: ReadonlyMap<string, Uint8Array>,
): Promise<DraftTrackFreezeStaging> {
  return stageFreezeRender(source, limits, request, render, "freeze", externalAssets);
}

/** Replace one saved freeze with a new host render and retain the previous WAVE for existing references. */
export async function stageDraftTrackRerender(
  source: Uint8Array, limits: OstfpLimits, request: DraftTrackFreezeRequest, render: Uint8Array,
  externalAssets?: ReadonlyMap<string, Uint8Array>,
): Promise<DraftTrackFreezeStaging> {
  return stageFreezeRender(source, limits, request, render, "rerender", externalAssets);
}

async function stageFreezeRender(
  source: Uint8Array, limits: OstfpLimits, request: DraftTrackFreezeRequest, render: Uint8Array,
  operation: "freeze" | "rerender",
  externalAssets?: ReadonlyMap<string, Uint8Array>,
): Promise<DraftTrackFreezeStaging> {
  const { channelId, renderAssetId, endTick, inputProjectSha256 } = request ?? {};
  if (!id(channelId) || typeof renderAssetId !== "string" || !/^[A-Za-z0-9_-]+(?![\s\S])/u.test(renderAssetId) ||
      !positiveInteger(endTick) || !sha256(inputProjectSha256)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a channel, safe render ID, positive endpoint and input ZIP SHA-256.");
  }
  const wav = ByteSequence.capture(render, limits.maxExpandedBytes);
  const supplied = captureExternalOstfpAssets(externalAssets, limits);
  const project = await openDraftTrackFreezeArchive(source, limits, supplied);
  if ((await project.original.identify()).sha256 !== inputProjectSha256) {
    throw new SdkError("SDK.STALE_ARTIFACT", "The input ZIP differs from the render source.");
  }
  const pcm = inspectPcmWave(wav);
  if (!pcm) throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected an integer PCM WAVE render.");
  const manifestBytes = project.readMember("manifest.json");
  const manifest = parseJson(manifestBytes.copyBytes()) as { documents: Fields[]; assets: Fields[]; externalAssets?: Fields[] };
  const productionIndex = manifest.documents.findIndex(document => document.role === "productionSession");
  if (productionIndex < 0) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Expected a Production Session member.");
  const path = manifest.documents[productionIndex]!.path as string;
  const productionBytes = project.readMember(path);
  const production = parseJson(productionBytes.copyBytes()) as Fields;
  const score = parseJson(project.score.original.copyBytes()) as Fields;
  const scoreSha256 = (await project.score.original.identify()).sha256;
  const before = inspectDraftTrackFreezes(productionBytes.copyBytes(), limits.maxExpandedBytes, scoreSha256);
  const freezeIndex = before.records.findIndex(record => record.channelId === channelId);
  if (operation === "freeze" && freezeIndex >= 0) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Channel is already frozen.");
  }
  if (operation === "rerender" && freezeIndex < 0) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Rerender requires a saved freeze on the selected channel.");
  }
  if (freezeIndex >= 0 && before.records[freezeIndex]!.renderAssetId === renderAssetId) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Rerender requires a new render asset ID.");
  }
  const channel = (production.channels as Fields[]).find(row => row.id === channelId);
  if (!channel) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Freeze channel was not declared.");
  if ((channel.kind !== "track" && channel.kind !== "audioTrack") || channel.audioChannels !== pcm.channels) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Render channels must match an eligible mixer channel.");
  }
  requireLinearProject(score, production);
  const regions = ((production.audioRegions ?? []) as Fields[]).filter(region => region.channelId === channelId);
  const track = channel.kind === "track" ? (score.tracks as Fields[]).find(row => row.id === channel.trackId) : undefined;
  const spans = [...((track?.clips ?? []) as Fields[]).map(clip => [clip.start, clip.duration]),
    ...regions.map(region => [region.startTick, region.durationTicks])];
  if (spans.some(([start, duration]) => typeof start !== "number" || !Number.isSafeInteger(start) ||
      !positiveInteger(duration) || start < 0 || start + duration > endTick)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Freeze endpoint must cover the selected channel's clips or audio regions.");
  }
  requireChannelInputs(project, path, [channelId], production, regions, endTick);
  if (draftFreezeFrameCounter(project.score.original)(endTick, pcm.sampleRate) !== pcm.frameCount) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Render frame count differs from the saved tempo interval.");
  }
  const existing = (production.assets ?? []) as Fields[];
  const renderPath = `assets/track-freeze/${renderAssetId}.wav`;
  if ([...existing, ...manifest.assets, ...(manifest.externalAssets ?? [])].some(asset => asset.id === renderAssetId) ||
      project.memberPaths.some(member => zipPathKey(member) === zipPathKey(renderPath))) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Render ID or member path already exists.");
  }
  const identity = await wav.identify();
  const asset = { id: renderAssetId, purpose: "audioSource", sha256: identity.sha256, mediaType: "audio/wav" };
  const freeze = { channelId, renderAssetId, endTick, scoreSha256, inputProjectSha256 };
  const limit = limits.maxExpandedBytes;
  const sourceAsset = { ...asset, uri: renderPath, byteLength: identity.byteLength,
    audioChannels: pcm.channels, sampleRateHz: pcm.sampleRate, frameCount: pcm.frameCount };
  const addProduction = (bytes: ByteSequence, key: string, entry: object) => production[key] === undefined
    ? insertValidatedNestedString(bytes.copyBytes(), null, "profileVersion", key, [entry], limit)
    : appendValidatedRootArrayMember(bytes.copyBytes(), key, entry, limit);
  const updatedAssets = addProduction(productionBytes, "assets", sourceAsset);
  const updated = freezeIndex < 0 ? addProduction(updatedAssets, "trackFreezes", freeze)
    : replaceValidatedRootArrayMember(updatedAssets.copyBytes(), "trackFreezes", freezeIndex, freeze, limit);
  let nextManifest = replaceValidatedNestedString(manifestBytes.copyBytes(), "documents", "sha256",
    (await updated.identify()).sha256, limit, productionIndex);
  nextManifest = appendValidatedRootArrayMember(nextManifest.copyBytes(), "assets",
    { ...asset, path: renderPath, sizeBytes: identity.byteLength }, limit);
  nextManifest = appendValidatedRootArrayMember(nextManifest.copyBytes(), "bindings",
    { documentPath: path, resourceId: renderAssetId, assetId: renderAssetId, resourceKind: "productionAsset" }, limit);
  const staged = await writeFreezeArchive(project, path, updated, nextManifest, limits, [[renderPath, wav]]);
  const inspected = await inspectOpenFreezeArchive(await openDraftTrackFreezeArchive(staged.copyBytes(), limits, supplied),
                                                    limits);
  const saved = inspected.records.find(item => item.declaration.channelId === channelId);
  if (!saved || saved.issues.length || saved.declaration.issues.length) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Staged freeze failed declaration or render inspection.");
  }
  return Object.freeze({ original: project.original, output: inspected.original, freeze: saved });
}

/** Stage removal of one freeze record while retaining the render and all existing mixer settings. */
export async function stageDraftTrackUnfreeze(
  source: Uint8Array, limits: OstfpLimits, channelId: string, expectedProjectSha256: string,
  externalAssets?: ReadonlyMap<string, Uint8Array>,
): Promise<DraftTrackUnfreezeStaging> {
  if (!id(channelId) || !sha256(expectedProjectSha256)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a channel and current ZIP SHA-256.");
  }
  const staged = await stageUnfreeze(source, limits, expectedProjectSha256, channelId, externalAssets);
  return Object.freeze({ original: staged.original, output: staged.output, removed: staged.removed[0] ?? null });
}

/** Validate all saved frozen tracks and clear their records in one candidate while retaining all render assets. */
export async function stageDraftTrackUnfreezeAll(
  source: Uint8Array, limits: OstfpLimits, expectedProjectSha256: string, externalAssets?: ReadonlyMap<string, Uint8Array>,
): Promise<DraftTrackUnfreezeAllStaging> {
  if (!sha256(expectedProjectSha256)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected the current ZIP SHA-256.");
  }
  return stageUnfreeze(source, limits, expectedProjectSha256, undefined, externalAssets);
}

async function stageUnfreeze(
  source: Uint8Array, limits: OstfpLimits, expectedProjectSha256: string, channelId?: string,
  externalAssets?: ReadonlyMap<string, Uint8Array>,
): Promise<DraftTrackUnfreezeAllStaging> {
  const supplied = captureExternalOstfpAssets(externalAssets, limits);
  const project = await openDraftTrackFreezeArchive(source, limits, supplied);
  if ((await project.original.identify()).sha256 !== expectedProjectSha256) {
    throw new SdkError("SDK.STALE_ARTIFACT", "The current ZIP differs from the reviewed unfreeze input.");
  }
  const manifestBytes = project.readMember("manifest.json");
  const manifest = parseJson(manifestBytes.copyBytes()) as { documents: Fields[] };
  const productionIndex = manifest.documents.findIndex(document => document.role === "productionSession");
  const unchanged = () => Object.freeze({ original: project.original, output: project.original, removed: Object.freeze([]) });
  if (productionIndex < 0) {
    if (channelId === undefined) return unchanged();
    throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Expected a Production Session member.");
  }
  const path = manifest.documents[productionIndex]!.path as string;
  const bytes = project.readMember(path).copyBytes();
  const production = parseJson(bytes) as Fields;
  const owners = indexDeclarations(production.channels, "channels");
  const verifyOwner = (id: string) => {
    const channels = owners.get(id);
    if (!channels?.length) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Unfreeze channel was not declared.");
    if (channels.length !== 1 || (channels[0]!.kind !== "track" && channels[0]!.kind !== "audioTrack")) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Unfreeze requires a unique track or audioTrack channel.");
    }
  };
  if (channelId !== undefined) verifyOwner(channelId);
  const scoreSha256 = (await project.score.original.identify()).sha256;
  const limit = limits.maxExpandedBytes;
  const before = inspectDraftTrackFreezes(bytes, limit, scoreSha256);
  const index = channelId === undefined ? -1 : before.records.findIndex(record => record.channelId === channelId);
  const removed = channelId === undefined ? before.records : index < 0 ? [] : [before.records[index]!];
  if (!removed.length) return unchanged();
  const channels = removed.map(record => record.channelId);
  if (channelId === undefined) channels.forEach(verifyOwner);

  const score = parseJson(project.score.original.copyBytes()) as Fields;
  requireLinearProject(score, production);
  const selected = new Set(channels);
  const regions = ((production.audioRegions ?? []) as Fields[]).filter(region => selected.has(region.channelId as string));
  const duration = (score.timeline as Fields).duration;
  requireChannelInputs(project, path, channels, production, regions,
    positiveInteger(duration) ? duration : Infinity);
  const updated = removed.length === before.records.length
    ? removeValidatedObjectField(bytes, null, "trackFreezes", limit)
    : omitValidatedRootArrayItems(bytes, "trackFreezes", new Set([index]), limit);
  const nextManifest = replaceValidatedNestedString(manifestBytes.copyBytes(), "documents", "sha256",
    (await updated.identify()).sha256, limit, productionIndex);
  const staged = await writeFreezeArchive(project, path, updated, nextManifest, limits);
  const verified = await openDraftTrackFreezeArchive(staged.copyBytes(), limits, supplied);
  return Object.freeze({ original: project.original, output: verified.original, removed: Object.freeze(removed) });
}

function requireChannelInputs(
  project: DraftFreezeArchive, path: string, channelIds: readonly string[], production: Fields, regions: readonly Fields[],
  endTick: number,
) {
  const assets = new Map(((production.assets ?? []) as Fields[]).map(asset => [asset.id as string, asset]));
  const checked = new Set<string>();
  for (const region of regions) {
    const assetId = region.sourceAssetId as string;
    const source = project.resolveResource(path, "productionAsset", assetId);
    const duration = region.durationTicks;
    const issue = positiveInteger(duration) ? audioMemberIssue(region, assets, duration) : { field: "durationTicks" };
    if (issue !== null) {
      throw new SdkError("SDK.INVALID_STRUCTURE", `Invalid original audio region ${region.id} at ${issue.field}.`);
    }
    if (checked.has(assetId)) continue;
    checked.add(assetId);
    const asset = assets.get(assetId)!; // audioMemberIssue resolved the audioSource declaration.
    const pcm = inspectPcmWave(source);
    if (pcm && (asset.frameCount !== pcm.frameCount || asset.audioChannels !== pcm.channels ||
        asset.sampleRateHz !== pcm.sampleRate)) {
      throw new SdkError("SDK.INVALID_STRUCTURE", `Original audio asset ${assetId} metadata differs from its PCM WAVE.`);
    }
  }
  const chain = channelIds.flatMap(channelId => project.inspectProductionDeviceChain(channelId));
  const controls = new Map(chain.map(slot => [slot.deviceId, new Map<string, readonly ControlPoint[]>()]));
  if (production.automation !== undefined) {
    project.inspectProductionAutomation(0); // Validate lane targets, types and ordered points once.
    for (const lane of production.automation as Fields[]) {
      const target = lane.target as Fields;
      if (target.kind === "deviceControl") {
        controls.get(target.deviceId as string)?.set(target.parameter as string, lane.points as ControlPoint[]);
      }
    }
  }
  const portable = new Map(project.portableDeviceDependencies.map(device => [device.deviceId, device]));
  for (const slot of chain) {
    const lanes = controls.get(slot.deviceId)!;
    if (!activeInInterval(slot.enabled, slot.bypass, lanes.get("enabled") ?? [], lanes.get("bypass") ?? [], endTick)) {
      continue;
    }
    const device = portable.get(slot.deviceId);
    if (device) {
      if (device.status !== "mapped" || device.routing?.slotStatus !== "mapped" ||
          device.routing.missingRequiredSidechainPortIds.length ||
          device.resourceUses.some(use => use.status !== "bound" || use.metadataIssues.length)) {
        throw new SdkError("SDK.UNRESOLVED_RESOURCE", `Portable DSP dependencies are unavailable for ${slot.deviceId}.`);
      }
    } else if (slot.state !== null && slot.state.status !== "bound") {
      throw new SdkError("SDK.UNRESOLVED_RESOURCE", `Native device state is unavailable for ${slot.deviceId}.`);
    }
  }
}

type ControlPoint = { readonly atTick: number; readonly value: boolean };

function activeInInterval(
  enabled: boolean, bypass: boolean, enablePoints: readonly ControlPoint[], bypassPoints: readonly ControlPoint[],
  endTick: number,
): boolean {
  let enableIndex = 0;
  let bypassIndex = 0;
  let tick = 0;
  while (tick < endTick) {
    // A point at zero overrides the saved flag. Apply simultaneous points before checking the state.
    if (enablePoints[enableIndex]?.atTick === tick) enabled = enablePoints[enableIndex++]!.value;
    if (bypassPoints[bypassIndex]?.atTick === tick) bypass = bypassPoints[bypassIndex++]!.value;
    if (enabled && !bypass) return true;
    tick = Math.min(enablePoints[enableIndex]?.atTick ?? Infinity, bypassPoints[bypassIndex]?.atTick ?? Infinity);
  }
  return false;
}

function requireLinearProject(score: Fields, production: Fields) {
  if ([score.performancePlans, score.takeGroups, production.audioTakeGroups, production.sidechainConnections]
    .some(value => Array.isArray(value) && value.length > 0) || production.audioModel !== undefined) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "This freeze transaction supports linear projects without take selection, sidechains or Audio Model.");
  }
}

async function writeFreezeArchive(
  project: DraftFreezeArchive, path: string, updated: ByteSequence, manifest: ByteSequence, limits: OstfpLimits,
  added: readonly (readonly [string, ByteSequence])[] = [],
): Promise<ByteSequence> {
  const replacements = new Map<string, ByteSequence>([[path, updated]]);
  const documents = (parseJson(manifest.copyBytes()) as { documents: Fields[] }).documents;
  const dspIndex = documents.findIndex(document => document.role === "dsp");
  if (dspIndex !== -1) {
    const dspPath = documents[dspIndex]!.path as string;
    const dsp = project.readMember(dspPath).copyBytes();
    if ((parseJson(dsp) as Fields).productionSha256 !== undefined) {
      const rebound = replaceValidatedNestedString(dsp, null, "productionSha256", (await updated.identify()).sha256,
        limits.maxExpandedBytes);
      replacements.set(dspPath, rebound);
      manifest = replaceValidatedNestedString(manifest.copyBytes(), "documents", "sha256",
        (await rebound.identify()).sha256, limits.maxExpandedBytes, dspIndex);
    }
  }
  const reserved = new Set(["mimetype", "manifest.json", project.scorePath]);
  const trailing = project.memberPaths.filter(member => !reserved.has(member)).map(member =>
    [member, replacements.get(member) ?? project.readMember(member)] as const);
  return writeStoredOstfp(project.scorePath, project.readMember("mimetype"), manifest,
    project.score.original, [...trailing, ...added], limits);
}
