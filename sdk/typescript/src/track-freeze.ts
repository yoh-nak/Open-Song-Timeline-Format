import { ByteSequence, SdkError } from "./index.js";
import { parseJson } from "./json.js";
import { openDraftTrackFreezeArchive } from "./package.js";
import type { OstfpLimits } from "./zip.js";
import { draftFreezeFrameCounter, inspectPcmWave } from "./generation_exchange.js";

type Fields = Record<string, unknown>;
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
  source: Uint8Array, limits: OstfpLimits,
): Promise<DraftOstfpTrackFreezeInspection> {
  const project = await openDraftTrackFreezeArchive(source, limits);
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
