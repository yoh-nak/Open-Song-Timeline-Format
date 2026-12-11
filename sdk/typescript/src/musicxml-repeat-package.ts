import { ByteSequence, type ArtifactIdentity } from "./index.js";
import { inspectPcmWave } from "./generation_exchange.js";
import { equalJson, parseJson } from "./json.js";
import { inspectNativeOstfpCandidate, prepareOstfpScoreMembers, type OstfpInspection } from "./package.js";
import { previewMusicXmlRepeat, stageMusicXmlRepeat, type MusicXmlRepeatOptions,
  type MusicXmlRepeatPreview, type MusicXmlRepeatResult } from "./musicxml-repeat-stage.js";
import { MusicXmlTempoError, musicXmlCoreLimit, musicXmlSourceLimit } from "./musicxml-tempo.js";
import { writeStoredOstfp } from "./zip.js";

const limits = { maxArchiveBytes: 16 * 1024 * 1024, maxExpandedBytes: 16 * 1024 * 1024, maxMembers: 256 };
const manifestFields = new Set(["packageFormat", "packageVersion", "projectId", "title", "score", "documents", "assets", "bindings"]);
const coreReviewFields = ["document", "extensions", "generation", "interchange", "provenance"];
const emptyRoutingFields = ["assets", "automation", "devices", "audioRegions", "audioTakeGroups", "sidechainConnections"];
const routingFields = new Set(["profile", "profileVersion", "score", "channels", "notes", ...emptyRoutingFields]);
type Row = Record<string, unknown>;
type RepeatProject = OstfpInspection<"6.0.0">;
type Production = Row & {
  score: Row;
  channels: { id: string; kind: string; deviceIds: unknown[] }[];
  assets?: (Row & { id: string })[];
  audioRegions?: (Row & { id: string; channelId: string; sourceAssetId: string; startTick: number;
    durationTicks: number; sourceStartFrame: number; sourceFrameCount: number })[];
};

/** Review the finite repeat, exact archive identity and members that would change. */
export type MusicXmlOstfpRepeatPreview = Omit<MusicXmlRepeatPreview, "kind"> & {
  readonly kind: "MusicXMLRepeatPackagePreview";
  readonly packageSha256: string;
  readonly changedMembers: readonly string[];
  readonly recordingReview?: Awaited<ReturnType<typeof reviewNativeRecordings>>;
};

/** Select the finite plan and optionally review the source frames of native recordings. */
export interface MusicXmlOstfpRepeatOptions extends MusicXmlRepeatOptions {
  readonly reviewRecordings?: boolean;
}

/** Supply the reviewed package plan and decide whether to omit unsupported formatting. */
export interface MusicXmlOstfpRepeatStageOptions extends MusicXmlOstfpRepeatOptions {
  readonly accepted: MusicXmlOstfpRepeatPreview;
  readonly allowOmissions?: boolean;
}

type PackageIdentity = ArtifactIdentity & { readonly format: "OSTFP"; readonly version: "2.0.0" };
type PackageReport = Omit<MusicXmlRepeatResult["report"], "base" | "output"> & {
  readonly base: PackageIdentity;
  readonly embeddedCore: MusicXmlRepeatResult["report"]["base"] & { readonly path: string };
  readonly changedMembers: readonly string[];
};

/** A staged package or strict refusal with the proposed omissions. */
export type MusicXmlOstfpRepeatResult =
  | { readonly status: "complete" | "partial"; readonly candidate: ByteSequence;
      readonly report: PackageReport & { readonly output: PackageIdentity } }
  | { readonly status: "rejected"; readonly candidate?: never; readonly report: PackageReport };

function require(condition: unknown, code: string, message: string): asserts condition {
  if (!condition) throw new MusicXmlTempoError(code, message);
}

function capture(source: Uint8Array, maxBytes: number) {
  require(source instanceof Uint8Array, "invalid-input", "Expected Uint8Array inputs.");
  require(source.byteLength <= maxBytes, "input-limit", "A MusicXML repeat input exceeds its size limit.");
  return ByteSequence.capture(source, maxBytes);
}

function inspectPackageScope(project: RepeatProject, score: Uint8Array, reviewRecordings: boolean) {
  const manifest = parseJson(project.readMember("manifest.json").copyBytes()) as Row & {
    documents: { path: string; role: string }[]; assets: { path: string }[];
  };
  require(Object.keys(manifest).every(key => manifestFields.has(key)), "package-review",
    "Manifest history, external assets or extension metadata require separate review.");
  const core = parseJson(score) as Row;
  require(!coreReviewFields.some(key => Object.hasOwn(core, key)), "score-review",
    "Core revision identities, provenance or extensions require separate review.");
  const members = ["manifest.json", project.scorePath, ...manifest.documents.map(doc => doc.path)];
  const declared = new Set(["mimetype", ...members, ...manifest.assets.map(asset => asset.path)]);
  require(project.memberPaths.every(path => declared.has(path)), "package-review",
    "Undeclared ZIP members require separate review.");
  const document = manifest.documents[0];
  require(manifest.documents.length <= 1 && (!document || document.role === "productionSession"),
    "companion-review", "Only one routing-only Production Session companion can be rebound.");
  let production: Production | undefined;
  if (document) {
    const companion = parseJson(project.readMember(document.path).copyBytes()) as Production;
    require(Object.keys(companion).every(key => routingFields.has(key)) &&
      emptyRoutingFields.every(key => (reviewRecordings && (key === "assets" || key === "audioRegions")) ||
        !Object.hasOwn(companion, key) || equalJson(companion[key], [])) &&
      Object.keys(companion.score).every(key => key === "formatVersion" || key === "sha256") &&
      companion.channels.every(channel => (reviewRecordings || channel.kind !== "audioTrack") && !channel.deviceIds.length) &&
      project.productionRouting?.issues.length === 0, "companion-review",
      "Production contains audio placement, time-dependent state or other bindings.");
    production = companion;
  }
  return { members, production, path: document?.path };
}

async function reviewNativeRecordings(project: RepeatProject, revised: RepeatProject,
  production: Production | undefined, path: string | undefined, plan: MusicXmlRepeatPreview["plan"]) {
  require(path && production?.audioRegions?.length, "companion-review", "Recording review needs a native recording.");
  const assets = new Map((production.assets ?? []).map(asset => [asset.id, asset]));
  const channels = new Set(production.channels.filter(channel => channel.kind === "audioTrack").map(channel => channel.id));
  const waves = new Map<string, { sampleRate: number; frameCount: number; sha256: string }>();
  const recordings = [];
  for (const region of production.audioRegions) {
    const asset = assets.get(region.sourceAssetId);
    require(asset?.purpose === "audioSource" && channels.has(region.channelId) && region.playbackMode === "native" &&
      region.pitchPolicy == null && (region.fadeInTicks ?? 0) === 0 && (region.fadeOutTicks ?? 0) === 0 && !region.mute,
      "companion-review", "Recording review requires an unmuted native recording with a local source and no fades or pitch policy.");
    const { startTick, durationTicks, sourceStartFrame, sourceFrameCount } = region;
    require([startTick, durationTicks, sourceStartFrame, sourceFrameCount, startTick + durationTicks,
      sourceStartFrame + sourceFrameCount].every(value => Number.isSafeInteger(value) && value >= 0) &&
      durationTicks > 0 && sourceFrameCount > 0, "companion-review", "Recording ticks and frames must be integral and nonempty.");
    let wave = waves.get(asset.id);
    if (!wave) {
      const bytes = project.resolveResource(path, "productionAsset", asset.id);
      const pcm = inspectPcmWave(bytes);
      require(pcm && pcm.sampleRate === asset.sampleRateHz && pcm.frameCount === asset.frameCount &&
        pcm.channels === asset.audioChannels, "recording-wave", "PCM WAVE content differs from the declared recording.");
      const identity = await bytes.identify();
      require(equalJson(identity, await revised.resolveResource(path, "productionAsset", asset.id).identify()),
        "repeat-candidate-mismatch", "A recording changed in the candidate.");
      wave = { ...pcm, sha256: identity.sha256 };
      waves.set(asset.id, wave);
    }
    require(sourceStartFrame + sourceFrameCount <= wave.frameCount, "recording-wave", "The frame window exceeds the PCM WAVE.");
    recordings.push({ regionId: region.id, sourceTicks: [startTick, startTick + durationTicks],
      sourceWindow: [sourceStartFrame, sourceStartFrame + sourceFrameCount], sampleRateHz: wave.sampleRate, wavSha256: wave.sha256 });
  }
  const visits = [];
  const checks = Math.floor(100_000 / plan.visits.length);
  const fraction = ({ numerator, denominator }: { numerator: string; denominator: string }) =>
    denominator === "1" ? numerator : `${numerator}/${denominator}`;
  let performanceTick = 0;
  for (const visit of plan.visits) {
    const slices = revised.inspectAudioVisit(plan.id, visit.id, checks).slices.map(row => {
      const { phase } = row;
      require(phase.mode === "native" && phase.status === "integrated", "unresolved-clock",
        "Every repeated recording slice needs an exact native source phase.");
      return { regionId: row.regionId, sourceTicks: [row.startTick, row.endTick],
        performanceTicks: [performanceTick + row.visitStartTick, performanceTick + row.visitEndTick],
        idealSourceFrames: [fraction(phase.start), fraction(phase.end)], exhaustion: phase.exhaustion };
    });
    visits.push({ visitId: visit.id, slices });
    performanceTick += visit.sourceRange.duration;
  }
  return { recordings, visits };
}

async function rebuild(project: RepeatProject, score: ByteSequence) {
  const updated = await prepareOstfpScoreMembers(project, score, limits);
  const candidate = writeStoredOstfp(project.scorePath, project.readMember("mimetype"), updated.manifest,
    updated.score, updated.trailingMembers, limits);
  const reopened = await inspectNativeOstfpCandidate(candidate.copyBytes(), limits);
  require(equalJson(await reopened.score.original.identify(), await score.identify()),
    "repeat-candidate-mismatch", "The reopened OSTFP does not contain the staged Core.");
  return { candidate, reopened };
}

async function prepare(source: Uint8Array, archive: ByteSequence, mapping: Uint8Array,
  { planId, reviewRecordings = false }: MusicXmlOstfpRepeatOptions) {
  require(typeof reviewRecordings === "boolean", "invalid-input", "Expected a boolean recording review policy.");
  const project = await inspectNativeOstfpCandidate(archive.copyBytes(), limits);
  const score = project.score.original.copyBytes();
  const core = await previewMusicXmlRepeat(source, score, mapping, { planId });
  const inserts = core.action === "insert";
  const scope = inserts || reviewRecordings ? inspectPackageScope(project, score, reviewRecordings) : undefined;
  const preview: MusicXmlOstfpRepeatPreview = {
    ...core, kind: "MusicXMLRepeatPackagePreview", packageSha256: (await archive.identify()).sha256,
    changedMembers: inserts ? scope!.members : [],
  };
  if (reviewRecordings) {
    const staged = await stageMusicXmlRepeat(source, score, mapping, { planId, accepted: core, allowOmissions: true });
    require(staged.status !== "rejected", "repeat-candidate-mismatch", "Could not build the recording review candidate.");
    const { candidate, reopened } = inserts ? await rebuild(project, staged.candidate) : { candidate: archive, reopened: project };
    const recordingReview = await reviewNativeRecordings(project, reopened, scope?.production, scope?.path, core.plan);
    const reviewed = { ...preview, recordingReview };
    require(new TextEncoder().encode(JSON.stringify(reviewed, null, 2)).byteLength + 1 <= musicXmlCoreLimit,
      "input-limit", "The recording preview exceeds the accepted report size.");
    return { project, score, core, preview: reviewed, candidate, staged };
  }
  return { project, score, core, preview };
}

/** Preview a finite MusicXML repeat in OSTFP 2.0 and optionally review native recording windows. */
export async function previewMusicXmlOstfpRepeat(
  xml: Uint8Array, packageBytes: Uint8Array, mapping: Uint8Array, { planId, reviewRecordings = false }: MusicXmlOstfpRepeatOptions,
): Promise<MusicXmlOstfpRepeatPreview> {
  const source = capture(xml, musicXmlSourceLimit), map = capture(mapping, musicXmlSourceLimit);
  const archive = capture(packageBytes, limits.maxArchiveBytes);
  return (await prepare(source.copyBytes(), archive, map.copyBytes(), { planId, reviewRecordings })).preview;
}

/** Stage a reviewed OSTFP repeat and rebind the changed Score and companion without changing the assets. */
export async function stageMusicXmlOstfpRepeat(
  xml: Uint8Array, packageBytes: Uint8Array, mapping: Uint8Array,
  { planId, accepted, allowOmissions = false, reviewRecordings = false }: MusicXmlOstfpRepeatStageOptions,
): Promise<MusicXmlOstfpRepeatResult> {
  require(typeof allowOmissions === "boolean", "invalid-input", "Expected a boolean omission policy.");
  require(accepted && typeof accepted === "object" && !Array.isArray(accepted), "repeat-preview-mismatch",
    "Supply the accepted OSTFP repeat preview.");
  const source = capture(xml, musicXmlSourceLimit), map = capture(mapping, musicXmlSourceLimit);
  const archive = capture(packageBytes, limits.maxArchiveBytes);
  const [archiveId, sourceId, mapId] = await Promise.all([archive.identify(), source.identify(), map.identify()]);
  require(accepted.packageSha256 === archiveId.sha256, "package-changed", "The OSTFP bytes changed after preview.");
  require(accepted.sourceSha256 === sourceId.sha256, "source-changed", "The MusicXML bytes changed after preview.");
  require(accepted.mappingSha256 === mapId.sha256, "mapping-changed", "The mapping bytes changed after preview.");
  const xmlBytes = source.copyBytes(), mapBytes = map.copyBytes();
  const prepared = await prepare(xmlBytes, archive, mapBytes, { planId, reviewRecordings });
  require(accepted.baseSha256 === prepared.core.baseSha256, "base-changed", "The Core bytes changed after preview.");
  require(equalJson(accepted, prepared.preview), "repeat-preview-mismatch", "The accepted preview differs from the recomputed plan.");
  const { project, score, core, preview } = prepared;
  const staged = prepared.staged ??
    await stageMusicXmlRepeat(xmlBytes, score, mapBytes, { planId, accepted: core, allowOmissions });
  const report: PackageReport = {
    scope: "repeat-plan", source: staged.report.source, mapping: staged.report.mapping, losses: staged.report.losses,
    base: { ...archiveId, format: "OSTFP", version: "2.0.0" },
    embeddedCore: { ...staged.report.base, path: project.scorePath }, changedMembers: preview.changedMembers,
  };
  if (staged.status === "rejected" || (staged.status === "partial" && !allowOmissions)) {
    return { status: "rejected", report };
  }
  const candidate = prepared.candidate ??
    (core.action === "insert" ? (await rebuild(project, staged.candidate)).candidate : archive);
  return {
    status: staged.status, candidate, report: { ...report, output: { ...await candidate.identify(), format: "OSTFP", version: "2.0.0" } },
  };
}
