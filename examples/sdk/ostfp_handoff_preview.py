# SPDX-License-Identifier: MIT
"""Prepare and export the existing OSTFP handoff fixture's retained audio."""

import argparse
from bisect import bisect_right
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import re
import struct
from tempfile import TemporaryDirectory
import wave
from zipfile import ZipFile

from ostf_sdk import (
    OstfpLimits, SdkError, inspect_edition_ostfp, inspect_ostfp_host_inventory,
    inspect_supplied_ostfp_external_asset, preflight_portable_dsp_serial, read_core_source_frame_positions,
    render_portable_dsp_serial,
)
from preset_map_inputs import read_bounded


LIMITS = OstfpLimits(max_archive_bytes=2_000_000, max_expanded_bytes=2_000_000, max_members=32)
COVERAGE = {"sourceChannelId": "source", "startTick": 0, "durationTicks": 960}
EXPECTED_PCM = "0483456cc860f634d341e9a1cffa99f80b1561370f5e7a09bf6bf2b24ac1e638"
RETAINED_RENDER_SUBJECT_NAMES = ("score", "production", "dsp", "input", "settings", "retainedWav")
SUBJECT_NAMES = {*RETAINED_RENDER_SUBJECT_NAMES, "externalPreset", "coverage"}
PRESET_LIMIT = 4096
REFERENCE_RECEIPT_FAMILY = "org.example.ostf.handoff-receipt"
PORTABLE_REPLAY_TAIL_LIMIT = 4096
PCM_FRAME_LIMIT = 96_000


class UnsupportedHandoffAutomation(ValueError):
    """The portable retained-render example cannot verify a saved lane."""

    def __init__(self, lane, cause):
        super().__init__(cause)
        self.lane_id = lane["id"]

    def report(self):
        return {"status": "refused", "code": "HANDOFF_UNSUPPORTED_PREVIEW",
                "reasonCode": "HANDOFF_AUTOMATION_REPLAY_UNSUPPORTED",
                "targetId": self.lane_id, "memberPath": "production.json", "pointer": "/automation/0",
                "cause": str(self)}


def digest(data):
    return sha256(data).hexdigest()


def inspect_subjects(project):
    slot, = project.inspect_production_device_chain("source")
    alternative, = project.stored_renderers.alternatives
    production = json.loads(project.read_member("production.json").copy_bytes())
    dsp = json.loads(project.read_member("dsp.json").copy_bytes())
    declaration, = dsp["renderAlternatives"]
    coverage = declaration["coverage"]
    source, = [row for row in production["audioRegions"] if row["id"] == "source-region"]
    retained, = [row for row in production["audioRegions"] if row["id"] == "retained-region"]
    if (slot.device_id != alternative.device_id or slot.state is None or slot.state.status != "bound"
            or alternative.asset_status != "bound" or alternative.issues
            or alternative.saved_region_ids != ("retained-region",)
            or source["channelId"] != coverage["sourceChannelId"]
            or any(region["startTick"] != coverage["startTick"] or region["durationTicks"] != coverage["durationTicks"]
                   for region in (source, retained))
            or retained["playbackMode"] != "native" or retained["gainDb"] != 0 or retained["mute"] is not False
            or retained["fadeInTicks"] != 0 or retained["fadeOutTicks"] != 0):
        raise ValueError("Unexpected device binding or retained-audio coverage.")
    inventory = inspect_ostfp_host_inventory(project)
    preset, = (asset for asset in inventory["externalAssets"] if asset["purpose"] == "pluginPreset")
    fallback = project.resolve_resource("production.json", "productionAsset", alternative.asset_id)
    dry = project.resolve_resource("production.json", "productionAsset", source["sourceAssetId"])
    subjects = {
        "score": project.score.original.identify().as_dict(),
        "production": project.read_member("production.json").identify().as_dict(),
        "dsp": project.read_member("dsp.json").identify().as_dict(),
        "input": dry.identify().as_dict(),
        "settings": slot.state_bytes.identify().as_dict(),
        "retainedWav": fallback.identify().as_dict(),
        "externalPreset": preset,
        "coverage": coverage,
    }
    return slot, alternative, subjects, fallback


def mono_pcm16(payload, sample_rate_hz=48000):
    with wave.open(BytesIO(payload)) as audio:
        frames = audio.getnframes()
        if ((audio.getframerate(), audio.getnchannels(), audio.getsampwidth()) != (sample_rate_hz, 1, 2)
                or not 1 <= frames <= PCM_FRAME_LIMIT):
            raise ValueError("Unexpected handoff PCM layout.")
        pcm = audio.readframes(frames)
    if len(pcm) != frames * 2:
        raise ValueError("Incomplete handoff PCM.")
    return frames, pcm


def encode_mono_pcm16(pcm, sample_rate_hz=48000):
    output = BytesIO()
    with wave.open(output, "wb") as audio:
        audio.setparams((1, 2, sample_rate_hz, 0, "NONE", "not compressed"))
        audio.writeframes(pcm)
    return output.getvalue()


def pcm_window(pcm, placement, sample_rate_hz=48000):
    start = placement.source_start_frame
    end = start + placement.source_frame_count
    if placement.sample_rate_hz != sample_rate_hz or not 0 <= start < end <= len(pcm) // 2:
        raise ValueError("The saved region exceeds the bound PCM source.")
    return [start, end], pcm[start * 2:end * 2]


def retained_source_clock(project, coverage, sample_rate_hz=48000):
    score_bytes = project.score.original.copy_bytes()
    timeline = json.loads(score_bytes)["timeline"]
    start_tick = coverage["startTick"]
    end_tick = start_tick + coverage["durationTicks"]
    boundaries = [start_tick, *(point["at"] for point in timeline["tempoChanges"]
                               if start_tick < point["at"] < end_tick), end_tick]
    clock = read_core_source_frame_positions(score_bytes, boundaries, sample_rate_hz, LIMITS.max_archive_bytes, 4096)
    return [{"tick": row.source_tick, "numerator": row.numerator, "denominator": row.denominator,
             "sampleFrame": row.sample_frame} for row in clock]


def retained_gain_positions(project, lane, ticks, origin, sample_rate_hz):
    if len(ticks) > 4096:
        raise UnsupportedHandoffAutomation(lane, "The retained render exceeds the supported gain boundary count.")
    positions = read_core_source_frame_positions(project.score.original.copy_bytes(), ticks,
                                                 sample_rate_hz, LIMITS.max_archive_bytes, 4096) if ticks else ()
    if any(position.denominator != "1" for position in positions):
        raise UnsupportedHandoffAutomation(lane, "The retained gain boundaries must align with whole audio frames.")
    return [position.sample_frame - origin for position in positions]


def retained_linear_gain_plan(project, lane, gain, clock, sample_rate_hz):
    ticks = sorted({row["tick"] for row in clock} |
                   {point["atTick"] for point in lane["points"] if clock[0]["tick"] < point["atTick"] < clock[-1]["tick"]})
    positions = retained_gain_positions(project, lane, ticks, clock[0]["sampleFrame"], sample_rate_hz)
    point_ticks = [point["atTick"] for point in lane["points"]]
    segments = []
    for left, right, start, end in zip(ticks[:-1], ticks[1:], positions[:-1], positions[1:], strict=True):
        prior = bisect_right(point_ticks, left) - 1
        if prior < 0:
            first_gain = end_gain = 1
        elif prior == len(point_ticks) - 1:
            first_gain = end_gain = gain(lane["points"][prior]["value"])
        else:
            first, last = lane["points"][prior:prior + 2]
            span = last["atTick"] - first["atTick"]
            delta = last["value"] - first["value"]
            first_gain = gain(first["value"] + delta * ((left - first["atTick"]) / span))
            end_gain = gain(first["value"] + delta * ((right - first["atTick"]) / span))
        segments.append({"startFrame": start, "endFrame": end, "startGain": first_gain, "endGain": end_gain})
    return {"laneId": lane["id"], "segments": segments}


def retained_input_gain_plan(project, automation, declaration, graph, clock, sample_rate_hz):
    """Check the shared gain mapping and express the saved lane on the sample clock."""
    lane = automation[0]
    target = lane["target"]
    if (len(automation) != 1 or lane["interpolation"] not in ("step", "linear") or lane["valueType"] != "number"
            or target["kind"] != "device" or target["deviceId"] != declaration["deviceId"]):
        raise UnsupportedHandoffAutomation(lane, "Expected one numeric step or linear lane on the bound fallback effect.")
    parameters = graph["parameters"]
    if len(parameters) != 1 or parameters[0]["id"] != target["parameterId"]:
        raise UnsupportedHandoffAutomation(lane, "The fallback graph does not export the saved gain parameter.")
    parameter, = parameters
    nodes = {item["id"]: item for item in graph["nodes"]}
    node = nodes[parameter["nodeId"]]
    inputs = graph["inputs"]
    incoming = [edge for edge in graph["connections"] if edge["from"]["kind"] == "input"]
    if (len(inputs) != 1 or inputs[0]["binding"] != "main" or len(incoming) != 1
            or incoming[0]["to"] != {"kind": "node", "id": node["id"], "port": "in"}
            or node["kind"] != "gain" or node["gain"] != 1 or parameter["field"] != "gain"
            or parameter["scale"] != "linear" or parameter["quantization"] != "continuous"
            or not 0 <= parameter["minimum"] < parameter["maximum"] == 1):
        raise UnsupportedHandoffAutomation(lane, "The fallback graph needs a normalized unity gain before other processing.")

    def gain(value):
        return parameter["minimum"] + (parameter["maximum"] - parameter["minimum"]) * value

    saved, = project.inspect_production_automation(clock[0]["tick"])
    if lane["interpolation"] == "linear":
        return retained_linear_gain_plan(project, lane, gain, clock, sample_rate_hz)
    start_tick, end_tick = clock[0]["tick"], clock[-1]["tick"]
    points = [point for point in lane["points"] if start_tick < point["atTick"] < end_tick]
    initial = gain(saved.value) if saved.value is not None else node["gain"]
    positions = retained_gain_positions(project, lane, [point["atTick"] for point in points],
                                        clock[0]["sampleFrame"], sample_rate_hz)
    steps = [{"frame": position, "linearGain": gain(point["value"])}
             for position, point in zip(positions, points, strict=True)]
    return {"laneId": lane["id"], "initialGain": initial, "steps": steps}


def apply_retained_gain_plan(plan, samples):
    if "segments" in plan:
        rendered = []
        for segment in plan["segments"]:
            start, end = segment["startFrame"], segment["endFrame"]
            first_gain = segment["startGain"]
            slope = (segment["endGain"] - first_gain) / (end - start)
            rendered.extend(samples[frame] * (first_gain + (frame - start) * slope)
                            for frame in range(start, end))
        return rendered
    boundaries = [0, *(step["frame"] for step in plan["steps"]), len(samples)]
    levels = [plan["initialGain"], *(step["linearGain"] for step in plan["steps"])]
    return [sample * level for start, end, level in zip(boundaries[:-1], boundaries[1:], levels, strict=True)
            for sample in samples[start:end]]


def open_static_replay(project, dsp, graph, external_assets):
    """Build an in-memory render input after the declared gain has been applied."""
    graphs = [{**item, "parameters": []} if item is graph else item for item in dsp["graphs"]]
    dsp_bytes = json.dumps({**dsp, "graphs": graphs}, separators=(",", ":")).encode()
    manifest = json.loads(project.read_member("manifest.json").copy_bytes())
    member, = (item for item in manifest["documents"] if item["path"] == "dsp.json")
    member["sha256"] = digest(dsp_bytes)
    replacements = {"dsp.json": dsp_bytes, "manifest.json": json.dumps(manifest, separators=(",", ":")).encode()}
    output = BytesIO()
    with ZipFile(output, "w") as archive:
        for name in project.member_paths:
            archive.writestr(name, replacements[name] if name in replacements else project.read_member(name).copy_bytes())
    return inspect_edition_ostfp(output.getvalue(), LIMITS, external_assets=external_assets)


def handoff_source(project, production, coverage):
    source, = (row for row in production["audioRegions"] if row["channelId"] == coverage["sourceChannelId"])
    if (source["id"] != "source-region" or source["playbackMode"] != "native"
            or source["gainDb"] != 0 or source["mute"] is not False
            or source["fadeInTicks"] != 0 or source["fadeOutTicks"] != 0):
        raise ValueError("Expected a dry native handoff source without gain or fades.")
    return project.resolve_resource("production.json", "productionAsset", source["sourceAssetId"])


def compare_portable_render(project, subjects, coverage, retained_pcm, placements, clock, external_assets=None):
    production = json.loads(project.read_member("production.json").copy_bytes())
    dsp = json.loads(project.read_member("dsp.json").copy_bytes())
    declaration, = dsp["renderAlternatives"]
    dry = handoff_source(project, production, coverage)
    dry_placement = placements[0]
    sample_rate_hz = dry_placement.sample_rate_hz
    frames = dry_placement.source_frame_count
    if len(retained_pcm) != frames * 2:
        raise ValueError("The written Tick interval and the saved PCM crop have different frame coverage.")
    graph_id = declaration["graphId"]
    graph, = (item for item in dsp["graphs"] if item["id"] == graph_id)
    automation = production.get("automation")
    offset, tail = graph["compensationFrames"], graph["tailFrames"]
    if not 0 <= offset <= tail <= PORTABLE_REPLAY_TAIL_LIMIT:
        raise ValueError("The declared finite tail cannot cover this aligned preview within its resource limit.")
    # The one source region supplies the complete invocation. The SDK processes
    # the declared zero-input tail; only the presentation interval is exported.
    raw_frames = frames + tail
    options = {
        "sampleRateHz": sample_rate_hz, "channels": 1, "includeTail": True,
        "maxFrames": raw_frames, "maxNodeSamples": raw_frames * 8, "maxDelaySamples": PORTABLE_REPLAY_TAIL_LIMIT,
    }
    prepared = open_static_replay(project, dsp, graph, external_assets) if automation else project
    plan = preflight_portable_dsp_serial(prepared, graph_id, {**options, "inputFrames": frames})
    if (plan["archiveIdentity"] != prepared.original.identify().as_dict()
            or plan["dspSha256"] != prepared.read_member(plan["dspPath"]).identify().as_dict()["sha256"]):
        raise ValueError("The DSP preflight identifies different prepared bytes.")
    if (plan["requestedFrames"] != raw_frames or plan["compensationFrames"] != offset
            or plan["tailFrames"] != tail):
        raise ValueError("The DSP preflight differs from the reviewed frame layout.")
    # A derived static graph can have different serialization in each SDK.
    invocation = {key: value for key, value in plan.items() if key not in ("archiveIdentity", "dspSha256")}
    preflight = {
        "archiveIdentity": project.original.identify().as_dict(),
        "productionIdentity": subjects["production"], "dspIdentity": subjects["dsp"],
        "inputIdentity": subjects["input"], "preparedStaticGraph": bool(automation),
        "verifiedExternalAssets": {
            identifier: {"sha256": digest(data), "byteLength": len(data)}
            for identifier, data in sorted((external_assets or {}).items())
        },
        "invocation": invocation,
    }
    _, full_dry_pcm = mono_pcm16(dry.copy_bytes(), sample_rate_hz)
    input_range, dry_pcm = pcm_window(full_dry_pcm, dry_placement, sample_rate_hz)
    samples = [sample / 32768 for sample, in struct.iter_unpack("<h", dry_pcm)]
    if automation:
        lane_measurement = retained_input_gain_plan(project, automation, declaration, graph, clock, sample_rate_hz)
        samples = apply_retained_gain_plan(lane_measurement, samples)
    input_f64le = struct.pack(f"<{frames}d", *samples)
    result = render_portable_dsp_serial(prepared, graph_id, input_f64le, options)
    if (result["status"] != "complete" or result["completedFrames"] != raw_frames
            or result["compensationFrames"] != offset):
        raise ValueError("The handoff comparison requires a complete render with the declared alignment.")
    output = result["output"].copy_bytes()
    end_frame = offset + frames
    quantized = []
    for sample, in struct.iter_unpack("<d", output[offset * 8:end_frame * 8]):
        if not -1 <= sample < 1:
            raise ValueError("The render exceeds signed PCM16 without clipping.")
        integer = round(sample * 32768)
        if integer > 32767:
            raise ValueError("The render exceeds signed PCM16 without clipping.")
        quantized.append(integer)
    rendered_pcm = struct.pack(f"<{frames}h", *quantized)
    first_difference = next((frame for frame, (rendered, saved) in enumerate(
        zip(quantized, (sample for sample, in struct.iter_unpack("<h", retained_pcm)), strict=True))
        if rendered != saved), None)
    return {"graphId": graph_id, "frameCount": frames, "quantization": "pcm16-nearest-ties-to-even",
            "preflight": preflight,
            "rawFrames": raw_frames, "compensationFrames": offset, "tailFrames": tail,
            "sourceClockBoundaries": clock,
            "comparedRawFrameRange": [offset, end_frame], "inputAssetFrameRange": input_range,
            "renderedFloat64Sha256": digest(output), "renderedPcmSha256": digest(rendered_pcm),
            "retainedPcmSha256": digest(retained_pcm), "firstDifferentFrame": first_difference,
            "matches": first_difference is None,
            **({"automation": lane_measurement} if automation else {})}


def prepare_native_preview(project, slot, production, request):
    dry = handoff_source(project, production, request)
    placement, = project.inspect_native_audio_region_placements(["source-region"], 4096)
    sample_rate_hz = placement.sample_rate_hz
    _, pcm = mono_pcm16(dry.copy_bytes(), sample_rate_hz)
    input_range, _ = pcm_window(pcm, placement, sample_rate_hz)
    clock = retained_source_clock(project, request, sample_rate_hz)
    first, last = clock[0], clock[-1]
    if (first["denominator"] != "1" or last["denominator"] != "1"
            or last["sampleFrame"] - first["sampleFrame"] != placement.source_frame_count):
        raise ValueError("Native input requires matching whole-frame source and project intervals.")
    report = {"status": "native-input-ready", "inputAssetFrameRange": input_range,
              "coverage": request, "sourceClockBoundaries": clock, "sampleRateHz": sample_rate_hz}
    if production.get("automation"):
        dsp = json.loads(project.read_member("dsp.json").copy_bytes())
        declaration, = dsp["renderAlternatives"]
        graph, = (item for item in dsp["graphs"] if item["id"] == declaration["graphId"])
        report["inputGainPlan"] = retained_input_gain_plan(project, production["automation"], declaration,
                                                          graph, clock, sample_rate_hz)
    return report, slot.state_bytes.copy_bytes()


def prepare_preview(project, expected, request, *, check_portable_render=False, external_assets=None, native_input=False):
    """Check the trusted subjects and return the saved region as WAV on success."""
    if not isinstance(expected, dict) or expected.keys() != SUBJECT_NAMES:
        raise ValueError("The handoff report must identify all expected subjects.")
    slot, alternative, actual, fallback = inspect_subjects(project)
    changed = [name for name, identity in expected.items() if actual[name] != identity]
    if request != actual["coverage"]:
        changed.append("requestedCoverage")
    if changed:
        return {"status": "refused", "code": "HANDOFF_SUBJECT_MISMATCH",
                "targetId": alternative.id, "changedSubjects": changed}, None
    production = json.loads(project.read_member("production.json").copy_bytes())
    if native_input:
        try:
            return prepare_native_preview(project, slot, production, request)
        except UnsupportedHandoffAutomation as error:
            return error.report(), None
    if production.get("automation") and not check_portable_render:
        return UnsupportedHandoffAutomation(production["automation"][0],
                                            "Saved automation requires portable render comparison.").report(), None
    start = request["startTick"]
    end = start + request["durationTicks"]
    for index, region in enumerate(production["audioRegions"]):
        if (region["id"] not in ("source-region", "retained-region") and region["startTick"] < end
                and start < region["startTick"] + region["durationTicks"]):
            return {"status": "refused", "code": "HANDOFF_OVERLAPPING_REGION", "targetId": region["id"],
                    "memberPath": "production.json", "pointer": f"/audioRegions/{index}",
                    "cause": "The retained reference route cannot verify another audio region in its covered interval."}, None
    playing = project.inspect_playback_at(request["startTick"]).regions
    if [(row.id, row.channel_muted, row.status) for row in playing] != [
        ("source-region", True, "bound"), ("retained-region", False, "bound"),
    ]:
        raise ValueError("The saved route does not isolate the retained track.")
    payload = fallback.copy_bytes()
    placements = project.inspect_native_audio_region_placements(["source-region", "retained-region"], 4096)
    sample_rate_hz = placements[1].sample_rate_hz
    if placements[0].sample_rate_hz != sample_rate_hz:
        return {"status": "refused", "code": "HANDOFF_UNSUPPORTED_PREVIEW",
                "reasonCode": "HANDOFF_SAMPLE_RATE_MISMATCH", "targetId": alternative.id,
                "memberPath": "dsp.json", "pointer": "/renderAlternatives/0/coverage",
                "cause": "The source and retained audio must have the same sample rate for exact comparison."}, None
    _, full_pcm = mono_pcm16(payload, sample_rate_hz)
    retained_range, pcm = pcm_window(full_pcm, placements[1], sample_rate_hz)
    clock = retained_source_clock(project, request, sample_rate_hz)
    first, last = clock[0], clock[-1]
    retained_frames = len(pcm) // 2
    if (first["denominator"] != "1" or last["denominator"] != "1"
            or last["sampleFrame"] - first["sampleFrame"] != retained_frames):
        return {"status": "refused", "code": "HANDOFF_UNSUPPORTED_PREVIEW",
                "reasonCode": "HANDOFF_FRAME_COVERAGE_MISMATCH", "targetId": alternative.id,
                "memberPath": "dsp.json", "pointer": "/renderAlternatives/0/coverage",
                "cause": "The written Tick interval and the saved PCM crop have different frame coverage.",
                "sourceClockBoundaries": clock, "retainedAssetFrameRange": retained_range}, None
    if len(pcm) != len(full_pcm):
        payload = encode_mono_pcm16(pcm, sample_rate_hz)
    try:
        comparison = (compare_portable_render(project, actual, request, pcm, placements, clock, external_assets)
                      if check_portable_render else None)
    except UnsupportedHandoffAutomation as error:
        return error.report(), None
    if comparison is not None and not comparison["matches"]:
        return {"status": "refused", "code": "HANDOFF_PORTABLE_RENDER_MISMATCH",
                "targetId": alternative.id, "portableRender": comparison}, None
    if comparison is None and digest(pcm) != EXPECTED_PCM:
        raise ValueError("Retained PCM differs from the authored fixture.")
    preview = {
        "status": "retained-audio", "targetId": alternative.id, "coverage": actual["coverage"],
        "nativePlugin": {"status": "unavailable-in-reference-host", **slot.plugin},
        "settingsStatus": slot.state.status, "unresolvedExternalAssetIds": list(project.unresolved_external_asset_ids),
        "relationship": alternative.relationship, "frames": retained_frames, "pcmSha256": digest(pcm),
        "retainedAssetFrameRange": retained_range,
        "sourceClockBoundaries": clock,
        **({"sampleRateHz": sample_rate_hz} if sample_rate_hz != 48000 else {}),
    }
    if comparison is not None:
        preview["portableRender"] = comparison
    return preview, payload


def review_required_handoff_receipts(project, receipt, reviewed_bytes):
    """Resolve only the reference host's saved-audio receipt companion."""
    if reviewed_bytes is None:
        return None
    reviewed = json.loads(reviewed_bytes)
    if not isinstance(reviewed, dict) or reviewed.get("subjects") != receipt:
        return None
    identity = {"sha256": digest(reviewed_bytes), "byteLength": len(reviewed_bytes)}
    required = set(project.required_opaque_document_paths)
    verified = []
    for document in inspect_ostfp_host_inventory(project)["documents"]:
        path = document["path"]
        if path not in required:
            continue
        if (document["role"], document["family"], document["version"]) != (
            "supplement", REFERENCE_RECEIPT_FAMILY, "1.0.0"
        ) or project.read_member(path).identify().as_dict() != identity:
            return None
        verified.append({"id": document["id"], "memberPath": path, "identity": identity})
    return verified


def inspect_preview(source, receipt, request, *, external_preset=None, external_assets=None,
                    check_portable_render=False, reviewed_receipt_bytes=None, native_input=False):
    """Return the checked preview, payload and opened project without writing a file."""
    from ostf_sdk.validation import preflight_edition_ostfp

    declaration = receipt.get("externalPreset") if isinstance(receipt, dict) else None
    preset_id = declaration.get("id") if isinstance(declaration, dict) else None
    preset_id = preset_id if isinstance(preset_id, str) else None
    external_assets = {identifier: bytes(data) if isinstance(data, bytearray) else data
                       for identifier, data in (external_assets or {}).items()}
    supplied_assets = dict(external_assets)
    if external_preset is not None and preset_id in supplied_assets:
        return {"status": "refused", "code": "SDK.INVALID_ARGUMENT", "targetId": preset_id,
                "cause": "The preset was supplied by both the preset and external asset options."}, None, None
    if external_preset is not None and preset_id is not None and declaration.get("onMissing") == "fail":
        if len(external_preset) > PRESET_LIMIT:
            return {"status": "refused", "code": "SDK.RESOURCE_LIMIT", "targetId": preset_id,
                    "cause": "The supplied preset exceeds the handoff byte limit."}, None, None
        supplied_assets[preset_id] = external_preset
    opening_options = {"external_assets": supplied_assets} if supplied_assets else {}
    opening = preflight_edition_ostfp(source, LIMITS, **opening_options)
    assessment = opening["operations"]["preview"]
    result = {"archiveIdentity": opening["originalIdentity"], "previewAssessment": assessment}
    refusal = {**result, "status": "refused", "code": "HANDOFF_PREVIEW_BLOCKED",
               "findings": opening["findings"]}
    needs_companion = assessment["reason"] == "required-companion-semantics-required"
    if assessment["status"] == "blocked" or (needs_companion and reviewed_receipt_bytes is None):
        return refusal, None, None

    try:
        project = inspect_edition_ostfp(source, LIMITS, **opening_options)
        if project.original.identify().as_dict() != opening["originalIdentity"]:
            return {**result, "status": "refused", "code": "SDK.STALE_ARTIFACT", "targetId": "archive",
                    "pointer": "/originalIdentity/sha256", "cause": "The archive changed after preflight."}, None, None
        if needs_companion:
            reviewed = review_required_handoff_receipts(project, receipt, reviewed_receipt_bytes)
            if not reviewed:
                return refusal, None, None
            result["reviewedRequiredCompanions"] = reviewed
        measured, payload = prepare_preview(project, receipt, request, check_portable_render=check_portable_render,
                                            native_input=native_input, **opening_options)
    except SdkError as error:
        location = {"pointer": error.pointer} if error.pointer else {}
        return {**result, "status": "refused", "code": error.diagnostic.code, "cause": error.diagnostic.message,
                **location}, None, None
    except (ValueError, KeyError, wave.Error, EOFError) as error:
        return {**result, "status": "refused", "code": "HANDOFF_UNSUPPORTED_PREVIEW", "cause": str(error)}, None, None
    if payload is None:
        return {**result, **measured}, None, None

    opening_proof = opening.get("verifiedExternalAssets", ())
    opening_assets = {row["id"]: row["identity"] for row in opening_proof}
    if opening_proof:
        measured["verifiedOpeningAssets"] = opening_proof
    if external_preset is not None:
        if preset_id is None or "sha256" not in declaration:
            return {**result, "status": "refused", "code": "HANDOFF_PRESET_DIGEST_MISSING",
                    "targetId": preset_id}, None, None
        identity = opening_assets.get(preset_id)
        if identity is None:
            # Optional presets passed separately still use the existing bound-asset check.
            try:
                supplied = inspect_supplied_ostfp_external_asset(project, preset_id, external_preset, PRESET_LIMIT)
            except SdkError as error:
                location = {"memberPath": "manifest.json", "pointer": error.pointer} if error.pointer else {}
                return {**result, "status": "refused", "code": error.diagnostic.code, "targetId": preset_id,
                        "cause": error.diagnostic.message, **location}, None, None
            identity = supplied["identity"]
        measured["suppliedPreset"] = {"id": preset_id, "status": "verified-host-bytes", "identity": identity}
    if external_assets:
        # Older SDKs still perform preflight but do not expose its verified identities.
        verified = [{"id": identifier, "status": "verified-host-bytes",
                     "identity": opening_assets.get(identifier) or {"sha256": digest(data), "byteLength": len(data)}}
                    for identifier, data in sorted(external_assets.items())]
        measured["verifiedExternalAssets"] = verified
        measured["resourceBindingFindings"] = [finding for finding in opening["findings"]
                                               if finding["code"] == "unbound-resource"]
        if preset_id in external_assets:
            measured["suppliedPreset"] = next(row for row in verified if row["id"] == preset_id)
    verified_preset_id = measured.get("suppliedPreset", {}).get("id")
    missing_assets = [finding for finding in opening["findings"] if finding["code"] == "unresolved-external-asset"
                      and finding["targetId"] != verified_preset_id]
    return {**result, **measured, "externalAssetFindings": missing_assets}, payload, project


def write_new_handoff_file(destination, payload):
    with TemporaryDirectory(prefix=".ostf-preview-", dir=destination.parent) as stage:
        staged = Path(stage) / destination.name
        staged.write_bytes(payload)
        if os.name == "nt":
            staged.rename(destination)
        else:
            os.link(staged, destination)


def export_preview(source, receipt, request, destination, *, external_preset=None, external_assets=None,
                   check_portable_render=False, reviewed_receipt_bytes=None):
    preview, payload, _ = inspect_preview(source, receipt, request, external_preset=external_preset,
                                          external_assets=external_assets, check_portable_render=check_portable_render,
                                          reviewed_receipt_bytes=reviewed_receipt_bytes)
    if payload is None:
        return preview

    try:
        write_new_handoff_file(destination, payload)
    except FileExistsError:
        return {"archiveIdentity": preview["archiveIdentity"], "previewAssessment": preview["previewAssessment"],
                "status": "refused", "code": "HANDOFF_OUTPUT_EXISTS", "targetId": preview["targetId"]}
    except OSError as error:
        return {"archiveIdentity": preview["archiveIdentity"], "previewAssessment": preview["previewAssessment"],
                "status": "refused", "code": "HANDOFF_OUTPUT_UNAVAILABLE", "targetId": preview["targetId"],
                "cause": error.strerror}
    return {**preview, "wavSha256": digest(payload)}


class ExternalAssetInputError(SdkError):
    def __init__(self, identifier, error):
        code = error.diagnostic.code if isinstance(error, SdkError) else "HANDOFF_INPUT_UNAVAILABLE"
        super().__init__(code, str(error), pointer="/externalAssets")
        self.target_id = identifier


def external_asset_paths(parser, entries):
    paths = dict(entries)
    if len(paths) != len(entries) or "" in paths:
        parser.error("Pass one file per nonempty external asset ID.")
    return paths


def read_external_assets(paths):
    if len(paths) > LIMITS.max_members:
        raise SdkError("SDK.RESOURCE_LIMIT", "Too many external assets.", pointer="/externalAssets")
    remaining = LIMITS.max_expanded_bytes
    assets = {}
    for identifier, filename in paths.items():
        try:
            data = read_bounded(Path(filename), remaining)
        except (SdkError, OSError) as error:
            raise ExternalAssetInputError(identifier, error) from error
        assets[identifier] = data
        remaining -= len(data)
    return assets


def preview_from_files(args, asset_paths):
    with args.receipt.open("rb") as stream:
        receipt_bytes = stream.read(65537)
    if len(receipt_bytes) > 65536:
        raise ValueError("The handoff report exceeds the receipt limit.")
    receipt_sha256 = digest(receipt_bytes)
    if args.receipt_sha256 is not None and receipt_sha256 != args.receipt_sha256:
        return {"status": "refused", "code": "HANDOFF_RECEIPT_MISMATCH",
                "cause": "The handoff report bytes differ from the supplied receipt digest.",
                "receiptSha256": receipt_sha256}
    receipt = json.loads(receipt_bytes)
    if not isinstance(receipt, dict) or "subjects" not in receipt:
        raise ValueError("A handoff report with expected subjects is required.")
    with args.project.open("rb") as stream:
        source = stream.read(LIMITS.max_archive_bytes + 1)
    if len(source) > LIMITS.max_archive_bytes:
        raise SdkError("SDK.RESOURCE_LIMIT", "The archive exceeds the handoff byte limit.",
                       pointer="/originalIdentity")
    if args.expected_archive_sha256 is not None:
        identity = {"sha256": digest(source), "byteLength": len(source)}
        if identity["sha256"] != args.expected_archive_sha256:
            return {"status": "refused", "code": "SDK.STALE_ARTIFACT", "targetId": "archive",
                    "pointer": "/originalIdentity/sha256", "archiveIdentity": identity,
                    "cause": "The archive changed since the previous assessment."}
    request = {"sourceChannelId": args.channel, "startTick": args.start_tick, "durationTicks": args.duration_ticks}
    preset = None
    if args.external_preset is not None:
        with args.external_preset.open("rb") as stream:
            preset = stream.read(PRESET_LIMIT + 1)
    reviewed = receipt_bytes if args.receipt_sha256 is not None and args.expected_archive_sha256 is not None else None
    result = export_preview(source, receipt["subjects"], request, args.destination, external_preset=preset,
                            external_assets=read_external_assets(asset_paths), check_portable_render=args.check_portable_render,
                            reviewed_receipt_bytes=reviewed)
    return {**result, "receiptSha256": receipt_sha256, "requestedCoverage": request}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("receipt", type=Path, help="Trusted report.json created for the original handoff")
    parser.add_argument("destination", type=Path, help="New WAV file")
    parser.add_argument("--channel", required=True, help="Source channel in the requested coverage")
    parser.add_argument("--start-tick", required=True, type=int)
    parser.add_argument("--duration-ticks", required=True, type=int)
    parser.add_argument("--external-preset", type=Path, help="Optional locally supplied bytes for the declared preset")
    parser.add_argument("--external-asset", nargs=2, action="append", default=[], metavar=("ID", "FILE"),
                        help="Locally authorized bytes for a Manifest asset ID. Repeat for each supplied asset.")
    parser.add_argument("--receipt-sha256", help="Expected lowercase SHA-256 of the exact handoff report bytes")
    parser.add_argument("--expected-archive-sha256", help="Expected lowercase SHA-256 from the previous OSTFP assessment")
    parser.add_argument("--check-portable-render", action="store_true", help="Require an exact PCM16 Portable DSP replay")
    args = parser.parse_args()
    if args.receipt_sha256 is not None and re.fullmatch(r"[a-f0-9]{64}", args.receipt_sha256) is None:
        parser.error("--receipt-sha256 must be 64 lowercase hexadecimal characters")
    if args.expected_archive_sha256 is not None and re.fullmatch(r"[a-f0-9]{64}", args.expected_archive_sha256) is None:
        parser.error("--expected-archive-sha256 must be 64 lowercase hexadecimal characters")
    paths = external_asset_paths(parser, args.external_asset)
    try:
        result = preview_from_files(args, paths)
    except SdkError as error:
        result = {"status": "refused", "code": error.diagnostic.code, "cause": error.diagnostic.message}
        if error.pointer is not None:
            result["pointer"] = error.pointer
        if isinstance(error, ExternalAssetInputError):
            result["targetId"] = error.target_id
    except (OSError, ValueError) as error:
        result = {"status": "refused", "code": "HANDOFF_INPUT_UNAVAILABLE", "cause": str(error)}
    print(json.dumps(result, indent=2))
    return 0 if result["status"] == "retained-audio" else 2


if __name__ == "__main__":
    raise SystemExit(main())
