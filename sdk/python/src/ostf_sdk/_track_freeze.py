"""Read draft track freeze records without changing the Production document."""

from dataclasses import dataclass
import re

from . import ByteSequence, MAX_SAFE_INTEGER, SdkError
from ._json import parse_json
from ._package import _open_draft_track_freeze_archive
from ._zip import OstfpLimits
from ._generation_exchange import _draft_freeze_frame_counter, _pcm_wave_frames

_FIELDS = {"channelId", "renderAssetId", "endTick", "scoreSha256", "inputProjectSha256"}
_WHITESPACE = re.compile(r"[\x09-\x0d\x20\xa0\u1680\u2000-\u200a\u2028\u2029\u202f\u205f\u3000\ufeff]")
_SHA256 = re.compile(r"[0-9a-f]{64}")


@dataclass(frozen=True, slots=True)
class DraftTrackFreezeRecordInspection:
    channel_id: str
    render_asset_id: str
    end_tick: int
    score_sha256: str
    input_project_sha256: str
    issues: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class DraftTrackFreezeInspection:
    original: ByteSequence
    records: tuple[DraftTrackFreezeRecordInspection, ...]


@dataclass(frozen=True, slots=True)
class DraftBoundTrackFreeze:
    declaration: DraftTrackFreezeRecordInspection
    issues: tuple[str, ...]
    observed_frame_count: int | None
    expected_frame_count: int | None


@dataclass(frozen=True, slots=True)
class DraftOstfpTrackFreezeInspection:
    original: ByteSequence
    production_path: str
    records: tuple[DraftBoundTrackFreeze, ...]


def _id(value):
    return isinstance(value, str) and bool(value) and _WHITESPACE.search(value) is None


def _sha256(value):
    return isinstance(value, str) and _SHA256.fullmatch(value) is not None


def _positive_integer(value):
    return type(value) in (int, float) and 1 <= value <= MAX_SAFE_INTEGER and value % 1 == 0


def _index_declarations(value, field):
    if not isinstance(value, list):
        raise SdkError("SDK.INVALID_STRUCTURE", f"Expected Production {field} array.", pointer=f"/{field}")
    result = {}
    for index, entry in enumerate(value):
        if not isinstance(entry, dict) or not _id(entry.get("id")):
            raise SdkError("SDK.INVALID_STRUCTURE", "Expected a declaration with an ID.", pointer=f"/{field}/{index}")
        result.setdefault(entry["id"], []).append(entry)
    return result


def inspect_draft_track_freezes(
    source: bytes, max_byte_length: int, active_score_sha256: str,
) -> DraftTrackFreezeInspection:
    """Inspect saved draft freeze records using declarations and the caller's active Score digest."""
    if not _sha256(active_score_sha256):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected the active Score SHA-256.")
    original = ByteSequence.capture(source, max_byte_length)
    production = parse_json(original.copy_bytes())
    if not isinstance(production, dict) or production.get("profile") != "OSTF-Production-Session":
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a Production Session document.")
    freezes = production.get("trackFreezes", [])
    if not isinstance(freezes, list):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected trackFreezes array.", pointer="/trackFreezes")
    if not freezes:
        return DraftTrackFreezeInspection(original, ())

    channels = _index_declarations(production.get("channels"), "channels")
    assets = _index_declarations(production.get("assets"), "assets")
    score = production.get("score")
    score_sha = score.get("sha256") if isinstance(score, dict) else None
    seen = set()
    records = []
    for index, freeze in enumerate(freezes):
        pointer = f"/trackFreezes/{index}"
        if not isinstance(freeze, dict) or freeze.keys() != _FIELDS:
            raise SdkError("SDK.INVALID_STRUCTURE", "Unexpected fields in draft freeze record.", pointer=pointer)
        channel_id, render_id, end_tick = (freeze[key] for key in ("channelId", "renderAssetId", "endTick"))
        score_sha256, input_sha256 = freeze["scoreSha256"], freeze["inputProjectSha256"]
        if not (_id(channel_id) and _id(render_id) and _positive_integer(end_tick)
                and _sha256(score_sha256) and _sha256(input_sha256)):
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid draft freeze record fields.", pointer=pointer)
        if channel_id in seen:
            raise SdkError("SDK.INVALID_STRUCTURE", "Duplicate freeze record for channel.", pointer=pointer + "/channelId")
        seen.add(channel_id)

        issues = []
        if score_sha256 != active_score_sha256 or score_sha != active_score_sha256:
            issues.append("stale-score")
        owners = channels.get(channel_id, [])
        channel_count = None
        if not owners:
            issues.append("missing-channel")
        elif len(owners) > 1:
            issues.append("ambiguous-channel")
        else:
            channel_count = owners[0].get("audioChannels")
            if owners[0].get("kind") not in ("track", "audioTrack") or not _positive_integer(channel_count):
                issues.append("ineligible-channel")
        renders = assets.get(render_id, [])
        if not renders:
            issues.append("missing-render-asset")
        elif len(renders) > 1:
            issues.append("ambiguous-render-asset")
        else:
            asset = renders[0]
            if (asset.get("purpose") != "audioSource" or not _sha256(asset.get("sha256"))
                    or not all(_positive_integer(asset.get(key)) for key in ("audioChannels", "sampleRateHz", "frameCount"))):
                issues.append("invalid-render-declaration")
            elif _positive_integer(channel_count) and asset["audioChannels"] != channel_count:
                issues.append("channel-count-mismatch")
        records.append(DraftTrackFreezeRecordInspection(
            channel_id, render_id, int(end_tick), score_sha256, input_sha256, tuple(issues),
        ))
    return DraftTrackFreezeInspection(original, tuple(records))


def inspect_draft_ostfp_track_freezes(source: bytes, limits: OstfpLimits) -> DraftOstfpTrackFreezeInspection:
    """Check a freeze draft's embedded render and expected frame count without playing or rewriting the project."""
    project = _open_draft_track_freeze_archive(source, limits)
    manifest = parse_json(project.read_member("manifest.json").copy_bytes())
    descriptor = next((document for document in manifest["documents"] if document["role"] == "productionSession"), None)
    if descriptor is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Expected a Production Session member.")
    path = descriptor["path"]
    production_bytes = project.read_member(path).copy_bytes()
    score = project.score.original
    declarations = inspect_draft_track_freezes(production_bytes, limits.max_expanded_bytes, score.identify().sha256)
    production = parse_json(production_bytes)
    assets = _index_declarations(production["assets"], "assets") if declarations.records else {}
    records = []
    count_frames = None
    for declaration in declarations.records:
        issues = []
        observed_frames = expected_frames = None
        if not declaration.issues:
            try:
                data = project.resolve_resource(path, "productionAsset", declaration.render_asset_id)
            except SdkError as error:
                if error.diagnostic.code != "SDK.UNRESOLVED_RESOURCE":
                    raise
                issues.append("unbound-render")
            else:
                pcm = _pcm_wave_frames(data)
                asset = assets[declaration.render_asset_id][0]
                if pcm is None:
                    issues.append("unsupported-pcm")
                else:
                    observed_frames, channels, sample_rate = pcm
                    if (asset["audioChannels"], asset["sampleRateHz"], asset["frameCount"]) != (
                        channels, sample_rate, observed_frames,
                    ):
                        issues.append("pcm-declaration-mismatch")
                    try:
                        if count_frames is None:
                            count_frames = _draft_freeze_frame_counter(score)
                        expected_frames = count_frames(declaration.end_tick, sample_rate)
                    except SdkError as error:
                        if error.diagnostic.code not in ("SDK.UNRESOLVED_RESOURCE", "SDK.INVALID_STRUCTURE", "SDK.NUMBER_RANGE"):
                            raise
                        issues.append("timing-unavailable")
                    else:
                        if observed_frames != expected_frames:
                            issues.append("render-length-mismatch")
        records.append(DraftBoundTrackFreeze(declaration, tuple(issues), observed_frames, expected_frames))
    return DraftOstfpTrackFreezeInspection(project.original, path, tuple(records))
