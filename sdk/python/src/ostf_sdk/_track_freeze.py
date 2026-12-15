"""Read draft track freeze records without changing the Production document."""

from collections.abc import Mapping
from dataclasses import dataclass
from math import inf
import re

from . import ByteSequence, MAX_SAFE_INTEGER, SdkError
from ._json import (_append_validated_root_array_member, _insert_validated_nested_string, _omit_validated_root_array_items,
                    _remove_validated_object_field, _replace_validated_nested_string,
                    _replace_validated_root_array_member, parse_json)
from ._package import _audio_member_issue, _capture_external_ostfp_assets, _open_draft_track_freeze_archive
from ._zip import OstfpLimits, _write_stored_ostfp
from ._zip_path import zip_path_key
from ._generation_exchange import _draft_freeze_frame_counter, _pcm_wave_frames

_FIELDS = {"channelId", "renderAssetId", "endTick", "scoreSha256", "inputProjectSha256"}
_WHITESPACE = re.compile(r"[\x09-\x0d\x20\xa0\u1680\u2000-\u200a\u2028\u2029\u202f\u205f\u3000\ufeff]")
_SHA256 = re.compile(r"[0-9a-f]{64}")
_RENDER_ID = re.compile(r"[A-Za-z0-9_-]+")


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


@dataclass(frozen=True, slots=True)
class DraftTrackFreezeStaging:
    original: ByteSequence
    output: ByteSequence
    freeze: DraftBoundTrackFreeze


@dataclass(frozen=True, slots=True)
class DraftTrackUnfreezeStaging:
    original: ByteSequence
    output: ByteSequence
    removed: DraftTrackFreezeRecordInspection | None


@dataclass(frozen=True, slots=True)
class DraftTrackUnfreezeAllStaging:
    original: ByteSequence
    output: ByteSequence
    removed: tuple[DraftTrackFreezeRecordInspection, ...]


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


def inspect_draft_ostfp_track_freezes(
    source: bytes, limits: OstfpLimits, *, external_assets: Mapping[str, bytes | bytearray] | None = None,
) -> DraftOstfpTrackFreezeInspection:
    """Check a freeze draft's embedded render and expected frame count without playing or rewriting the project."""
    supplied = _capture_external_ostfp_assets(external_assets, limits)
    return _inspect_open_freeze_archive(_open_draft_track_freeze_archive(source, limits, supplied), limits)


def _inspect_open_freeze_archive(project, limits):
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


def stage_draft_track_freeze(
    source: bytes, limits: OstfpLimits, render: bytes, *, channel_id: str, render_asset_id: str,
    end_tick: int, input_project_sha256: str, external_assets: Mapping[str, bytes | bytearray] | None = None,
) -> DraftTrackFreezeStaging:
    """Stage an externally rendered PCM WAVE as a draft freeze. The host owns conditional persistence."""
    return _stage_freeze_render(source, limits, render, channel_id, render_asset_id, end_tick, input_project_sha256,
                                rerender=False, external_assets=external_assets)


def stage_draft_track_rerender(
    source: bytes, limits: OstfpLimits, render: bytes, *, channel_id: str, render_asset_id: str,
    end_tick: int, input_project_sha256: str, external_assets: Mapping[str, bytes | bytearray] | None = None,
) -> DraftTrackFreezeStaging:
    """Replace one saved freeze with a new host render while retaining the previous WAVE."""
    return _stage_freeze_render(source, limits, render, channel_id, render_asset_id, end_tick, input_project_sha256,
                                rerender=True, external_assets=external_assets)


def _stage_freeze_render(source, limits, render, channel_id, render_asset_id, end_tick, input_project_sha256, *,
                         rerender, external_assets):
    if (not _id(channel_id) or not isinstance(render_asset_id, str) or _RENDER_ID.fullmatch(render_asset_id) is None
            or type(end_tick) is not int or not _positive_integer(end_tick) or not _sha256(input_project_sha256)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a channel, safe render ID, positive endpoint and input ZIP SHA-256.")
    wav = ByteSequence.capture(render, limits.max_expanded_bytes)
    supplied = _capture_external_ostfp_assets(external_assets, limits)
    project = _open_draft_track_freeze_archive(source, limits, supplied)
    if project.original.identify().sha256 != input_project_sha256:
        raise SdkError("SDK.STALE_ARTIFACT", "The input ZIP differs from the render source.")
    pcm = _pcm_wave_frames(wav)
    if pcm is None:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected an integer PCM WAVE render.")
    frame_count, channels, rate = pcm
    manifest_bytes = project.read_member("manifest.json").copy_bytes()
    manifest = parse_json(manifest_bytes)
    production_index = next((index for index, doc in enumerate(manifest["documents"])
                             if doc["role"] == "productionSession"), None)
    if production_index is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Expected a Production Session member.")
    path = manifest["documents"][production_index]["path"]
    production_bytes = project.read_member(path).copy_bytes()
    production = parse_json(production_bytes)
    score = parse_json(project.score.original.copy_bytes())
    score_sha256 = project.score.original.identify().sha256
    before = inspect_draft_track_freezes(production_bytes, limits.max_expanded_bytes, score_sha256)
    freeze_index = next((index for index, row in enumerate(before.records) if row.channel_id == channel_id), None)
    if not rerender and freeze_index is not None:
        raise SdkError("SDK.INVALID_ARGUMENT", "Channel is already frozen.")
    if rerender and freeze_index is None:
        raise SdkError("SDK.INVALID_ARGUMENT", "Rerender requires a saved freeze on the selected channel.")
    if freeze_index is not None and before.records[freeze_index].render_asset_id == render_asset_id:
        raise SdkError("SDK.INVALID_ARGUMENT", "Rerender requires a new render asset ID.")
    channel = next((row for row in production["channels"] if row["id"] == channel_id), None)
    if channel is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Freeze channel was not declared.")
    if channel["kind"] not in ("track", "audioTrack") or channel["audioChannels"] != channels:
        raise SdkError("SDK.INVALID_STRUCTURE", "Render channels must match an eligible mixer channel.")
    _require_linear_project(score, production)
    regions = [region for region in production.get("audioRegions", []) if region["channelId"] == channel_id]
    track = next((row for row in score["tracks"] if row["id"] == channel.get("trackId")), {})
    spans = [(clip.get("start"), clip.get("duration")) for clip in track.get("clips", [])]
    spans.extend((region.get("startTick"), region.get("durationTicks")) for region in regions)
    if any((start != 0 and not _positive_integer(start)) or not _positive_integer(duration)
           or start + duration > end_tick for start, duration in spans):
        raise SdkError("SDK.INVALID_ARGUMENT", "Freeze endpoint must cover the selected channel's clips or audio regions.")
    _require_channel_inputs(project, path, (channel_id,), production, regions, end_tick)
    if _draft_freeze_frame_counter(project.score.original)(end_tick, rate) != frame_count:
        raise SdkError("SDK.INVALID_STRUCTURE", "Render frame count differs from the saved tempo interval.")
    render_path = f"assets/track-freeze/{render_asset_id}.wav"
    assets = [*production.get("assets", []), *manifest["assets"], *manifest.get("externalAssets", [])]
    if (any(asset["id"] == render_asset_id for asset in assets)
            or any(zip_path_key(member) == zip_path_key(render_path) for member in project.member_paths)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Render ID or member path already exists.")
    identity = wav.identify()
    asset = {"id": render_asset_id, "purpose": "audioSource", "sha256": identity.sha256, "mediaType": "audio/wav"}
    freeze = {"channelId": channel_id, "renderAssetId": render_asset_id, "endTick": end_tick,
              "scoreSha256": score_sha256, "inputProjectSha256": input_project_sha256}
    limit = limits.max_expanded_bytes
    source_asset = {**asset, "uri": render_path, "byteLength": identity.byte_length,
                    "audioChannels": channels, "sampleRateHz": rate, "frameCount": frame_count}

    def add_production(data, key, entry):
        if key not in production:
            return _insert_validated_nested_string(data, None, "profileVersion", key, [entry], limit)
        return _append_validated_root_array_member(data, key, entry, limit)

    updated_assets = add_production(production_bytes, "assets", source_asset)
    if freeze_index is None:
        updated = add_production(updated_assets.copy_bytes(), "trackFreezes", freeze)
    else:
        updated = _replace_validated_root_array_member(updated_assets.copy_bytes(), "trackFreezes", freeze_index, freeze, limit)
    next_manifest = _replace_validated_nested_string(manifest_bytes, "documents", "sha256",
                                                     updated.identify().sha256, limit, index=production_index)
    next_manifest = _append_validated_root_array_member(next_manifest.copy_bytes(), "assets",
                                                        {**asset, "path": render_path, "sizeBytes": identity.byte_length}, limit)
    binding = {"documentPath": path, "resourceId": render_asset_id, "assetId": render_asset_id, "resourceKind": "productionAsset"}
    next_manifest = _append_validated_root_array_member(next_manifest.copy_bytes(), "bindings", binding, limit)
    staged = _write_production_archive(project, path, updated, next_manifest, limits, ((render_path, wav),))
    inspected = _inspect_open_freeze_archive(_open_draft_track_freeze_archive(staged.copy_bytes(), limits, supplied),
                                              limits)
    saved = next((row for row in inspected.records if row.declaration.channel_id == channel_id), None)
    if saved is None or saved.issues or saved.declaration.issues:
        raise SdkError("SDK.INVALID_STRUCTURE", "Staged freeze failed declaration or render inspection.")
    return DraftTrackFreezeStaging(project.original, inspected.original, saved)


def stage_draft_track_unfreeze(
    source: bytes, limits: OstfpLimits, *, channel_id: str, expected_project_sha256: str,
    external_assets: Mapping[str, bytes | bytearray] | None = None,
) -> DraftTrackUnfreezeStaging:
    """Stage removal of one freeze record while retaining the render and all mixer settings."""
    if not _id(channel_id) or not _sha256(expected_project_sha256):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a channel and current ZIP SHA-256.")
    staged = _stage_unfreeze(source, limits, expected_project_sha256, channel_id, external_assets=external_assets)
    return DraftTrackUnfreezeStaging(staged.original, staged.output, staged.removed[0] if staged.removed else None)


def stage_draft_track_unfreeze_all(
    source: bytes, limits: OstfpLimits, *, expected_project_sha256: str,
    external_assets: Mapping[str, bytes | bytearray] | None = None,
) -> DraftTrackUnfreezeAllStaging:
    """Validate all saved frozen tracks and clear their records in one candidate while retaining all render assets."""
    if not _sha256(expected_project_sha256):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected the current ZIP SHA-256.")
    return _stage_unfreeze(source, limits, expected_project_sha256, external_assets=external_assets)


def _stage_unfreeze(source, limits, expected_project_sha256, channel_id=None, *, external_assets):
    supplied = _capture_external_ostfp_assets(external_assets, limits)
    project = _open_draft_track_freeze_archive(source, limits, supplied)
    if project.original.identify().sha256 != expected_project_sha256:
        raise SdkError("SDK.STALE_ARTIFACT", "The current ZIP differs from the reviewed unfreeze input.")
    manifest_bytes = project.read_member("manifest.json").copy_bytes()
    manifest = parse_json(manifest_bytes)
    production_index = next((index for index, document in enumerate(manifest["documents"])
                             if document["role"] == "productionSession"), None)
    if production_index is None:
        if channel_id is None:
            return DraftTrackUnfreezeAllStaging(project.original, project.original, ())
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Expected a Production Session member.")
    path = manifest["documents"][production_index]["path"]
    production_bytes = project.read_member(path).copy_bytes()
    production = parse_json(production_bytes)
    owners = _index_declarations(production["channels"], "channels")

    def verify_owner(identifier):
        channels = owners.get(identifier)
        if not channels:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Unfreeze channel was not declared.")
        if len(channels) != 1 or channels[0]["kind"] not in ("track", "audioTrack"):
            raise SdkError("SDK.INVALID_STRUCTURE", "Unfreeze requires a unique track or audioTrack channel.")

    if channel_id is not None:
        verify_owner(channel_id)
    limit = limits.max_expanded_bytes
    before = inspect_draft_track_freezes(production_bytes, limit, project.score.original.identify().sha256)
    index = next((index for index, record in enumerate(before.records) if record.channel_id == channel_id), None)
    removed = before.records if channel_id is None else (() if index is None else (before.records[index],))
    if not removed:
        return DraftTrackUnfreezeAllStaging(project.original, project.original, ())
    channels = [record.channel_id for record in removed]
    if channel_id is None:
        for channel in channels:
            verify_owner(channel)

    score = parse_json(project.score.original.copy_bytes())
    _require_linear_project(score, production)
    selected = set(channels)
    regions = [region for region in production.get("audioRegions", []) if region["channelId"] in selected]
    duration = score["timeline"].get("duration")
    _require_channel_inputs(project, path, channels, production, regions,
                            int(duration) if _positive_integer(duration) else inf)
    if len(removed) == len(before.records):
        updated = _remove_validated_object_field(production_bytes, None, "trackFreezes", limit)
    else:
        updated = _omit_validated_root_array_items(production_bytes, "trackFreezes", {index}, limit)
    next_manifest = _replace_validated_nested_string(manifest_bytes, "documents", "sha256",
                                                     updated.identify().sha256, limit, index=production_index)
    staged = _write_production_archive(project, path, updated, next_manifest, limits)
    verified = _open_draft_track_freeze_archive(staged.copy_bytes(), limits, supplied)
    return DraftTrackUnfreezeAllStaging(project.original, verified.original, removed)


def _require_channel_inputs(project, path, channel_ids, production, regions, end_tick):
    assets = {asset["id"]: asset for asset in production.get("assets", [])}
    checked = set()
    for region in regions:
        asset_id = region["sourceAssetId"]
        source = project.resolve_resource(path, "productionAsset", asset_id)
        duration = region.get("durationTicks")
        if not _positive_integer(duration):
            raise SdkError("SDK.INVALID_STRUCTURE", f"Invalid original audio region {region['id']} at durationTicks.")
        issue = _audio_member_issue(region, assets, int(duration))
        if issue is not None:
            raise SdkError("SDK.INVALID_STRUCTURE", f"Invalid original audio region {region['id']} at {issue[1]}.")
        if asset_id in checked:
            continue
        checked.add(asset_id)
        asset = assets[asset_id]
        pcm = _pcm_wave_frames(source)
        if pcm is not None and pcm != (asset.get("frameCount"), asset.get("audioChannels"), asset.get("sampleRateHz")):
            raise SdkError("SDK.INVALID_STRUCTURE", f"Original audio asset {asset_id} metadata differs from its PCM WAVE.")
    chain = [slot for channel_id in channel_ids for slot in project.inspect_production_device_chain(channel_id)]
    controls = {slot.device_id: {} for slot in chain}
    if "automation" in production:
        project.inspect_production_automation(0)  # Validate targets, types and ordered points once.
        for lane in production["automation"]:
            target = lane["target"]
            if target["kind"] == "deviceControl" and target["deviceId"] in controls:
                controls[target["deviceId"]][target["parameter"]] = lane["points"]

    portable = {device.device_id: device for device in project.portable_device_dependencies}
    for slot in chain:
        lanes = controls[slot.device_id]
        if not _active_in_interval(slot.enabled, slot.bypass, lanes.get("enabled", ()), lanes.get("bypass", ()), end_tick):
            continue
        device = portable.get(slot.device_id)
        if device is not None:
            if (device.status != "mapped" or device.routing is None or device.routing.slot_status != "mapped"
                    or device.routing.missing_required_sidechain_port_ids
                    or any(use.status != "bound" or use.metadata_issues for use in device.resource_uses)):
                raise SdkError("SDK.UNRESOLVED_RESOURCE", f"Portable DSP dependencies are unavailable for {slot.device_id}.")
        elif slot.state is not None and slot.state.status != "bound":
            raise SdkError("SDK.UNRESOLVED_RESOURCE", f"Native device state is unavailable for {slot.device_id}.")


def _active_in_interval(enabled, bypass, enable_points, bypass_points, end_tick):
    enable_index = bypass_index = 0
    next_enable = enable_points[0]["atTick"] if enable_points else inf
    next_bypass = bypass_points[0]["atTick"] if bypass_points else inf
    tick = 0
    while tick < end_tick:
        # Evaluate the combined state only after applying both points at the same tick.
        if next_enable == tick:
            enabled = enable_points[enable_index]["value"]
            enable_index += 1
            next_enable = enable_points[enable_index]["atTick"] if enable_index < len(enable_points) else inf
        if next_bypass == tick:
            bypass = bypass_points[bypass_index]["value"]
            bypass_index += 1
            next_bypass = bypass_points[bypass_index]["atTick"] if bypass_index < len(bypass_points) else inf
        if enabled and not bypass:
            return True
        tick = min(next_enable, next_bypass)
    return False


def _require_linear_project(score, production):
    if (any(isinstance(value, list) and value for value in (score.get("performancePlans"), score.get("takeGroups"),
                                                           production.get("audioTakeGroups"), production.get("sidechainConnections")))
            or "audioModel" in production):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "This freeze transaction supports linear projects without take selection, sidechains or Audio Model.")


def _write_production_archive(project, path, updated, manifest, limits, added=()):
    replacements = {path: updated}
    documents = parse_json(manifest.copy_bytes())["documents"]
    dsp_index = next((index for index, document in enumerate(documents) if document["role"] == "dsp"), None)
    if dsp_index is not None:
        dsp_path = documents[dsp_index]["path"]
        dsp = project.read_member(dsp_path).copy_bytes()
        if "productionSha256" in parse_json(dsp):
            rebound = _replace_validated_nested_string(dsp, None, "productionSha256", updated.identify().sha256,
                                                       limits.max_expanded_bytes)
            replacements[dsp_path] = rebound
            manifest = _replace_validated_nested_string(manifest.copy_bytes(), "documents", "sha256",
                                                         rebound.identify().sha256, limits.max_expanded_bytes, index=dsp_index)
    reserved = {"mimetype", "manifest.json", project.score_path}
    trailing = [(member, replacements[member] if member in replacements else project.read_member(member))
                for member in project.member_paths if member not in reserved]
    return _write_stored_ostfp(project.score_path, project.read_member("mimetype"), manifest,
                              project.score.original, [*trailing, *added], limits)
