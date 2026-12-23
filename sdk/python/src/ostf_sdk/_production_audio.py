"""Stage a verified original PCM WAVE for an unbound Production resource."""

from collections.abc import Mapping
from dataclasses import dataclass
import json

from . import ArtifactIdentity, ByteSequence, SdkError
from ._dsp_render import _check_dsp_for_visit_edit
from ._expression import _check_score_scoped_expression_for_visit_edit
from ._generation_exchange import _pcm_wave_frames
from ._json import (_append_validated_array_members, _append_validated_root_array_member, _insert_validated_nested_string, _replace_validated_array_scalars,
                    _remove_validated_array_member, _replace_validated_nested_string, parse_json)
from ._package import _audio_member_issue, inspect_edition_ostfp
from ._package_evidence import CANDIDATE_PACKAGE_EVIDENCE_FAMILY, build_package_evidence
from ._zip import OstfpLimits, _write_stored_ostfp
from ._zip_path import zip_path_key


@dataclass(frozen=True, slots=True)
class ProductionWaveEvidenceReview:
    history_id: str
    history_path: str
    new_ids: Mapping[str, str]
    max_document_bytes: int


def _checkpoint_production_evidence(project, manifest, documents, review, member_path, limits):
    evidence = [doc for doc in documents if doc["family"] == CANDIDATE_PACKAGE_EVIDENCE_FAMILY]
    ids = dict(review.new_ids)
    if not evidence or ids.keys() != {doc["role"] for doc in evidence}:
        raise SdkError("SDK.INVALID_ARGUMENT", "Supply one new ID for every active package evidence role.")
    occupied = {doc["id"] for doc in documents}
    for identifier in ids.values():
        if not isinstance(identifier, str) or not identifier or identifier in occupied:
            raise SdkError("SDK.INVALID_ARGUMENT", "Evidence IDs must be new and unique.")
        occupied.add(identifier)
    if (not isinstance(review.history_id, str) or not review.history_id
            or not isinstance(review.history_path, str) or not review.history_path
            or (project.history and any(entry.id == review.history_id for entry in project.history.entries))
            or any(zip_path_key(path) == zip_path_key(review.history_path) for path in project.member_paths)
            or (member_path is not None and zip_path_key(member_path) == zip_path_key(review.history_path))):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a new history ID and member path.")
    limit = limits.max_expanded_bytes
    source_manifest = manifest.copy_bytes()
    descriptor = parse_json(source_manifest, require_number_round_trip=True)
    entry = {"id": review.history_id, "path": review.history_path, "kind": "project", "formatVersion": "2.0.0",
             **project.original.identify().as_dict()}
    updated = (_append_validated_root_array_member(source_manifest, "history", entry, limit)
               if "history" in descriptor else
               _insert_validated_nested_string(source_manifest, None, "packageVersion", "history", [entry], limit))
    subject = parse_json(updated.copy_bytes(), require_number_round_trip=True)
    replacements = {}
    for doc in evidence:
        index = documents.index(doc)
        identifier = ids[doc["role"]]
        content = build_package_evidence(subject, doc["role"], identifier)
        member = ByteSequence.capture(json.dumps(content, ensure_ascii=False, separators=(",", ":")).encode(),
                                      review.max_document_bytes)
        updated = _replace_validated_nested_string(updated.copy_bytes(), "documents", "id", identifier, limit, index=index)
        updated = _replace_validated_nested_string(updated.copy_bytes(), "documents", "sha256", member.identify().sha256, limit, index=index)
        replacements[doc["path"]] = member
    return updated, replacements


def bind_ostfp_production_wave(
    source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits,
    resource_id: str, asset_id: str, member_path: str, wav: bytes | bytearray,
    *, review: ProductionWaveEvidenceReview | None = None,
) -> ByteSequence:
    """Stage a verified original PCM WAVE for an unbound Production audio source."""
    if not all(isinstance(value, str) and value for value in (resource_id, asset_id, member_path)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a resource ID, package asset ID and member path.")
    wav_bytes = ByteSequence.capture(wav, limits.max_expanded_bytes)
    project = inspect_edition_ostfp(source, limits)
    if project.original.identify() != expected:
        raise SdkError("SDK.STALE_ARTIFACT", "The reviewed OSTFP has changed.")
    manifest = project.read_member("manifest.json")
    descriptor = parse_json(manifest.copy_bytes())
    documents = descriptor["documents"]
    production_companion = next((document for document in documents if document["role"] == "productionSession"), None)
    if (production_companion is None or any(document["role"] not in {"productionSession", "expression", "dsp"}
            and not (review and document["family"] == CANDIDATE_PACKAGE_EVIDENCE_FAMILY) for document in documents)):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected Production with optional Expression or DSP companions.")
    path = production_companion["path"]
    if not any(row.document_path == path and row.resource_kind == "productionAsset" and row.resource_id == resource_id
               for row in project.unbound_resources):
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "The selected Production resource is not unbound.")
    key = zip_path_key(member_path)
    if (any(zip_path_key(name) == key for name in project.member_paths)
            or any(asset["id"] == asset_id or ("path" in asset and zip_path_key(asset["path"]) == key)
                   for asset in descriptor["assets"])):
        raise SdkError("SDK.INVALID_ARGUMENT", "The package asset ID or member path already exists.")
    production = parse_json(project.read_member(path).copy_bytes())
    saved, = (asset for asset in production["assets"] if asset["id"] == resource_id)
    supplied = wav_bytes.identify()
    pcm = _pcm_wave_frames(wav_bytes)
    if (saved["purpose"] != "audioSource" or saved.get("mediaType") != "audio/wav"
            or saved.get("sha256") != supplied.sha256 or saved.get("byteLength") != supplied.byte_length
            or pcm is None or pcm != (saved.get("frameCount"), saved.get("audioChannels"), saved.get("sampleRateHz"))):
        raise SdkError("SDK.INVALID_ARGUMENT", "The supplied PCM WAVE does not match the saved source identity and audio layout.")
    with_asset = _append_validated_root_array_member(
        manifest.copy_bytes(), "assets", {"id": asset_id, "path": member_path, "purpose": "audioSource",
        "mediaType": "audio/wav", "sha256": supplied.sha256, "sizeBytes": supplied.byte_length}, limits.max_expanded_bytes,
    )
    with_binding = _append_validated_root_array_member(
        with_asset.copy_bytes(), "bindings", {"documentPath": path, "resourceKind": "productionAsset",
        "resourceId": resource_id, "assetId": asset_id}, limits.max_expanded_bytes,
    )
    replacements = {}
    if review is not None:
        with_binding, replacements = _checkpoint_production_evidence(project, with_binding, documents, review, member_path, limits)
    reserved = {"mimetype", "manifest.json", project.score_path}
    trailing = [(name, replacements[name] if name in replacements else project.read_member(name))
                for name in project.member_paths if name not in reserved]
    trailing.append((member_path, wav_bytes))
    if review is not None:
        trailing.append((review.history_path, project.original))
    output = _write_stored_ostfp(project.score_path, project.read_member("mimetype"), with_binding,
                                 project.score.original, trailing, limits)
    reopened = inspect_edition_ostfp(output.copy_bytes(), limits)
    reopened.resolve_resource(path, "productionAsset", resource_id)
    return reopened.original


def stage_ostfp_native_audio_region_crop(
    source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, region_id: str,
    source_start_frame: int, source_frame_count: int, max_checks: int, *,
    review: ProductionWaveEvidenceReview | None = None,
) -> ByteSequence:
    """Stage a source-frame crop of a bound native Audio Region in a reviewed OSTFP."""
    if (type(source_start_frame) is not int or type(source_frame_count) is not int or source_start_frame < 0
            or source_frame_count <= 0 or source_start_frame + source_frame_count > (1 << 53) - 1):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a positive safe source frame range.")
    return _stage_native_audio_region_change(source, expected, limits, region_id,
        {"sourceStartFrame": source_start_frame, "sourceFrameCount": source_frame_count}, max_checks, review)


def stage_ostfp_native_audio_region_move(
    source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, region_id: str,
    start_tick: int, max_checks: int, *, review: ProductionWaveEvidenceReview | None = None,
) -> ByteSequence:
    """Stage a timeline move of a bound native Audio Region in a reviewed OSTFP."""
    if type(start_tick) is not int or not 0 <= start_tick <= (1 << 53) - 1:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative safe Source Tick.")
    return _stage_native_audio_region_change(source, expected, limits, region_id, {"startTick": start_tick}, max_checks, review)


def stage_ostfp_audio_visit_comp_selection(
    source: bytes, expected: ArtifactIdentity, limits: OstfpLimits, group_id: str, plan_id: str,
    visit_id: str, comp_id: str | None, max_checks: int, *, review: ProductionWaveEvidenceReview | None = None,
) -> ByteSequence:
    """Stage a finite Visit override for an OSTFP with supported Production routing and companions."""
    if comp_id is not None and (not isinstance(comp_id, str) or not comp_id):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a Comp ID or explicit silence.")
    return _stage_audio_visit_comp_change(source, expected, limits, group_id, plan_id, visit_id, max_checks, comp_id, clear=False, review=review)


def clear_ostfp_audio_visit_comp_selection(
    source: bytes, expected: ArtifactIdentity, limits: OstfpLimits, group_id: str, plan_id: str,
    visit_id: str, max_checks: int, *, review: ProductionWaveEvidenceReview | None = None,
) -> ByteSequence:
    """Remove a finite Visit override so playback uses the saved Take Group selection."""
    return _stage_audio_visit_comp_change(source, expected, limits, group_id, plan_id, visit_id, max_checks, None, clear=True, review=review)


def _stage_audio_visit_comp_change(source, expected, limits, group_id, plan_id, visit_id, max_checks, comp_id, *, clear, review):
    if not all(isinstance(identifier, str) and identifier for identifier in (group_id, plan_id, visit_id)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected Take Group, Performance Plan and Visit IDs.")
    project = inspect_edition_ostfp(source, limits)
    if project.original.identify() != expected:
        raise SdkError("SDK.STALE_ARTIFACT", "The reviewed OSTFP has changed.")
    manifest = project.read_member("manifest.json").copy_bytes()
    documents = parse_json(manifest)["documents"]
    production_index = next((i for i, doc in enumerate(documents) if doc["role"] == "productionSession"), None)
    if production_index is None or any(i != production_index and doc["role"] not in {"expression", "dsp"}
                                       and not (review and doc["family"] == CANDIDATE_PACKAGE_EVIDENCE_FAMILY)
                                       for i, doc in enumerate(documents)):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Visit Comp selection requires supported Production documents and explicit review of active package evidence.")
    path = documents[production_index]["path"]
    production = project.read_member(path).copy_bytes()
    data = parse_json(production, require_number_round_trip=True)
    fields = {"profile", "profileVersion", "score", "channels", "devices", "assets", "audioRegions", "audioTakeGroups", "notes",
              "sidechainConnections", "automation"}
    if set(data) - fields:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Visit Comp selection requires Production without other editing dependencies.")
    issues = project.inspect_audio_visit_override_diagnostics(max_checks, include_saved_selection=True)
    if issues:
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid saved Audio Take Group or Visit selection.", pointer=issues[0].pointer)
    automation = data.get("automation", [])
    if not isinstance(automation, list) or any(not isinstance(lane, dict) or not isinstance(lane.get("points"), list) for lane in automation):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected Production automation lanes with point arrays.")
    if sum(1 + len(lane["points"]) for lane in automation) > max_checks:
        raise SdkError("SDK.RESOURCE_LIMIT", "Visit automation check limit exceeded.")
    lanes = project.inspect_production_automation(0) if automation else ()
    activated_sends = {lane["target"]["sendId"] for lane in automation
                       if lane["target"]["kind"] == "send" and lane["target"]["parameter"] == "enabled"
                       and any(point["value"] is True for point in lane["points"])}
    source_graphs, automation_targets, send_targets = _check_visit_portable_effect_slots(
        project, data["channels"], data.get("devices", []), len(data.get("sidechainConnections", [])),
        max_checks, activated_sends)
    region_targets = {lane.target_id for lane in lanes if lane.target_kind == "audioRegion"}
    if region_targets:
        source_regions = tuple(region.id for region in project.playback.regions
                               if region.id in region_targets and region.channel_id in automation_targets
                               and region.selection in {"ordinary", "muted"})
        if len(source_regions) != len(region_targets):
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Visit Region automation requires ordinary Audio Regions on detector source tracks.")
        source_ids = set(source_regions)
        native_regions = []
        assets = {asset["id"]: asset for asset in data.get("assets", [])}
        for index, region in enumerate(data.get("audioRegions", [])):
            if region["id"] not in source_ids:
                continue
            if region["playbackMode"] != "fit":
                native_regions.append(region["id"])
                continue
            if region.get("pitchPolicy") != "followRate":
                raise SdkError("SDK.UNSUPPORTED_FORMAT", "Visit Region automation supports fit with followRate pitch policy.")
            issue = _audio_member_issue(region, assets, int(region["durationTicks"]))
            if issue:
                raise SdkError("SDK.INVALID_STRUCTURE", "The fit Audio Region has an invalid fade or source range.",
                               pointer=f"/audioRegions/{index}/{issue[1]}")
            project.resolve_resource(path, "productionAsset", region["sourceAssetId"])
        project.inspect_native_audio_region_placements(tuple(native_regions), max_checks)
    for lane in lanes:
        supported = (lane.target_kind == "audioRegion" and lane.parameter in {"gainDb", "mute"}
                     or lane.target_kind == "channel" and lane.target_id in automation_targets
                     and lane.parameter in {"pan", "gainDb", "mute"}
                     or lane.target_kind == "send" and lane.target_id in send_targets and lane.parameter in {"gainDb", "enabled"})
        if not supported:
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Visit Comp editing supports gain, pan, and mute automation on detector source channels, and gain or enabled automation on their Sends.")
    companions = _read_production_edit_companion_pins(project, documents, max_checks, source_graphs)
    visit = project.inspect_audio_visit(plan_id, visit_id, max_checks)
    selected = next((row for row in visit.groups if row.group_id == group_id), None)
    if selected is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "The Audio Take Group does not intersect the selected Visit.")
    matches = [(i, row) for i, row in enumerate(data["audioTakeGroups"]) if row["id"] == group_id]
    if len(matches) != 1:
        raise SdkError("SDK.INVALID_STRUCTURE", "The Audio Take Group ID is ambiguous.")
    index, group = matches[0]
    expected_comp = group["activeCompId"] if clear else comp_id
    output = next(((i, comp) for i, comp in enumerate(group["comps"]) if comp["id"] == expected_comp), None)
    if expected_comp is not None and output is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "The Comp does not exist in the selected Audio Take Group.")
    if (clear and selected.source == "saved") or (not clear and selected.source == "visit" and selected.comp_id == comp_id):
        return project.original
    limit = limits.max_expanded_bytes
    selection = {"performancePlanId": plan_id, "visitId": visit_id, "compId": comp_id}
    selection_path = ("audioTakeGroups", index, "visitSelections")
    existing = next((i for i, row in enumerate(group.get("visitSelections", []))
                     if row["performancePlanId"] == plan_id and row["visitId"] == visit_id), None)
    if clear:
        changed = _remove_validated_array_member(production, selection_path, existing, limit)
    elif "visitSelections" not in group:
        changed = _insert_validated_nested_string(production, "audioTakeGroups", "id", "visitSelections", [selection], limit, index=index)
    elif existing is None:
        changed = _append_validated_array_members(production, selection_path, (selection,), limit)
    else:
        changed = _replace_validated_array_scalars(production, selection_path, "compId", {existing: comp_id}, limit)
    reopened = _reopen_production_edit(project, manifest, documents, production_index, changed, companions, limits, review)
    visit = reopened.inspect_audio_visit(plan_id, visit_id, max_checks)
    selected = next((row for row in visit.groups if row.group_id == group_id), None)
    expected_source = "saved" if clear else "visit"
    if selected is None or selected.source != expected_source or selected.comp_id != expected_comp:
        raise SdkError("SDK.INVALID_STRUCTURE", "The staged Visit Comp selection could not be resolved.")
    if output is not None:
        comp_index, comp = output
        region_ids = set(comp["outputAudioRegionIds"])
        asset_ids = dict.fromkeys(row.asset_id for row in visit.slices if row.region_id in region_ids)
        for asset_id in asset_ids:
            try:
                reopened.resolve_resource(path, "productionAsset", asset_id)
            except SdkError as error:
                if error.diagnostic.code != "SDK.UNRESOLVED_RESOURCE":
                    raise
                pointer = f"/audioTakeGroups/{index}/comps/{comp_index}/outputAudioRegionIds"
                raise SdkError("SDK.UNRESOLVED_RESOURCE", f"Selected Visit Comp needs audio asset {asset_id}.",
                               pointer=pointer) from error
    return reopened.original


def _check_visit_portable_effect_slots(project, channels, devices, sidechain_count, max_checks, activated_sends):
    source_graphs = set()
    automation_targets = set()
    if not devices and not sidechain_count:
        return source_graphs, automation_targets, set()
    routing = project.production_routing
    if routing is None or routing.cycle_status != "not-detected" or (sidechain_count and routing.issues):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Visit Comp editing requires unambiguous Production routing.")
    if len(channels) + len(devices) + len(routing.edges) + sidechain_count > max_checks:
        raise SdkError("SDK.RESOURCE_LIMIT", "Visit device routing check limit exceeded.")
    fields = {"id", "role", "enabled", "bypass", "portableDspGraphId", "rendererSelection"}
    audio_tracks = {channel["id"] for channel in channels if channel["kind"] == "audioTrack"}
    dependencies = {device.device_id: device for device in project.portable_device_dependencies}
    channel_by_id = {channel["id"]: channel for channel in channels}
    incoming = {}
    for edge in routing.edges:
        if edge.kind == "sidechain" or edge.enabled or (edge.kind == "send" and edge.id in activated_sends):
            incoming.setdefault(edge.target_channel_id, []).append(edge)
    checked_sidechains = 0
    for device in devices:
        dependency = dependencies.get(device["id"])
        slot = None if dependency is None or dependency.status != "mapped" else dependency.routing
        if (set(device) - fields or device["role"] != "effect" or device["enabled"] is not True
                or device.get("rendererSelection") != "portable" or slot is None or slot.slot_status != "mapped"):
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Visit Comp editing supports enabled portable effects mapped to a unique compatible channel.")
        if slot.missing_required_sidechain_port_ids:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Visit Comp editing requires connected mandatory detector ports.")
        for sidechain in slot.sidechains:
            if sidechain.status not in {"mapped", "disabled"}:
                raise SdkError("SDK.UNSUPPORTED_FORMAT", "Visit editing requires a resolved, width-matched sidechain.")
            connection = project.inspect_production_sidechain(sidechain.id)
            checked_sidechains += 1
            pending = [connection.source_channel_id]
            while pending:
                channel_id = pending.pop()
                if channel_id in automation_targets:
                    continue
                channel = channel_by_id[channel_id]
                inputs = incoming.get(channel_id, ())
                track = channel["kind"] == "audioTrack" and not inputs
                # The host maps channel widths on mixer links. Detector ports still require exact width.
                bus = (channel["kind"] == "bus" and len(inputs) >= 2
                       and all(edge.kind in {"output", "send"} for edge in inputs))
                if not track and not bus:
                    raise SdkError("SDK.UNSUPPORTED_FORMAT",
                                   "Visit sidechains require leaf Audio Tracks and Buses fed by at least two audio routes.")
                automation_targets.add(channel_id)
                pending.extend(edge.source_channel_id for edge in inputs)
    if checked_sidechains != sidechain_count:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Visit Comp editing requires resolved sidechain destinations.")
    for device in devices:
        dependency = dependencies[device["id"]]
        channel_id = dependency.routing.channel_id
        detector_source = channel_id in automation_targets
        if channel_id not in audio_tracks and not detector_source:
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Visit Comp editing supports effects on Audio Tracks or detector Buses in the source path.")
        if dependency.graph_id and detector_source:
            source_graphs.add(dependency.graph_id)
    send_targets = {edge.id for edge in routing.edges if edge.kind == "send" and edge.target_channel_id in automation_targets}
    return source_graphs, automation_targets, send_targets


def _stage_native_audio_region_change(source, expected, limits, region_id, change, max_checks, review):
    project = inspect_edition_ostfp(source, limits)
    if project.original.identify() != expected:
        raise SdkError("SDK.STALE_ARTIFACT", "The reviewed OSTFP has changed.")
    manifest = project.read_member("manifest.json")
    documents = parse_json(manifest.copy_bytes())["documents"]
    if any(doc["role"] not in {"productionSession", "expression", "dsp"} and
           not (review and doc["family"] == CANDIDATE_PACKAGE_EVIDENCE_FAMILY) for doc in documents):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Native Audio Region edit needs supported companions and explicit review of any package evidence.")
    placement = project.inspect_native_audio_region_placement(region_id, max_checks)
    duration = placement.end.source_tick - placement.start.source_tick
    if "startTick" in change and change["startTick"] > (1 << 53) - 1 - duration:
        raise SdkError("SDK.INVALID_ARGUMENT", "The moved region end exceeds the safe Source Tick range.")
    path = placement.document_path
    production = project.read_member(path).copy_bytes()
    data = parse_json(production, require_number_round_trip=True)
    if set(data) - {"profile", "profileVersion", "score", "channels", "devices", "assets", "audioRegions", "notes"} or data.get("devices"):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Native Audio Region edit requires device-free Production without other editing dependencies.")
    region_index = next(i for i, row in enumerate(data["audioRegions"]) if row["id"] == region_id)
    assets = {row["id"]: row for row in data["assets"]}
    issue = _audio_member_issue(data["audioRegions"][region_index], assets, duration)
    if issue:
        raise SdkError("SDK.INVALID_STRUCTURE", "The saved Audio Region has an invalid fade or source range.",
                       pointer=f"/audioRegions/{region_index}/{issue[1]}")
    wave = _pcm_wave_frames(project.resolve_resource(path, "productionAsset", placement.source_asset_id))
    if wave is None or wave[2] != placement.sample_rate_hz:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Native Audio Region edit requires a bound PCM WAVE at the saved sample rate.")
    asset = assets[placement.source_asset_id]
    for field, actual in (("frameCount", wave[0]), ("audioChannels", wave[1])):
        if field in asset and asset[field] != actual:
            asset_index = data["assets"].index(asset)
            raise SdkError("SDK.INVALID_STRUCTURE", "Saved Production audio layout differs from the bound PCM WAVE.",
                           pointer=f"/assets/{asset_index}/{field}")
    source_start_frame = change.get("sourceStartFrame", placement.source_start_frame)
    source_frame_count = change.get("sourceFrameCount", placement.source_frame_count)
    if source_start_frame + source_frame_count > wave[0]:
        raise SdkError("SDK.INVALID_ARGUMENT", "The proposed crop exceeds its PCM WAVE.")
    companions = _read_production_edit_companion_pins(project, documents)
    fields_to_change = {field: value for field, value in change.items() if data["audioRegions"][region_index][field] != value}
    if not fields_to_change:
        return project.original
    limit = limits.max_expanded_bytes
    changed = ByteSequence.capture(production, limit)
    for field, value in fields_to_change.items():
        changed = _replace_validated_array_scalars(changed.copy_bytes(), "audioRegions", field, {region_index: value}, limit)
    doc_index = next(i for i, doc in enumerate(documents) if doc["path"] == path)
    reopened = _reopen_production_edit(project, manifest.copy_bytes(), documents, doc_index, changed, companions, limits, review)
    reopened.inspect_native_audio_region_placement(region_id, max_checks)
    return reopened.original


def _read_production_edit_companion_pins(project, documents, visit_checks=None, source_graphs=()):
    companions = []
    production = next((entry for entry in documents if entry["role"] == "productionSession"), None)
    for index, doc in enumerate(documents):
        if doc["role"] not in {"expression", "dsp"}:
            continue
        member = project.read_member(doc["path"])
        value = parse_json(member.copy_bytes(), require_number_round_trip=True)
        common = {"profile", "profileVersion", "id", "score", "resources", "productionSha256"}
        fields = {"vocabularies", "lanes"} if doc["role"] == "expression" else {"graphs"}
        if set(value) - common - fields or any(not isinstance(value.get(key), list) for key in fields):
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Production edit requires separate review of active companion content.")
        if any(value[key] for key in fields):
            if visit_checks is None:
                raise SdkError("SDK.UNSUPPORTED_FORMAT", "Production edit requires separate review of active companion content.")
            if doc["role"] == "dsp":
                _check_dsp_for_visit_edit(project, doc["path"], value, visit_checks, source_graphs, production)
            elif value["lanes"]:
                _check_score_scoped_expression_for_visit_edit(project, visit_checks)
            else:
                raise SdkError("SDK.UNSUPPORTED_FORMAT", "Production edit requires separate review of active companion content.")
        if "productionSha256" in value:
            companions.append((doc["path"], member, index))
    return companions


def _reopen_production_edit(project, manifest, documents, production_index, changed, companions, limits, review=None):
    limit = limits.max_expanded_bytes
    production_digest = changed.identify().sha256
    updated = _replace_validated_nested_string(manifest, "documents", "sha256", production_digest, limit, index=production_index)
    replacements = {documents[production_index]["path"]: changed}
    for companion_path, member, index in companions:
        rebound = _replace_validated_nested_string(member.copy_bytes(), None, "productionSha256", production_digest, limit)
        replacements[companion_path] = rebound
        updated = _replace_validated_nested_string(updated.copy_bytes(), "documents", "sha256",
                                                  rebound.identify().sha256, limit, index=index)
    if review is not None:
        updated, evidence = _checkpoint_production_evidence(project, updated, documents, review, None, limits)
        replacements.update(evidence)
    reserved = {"mimetype", "manifest.json", project.score_path}
    members = [(name, replacements[name] if name in replacements else project.read_member(name))
               for name in project.member_paths if name not in reserved]
    if review is not None:
        members.append((review.history_path, project.original))
    output = _write_stored_ostfp(project.score_path, project.read_member("mimetype"), updated, project.score.original, members, limits)
    return inspect_edition_ostfp(output.copy_bytes(), limits)
