"""Verify the distributed WAV binding APIs on the same device-free OSTFP cases."""

from array import array
from contextlib import closing
import hashlib
from io import BytesIO
import json
from math import exp, floor, log10, prod
from os import environ
from pathlib import Path
import platform
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave
from zipfile import ZIP_STORED, ZipFile, ZipInfo

sys.path.insert(0, str(Path(sys.argv[3]).resolve()))
from ostf_sdk import (ByteSequence, OstfpFrameFraction, OstfpLimits, ProductionWaveEvidenceReview, SdkError, SqliteEfficientCheckpointStorage,
                      bind_ostfp_production_wave, clear_ostfp_audio_visit_comp_selection, inspect_edition_ostfp, read_core_source_frame_positions,
                      render_portable_dsp_serial, restore_candidate_history_snapshot, sample_expression_source_lane,
                      stage_ostfp_audio_visit_comp_selection, stage_ostfp_native_audio_region_crop,
                      stage_ostfp_native_audio_region_move)
from ostf_sdk._package_evidence import build_package_evidence

ROOT = Path(__file__).resolve().parents[1]
PRODUCTION = "mix/production.json"
LIMITS = OstfpLimits(100_000, 16, 100_000)
TARGET_PATH = "recordings/recovered.wav"


def encode(value):
    return json.dumps(value, indent=2).encode()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def check_native_visit_sidechain(directory, library):
    """Cross-check the saved mono matrix and both Visit boundaries at the native ABI."""
    sys.path.insert(0, str(ROOT / "sdk/portable-dsp/examples/c-api"))
    from portable_dsp_compressor import Compressor
    from portable_dsp_runtime_inventory import check_runtime

    runtime = check_runtime(library, "mono-sidechain-compressor")
    if runtime["status"] != "available":
        raise ValueError(runtime["findings"])
    frames = 110
    sample_rate = 48000
    visit_boundary = 55
    main_frame = (0.25, 0.125)
    partitions = ((frames,), (visit_boundary, visit_boundary), (17, 37, 2, 54))
    tolerance = 2 ** -23
    report = {
        "format": "OSTF-NativeVisitSidechain-1", "platform": platform.system(), "machine": platform.machine(),
        "runtime": runtime, "sampleRateHz": sample_rate, "frames": frames, "visitBoundaryFrame": visit_boundary,
        "programChannels": 2, "detectorChannels": 1, "mainFrame": main_frame, "absoluteTolerance": tolerance,
        "blockPartitions": partitions, "cases": {},
    }
    native_outputs = {}
    for label in ("open", "silent-repeat", "cleared", "release-open", "release-silent-repeat", "release-cleared"):
        prefix = directory / f"visit-sidechain-stereo-mono-key-{label}"
        archive = prefix.with_suffix(".ostfp").read_bytes()
        detector = prefix.with_suffix(".f64").read_bytes()
        reference = prefix.with_name(f"{prefix.name}-rendered.f64").read_bytes()
        view = inspect_edition_ostfp(archive, LIMITS)
        dsp = view.read_member("companions/dsp.json").copy_bytes()
        graph, = (graph for graph in json.loads(dsp)["graphs"] if graph["id"] == "key-comp")
        compressor, matrix = graph["nodes"]
        assert compressor["kind"] == "compressor" and compressor["channels"] == 2
        assert (matrix["kind"], matrix["inputChannels"], matrix["channels"], matrix["coefficients"]) == (
            "matrix", 1, 2, [[1], [1]])
        assert graph["sampleRateHz"] == sample_rate
        mono = struct.unpack(f"<{frames}d", detector)
        expected = struct.unpack(f"<{frames * 2}d", reference)
        settings = {name: compressor[key] for name, key in (
            ("threshold_db", "thresholdDb"), ("ratio", "ratio"), ("knee_db", "kneeDb"),
            ("attack_frames", "attackFrames"), ("release_frames", "releaseFrames"), ("makeup_db", "makeupDb"))}
        with Compressor(library, sample_rate_hz=sample_rate, max_block_frames=frames, channels=2, **settings) as node:
            def render(parts, key_width, *, reset_at_visit=False):
                node.reset()
                output = array("f")
                start = 0
                for count in parts:
                    if reset_at_visit and start == visit_boundary:
                        node.reset()
                    end = start + count
                    block = array("f", main_frame * count)
                    key = array("f", (sample for sample in mono[start:end] for _ in range(key_width)))
                    original_key = key.tobytes()
                    node.process_sidechain(block, key, detector_channels=key_width)
                    assert key.tobytes() == original_key
                    output.extend(block)
                    start = end
                assert start == frames
                return output

            actual = render(partitions[0], 1)
            for parts in partitions:
                # Peak-linking a duplicated detector is equivalent to consuming it as mono.
                assert render(parts, 2).tobytes() == render(parts, 1).tobytes() == actual.tobytes()
            if label == "release-silent-repeat":
                restarted = render(partitions[1], 1, reset_at_visit=True)
                assert restarted[:visit_boundary * 2] == actual[:visit_boundary * 2]
                assert restarted[visit_boundary * 2:] == array("f", main_frame * visit_boundary)
                assert actual[visit_boundary * 2] < restarted[visit_boundary * 2]
                report["resetControl"] = {
                    "firstContinuousFrame": list(actual[visit_boundary * 2:visit_boundary * 2 + 2]),
                    "firstResetFrame": list(restarted[visit_boundary * 2:visit_boundary * 2 + 2]),
                }
        error = max(abs(actual_sample - expected_sample)
                    for actual_sample, expected_sample in zip(actual, expected, strict=True))
        assert error <= tolerance, (label, error)
        native_outputs[label] = actual
        report["cases"][label] = {
            "archiveSha256": digest(archive), "dspSha256": digest(dsp), "detectorFloat64Sha256": digest(detector),
            "referenceFloat64Sha256": digest(reference), "nativeFloat32Sha256": digest(struct.pack(f"<{len(actual)}f", *actual)),
            "settings": settings, "maxAbsoluteError": error,
        }
    boundary = visit_boundary * 2
    for prefix in ("", "release-"):
        opened = native_outputs[f"{prefix}open"]
        assert all(native_outputs[f"{prefix}{label}"][:boundary] == opened[:boundary]
                   for label in ("silent-repeat", "cleared"))
        assert native_outputs[f"{prefix}cleared"][boundary:] != opened[boundary:]
    assert native_outputs["silent-repeat"][boundary:] == array("f", main_frame * visit_boundary)
    return report


def pcm_wav(channels, rate, frames=8, scale=1, *, reverse_stereo=False):
    buffer = BytesIO()
    with wave.open(buffer, "wb") as stream:
        stream.setparams((channels, 2, rate, frames, "NONE", "not compressed"))
        for frame in range(frames):
            samples = (256 + 128 * frame, -128 - 64 * frame)
            if reverse_stereo:
                samples = samples[::-1]
            stream.writeframesraw(struct.pack("<" + "h" * channels, *(int(sample * scale) for sample in samples[:channels])))
    return buffer.getvalue()


def fixture(take, room, *, project_id="wave-binding-check", frame_count=8, companions=False, opaque=False,
            active_evidence=False, archived=None, expression_lane=False, score_expression=False, pin_dsp=True, companions_first=False, tempo_change=False,
            fades=None, managed_take=False, overlap_render=False, mute_repeated_room=False, alternate_room=None):
    template = ROOT / "examples/6.0/a-path-into-the-chorus.ostfp"
    with ZipFile(template) as bundle:
        members = {name: bundle.read(name) for name in bundle.namelist()}
    manifest = json.loads(members["manifest.json"])
    assert not manifest["documents"] and not manifest["assets"] and not manifest["bindings"]
    manifest["projectId"] = project_id
    if tempo_change:
        score_path = manifest["score"]["path"]
        score = json.loads(members[score_path])
        score["timeline"]["tempoChanges"].append({"at": 1 if overlap_render else 480, "bpm": 96})
        if overlap_render:
            score["timeline"]["sections"].extend([
                {"id": "fade-entry", "start": 0, "duration": 1},
                {"id": "fade-return", "start": 2, "duration": 1},
            ])
            score["performancePlans"] = [{"id": "fade-plan", "mode": "orderedFinite", "defaultRealization": "fixed",
                "visits": [{"id": identifier, "ordinal": ordinal, "sourceSectionIds": ["fade-entry", "fade-return"], "parts": []}
                           for ordinal, identifier in enumerate(("fade-cut", "fade-repeat"))]}]
        members[score_path] = encode(score)
        manifest["score"]["sha256"] = digest(members[score_path])
    channel = {"id": "take-track", "kind": "audioTrack", "audioChannels": 2, "gainDb": 0, "pan": 0, "mute": False,
               "solo": False, "soloSafe": False, "deviceIds": [], "sends": [], "outputChannelId": "master"}
    master = {key: value for key, value in channel.items() if key != "outputChannelId"}
    master.update(id="master", kind="master")
    room_channel = {**channel, "id": "room-track", "audioChannels": 1}
    production = {"profile": "OSTF-Production-Session", "profileVersion": "0.8.0",
                  "score": {"formatVersion": manifest["score"]["version"], "sha256": manifest["score"]["sha256"]},
                  "channels": [channel, room_channel, master], "devices": [], "assets": [
                      {"id": resource, "purpose": "audioSource", "uri": f"original/{resource}.wav", "sha256": digest(data),
                       "mediaType": "audio/wav", "byteLength": len(data), "sampleRateHz": rate,
                       "frameCount": frames, "audioChannels": channels}
                      for resource, data, rate, frames, channels in (("take", take, 44100, frame_count, 2), ("room", room, 48000, 8, 1))
                  ], "audioRegions": [{"id": "take-region", "channelId": channel["id"], "sourceAssetId": "take",
                      "startTick": 0, "durationTicks": 480, "sourceStartFrame": 0, "sourceFrameCount": 8, "playbackMode": "native",
                      "gainDb": 0, "mute": False},
                      {"id": "room-region", "channelId": room_channel["id"], "sourceAssetId": "room",
                       "startTick": 480, "durationTicks": 480, "sourceStartFrame": 2, "sourceFrameCount": 4,
                       "playbackMode": "native", "gainDb": 0, "mute": False}]}
    if fades is not None:
        for region in production["audioRegions"]:
            region.update(fadeInTicks=fades[0], fadeOutTicks=fades[1])
    if overlap_render:
        production["assets"][1]["frameCount"] = frame_count
        stereo, mono = production["audioRegions"]
        duration = 3 if tempo_change else 2
        stereo.update(durationTicks=duration, sourceFrameCount=frame_count - 16, fadeInTicks=duration - 1, fadeOutTicks=1)
        mono.update(durationTicks=duration, sourceFrameCount=frame_count - 16, fadeInTicks=0, fadeOutTicks=1)
    if mute_repeated_room or alternate_room is not None:
        mono["startTick"] = 0
        production["audioRegions"].append({**mono, "id": "room-take", "mute": True})
        production["audioTakeGroups"] = [{
            "id": "room-group", "channelId": "room-track", "startTick": 0, "durationTicks": 3,
            "takes": [{"id": "room-recording", "kind": "take", "audioRegionIds": ["room-take"]}],
            "activeCompId": "room-comp",
            "comps": [{"id": "room-comp", "outputMode": "regions", "outputAudioRegionIds": ["room-region"],
                       "compRegions": [{"id": "room-use", "kind": "source", "startTick": 0, "durationTicks": 3,
                                        "takeId": "room-recording", "audioRegionId": "room-take"}]}],
            "visitSelections": [{"performancePlanId": "fade-plan", "visitId": "fade-repeat", "compId": None}],
        }]
        if alternate_room is not None:
            production["assets"].append({**production["assets"][1], "id": "alternate-room", "uri": "original/alternate-room.wav",
                                        "sha256": digest(alternate_room), "byteLength": len(alternate_room)})
            production["audioRegions"].extend([
                {**mono, "id": "alternate-room-take", "sourceAssetId": "alternate-room", "mute": True},
                {**mono, "id": "alternate-room-output", "sourceAssetId": "alternate-room", "mute": True},
            ])
            group, = production["audioTakeGroups"]
            group["takes"].append({"id": "alternate-recording", "kind": "take", "audioRegionIds": ["alternate-room-take"]})
            group["comps"].append({"id": "alternate-comp", "outputMode": "regions", "outputAudioRegionIds": ["alternate-room-output"],
                "compRegions": [{"id": "alternate-use", "kind": "source", "startTick": 0, "durationTicks": 3,
                                 "takeId": "alternate-recording", "audioRegionId": "alternate-room-take"}]})
            del group["visitSelections"]  # The host will stage this selection from the bound archive.
    if managed_take:
        production["audioRegions"][0]["mute"] = True
        production["audioTakeGroups"] = [{"id": "take-group", "channelId": "take-track", "startTick": 0, "durationTicks": 480,
            "takes": [{"id": "recording", "kind": "take", "audioRegionIds": ["take-region"]}], "activeCompId": None, "comps": []}]
    members[PRODUCTION] = encode(production)
    manifest["documents"].append({"id": "mix", "role": "productionSession", "path": PRODUCTION,
        "family": production["profile"], "version": production["profileVersion"], "required": True, "sha256": digest(members[PRODUCTION])})
    if companions:
        evidence_path, evidence = "shared/evidence.bin", b"unchanged shared companion resource"
        members[evidence_path] = evidence
        manifest["assets"].append({"id": "shared-evidence", "path": evidence_path, "purpose": "other",
                                   "mediaType": "application/octet-stream", "sha256": digest(evidence), "sizeBytes": len(evidence)})
        for role, family, fields in (
            ("expression", "OSTF-Musical-Expression", {"vocabularies": [], "lanes": []}),
            ("dsp", "OSTF-Portable-DSP", {"graphs": []}),
        ):
            path = f"companions/{role}.json"
            if role == "expression" and expression_lane:
                fields["vocabularies"] = [{"id": "test", "namespace": "urn:example:crop", "version": "1",
                    "dimensions": [{"id": "energy", "label": "Energy", "definition": "Fixture energy",
                                    "quantity": "relative-intent", "unit": "ratio", "minimum": 0, "maximum": 1}]}]
                fields["lanes"] = [{"id": "energy", "dimension": {"vocabularyId": "test", "dimensionId": "energy"},
                    "scope": {"target": {"kind": "song"}, "range": {"kind": "source-ticks", "startTick": 0, "durationTicks": 480}},
                    "adherence": "preferred", "priority": 1, "interpolation": "step",
                    "points": [{"atTick": 0, "value": 0.5}]}]
            if role == "expression" and score_expression:
                track_id = json.loads(members[manifest["score"]["path"]])["tracks"][0]["id"]
                fields["vocabularies"] = [{"id": "basic", "namespace": "urn:ostf:expression:basic:1", "version": "1.0.0",
                    "dimensions": [{"id": "energy", "label": "Energy", "definition": "Authored energy.",
                                    "quantity": "relative-intent", "unit": "normalized", "minimum": 0, "maximum": 1, "neutral": 0.5}]}]
                fields["lanes"] = [{"id": lane_id, "dimension": {"vocabularyId": "basic", "dimensionId": "energy"},
                    "scope": {"target": target, "range": {"kind": "source-ticks", "startTick": 0, "durationTicks": 3}},
                    "adherence": "preferred", "priority": 1, "interpolation": "linear",
                    "points": [{"atTick": 0, "value": start}, {"atTick": 2, "value": end}]}
                    for lane_id, target, start, end in (("song-energy", {"kind": "song"}, 0.25, 0.75),
                        ("track-energy", {"kind": "entities", "refs": [{"domain": "core", "type": "track", "id": track_id}]}, 0.5, 1))]
            companion = {"profile": family, "profileVersion": "1.1.0", "id": role, **fields,
                "score": production["score"], "resources": [
                    {"id": "shared", "kind": "evidence", "uri": evidence_path, "sha256": digest(evidence),
                     "mediaType": "application/octet-stream", "byteLength": len(evidence)}]}
            if role != "dsp" or pin_dsp:
                companion["productionSha256"] = digest(members[PRODUCTION])
            members[path] = encode(companion)
            manifest["documents"].append({"role": role, "id": role, "path": path, "family": family, "version": "1.1.0",
                                          "sha256": digest(members[path])})
            manifest["bindings"].append({"documentPath": path, "resourceKind": role + "Resource", "resourceId": "shared",
                                         "assetId": "shared-evidence"})
    if opaque:
        path = "companions/unknown.json"
        members[path] = encode({"format": "Example-Opaque", "version": "1.0.0"})
        manifest["documents"].append({"role": "metadata", "id": "unknown", "path": path, "family": "Example-Opaque",
                                      "version": "1.0.0", "sha256": digest(members[path])})
    if archived is not None:
        history_path = "history/reviewed.ostfp"
        members[history_path] = archived
        manifest["history"] = [{"id": "reviewed", "path": history_path, "kind": "project", "formatVersion": "2.0.0",
                                "sha256": digest(archived), "byteLength": len(archived)}]
    if active_evidence or companions_first:
        manifest["documents"].reverse()
    if active_evidence:
        add_fixture_package_evidence(members, manifest)
    members["manifest.json"] = encode(manifest)
    return write_fixture_package(members)


def add_fixture_package_evidence(members, manifest):
    for role in ("generation", "reproducibility"):
        path, identifier = f"evidence/{role}.json", f"original-{role}"
        evidence = build_package_evidence(manifest, role, identifier)
        members[path] = encode(evidence)
        manifest["documents"].append({"id": identifier, "role": role, "path": path, "family": evidence["profile"],
                                      "version": evidence["profileVersion"], "sha256": digest(members[path])})


def write_fixture_package(members):
    buffer = BytesIO()
    with ZipFile(buffer, "w", ZIP_STORED) as bundle:
        for name, data in members.items():
            bundle.writestr(ZipInfo(name), data)
    return buffer.getvalue()


def stage_repeated_room_selection(reviewed, expected, comp_id):
    """Author the fixture's Visit selection and retain its exact reviewed archive for Undo."""
    if reviewed.identify() != expected:
        raise SdkError("SDK.STALE_ARTIFACT", "The reviewed Visit fixture has changed.")
    archive = reviewed.copy_bytes()
    base = inspect_edition_ostfp(archive, LIMITS)
    assert not base.inspect_audio_visit_override_diagnostics(512, include_saved_selection=True)
    repeated = base.inspect_audio_visit("fade-plan", "fade-repeat", 512)
    selected, = repeated.groups
    assert (selected.group_id, selected.comp_id, selected.source) == ("room-group", "room-comp", "saved")

    members = {path: base.read_member(path).copy_bytes() for path in base.member_paths}
    production = json.loads(members[PRODUCTION])
    group, = production["audioTakeGroups"]
    assert comp_id is None or comp_id in {row["id"] for row in group["comps"]}
    group["visitSelections"] = [{"performancePlanId": "fade-plan", "visitId": "fade-repeat", "compId": comp_id}]
    members[PRODUCTION] = encode(production)
    manifest = json.loads(members["manifest.json"])
    document, = manifest["documents"]
    assert document["path"] == PRODUCTION and "history" not in manifest
    document["sha256"] = digest(members[PRODUCTION])
    path = "history/before-repeat-comp.ostfp"
    manifest["history"] = [{"id": "before-repeat-comp", "path": path, "kind": "project", "formatVersion": "2.0.0",
                            "sha256": expected.sha256, "byteLength": expected.byte_length}]
    members["manifest.json"] = encode(manifest)
    members[path] = archive
    candidate = write_fixture_package(members)
    reopened = inspect_edition_ostfp(candidate, LIMITS)
    assert not reopened.inspect_audio_visit_override_diagnostics(512, include_saved_selection=True)
    edited, = reopened.inspect_audio_visit("fade-plan", "fade-repeat", 512).groups
    assert (edited.group_id, edited.comp_id, edited.source) == ("room-group", comp_id, "visit")
    assert reopened.inspect_audio_visit("fade-plan", "fade-cut", 512) == base.inspect_audio_visit("fade-plan", "fade-cut", 512)
    for name in base.member_paths:
        if name not in {"manifest.json", PRODUCTION}:
            assert reopened.read_member(name).copy_bytes() == base.read_member(name).copy_bytes()
    return candidate


def check_visit_comp_writer(base, active_companion):
    def stage(archive, comp_id, visit_id="fade-repeat", expected=None, max_checks=512):
        return stage_ostfp_audio_visit_comp_selection(archive.copy_bytes(), expected or archive.identify(), LIMITS,
                                                     "room-group", "fade-plan", visit_id, comp_id, max_checks)

    alternate = stage(base, "alternate-comp")
    assert stage(alternate, "alternate-comp").copy_bytes() == alternate.copy_bytes()
    pinned = stage(alternate, "room-comp", "fade-cut")
    silent = stage(pinned, None)
    before = inspect_edition_ostfp(base.copy_bytes(), LIMITS)
    after = inspect_edition_ostfp(silent.copy_bytes(), LIMITS)
    original_production = before.read_member(PRODUCTION).copy_bytes()
    updated_production = after.read_member(PRODUCTION).copy_bytes()
    earlier = b'{"performancePlanId":"fade-plan","visitId":"fade-cut","compId":"room-comp"}'
    later = b'{"performancePlanId":"fade-plan","visitId":"fade-repeat","compId":null}'
    assert updated_production.replace(b',"visitSelections":[' + later + b',' + earlier + b']', b'') == original_production
    for name in before.member_paths:
        if name not in {"manifest.json", PRODUCTION}:
            assert after.read_member(name).copy_bytes() == before.read_member(name).copy_bytes()
    assert [(row.comp_id, row.source) for row in after.inspect_audio_visit("fade-plan", "fade-cut", 512).groups] == [
        ("room-comp", "visit")]
    assert [(row.comp_id, row.source) for row in after.inspect_audio_visit("fade-plan", "fade-repeat", 512).groups] == [
        (None, "visit")]

    def clear(archive, visit_id):
        return clear_ostfp_audio_visit_comp_selection(archive.copy_bytes(), archive.identify(), LIMITS,
                                                     "room-group", "fade-plan", visit_id, 512)

    cleared = clear(silent, "fade-repeat")
    cleared_project = inspect_edition_ostfp(cleared.copy_bytes(), LIMITS)
    assert cleared_project.inspect_audio_visit("fade-plan", "fade-repeat", 512) == before.inspect_audio_visit("fade-plan", "fade-repeat", 512)
    assert cleared_project.inspect_audio_visit("fade-plan", "fade-cut", 512) == after.inspect_audio_visit("fade-plan", "fade-cut", 512)
    assert clear(cleared, "fade-repeat").copy_bytes() == cleared.copy_bytes()
    assert clear(base, "fade-repeat").copy_bytes() == base.copy_bytes()
    final = inspect_edition_ostfp(clear(cleared, "fade-cut").copy_bytes(), LIMITS)
    assert final.read_member(PRODUCTION).copy_bytes().replace(b',"visitSelections":[]', b'') == original_production
    for code, arguments, keywords in (
        ("SDK.STALE_ARTIFACT", (silent, "alternate-comp"), {"expected": base.identify()}),
        ("SDK.UNRESOLVED_RESOURCE", (base, "missing-comp"), {}),
        ("SDK.RESOURCE_LIMIT", (base, None), {"max_checks": 0}),
        ("SDK.UNSUPPORTED_FORMAT", (active_companion, None), {}),
    ):
        try:
            stage(*arguments, **keywords)
        except SdkError as failure:
            assert failure.diagnostic.code == code, failure
        else:
            raise AssertionError(f"Visit Comp edit should refuse {code}")
    return alternate, silent, cleared, stage(silent, "alternate-comp")


def check_visit_comp_media_recovery(base, silent, directory):
    cases = []
    for archive, mode, resource_id, expected_comp, comp_index in (
        (base, "select", "alternate-room", "alternate-comp", 1),
        (silent, "clear", "room", "room-comp", 0),
    ):
        project = inspect_edition_ostfp(archive.copy_bytes(), LIMITS)
        members = {name: project.read_member(name).copy_bytes() for name in project.member_paths}
        manifest = json.loads(members["manifest.json"])
        binding, = [row for row in manifest["bindings"] if row["documentPath"] == PRODUCTION
                    and row["resourceKind"] == "productionAsset" and row["resourceId"] == resource_id]
        asset, = [row for row in manifest["assets"] if row["id"] == binding["assetId"]]
        wav = members.pop(asset["path"])
        manifest["bindings"].remove(binding)
        manifest["assets"].remove(asset)
        members["manifest.json"] = encode(manifest)
        missing = bytearray(write_fixture_package(members))
        missing_bytes = bytes(missing)
        pointer = f"/audioTakeGroups/0/comps/{comp_index}/outputAudioRegionIds"

        def edit(source, identity):
            if mode == "clear":
                return clear_ostfp_audio_visit_comp_selection(source, identity, LIMITS, "room-group", "fade-plan", "fade-repeat", 512)
            return stage_ostfp_audio_visit_comp_selection(source, identity, LIMITS, "room-group", "fade-plan",
                                                         "fade-repeat", expected_comp, 512)

        reviewed = inspect_edition_ostfp(missing, LIMITS).original.identify()
        try:
            edit(missing, reviewed)
        except SdkError as error:
            assert (error.diagnostic.code, error.pointer) == ("SDK.UNRESOLVED_RESOURCE", pointer), error
            assert resource_id in error.diagnostic.message
        else:
            raise AssertionError("Visit writer accepted a selected Comp with missing audio.")
        assert missing == missing_bytes
        if mode == "select":
            muted = stage_ostfp_audio_visit_comp_selection(missing_bytes, reviewed, LIMITS, "room-group",
                                                          "fade-plan", "fade-repeat", None, 512)
            result, = inspect_edition_ostfp(muted.copy_bytes(), LIMITS).inspect_audio_visit("fade-plan", "fade-repeat", 512).groups
            assert result.comp_id is None and result.source == "visit"
        recovered = bind_ostfp_production_wave(missing, reviewed, LIMITS, resource_id, asset["id"], asset["path"], wav)
        candidate = edit(recovered.copy_bytes(), recovered.identify())
        reopened = inspect_edition_ostfp(candidate.copy_bytes(), LIMITS)
        result, = reopened.inspect_audio_visit("fade-plan", "fade-repeat", 512).groups
        assert (result.comp_id, result.source) == (expected_comp, "saved" if mode == "clear" else "visit")
        assert reopened.read_member(asset["path"]).copy_bytes() == wav
        source_file, output_file, wav_file = (f"comp-missing-{mode}.{ext}" for ext in ("ostfp", "result.ostfp", "wav"))
        (directory / source_file).write_bytes(missing)
        (directory / output_file).write_bytes(candidate.copy_bytes())
        (directory / wav_file).write_bytes(wav)
        cases.append({"mode": mode, "sourceFile": source_file, "outputFile": output_file, "wavFile": wav_file,
                      "resourceId": resource_id, "assetId": asset["id"], "memberPath": asset["path"],
                      "compId": expected_comp, "pointer": pointer})
    (directory / "comp-missing-cases.json").write_bytes(encode(cases))


def check_visit_comp_companions(take, room, alternate_room, directory):
    original = fixture(take, room, frame_count=128, companions=True, score_expression=True, pin_dsp=False, companions_first=True,
                       tempo_change=True, overlap_render=True, alternate_room=alternate_room)
    current = ByteSequence.capture(original, LIMITS.max_archive_bytes)
    for resource, asset, path, wav in (("take", "pkg-take", TARGET_PATH, take),
                                       ("room", "pkg-room", "recordings/room.wav", room),
                                       ("alternate-room", "pkg-alternate", "recordings/alternate-room.wav", alternate_room)):
        current = bind_ostfp_production_wave(current.copy_bytes(), current.identify(), LIMITS, resource, asset, path, wav)
    original_project = inspect_edition_ostfp(current.copy_bytes(), LIMITS)
    (directory / "visit-comp-companions-input.ostfp").write_bytes(current.copy_bytes())
    for mode, expected_comp, expected_source in (("set", "alternate-comp", "visit"), ("clear", "room-comp", "saved")):
        edit = (stage_ostfp_audio_visit_comp_selection(current.copy_bytes(), current.identify(), LIMITS,
                                                      "room-group", "fade-plan", "fade-repeat", "alternate-comp", 512)
                if mode == "set" else clear_ostfp_audio_visit_comp_selection(current.copy_bytes(), current.identify(), LIMITS,
                                                                           "room-group", "fade-plan", "fade-repeat", 512))
        before = inspect_edition_ostfp(current.copy_bytes(), LIMITS)
        after = inspect_edition_ostfp(edit.copy_bytes(), LIMITS)
        old_pin = before.read_member(PRODUCTION).identify().sha256.encode()
        new_pin = after.read_member(PRODUCTION).identify().sha256.encode()
        assert new_pin != old_pin
        expression = "companions/expression.json"
        assert after.read_member(expression).copy_bytes() == before.read_member(expression).copy_bytes().replace(old_pin, new_pin)
        for lane, expected in (("song-energy", 0.5), ("track-energy", 0.75)):
            sample = sample_expression_source_lane(after, lane, 1, 16)
            assert sample["value"] == expected and sample["target"] == sample_expression_source_lane(before, lane, 1, 16)["target"]
        for path in before.member_paths:
            if path not in {"manifest.json", PRODUCTION, expression}:
                assert after.read_member(path).copy_bytes() == before.read_member(path).copy_bytes()
        for role in ("expression", "dsp"):
            assert after.resolve_resource(f"companions/{role}.json", f"{role}Resource", "shared").copy_bytes() == (
                original_project.read_member("shared/evidence.bin").copy_bytes())
        group, = after.inspect_audio_visit("fade-plan", "fade-repeat", 512).groups
        assert (group.comp_id, group.source) == (expected_comp, expected_source)
        assert after.inspect_audio_visit("fade-plan", "fade-cut", 512) == original_project.inspect_audio_visit("fade-plan", "fade-cut", 512)
        (directory / f"visit-comp-companions-{mode}.ostfp").write_bytes(edit.copy_bytes())
        current = edit

    original_members = {path: original_project.read_member(path).copy_bytes() for path in original_project.member_paths}
    manifest = json.loads(original_members["manifest.json"])
    bad_members = original_members.copy()
    expression = json.loads(bad_members["companions/expression.json"])
    expression["lanes"][0]["scope"]["target"] = {"kind": "entities", "refs": [{"domain": "production", "type": "audio-region",
                                                                              "id": "alternate-room-output"}]}
    bad_members["companions/expression.json"] = encode(expression)
    bad_manifest = json.loads(bad_members["manifest.json"])
    next(doc for doc in bad_manifest["documents"] if doc["role"] == "expression")["sha256"] = digest(bad_members["companions/expression.json"])
    bad_members["manifest.json"] = encode(bad_manifest)
    bad_archive = ByteSequence.capture(write_fixture_package(bad_members), LIMITS.max_archive_bytes)
    (directory / "visit-comp-production-target.ostfp").write_bytes(bad_archive.copy_bytes())
    try:
        stage_ostfp_audio_visit_comp_selection(bad_archive.copy_bytes(), bad_archive.identify(), LIMITS,
                                              "room-group", "fade-plan", "fade-repeat", "alternate-comp", 512)
    except SdkError as failure:
        assert failure.diagnostic.code == "SDK.UNSUPPORTED_FORMAT", failure
    else:
        raise AssertionError("Visit Comp edit should refuse Expression targeting an audio region")
    attached = check_visit_comp_detached_dsp(original_project, original_members, directory)
    check_visit_comp_routed_dsp(attached, directory)
    check_visit_sidechain_detector(attached, directory)
    dsp_path = "companions/dsp.json"
    original_members[dsp_path] = attached.read_member(dsp_path).copy_bytes()
    next(doc for doc in manifest["documents"] if doc["path"] == dsp_path)["sha256"] = digest(original_members[dsp_path])
    add_fixture_package_evidence(original_members, manifest)
    original_members["manifest.json"] = encode(manifest)
    evidence_limits = OstfpLimits(160_000, LIMITS.max_members, 160_000)
    original = ByteSequence.capture(write_fixture_package(original_members), evidence_limits.max_archive_bytes)
    (directory / "visit-comp-evidence-input.ostfp").write_bytes(original.copy_bytes())

    def review_for(mode):
        return ProductionWaveEvidenceReview(f"before-visit-{mode}", f"history/before-visit-{mode}.ostfp",
                                           {role: f"visit-{mode}-{role}" for role in ("generation", "reproducibility")}, 16_000)

    def set_comp(snapshot, expected, comp, review=None):
        return stage_ostfp_audio_visit_comp_selection(snapshot.copy_bytes(), expected, evidence_limits,
                                                     "room-group", "fade-plan", "fade-repeat", comp, 512, review=review)

    set_review, clear_review = review_for("set"), review_for("clear")
    original_identity = original.identify()
    for review, code in ((None, "SDK.UNSUPPORTED_FORMAT"),
                         (ProductionWaveEvidenceReview(set_review.history_id, set_review.history_path,
                                                      {"generation": "incomplete"}, 16_000), "SDK.INVALID_ARGUMENT")):
        try:
            set_comp(original, original_identity, "alternate-comp", review)
        except SdkError as failure:
            assert failure.diagnostic.code == code, failure
        else:
            raise AssertionError(f"Reviewed Visit Comp edit should refuse {code}")
    selected = set_comp(original, original_identity, "alternate-comp", set_review)
    selected_identity = selected.identify()
    changed = inspect_edition_ostfp(selected.copy_bytes(), evidence_limits)
    stale_members = {path: changed.read_member(path).copy_bytes() for path in changed.member_paths}
    stale_members[dsp_path] = original_members[dsp_path]
    stale_manifest = json.loads(stale_members["manifest.json"])
    next(doc for doc in stale_manifest["documents"] if doc["path"] == dsp_path)["sha256"] = digest(stale_members[dsp_path])
    for doc in stale_manifest["documents"]:
        if doc["role"] in {"generation", "reproducibility"}:
            stale_members[doc["path"]] = encode(build_package_evidence(stale_manifest, doc["role"], doc["id"]))
            doc["sha256"] = digest(stale_members[doc["path"]])
    stale_members["manifest.json"] = encode(stale_manifest)
    stale_pin = write_fixture_package(stale_members)
    (directory / "visit-comp-evidence-stale-pin.ostfp").write_bytes(stale_pin)
    try:
        inspect_edition_ostfp(stale_pin, evidence_limits)
    except SdkError as failure:
        assert failure.diagnostic.code == "SDK.INVALID_MANIFEST" and "Production pin disagrees" in str(failure)
    else:
        raise AssertionError("Reopen should refuse an obsolete DSP Production pin despite refreshed evidence")

    def clear_reviewed_comp(snapshot):
        return clear_ostfp_audio_visit_comp_selection(snapshot.copy_bytes(), selected_identity, evidence_limits,
                                                     "room-group", "fade-plan", "fade-repeat", 512, review=clear_review).copy_bytes()

    cleared = clear_reviewed_comp(selected)
    for mode, reviewed, candidate, comp, origin in (("set", original, selected.copy_bytes(), "alternate-comp", "visit"),
                                                    ("clear", selected, cleared, "room-comp", "saved")):
        view = inspect_edition_ostfp(candidate, evidence_limits)
        group, = view.inspect_audio_visit("fade-plan", "fade-repeat", 512).groups
        assert (group.comp_id, group.source) == (comp, origin)
        restored = restore_candidate_history_snapshot(candidate, evidence_limits, f"before-visit-{mode}", evidence_limits)
        assert restored.output.copy_bytes() == reviewed.copy_bytes()
        production_hash = view.read_member(PRODUCTION).identify().sha256
        expression = view.read_member("companions/expression.json")
        assert json.loads(expression.copy_bytes())["productionSha256"] == production_hash
        check_fixed_kernel_dsp(view, original_members["recordings/alternate-room.wav"])
        dsp_hash = view.read_member(dsp_path).identify().sha256
        for role in ("generation", "reproducibility"):
            evidence = json.loads(view.read_member(f"evidence/{role}.json").copy_bytes())
            assert evidence["id"] == f"visit-{mode}-{role}"
            assert next(doc for doc in evidence["subject"]["documents"] if doc["path"] == PRODUCTION)["sha256"] == production_hash
            assert next(doc for doc in evidence["subject"]["documents"] if doc["path"] == dsp_path)["sha256"] == dsp_hash
        for name in (view.score_path, "shared/evidence.bin", TARGET_PATH,
                     "recordings/room.wav", "recordings/alternate-room.wav"):
            assert view.read_member(name).copy_bytes() == original_members[name]
        (directory / f"visit-comp-evidence-{mode}.ostfp").write_bytes(candidate)
    assert restore_candidate_history_snapshot(cleared, evidence_limits, set_review.history_id,
                                              evidence_limits).output.copy_bytes() == original.copy_bytes()
    rival = set_comp(selected, selected_identity, None, review_for("silence"))

    def verify_after_save_or_undo(archive, state):
        view = inspect_edition_ostfp(archive, evidence_limits)
        comp, origin = {"edited": ("room-comp", "saved"), "original": ("alternate-comp", "visit"), "rival": (None, "visit")}[state]
        group, = view.inspect_audio_visit("fade-plan", "fade-repeat", 512).groups
        assert (group.comp_id, group.source) == (comp, origin)
        check_fixed_kernel_dsp(view, original_members["recordings/alternate-room.wav"])

    check_revision_guarded_recovery(directory / "visit-comp-evidence-py.sqlite", selected.copy_bytes(), cleared,
                                    rival.copy_bytes(), clear_review.history_id, clear_reviewed_comp,
                                    verify_after_save_or_undo, limits=evidence_limits)


def check_fixed_kernel_dsp(view, original_kernel):
    dsp = json.loads(view.read_member("companions/dsp.json").copy_bytes())
    assert dsp["productionSha256"] == view.read_member(PRODUCTION).identify().sha256
    assert view.resolve_resource(PRODUCTION, "productionAsset", "alternate-room").copy_bytes() == original_kernel
    result = render_portable_dsp_serial(view, "fixed-kernel", struct.pack("<2d", 1, -0.5),
        {"sampleRateHz": 48000, "channels": 1, "includeTail": False, "maxFrames": 2, "maxNodeSamples": 2, "maxDelaySamples": 1})
    assert result["status"] == "complete" and result["output"].copy_bytes() == struct.pack("<2d", -1 / 64, 1 / 128)


def check_visit_comp_detached_dsp(original_project, original_members, directory):
    dsp_path = "companions/dsp.json"
    old_production = original_project.read_member(PRODUCTION).identify().sha256
    graph = {"id": "fixed-kernel", "name": "Fixed alternate take kernel", "role": "effect", "sampleRateHz": 48000,
             "channels": 1, "arithmetic": "float64-ordered", "initialization": "node-defined-reset",
             "compensationFrames": 0, "tailFrames": 0, "parameters": [],
             "inputs": [{"id": "main", "binding": "main", "channels": 1, "required": True}],
             "nodes": [{"id": "filter", "kind": "fir", "channels": 1,
                        "kernel": {"kind": "audioAsset", "assetId": "alternate-room", "startFrame": 2,
                                   "frameCount": 1, "channelMapping": "mono-shared"}}],
             "connections": [{"from": {"kind": "input", "id": "main"}, "to": {"kind": "node", "id": "filter", "port": "in"}},
                             {"from": {"kind": "node", "id": "filter"}, "to": {"kind": "output"}}]}

    def with_graph(label, saved_graph, *, pin=True):
        members = original_members.copy()
        dsp = json.loads(members[dsp_path])
        dsp["graphs"] = [saved_graph]
        if pin:
            dsp["productionSha256"] = old_production
        members[dsp_path] = encode(dsp)
        manifest = json.loads(members["manifest.json"])
        next(doc for doc in manifest["documents"] if doc["path"] == dsp_path)["sha256"] = digest(members[dsp_path])
        members["manifest.json"] = encode(manifest)
        archive = write_fixture_package(members)
        (directory / f"visit-dsp-{label}.ostfp").write_bytes(archive)
        return ByteSequence.capture(archive, LIMITS.max_archive_bytes)

    def set_comp(source):
        return stage_ostfp_audio_visit_comp_selection(source.copy_bytes(), source.identify(), LIMITS,
                                                     "room-group", "fade-plan", "fade-repeat", "alternate-comp", 512)

    original = with_graph("input", graph)
    selected = set_comp(original)
    cleared = clear_ostfp_audio_visit_comp_selection(selected.copy_bytes(), selected.identify(), LIMITS,
                                                   "room-group", "fade-plan", "fade-repeat", 512)
    for label, archive, expected_comp in (("input", original, "room-comp"), ("set", selected, "alternate-comp"),
                                          ("clear", cleared, "room-comp")):
        view = inspect_edition_ostfp(archive.copy_bytes(), LIMITS)
        group, = view.inspect_audio_visit("fade-plan", "fade-repeat", 512).groups
        assert group.comp_id == expected_comp
        dsp = json.loads(view.read_member(dsp_path).copy_bytes())
        assert dsp["graphs"] == [graph]
        check_fixed_kernel_dsp(view, original_members["recordings/alternate-room.wav"])
        (directory / f"visit-dsp-{label}.ostfp").write_bytes(archive.copy_bytes())

    sidechain = {**graph, "inputs": [*graph["inputs"], {"id": "side", "binding": "sidechain", "channels": 1, "required": False}]}
    for source, expected in ((with_graph("sidechain", sidechain), "SDK.UNSUPPORTED_FORMAT"),
                             (with_graph("missing-pin", graph, pin=False), "SDK.UNRESOLVED_RESOURCE")):
        try:
            set_comp(source)
        except SdkError as failure:
            assert failure.diagnostic.code == expected, failure
        else:
            raise AssertionError(f"Visit DSP dependency check should refuse {expected}")
    return inspect_edition_ostfp(original.copy_bytes(), LIMITS)


def check_visit_comp_routed_dsp(detached, directory):
    def attach(channel_id, *, order=None, bypass=True):
        members = {name: detached.read_member(name).copy_bytes() for name in detached.member_paths}
        manifest = json.loads(members["manifest.json"])
        production = json.loads(members[PRODUCTION])
        production["devices"] = [{"id": "room-filter", "role": "effect", "enabled": True, "bypass": False,
                                  "portableDspGraphId": "fixed-kernel", "rendererSelection": "portable"}]
        if order is not None:
            production["devices"].extend({"id": identifier, "role": "effect", "enabled": True, "bypass": is_bypassed,
                                          "portableDspGraphId": identifier, "rendererSelection": "portable"}
                                         for identifier, is_bypassed in (("clip", False), ("boost", False), ("skip", bypass)))
        next(channel for channel in production["channels"] if channel["id"] == channel_id)["deviceIds"] = order or ["room-filter"]
        members[PRODUCTION] = encode(production)
        production_digest = digest(members[PRODUCTION])
        for document in manifest["documents"]:
            path = document["path"]
            if document["role"] in {"expression", "dsp"}:
                member = json.loads(members[path])
                member["productionSha256"] = production_digest
                if document["role"] == "dsp":
                    fir = member["graphs"][0]
                    fir["nodes"][0]["kernel"]["frameCount"] = 2
                    fir["tailFrames"] = 1
                    if order is not None:
                        for identifier, parameters in (
                            ("boost", {"kind": "gain", "gain": 4}), ("skip", {"kind": "gain", "gain": 0}),
                            ("clip", {"kind": "saturator", "algorithm": "hard-clip", "drive": 1, "ceiling": 1 / 16, "mix": 1}),
                        ):
                            member["graphs"].append({**fir, "id": identifier, "name": identifier, "tailFrames": 0,
                                "nodes": [{"id": "filter", "channels": 1, **parameters}]})
                members[path] = encode(member)
            document["sha256"] = digest(members[path])
        members["manifest.json"] = encode(manifest)
        return ByteSequence.capture(write_fixture_package(members), LIMITS.max_archive_bytes)

    def select(source, comp):
        return stage_ostfp_audio_visit_comp_selection(source.copy_bytes(), source.identify(), LIMITS,
                                                     "room-group", "fade-plan", "fade-repeat", comp, 512)

    original = attach("room-track")
    selected = select(original, "alternate-comp")
    silent = select(selected, None)
    cleared = clear_ostfp_audio_visit_comp_selection(silent.copy_bytes(), silent.identify(), LIMITS,
                                                   "room-group", "fade-plan", "fade-repeat", 512)
    routed_results = {}
    for label, candidate, expected_asset, expected in (
        ("input", original, "room", -1 / 4096), ("set", selected, "alternate-room", 1 / 4096),
        ("silence", silent, None, 0), ("clear", cleared, "room", -1 / 4096),
    ):
        view = inspect_edition_ostfp(candidate.copy_bytes(), LIMITS)
        device, = view.portable_device_dependencies
        slot, = view.inspect_production_device_chain("room-track")
        assert (device.device_id, device.graph_id, device.status, slot.device_id) == ("room-filter", "fixed-kernel", "mapped", "room-filter")
        assert (device.routing.channel_id, device.routing.slot_status) == ("room-track", "mapped")
        assert any(edge.kind == "output" and edge.source_channel_id == "room-track" and edge.target_channel_id == "master"
                   for edge in view.production_routing.edges)
        point = view.inspect_visit_playback("fade-plan", "fade-repeat", 0, 512)
        playing = {region.id for region in point.playback.regions
                   if region.channel_id == "room-track" and not region.region_muted and region.status == "bound"}
        inputs = [row for row in view.inspect_audio_visit("fade-plan", "fade-repeat", 512).slices
                  if row.segment_index == 0 and row.region_id in playing]
        if expected_asset is None:
            assert not inputs
            sample = 0
        else:
            slice_, = inputs
            assert slice_.asset_id == expected_asset and slice_.phase.status == "integrated"
            start = slice_.phase.start
            assert int(start.numerator) == 2 * int(start.denominator)
            wav = view.resolve_resource(PRODUCTION, "productionAsset", slice_.asset_id).copy_bytes()
            with wave.open(BytesIO(wav), "rb") as source:
                assert (source.getframerate(), source.getnchannels(), source.getsampwidth()) == (48_000, 1, 2)
                source.setpos(2)
                sample = struct.unpack("<h", source.readframes(1))[0] / 32768
        rendered = render_portable_dsp_serial(view, device.graph_id, struct.pack("<d", sample),
            {"sampleRateHz": 48000, "channels": 1, "includeTail": False, "maxFrames": 1, "maxNodeSamples": 2, "maxDelaySamples": 2})
        assert rendered["status"] == "complete" and struct.unpack("<d", rendered["output"].copy_bytes()) == (expected,)
        routed_results[label] = render_routed_visit_fixture(view)
        (directory / f"visit-routed-dsp-{label}.pcm").write_bytes(routed_results[label])
        (directory / f"visit-routed-dsp-{label}.ostfp").write_bytes(candidate.copy_bytes())
    assert routed_results["input"] == routed_results["clear"]
    assert all(value[:55 * 4] == routed_results["input"][:55 * 4] for value in routed_results.values())
    assert len(set(routed_results.values())) == 3

    order = ["boost", "skip", "clip", "room-filter"]
    chain_outputs = {}
    for label, saved_order, bypass in (("ordered", order, True), ("reversed", ["clip", "skip", "boost", "room-filter"], True),
                                       ("unbypassed", order, False)):
        source = attach("room-track", order=saved_order, bypass=bypass)
        edited = select(source, "alternate-comp")
        view = inspect_edition_ostfp(edited.copy_bytes(), LIMITS)
        chain = view.inspect_production_device_chain("room-track")
        assert [slot.device_id for slot in chain] == saved_order
        assert [slot.device_id for slot in chain if slot.bypass] == (["skip"] if bypass else [])
        if label == "ordered":
            original_view = inspect_edition_ostfp(source.copy_bytes(), LIMITS)
            initial_pcm = render_routed_visit_fixture(original_view)
            silent_view = inspect_edition_ostfp(select(edited, None).copy_bytes(), LIMITS)
            silence_pcm = render_routed_visit_fixture(silent_view)
        chain_outputs[label] = render_routed_visit_fixture(view)
        (directory / f"visit-chain-{label}-input.ostfp").write_bytes(source.copy_bytes())
        (directory / f"visit-chain-{label}-set.ostfp").write_bytes(edited.copy_bytes())
        (directory / f"visit-chain-{label}.pcm").write_bytes(chain_outputs[label])
    assert chain_outputs["ordered"][:55 * 4] == initial_pcm[:55 * 4]
    assert chain_outputs["ordered"][55 * 4:] != initial_pcm[55 * 4:]
    assert len(set(chain_outputs.values())) == 3
    check_reviewed_visit_chain(original_view, directory, order, initial_pcm, chain_outputs["ordered"], silence_pcm)

    wrong_width = attach("take-track")
    (directory / "visit-routed-dsp-width.ostfp").write_bytes(wrong_width.copy_bytes())
    try:
        select(wrong_width, "alternate-comp")
    except SdkError as failure:
        assert failure.diagnostic.code == "SDK.UNSUPPORTED_FORMAT", failure
    else:
        raise AssertionError("Visit routed DSP should refuse a slot with a different channel width")


def check_visit_sidechain_detector(detached, directory):
    half_gain_db = -6.020599913279624
    results = {}
    rendered = {}
    coefficients_id = "detector-coefficients"
    coefficients_path = "resources/detector.f64le"
    coefficients = struct.pack("<2d", 1, 0.75)
    wav_kernel_id = "detector-kernel"
    wav_kernel_path = "recordings/detector-kernel.wav"

    def insert_detector_matrix(graph):
        graph["inputs"][1]["channels"] = 1
        graph["nodes"].append({"id": "detector-width", "kind": "matrix", "inputChannels": 1,
                               "channels": 2, "coefficients": [[1], [1]]})
        graph["connections"][-1]["from"] = {"kind": "node", "id": "detector-width"}
        graph["connections"].append({"from": {"kind": "input", "id": "detector"},
                                     "to": {"kind": "node", "id": "detector-width", "port": "in"}})

    def kernel_wave(rate=48000, channels=1, padding=0):
        # Sentinels outside the selected two-frame window reveal an incorrect offset.
        frames = ((-0.25, 0.125), (1.0, 0.5), (0.75, -0.25), (0.125, -0.5)) + ((0, 0),) * padding
        samples = struct.pack(f"<{len(frames) * channels}f", *(value for frame in frames for value in frame[:channels]))
        fmt = struct.pack("<4sIHHIIHH", b"fmt ", 16, 3, channels, rate, rate * channels * 4, channels * 4, 32)
        data = struct.pack("<4sI", b"data", len(samples)) + samples
        return struct.pack("<4sI4s", b"RIFF", 4 + len(fmt) + len(data), b"WAVE") + fmt + data

    def set_kernel_wave(members, manifest, production, wav):
        members[wav_kernel_path] = wav
        sha256 = digest(wav)
        next(row for row in manifest["assets"] if row["id"] == wav_kernel_id).update(sha256=sha256, sizeBytes=len(wav))
        next(row for row in production["assets"] if row["id"] == wav_kernel_id).update(sha256=sha256, byteLength=len(wav))

    def clear(snapshot):
        return clear_ostfp_audio_visit_comp_selection(snapshot.copy_bytes(), snapshot.identify(), LIMITS,
                                                     "room-group", "fade-plan", "fade-repeat", 512)

    def write_with_production(members, manifest, production):
        members[PRODUCTION] = encode(production)
        for document in manifest["documents"]:
            path = document["path"]
            if document["role"] in {"expression", "dsp"}:
                companion = json.loads(members[path])
                companion["productionSha256"] = digest(members[PRODUCTION])
                members[path] = encode(companion)
            document["sha256"] = digest(members[path])
        members["manifest.json"] = encode(manifest)
        return write_fixture_package(members)

    for label, tap, muted, follow, enabled, comp, expected_gate in (
        ("pre-ignore-mute", "preFader", True, False, True, "alternate-comp", "passes"),
        ("post-gain", "postFader", False, True, True, "alternate-comp", "passes"),
        ("follow-mute", "preFader", True, True, True, "alternate-comp", "muted"),
        ("disabled", "preFader", False, False, False, "alternate-comp", "disabled"),
        ("silent-repeat", "preFader", True, False, True, None, "passes"),
        ("cleared", "preFader", True, False, True, "room-comp", "passes"),
        ("stereo-original", "preFader", True, False, True, "alternate-comp", "passes"),
        ("stereo-silent-repeat", "preFader", True, False, True, None, "passes"),
        ("stereo-cleared", "preFader", True, False, True, "room-comp", "passes"),
        ("stereo-mono-key-open", "preFader", True, False, True, "alternate-comp", "passes"),
        ("stereo-mono-key-silent-repeat", "preFader", True, False, True, None, "passes"),
        ("stereo-mono-key-cleared", "preFader", True, False, True, "room-comp", "passes"),
        ("stereo-mono-key-release-open", "preFader", True, False, True, "alternate-comp", "passes"),
        ("stereo-mono-key-release-silent-repeat", "preFader", True, False, True, None, "passes"),
        ("stereo-mono-key-release-cleared", "preFader", True, False, True, "room-comp", "passes"),
        ("insert-pre", "preFader", True, False, True, "alternate-comp", "passes"),
        ("insert-post", "postFader", False, True, True, "alternate-comp", "passes"),
        ("insert-bypassed", "preFader", True, False, True, "alternate-comp", "passes"),
        ("insert-silent-repeat", "preFader", True, False, True, None, "passes"),
        ("insert-cleared", "preFader", True, False, True, "room-comp", "passes"),
        ("clip-post", "postFader", False, True, True, "alternate-comp", "passes"),
        ("clip-reversed", "postFader", False, True, True, "alternate-comp", "passes"),
        ("clip-bypassed", "postFader", False, True, True, "alternate-comp", "passes"),
        ("clip-silent-repeat", "postFader", False, True, True, None, "passes"),
        ("clip-cleared", "postFader", False, True, True, "room-comp", "passes"),
        ("fir-post", "postFader", False, True, True, "alternate-comp", "passes"),
        ("fir-silent-repeat", "postFader", False, True, True, None, "passes"),
        ("fir-cleared", "postFader", False, True, True, "room-comp", "passes"),
        ("fir-resource-post", "postFader", False, True, True, "alternate-comp", "passes"),
        ("fir-resource-silent-repeat", "postFader", False, True, True, None, "passes"),
        ("fir-resource-cleared", "postFader", False, True, True, "room-comp", "passes"),
        ("fir-wav-post", "postFader", False, True, True, "alternate-comp", "passes"),
        ("fir-wav-silent-repeat", "postFader", False, True, True, None, "passes"),
        ("fir-wav-cleared", "postFader", False, True, True, "room-comp", "passes"),
        ("fir-wav-stereo-post", "postFader", False, True, True, "alternate-comp", "passes"),
        ("fir-wav-stereo-shared", "postFader", False, True, True, "alternate-comp", "passes"),
        ("fir-wav-stereo-silent-repeat", "postFader", False, True, True, None, "passes"),
        ("fir-wav-stereo-cleared", "postFader", False, True, True, "room-comp", "passes"),
        ("fir-wav-stereo-pan-pre", "preFader", False, True, True, "alternate-comp", "passes"),
        ("fir-wav-stereo-pan-post", "postFader", False, True, True, "alternate-comp", "passes"),
        ("fir-wav-stereo-pan-silent-repeat", "postFader", False, True, True, None, "passes"),
        ("fir-wav-stereo-pan-cleared", "postFader", False, True, True, "room-comp", "passes"),
        ("fir-wav-stereo-pan-automation-pre", "preFader", False, True, True, "alternate-comp", "passes"),
        ("fir-wav-stereo-pan-automation-post", "postFader", False, True, True, "alternate-comp", "passes"),
        ("fir-wav-stereo-pan-automation-silent-repeat", "postFader", False, True, True, None, "passes"),
        ("fir-wav-stereo-pan-automation-cleared", "postFader", False, True, True, "room-comp", "passes"),
        ("fir-wav-stereo-pan-automation-gain-pre", "preFader", False, True, True, "alternate-comp", "passes"),
        ("fir-wav-stereo-pan-automation-gain-post", "postFader", False, True, True, "alternate-comp", "passes"),
        ("fir-wav-stereo-pan-automation-gain-silent-repeat", "postFader", False, True, True, None, "passes"),
        ("fir-wav-stereo-pan-automation-gain-cleared", "postFader", False, True, True, "room-comp", "passes"),
        ("fir-wav-stereo-pan-automation-gain-linear-pre", "preFader", False, True, True, "alternate-comp", "passes"),
        ("fir-wav-stereo-pan-automation-gain-linear-post", "postFader", False, True, True, "alternate-comp", "passes"),
        ("fir-wav-stereo-pan-automation-gain-linear-silent-repeat", "postFader", False, True, True, None, "passes"),
        ("fir-wav-stereo-pan-automation-gain-linear-cleared", "postFader", False, True, True, "room-comp", "passes"),
        ("fir-wav-stereo-pan-automation-gain-linear-boundaries-pre", "preFader", False, True, True, "alternate-comp", "passes"),
        ("fir-wav-stereo-pan-automation-gain-linear-boundaries-post", "postFader", False, True, True, "alternate-comp", "passes"),
        ("fir-wav-stereo-pan-automation-gain-linear-boundaries-silent-repeat", "postFader", False, True, True, None, "passes"),
        ("fir-wav-stereo-pan-automation-gain-linear-boundaries-cleared", "postFader", False, True, True, "room-comp", "passes"),
        ("stereo-bus-alternate", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-default", "postFader", False, True, True, "room-comp", "passes"),
        ("stereo-bus-silent-repeat", "postFader", False, True, True, None, "passes"),
        ("stereo-track-mute-ignore", "preFader", False, False, True, "alternate-comp", "passes"),
        ("stereo-track-mute-follow", "preFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-track-mute-cleared", "preFader", False, True, True, "room-comp", "passes"),
        ("stereo-bus-track-mute", "postFader", False, False, True, "alternate-comp", "passes"),
        ("stereo-bus-send-track-mute", "postFader", False, False, True, "alternate-comp", "passes"),
        ("stereo-track-mute-contiguous-ignore", "preFader", False, False, True, "alternate-comp", "passes"),
        ("stereo-track-mute-contiguous-follow", "preFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-track-mute-contiguous-cleared", "preFader", False, True, True, "room-comp", "passes"),
        ("stereo-bus-send-contiguous-open", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-send-contiguous-disabled", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-send-contiguous-joint", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-send-contiguous-joint-cleared", "postFader", False, True, True, "room-comp", "passes"),
        ("stereo-bus-contiguous-open", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-contiguous-muted", "postFader", True, True, True, "alternate-comp", "passes"),
        ("stereo-bus-contiguous-track-mute", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-muted-room", "postFader", True, True, True, "room-comp", "passes"),
        ("stereo-bus-cleared", "postFader", False, True, True, "room-comp", "passes"),
        ("stereo-bus-pan-pre", "preFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-pan-post", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-pan-muted-ignore", "preFader", False, False, True, "alternate-comp", "passes"),
        ("stereo-bus-pan-muted-follow", "preFader", False, True, True, "alternate-comp", "muted"),
        ("stereo-bus-mute-auto-ignore", "preFader", False, False, True, "alternate-comp", "passes"),
        ("stereo-bus-mute-auto-follow", "preFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-mute-auto-cleared", "preFader", False, True, True, "room-comp", "passes"),
        ("stereo-bus-pan-muted-cleared", "preFader", False, False, True, "room-comp", "passes"),
        ("stereo-bus-pan-step-post", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-pan-linear-pre", "preFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-pan-linear-post", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-pan-linear-cleared", "postFader", False, True, True, "room-comp", "passes"),
        ("stereo-bus-input-pre", "preFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-input-post", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-input-cleared", "postFader", False, True, True, "room-comp", "passes"),
        ("stereo-bus-input-linear-pre", "preFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-input-linear-post", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-input-clip-pre", "preFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-input-clip-post", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-input-clip-bypassed", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-input-clip-cleared", "postFader", False, True, True, "room-comp", "passes"),
        ("stereo-bus-input-fir-pre", "preFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-input-fir-post", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-input-fir-silent", "postFader", False, True, True, None, "passes"),
        ("stereo-bus-input-fir-cleared", "postFader", False, True, True, "room-comp", "passes"),
        ("stereo-bus-input-chain-pre", "preFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-input-chain-post", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-input-chain-reversed", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-input-chain-bypass-gain", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-input-chain-cleared", "postFader", False, True, True, "room-comp", "passes"),
        ("stereo-bus-pan-clip-pre", "preFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-pan-clip-post", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-pan-clip-bypassed", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-pan-clip-cleared", "postFader", False, True, True, "room-comp", "passes"),
        ("stereo-bus-three-pre", "preFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-three-post", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-three-muted", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-three-silent", "postFader", False, True, True, None, "passes"),
        ("stereo-region-fir-control", "preFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-region-fir-layer-open", "preFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-region-fir-layer-muted", "preFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-region-fir-layer-muted-cleared", "preFader", False, True, True, "room-comp", "passes"),
        ("stereo-region-fir-fit", "preFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-region-fir-fit-cleared", "preFader", False, True, True, "room-comp", "passes"),
        ("stereo-region-fir-linear", "preFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-region-fir-linear-cleared", "preFader", False, True, True, "room-comp", "passes"),
        ("stereo-bus-three-region-automation", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-three-region-automation-cleared", "postFader", False, True, True, "room-comp", "passes"),
        ("stereo-bus-three-cleared", "postFader", False, True, True, "room-comp", "passes"),
        ("stereo-bus-nested-pre", "preFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-nested-post", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-nested-muted", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-nested-silent", "postFader", False, True, True, None, "passes"),
        ("stereo-bus-nested-cleared", "postFader", False, True, True, "room-comp", "passes"),
        ("stereo-bus-nested-mute-auto", "postFader", False, False, True, "alternate-comp", "passes"),
        ("stereo-bus-nested-mute-auto-cleared", "postFader", False, False, True, "room-comp", "passes"),
        ("stereo-bus-nested-automation", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-send-pre", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-send-post", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-send-disabled", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-send-muted", "postFader", True, True, True, "alternate-comp", "passes"),
        ("stereo-bus-send-pre-muted", "postFader", True, True, True, "alternate-comp", "passes"),
        ("stereo-bus-send-silent", "postFader", False, True, True, None, "passes"),
        ("stereo-bus-send-cleared", "postFader", False, True, True, "room-comp", "passes"),
        ("stereo-bus-send-auto-step", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-send-auto-linear", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-send-auto-silent", "postFader", False, True, True, None, "passes"),
        ("stereo-bus-send-auto-cleared", "postFader", False, True, True, "room-comp", "passes"),
        ("mono-bus-clip-pre", "preFader", False, True, True, "alternate-comp", "passes"),
        ("mono-bus-clip-post", "postFader", False, True, True, "alternate-comp", "passes"),
        ("mono-bus-clip-bypassed", "postFader", False, True, True, "alternate-comp", "passes"),
        ("mono-bus-mute-room", "postFader", True, True, True, "alternate-comp", "passes"),
        ("mono-bus-mute-take", "postFader", False, True, True, "alternate-comp", "passes"),
        ("mono-bus-clip-silent", "postFader", False, True, True, None, "passes"),
        ("mono-bus-clip-cleared", "postFader", False, True, True, "room-comp", "passes"),
        ("stereo-bus-mixed-unity", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-mixed-power", "postFader", False, True, True, "alternate-comp", "passes"),
        ("stereo-bus-mixed-silent", "postFader", False, True, True, None, "passes"),
        ("stereo-bus-mixed-cleared", "postFader", False, True, True, "room-comp", "passes"),
        ("mono-bus-downmix-average", "postFader", False, True, True, "alternate-comp", "passes"),
        ("mono-bus-downmix-power", "postFader", False, True, True, "alternate-comp", "passes"),
        ("mono-bus-downmix-silent", "postFader", False, True, True, None, "passes"),
        ("mono-bus-downmix-cleared", "postFader", False, True, True, "room-comp", "passes"),
    ):
        mono_bus = label.startswith("mono-bus-")
        downmix = label.startswith("mono-bus-downmix-")
        power_downmix = label == "mono-bus-downmix-power"
        mixed_bus = label.startswith("stereo-bus-mixed-")
        power_pan = label == "stereo-bus-mixed-power"
        bus = mono_bus or label.startswith("stereo-bus-")
        take_muted = label == "mono-bus-mute-take"
        nested = label.startswith("stereo-bus-nested-")
        inner_muted = label == "stereo-bus-nested-muted"
        inner_automated = label == "stereo-bus-nested-automation"
        inner_mute_automated = label.startswith("stereo-bus-nested-mute-auto")
        send_input = label.startswith("stereo-bus-send-")
        send_automated = label.startswith("stereo-bus-send-auto-")
        send_linear = send_automated and label != "stereo-bus-send-auto-step"
        contiguous_send = label.startswith("stereo-bus-send-contiguous-")
        simultaneous_send = label.startswith("stereo-bus-send-contiguous-joint")
        send_pre = contiguous_send or label in {"stereo-bus-send-pre", "stereo-bus-send-pre-muted", "stereo-bus-send-track-mute"}
        send_enabled = not (send_automated or simultaneous_send or label in {
            "stereo-bus-send-disabled", "stereo-bus-send-contiguous-disabled"})
        three_inputs = nested or send_input or label.startswith("stereo-bus-three-")
        third_muted = label == "stereo-bus-three-muted"
        third_automated = label.startswith("stereo-bus-three-region-automation")
        bus_clip = label.startswith(("stereo-bus-pan-clip-", "mono-bus-clip-"))
        input_automated = label.startswith("stereo-bus-input-")
        input_chain = label.startswith("stereo-bus-input-chain-")
        input_clip = input_chain or label.startswith("stereo-bus-input-clip-")
        input_fir = label.startswith("stereo-bus-input-fir-")
        input_effect = "bus-input-fir" if input_fir else "bus-input-clip" if input_clip else None
        input_order = [input_effect] if input_effect else []
        if input_chain:
            input_order.insert(0, "bus-input-gain")
        if label == "stereo-bus-input-chain-reversed":
            input_order.reverse()
        input_bypass = {"stereo-bus-input-clip-bypassed": "bus-input-clip",
                        "stereo-bus-input-chain-bypass-gain": "bus-input-gain"}.get(label)
        bus_linear = label.startswith(("stereo-bus-pan-linear-", "stereo-bus-input-linear-"))
        bus_automated = bus_linear or label == "stereo-bus-pan-step-post" or input_automated or inner_automated
        region_fir = label.startswith("stereo-region-fir-")
        layered_regions = label.startswith("stereo-region-fir-layer-")
        mute_fit_layer = label.startswith("stereo-region-fir-layer-muted")
        region_fit = label.startswith("stereo-region-fir-fit")
        region_fir_linear = region_fit or label.startswith("stereo-region-fir-linear")
        detector_source = "take-track" if region_fir else "key-bus" if bus else "room-track"
        control_channel = "room-track" if input_automated else "inner-bus" if inner_automated else detector_source
        bus_pan = 0.5 if label.startswith("stereo-bus-pan-") else 0
        bus_muted = label.startswith("stereo-bus-pan-muted-") or inner_mute_automated
        bus_mute_automated = label.startswith("stereo-bus-mute-auto-")
        track_mute_automated = simultaneous_send or label.startswith("stereo-track-mute-") or label in {
            "stereo-bus-track-mute", "stereo-bus-send-track-mute", "stereo-bus-contiguous-track-mute"}
        contiguous = "-contiguous-" in label
        detector_mute_automated = bus_mute_automated or (track_mute_automated and not bus)
        stereo_wav = label.startswith("fir-wav-stereo-")
        channels = 2 if stereo_wav or label.startswith("stereo-") else 1
        mono_key = label.startswith("stereo-mono-key-")
        detector_width = 1 if mono_key else channels
        room_width = 1 if mixed_bus else detector_width
        source_pan = 0.5 if input_automated or send_input or label.startswith("fir-wav-stereo-pan-") else 0
        automated_pan = bus_automated or label.startswith("fir-wav-stereo-pan-automation-")
        automated_gain = bus_automated or label.startswith("fir-wav-stereo-pan-automation-gain-")
        linear = bus_linear or label.startswith("fir-wav-stereo-pan-automation-gain-linear-")
        linear_boundaries = bus_linear or label.startswith("fir-wav-stereo-pan-automation-gain-linear-boundaries-")
        parallel = input_fir or stereo_wav and label != "fir-wav-stereo-shared"
        kernel_channels = 2 if parallel else 1
        fir_taps = ((1, 0.75), (0.5, -0.25) if parallel else (1, 0.75))
        clip = label.startswith("clip-")
        fir = region_fir or label.startswith("fir-")
        bound_fir = label.startswith("fir-resource-")
        wav_fir = input_fir or label.startswith("fir-wav-")
        threshold_db = -96 if fir else -24
        release_frames = 8 if label.startswith("stereo-mono-key-release-") else 0
        insert = clip or label.startswith("insert-")
        source_order = ["source-fir"] if fir else ["source-gain"] if insert else []
        if clip:
            source_order.append("source-clip")
        if label == "clip-reversed":
            source_order.reverse()
        bypassed = {"insert-bypassed": "source-gain", "clip-bypassed": "source-clip",
                    "stereo-bus-pan-clip-bypassed": "bus-mix-clip", "mono-bus-clip-bypassed": "bus-mix-clip"}.get(label)
        cleared_override = label.endswith("cleared")
        main_frame = (0.25, 0.125)[:channels]
        main = struct.pack(f"<{110 * channels}d", *(main_frame * 110))
        render_options = {"sampleRateHz": 48000, "channels": channels, "includeTail": False, "maxFrames": 110,
                          "maxNodeSamples": (330 if mono_key else 220) * channels, "maxDelaySamples": 0}
        members = {name: detached.read_member(name).copy_bytes() for name in detached.member_paths}
        manifest = json.loads(members["manifest.json"])
        production = json.loads(members[PRODUCTION])
        if contiguous:
            score_path = manifest["score"]["path"]
            score = json.loads(members[score_path])
            entry = next(section for section in score["timeline"]["sections"] if section["id"] == "fade-entry")
            entry["duration"] = 3 if contiguous_send else 2
            if contiguous_send:
                next(point for point in score["timeline"]["tempoChanges"] if point["at"] == 1)["bpm"] = 192
            for visit in score["performancePlans"][0]["visits"]:
                visit["sourceSectionIds"] = ["fade-entry"]
            members[score_path] = encode(score)
            sha256 = digest(members[score_path])
            manifest["score"]["sha256"] = production["score"]["sha256"] = sha256
            for document in manifest["documents"]:
                companion = json.loads(members[document["path"]])
                companion["score"]["sha256"] = sha256
                members[document["path"]] = encode(companion)
        source_waves = [("alternate-room", "recordings/alternate-room.wav", -0.5)]
        if room_width == 2:
            source_waves.append(("room", "recordings/room.wav", 1))
        for resource_id, wave_path, amplitude in source_waves:
            wav = pcm_wav(room_width, 48000, 128, scale=amplitude, reverse_stereo=room_width == 2 and resource_id == "alternate-room")
            members[wave_path] = wav
            next(asset for asset in manifest["assets"] if asset["path"] == wave_path).update(sha256=digest(wav), sizeBytes=len(wav))
            next(asset for asset in production["assets"] if asset["id"] == resource_id).update(
                sha256=digest(wav), byteLength=len(wav), audioChannels=room_width)
        room = next(channel for channel in production["channels"] if channel["id"] == "room-track")
        room.update(mute=muted, gainDb=half_gain_db, audioChannels=room_width, pan=source_pan)
        if mono_bus:
            next(channel for channel in production["channels"] if channel["id"] == "master")["audioChannels"] = 1
        if mono_bus and not downmix:
            take_track = next(channel for channel in production["channels"] if channel["id"] == "take-track")
            take_track.update(audioChannels=1, mute=take_muted)
            asset = next(row for row in production["assets"] if row["id"] == "take")
            binding = next(row for row in manifest["bindings"] if row["documentPath"] == PRODUCTION
                           and row["resourceKind"] == "productionAsset" and row["resourceId"] == "take")
            manifest_asset = next(row for row in manifest["assets"] if row["id"] == binding["assetId"])
            mono_take = pcm_wav(1, asset["sampleRateHz"], asset["frameCount"], scale=-0.5)
            members[manifest_asset["path"]] = mono_take
            manifest_asset.update(sha256=digest(mono_take), sizeBytes=len(mono_take))
            asset.update(sha256=digest(mono_take), byteLength=len(mono_take), audioChannels=1)
        if detector_mute_automated or inner_mute_automated or track_mute_automated:
            mute_target = "inner-bus" if inner_mute_automated else "room-track" if track_mute_automated else detector_source
            production["automation"] = [{"id": "detector-mute", "target": {
                "kind": "channel", "channelId": mute_target, "parameter": "mute"},
                "interpolation": "step", "valueType": "boolean", "points": [{"atTick": 1, "value": True}]}]
        if simultaneous_send:
            production["automation"][0]["points"].append({"atTick": 2, "value": False})
            production["automation"].append({
                "id": "send-enable", "target": {"kind": "send", "sendId": "room-send", "parameter": "enabled"},
                "interpolation": "step", "valueType": "boolean", "points": [{"atTick": 1, "value": True}]})
        if automated_pan:
            production["automation"] = [{"id": "detector-pan", "target": {"kind": "channel", "channelId": control_channel, "parameter": "pan"},
                                         "interpolation": "step", "valueType": "number",
                                         "points": [{"atTick": 1, "value": -0.5}, {"atTick": 4, "value": 0.75}]}]
        if automated_gain:
            production["automation"].append({"id": "detector-gain", "target": {"kind": "channel", "channelId": control_channel,
                                                                             "parameter": "gainDb"},
                                             "interpolation": "step", "valueType": "number",
                                             "points": [{"atTick": 1, "value": 0}]})
        if linear_boundaries:
            production["automation"][0].update(interpolation="linear", points=[{"atTick": 1, "value": -0.75}, {"atTick": 3, "value": 0.25}])
            production["automation"][1].update(interpolation="linear", points=[{"atTick": 0, "value": half_gain_db}, {"atTick": 2, "value": 0}])
        elif linear:
            production["automation"][0].update(interpolation="linear", points=[{"atTick": 0, "value": 0.5}, {"atTick": 3, "value": -0.5}])
            production["automation"][1].update(interpolation="linear", points=[{"atTick": 0, "value": half_gain_db}, {"atTick": 3, "value": 0}])
        production["channels"].append({**room, "id": "key-target", "audioChannels": channels, "mute": False,
                                       "gainDb": 0, "pan": 0, "deviceIds": ["key-comp"]})
        if bus:
            production["channels"].append({"id": detector_source, "kind": "bus", "audioChannels": channels,
                "gainDb": half_gain_db, "pan": bus_pan, "mute": bus_muted, "solo": False, "soloSafe": False,
                "deviceIds": ["bus-mix-clip"] if bus_clip else [], "outputChannelId": "master"})
            for channel in production["channels"]:
                if channel["id"] in {"room-track", "take-track"}:
                    channel["outputChannelId"] = detector_source
        if three_inputs:
            take_track = next(channel for channel in production["channels"] if channel["id"] == "take-track")
            take_region = next(region for region in production["audioRegions"] if region["id"] == "take-region")
            production["channels"].append({**take_track, "id": "third-track", "gainDb": half_gain_db, "pan": 1, "mute": third_muted})
            production["audioRegions"].append({**take_region, "id": "third-region", "channelId": "third-track"})
        if layered_regions:
            take_region = next(region for region in production["audioRegions"] if region["id"] == "take-region")
            production["audioRegions"].append({**take_region, "id": "fit-layer-region",
                "playbackMode": "fit", "pitchPolicy": "followRate", "sourceStartFrame": 5, "sourceFrameCount": 63})
            if mute_fit_layer:
                production["automation"] = [{
                    "id": "fit-layer-mute", "target": {"kind": "audioRegion", "audioRegionId": "fit-layer-region", "parameter": "mute"},
                    "interpolation": "step", "valueType": "boolean", "points": [{"atTick": 1, "value": True}]}]
        if region_fit:
            take_region = next(region for region in production["audioRegions"] if region["id"] == "take-region")
            take_region.update(playbackMode="fit", pitchPolicy="followRate", sourceStartFrame=5, sourceFrameCount=63)
        if region_fir_linear:
            production["automation"] = [{
                "id": "take-region-gain", "target": {"kind": "audioRegion", "audioRegionId": "take-region", "parameter": "gainDb"},
                "interpolation": "linear", "valueType": "number",
                "points": [{"atTick": 0, "value": half_gain_db}, {"atTick": 2, "value": 0}, {"atTick": 3, "value": 0}]}]
        if third_automated:
            production["automation"] = [
                {"id": "third-region-gain", "target": {"kind": "audioRegion", "audioRegionId": "third-region", "parameter": "gainDb"},
                 "interpolation": "step", "valueType": "number",
                 "points": [{"atTick": 0, "value": half_gain_db}, {"atTick": 3, "value": 0}]},
                {"id": "third-region-mute", "target": {"kind": "audioRegion", "audioRegionId": "third-region", "parameter": "mute"},
                 "interpolation": "step", "valueType": "boolean", "points": [{"atTick": 1, "value": True}]}]
        if nested:
            outer = next(channel for channel in production["channels"] if channel["id"] == detector_source)
            production["channels"].append({**outer, "id": "inner-bus", "outputChannelId": detector_source,
                                          "pan": 0.5 if inner_automated else -0.5, "mute": inner_muted, "deviceIds": ["inner-clip"]})
            for channel in production["channels"]:
                if channel["id"] in {"room-track", "take-track"}:
                    channel["outputChannelId"] = "inner-bus"
        if send_input:
            room["outputChannelId"] = "master"
            room["sends"] = [{"id": "room-send", "targetChannelId": detector_source, "gainDb": half_gain_db,
                              "preFader": send_pre, "enabled": send_enabled}]
        if send_automated:
            production["automation"] = [
                {"id": "send-enable", "target": {"kind": "send", "sendId": "room-send", "parameter": "enabled"},
                 "interpolation": "step", "valueType": "boolean", "points": [{"atTick": 1, "value": True}]},
                {"id": "send-level", "target": {"kind": "send", "sendId": "room-send", "parameter": "gainDb"},
                 "interpolation": "linear" if send_linear else "step", "valueType": "number",
                 "points": [{"atTick": 0, "value": half_gain_db}, {"atTick": 3, "value": 0}] if send_linear else [{"atTick": 1, "value": 0}]},
                {"id": "send-source-pan", "target": {"kind": "channel", "channelId": "room-track", "parameter": "pan"},
                 "interpolation": "step", "valueType": "number", "points": [{"atTick": 0, "value": 0.5}]},
            ]
        production["devices"] = [{"id": "key-comp", "role": "effect", "enabled": True, "bypass": False,
                                  "portableDspGraphId": "key-comp", "rendererSelection": "portable"}]
        if source_order:
            source_channel = next(channel for channel in production["channels"] if channel["id"] == detector_source)
            source_channel["deviceIds"] = source_order
            production["devices"].extend({**production["devices"][0], "id": device_id, "portableDspGraphId": device_id,
                                          "bypass": device_id == bypassed} for device_id in source_order)
        if bus_clip:
            production["devices"].append({**production["devices"][0], "id": "bus-mix-clip",
                                          "portableDspGraphId": "bus-mix-clip", "bypass": bypassed == "bus-mix-clip"})
        if nested:
            production["devices"].append({**production["devices"][0], "id": "inner-clip", "portableDspGraphId": "inner-clip"})
        if input_order:
            room["deviceIds"] = input_order
            production["devices"].extend({**production["devices"][0], "id": device_id,
                                          "portableDspGraphId": device_id, "bypass": device_id == input_bypass}
                                         for device_id in input_order)
        production["sidechainConnections"] = [{"id": "room-key", "sourceChannelId": detector_source, "targetDeviceId": "key-comp",
                                                "targetPortId": "detector", "tapPoint": tap, "followMute": follow,
                                                "gainDb": 0, "enabled": enabled}]
        production["audioTakeGroups"][0]["visitSelections"] = [{"performancePlanId": "fade-plan", "visitId": "fade-repeat", "compId": comp}]
        if wav_fir:
            asset = next(asset for asset in production["assets"] if asset["id"] == "room")
            production["assets"].append({**asset, "id": wav_kernel_id, "uri": wav_kernel_path, "frameCount": 4,
                                         "audioChannels": kernel_channels})
            manifest["assets"].append({"id": wav_kernel_id, "path": wav_kernel_path, "purpose": "audioSource", "mediaType": asset["mediaType"]})
            manifest["bindings"].append({"documentPath": PRODUCTION, "resourceKind": "productionAsset", "resourceId": wav_kernel_id,
                                         "assetId": wav_kernel_id})
            set_kernel_wave(members, manifest, production, kernel_wave(channels=kernel_channels))
        members[PRODUCTION] = encode(production)
        for document in manifest["documents"]:
            path = document["path"]
            if document["role"] in {"expression", "dsp"}:
                member = json.loads(members[path])
                member["productionSha256"] = digest(members[PRODUCTION])
                if document["role"] == "dsp":
                    graph, = member["graphs"]
                    graph.update(id="key-comp", name="Room key compressor", tailFrames=0, channels=channels,
                                 nodes=[{"id": "filter", "kind": "compressor", "channels": channels, "thresholdDb": threshold_db, "ratio": 4,
                                         "kneeDb": 0, "attackFrames": 0, "releaseFrames": release_frames, "makeupDb": 0}])
                    graph["inputs"][0]["channels"] = channels
                    graph["inputs"].append({"id": "detector", "binding": "sidechain", "channels": detector_width, "required": False})
                    graph["connections"].append({"from": {"kind": "input", "id": "detector"},
                                                 "to": {"kind": "node", "id": "filter", "port": "detector"}})
                    if mono_key:
                        insert_detector_matrix(graph)
                    if source_order:
                        if bound_fir:
                            asset = {"id": coefficients_id, "sha256": digest(coefficients), "mediaType": "application/octet-stream"}
                            member["resources"].append({**asset, "kind": "coefficients", "uri": coefficients_path,
                                                        "byteLength": len(coefficients)})
                            members[coefficients_path] = coefficients
                            manifest["assets"].append({**asset, "path": coefficients_path, "purpose": "other", "sizeBytes": len(coefficients)})
                            manifest["bindings"].append({"documentPath": path, "resourceKind": "dspResource", "resourceId": coefficients_id,
                                                         "assetId": coefficients_id})
                            kind = {"kind": "fir", "kernel": {"kind": "resource", "resourceId": coefficients_id, "coefficientCount": 2}}
                        elif wav_fir:
                            kind = {"kind": "fir", "kernel": {"kind": "audioAsset", "assetId": wav_kernel_id, "startFrame": 1,
                                                             "frameCount": 2, "channelMapping": "parallel" if parallel else "mono-shared"}}
                        elif fir:
                            kind = {"kind": "fir", "kernel": {"kind": "inline", "coefficients": [1, 0.75]}}
                        else:
                            kind = {"kind": "gain", "gain": 4}
                        source_id = "source-fir" if fir else "source-gain"
                        member["graphs"].append({**graph, "id": source_id, "name": "Detector source effect",
                                                 "inputs": graph["inputs"][:1], "connections": graph["connections"][:-1],
                                                 "nodes": [{"id": "filter", "channels": channels, **kind}]})
                    if clip:
                        member["graphs"].append({**member["graphs"][-1], "id": "source-clip", "name": "Detector source clip",
                                                 "nodes": [{"id": "filter", "kind": "saturator", "channels": channels,
                                                            "algorithm": "hard-clip", "drive": 1, "ceiling": 0.25, "mix": 1}]})
                    if input_effect:
                        node = {"id": "filter", "channels": 2}
                        if input_fir:
                            node.update(kind="fir", kernel={"kind": "audioAsset", "assetId": wav_kernel_id,
                                        "startFrame": 1, "frameCount": 2, "channelMapping": "parallel"})
                        else:
                            node.update(kind="saturator", algorithm="hard-clip", drive=1, ceiling=1 / 128, mix=1)
                        member["graphs"].append({**graph, "id": input_effect, "name": "Effect before Bus",
                                                 "inputs": graph["inputs"][:1], "connections": graph["connections"][:-1],
                                                 "nodes": [node]})
                    if input_chain:
                        member["graphs"].append({**graph, "id": "bus-input-gain", "name": "Gain before Bus",
                                                 "inputs": graph["inputs"][:1], "connections": graph["connections"][:-1],
                                                 "nodes": [{"id": "filter", "kind": "gain", "channels": 2, "gain": 4}]})
                    if bus_clip or nested:
                        member["graphs"].append({**graph, "id": "inner-clip" if nested else "bus-mix-clip", "name": "Clip summed Bus",
                                                 "inputs": graph["inputs"][:1], "connections": graph["connections"][:-1],
                                                 "nodes": [{"id": "filter", "kind": "saturator", "channels": channels,
                                                            "algorithm": "hard-clip", "drive": 1, "ceiling": 1 / 64, "mix": 1}]})
                members[path] = encode(member)
            document["sha256"] = digest(members[path])
        members["manifest.json"] = encode(manifest)
        archive = write_fixture_package(members)
        if cleared_override:
            if mixed_bus:
                original_label, rival_label = "stereo-bus-mixed-unity", "stereo-bus-mixed-silent"
            elif downmix:
                original_label, rival_label = "mono-bus-downmix-average", "mono-bus-downmix-silent"
            elif mono_bus:
                original_label, rival_label = "mono-bus-clip-post", "mono-bus-clip-silent"
            elif send_automated:
                original_label, rival_label = "stereo-bus-send-auto-linear", "stereo-bus-send-auto-silent"
            elif simultaneous_send:
                original_label, rival_label = "stereo-bus-send-contiguous-joint", "stereo-bus-send-contiguous-disabled"
            elif send_input:
                original_label, rival_label = "stereo-bus-send-post", "stereo-bus-send-silent"
            elif inner_mute_automated:
                original_label, rival_label = "stereo-bus-nested-mute-auto", "stereo-bus-nested-muted"
            elif nested:
                original_label, rival_label = "stereo-bus-nested-post", "stereo-bus-nested-silent"
            elif third_automated:
                original_label, rival_label = "stereo-bus-three-region-automation", "stereo-bus-three-muted"
            elif three_inputs:
                original_label, rival_label = "stereo-bus-three-post", "stereo-bus-three-silent"
            elif bus_clip:
                original_label, rival_label = "stereo-bus-pan-clip-post", "stereo-bus-pan-clip-bypassed"
            elif input_chain:
                original_label, rival_label = "stereo-bus-input-chain-post", "stereo-bus-input-chain-reversed"
            elif input_fir:
                original_label, rival_label = "stereo-bus-input-fir-post", "stereo-bus-input-fir-silent"
            elif input_clip:
                original_label, rival_label = "stereo-bus-input-clip-post", "stereo-bus-input-clip-bypassed"
            elif input_automated:
                original_label, rival_label = "stereo-bus-input-post", "stereo-bus-input-pre"
            elif bus_linear:
                original_label, rival_label = "stereo-bus-pan-linear-post", "stereo-bus-pan-step-post"
            elif bus_mute_automated:
                original_label, rival_label = "stereo-bus-mute-auto-follow", "stereo-bus-mute-auto-ignore"
            elif bus_muted:
                original_label, rival_label = "stereo-bus-pan-muted-ignore", "stereo-bus-pan-muted-follow"
            elif bus:
                original_label, rival_label = "stereo-bus-alternate", "stereo-bus-silent-repeat"
            elif linear_boundaries:
                prefix = "fir-wav-stereo-pan-automation-gain-linear-boundaries-"
                original_label, rival_label = prefix + "post", prefix + "silent-repeat"
            elif linear:
                prefix = "fir-wav-stereo-pan-automation-gain-linear-"
                original_label, rival_label = prefix + "post", prefix + "silent-repeat"
            elif automated_gain:
                original_label, rival_label = "fir-wav-stereo-pan-automation-gain-post", "fir-wav-stereo-pan-automation-gain-silent-repeat"
            elif automated_pan:
                original_label, rival_label = "fir-wav-stereo-pan-automation-post", "fir-wav-stereo-pan-automation-silent-repeat"
            elif label == "fir-wav-stereo-pan-cleared":
                original_label, rival_label = "fir-wav-stereo-pan-post", "fir-wav-stereo-pan-silent-repeat"
            elif mute_fit_layer:
                original_label, rival_label = "stereo-region-fir-layer-muted", "stereo-region-fir-layer-open"
            elif region_fit:
                original_label, rival_label = "stereo-region-fir-fit", "stereo-region-fir-control"
            elif region_fir_linear:
                original_label, rival_label = "stereo-region-fir-linear", "stereo-region-fir-control"
            elif stereo_wav:
                original_label, rival_label = "fir-wav-stereo-post", "fir-wav-stereo-silent-repeat"
            elif wav_fir:
                original_label, rival_label = "fir-wav-post", "fir-wav-silent-repeat"
            elif bound_fir:
                original_label, rival_label = "fir-resource-post", "fir-resource-silent-repeat"
            elif fir:
                original_label, rival_label = "fir-post", "fir-silent-repeat"
            elif clip:
                original_label, rival_label = "clip-post", "clip-silent-repeat"
            elif insert:
                original_label, rival_label = "insert-pre", "insert-silent-repeat"
            elif contiguous:
                original_label, rival_label = "stereo-track-mute-contiguous-follow", "stereo-track-mute-contiguous-ignore"
            elif track_mute_automated:
                original_label, rival_label = "stereo-track-mute-follow", "stereo-track-mute-ignore"
            elif mono_key:
                prefix = "stereo-mono-key-release-" if release_frames else "stereo-mono-key-"
                original_label, rival_label = prefix + "open", prefix + "silent-repeat"
            elif channels == 2:
                original_label, rival_label = "stereo-original", "stereo-silent-repeat"
            else:
                original_label, rival_label = "pre-ignore-mute", "silent-repeat"
            original = ByteSequence.capture((directory / f"visit-sidechain-{original_label}.ostfp").read_bytes(), LIMITS.max_archive_bytes)
            cleared = clear(original)
            archive = cleared.copy_bytes()
            check_revision_guarded_recovery(directory / f"visit-sidechain-{label}-py.sqlite", original.copy_bytes(), archive,
                                            (directory / f"visit-sidechain-{rival_label}.ostfp").read_bytes(), None,
                                            stage=lambda snapshot: clear(snapshot).copy_bytes())
            if label == "stereo-bus-cleared":
                silent = stage_ostfp_audio_visit_comp_selection(archive, cleared.identify(), LIMITS,
                                                                "room-group", "fade-plan", "fade-repeat", None, 512)
                silent_view = inspect_edition_ostfp(silent.copy_bytes(), LIMITS)
                group, = silent_view.inspect_audio_visit("fade-plan", "fade-repeat", 512).groups
                assert (group.comp_id, group.source) == (None, "visit")
                (directory / "visit-sidechain-stereo-bus-staged-silence.ostfp").write_bytes(silent.copy_bytes())
        view = inspect_edition_ostfp(archive, LIMITS)
        if power_pan:
            assert archive == (directory / "visit-sidechain-stereo-bus-mixed-unity.ostfp").read_bytes()
        if power_downmix:
            assert archive == (directory / "visit-sidechain-mono-bus-downmix-average.ostfp").read_bytes()
        if label == "stereo-original":
            incompatible = dict(members)
            incompatible_manifest = json.loads(encode(manifest))
            dsp_path = "companions/dsp.json"
            dsp = json.loads(incompatible[dsp_path])
            insert_detector_matrix(dsp["graphs"][0])
            incompatible[dsp_path] = encode(dsp)
            next(row for row in incompatible_manifest["documents"] if row["path"] == dsp_path)["sha256"] = digest(incompatible[dsp_path])
            incompatible["manifest.json"] = encode(incompatible_manifest)
            bad = write_fixture_package(incompatible)
            (directory / "visit-sidechain-stereo-source-mono-port.ostfp").write_bytes(bad)
            bad_project = inspect_edition_ostfp(bad, LIMITS)
            (dependency,) = (row for row in bad_project.portable_device_dependencies if row.device_id == "key-comp")
            assert dependency.routing.sidechains[0].status == "width-mismatch"
            try:
                clear(bad_project.original)
            except SdkError as failure:
                assert failure.diagnostic.code == "SDK.UNSUPPORTED_FORMAT" and "width-matched sidechain" in str(failure)
            else:
                raise AssertionError("Visit editing must not implicitly downmix a stereo detector source.")
        if label == "stereo-bus-mixed-unity":
            mismatched_port = json.loads(encode(production))
            mismatched_port["sidechainConnections"][0]["sourceChannelId"] = "room-track"
            bad = write_with_production(members.copy(), json.loads(encode(manifest)), mismatched_port)
            (directory / "visit-sidechain-stereo-bus-mixed-port-mismatch.ostfp").write_bytes(bad)
            invalid = inspect_edition_ostfp(bad, LIMITS)
            device = next(row for row in invalid.portable_device_dependencies if row.device_id == "key-comp")
            assert device.routing.sidechains[0].status == "width-mismatch"
            try:
                clear(invalid.original)
            except SdkError as failure:
                assert failure.diagnostic.code == "SDK.UNSUPPORTED_FORMAT" and "width-matched sidechain" in str(failure), failure
            else:
                raise AssertionError("Visit editing must reject mono directly into a stereo detector port")
        if label == "mono-bus-downmix-average":
            mismatched_port = json.loads(encode(production))
            mismatched_port["sidechainConnections"][0]["sourceChannelId"] = "take-track"
            bad = write_with_production(members.copy(), json.loads(encode(manifest)), mismatched_port)
            (directory / "visit-sidechain-mono-bus-downmix-port-mismatch.ostfp").write_bytes(bad)
            invalid = inspect_edition_ostfp(bad, LIMITS)
            device = next(row for row in invalid.portable_device_dependencies if row.device_id == "key-comp")
            assert device.routing.sidechains[0].status == "width-mismatch"
            try:
                clear(invalid.original)
            except SdkError as failure:
                assert failure.diagnostic.code == "SDK.UNSUPPORTED_FORMAT" and "width-matched sidechain" in str(failure), failure
            else:
                raise AssertionError("Visit editing must reject stereo directly into a mono detector port")
        if label == "stereo-bus-send-auto-linear":
            unrelated = json.loads(encode(production))
            key_bus = next(row for row in unrelated["channels"] if row["id"] == detector_source)
            unrelated["channels"].append({**key_bus, "id": "unrelated-send-bus"})
            room_send, = next(row for row in unrelated["channels"] if row["id"] == "room-track")["sends"]
            room_send["targetChannelId"] = "unrelated-send-bus"
            unrelated["automation"] = unrelated["automation"][:2]
            bad = write_with_production(members.copy(), json.loads(encode(manifest)), unrelated)
            (directory / "visit-sidechain-stereo-bus-send-auto-unrelated.ostfp").write_bytes(bad)
            try:
                clear(inspect_edition_ostfp(bad, LIMITS).original)
            except SdkError as failure:
                assert failure.diagnostic.code == "SDK.UNSUPPORTED_FORMAT" and "their Sends" in str(failure), failure
            else:
                raise AssertionError("Visit editing must reject automation on a Send outside the detector path")
        if inner_automated:
            updated = clear(view.original)
            reopened = inspect_edition_ostfp(updated.copy_bytes(), LIMITS)
            after = json.loads(reopened.read_member(PRODUCTION).copy_bytes())
            assert after["automation"] == production["automation"]
            (directory / "visit-sidechain-stereo-bus-nested-automation-cleared.ostfp").write_bytes(updated.copy_bytes())
        if label == "stereo-bus-nested-post":
            feedback = json.loads(encode(production))
            next(channel for channel in feedback["channels"] if channel["id"] == detector_source)["outputChannelId"] = "inner-bus"
            bad = write_with_production(members.copy(), json.loads(encode(manifest)), feedback)
            (directory / "visit-sidechain-stereo-bus-nested-cycle.ostfp").write_bytes(bad)
            try:
                clear(inspect_edition_ostfp(bad, LIMITS).original)
            except SdkError as failure:
                assert failure.diagnostic.code == "SDK.UNSUPPORTED_FORMAT" and "unambiguous Production routing" in str(failure), failure
            else:
                raise AssertionError("Visit editing must reject feedback between detector Buses")
        if label == "stereo-track-mute-contiguous-ignore":
            tempo = view.inspect_plan_source_ticks("fade-plan", [24], 48_000, 64)[0]
            assert (tempo.visit_id, tempo.segment_index, tempo.source_tick.numerator, tempo.source_tick.denominator) == (
                "fade-cut", 0, "509", "500")
        if label == "stereo-region-fir-fit":
            # A score-only package has no Production document to supply a clock.
            score_path = manifest["score"]["path"]
            clock_manifest = json.loads(encode(manifest))
            clock_manifest.update(documents=[], assets=[], bindings=[])
            clock_score = json.loads(members[score_path])
            next(tempo for tempo in clock_score["timeline"]["tempoChanges"] if tempo["at"] == 1)["bpm"] = 96.1
            for case in ("decimal", "reordered", "rounded", "duplicate-ordinal"):
                score_case = json.loads(encode(clock_score))
                visits = score_case["performancePlans"][0]["visits"]
                if case == "reordered":
                    visits.reverse()
                elif case == "duplicate-ordinal":
                    visits[1]["ordinal"] = visits[0]["ordinal"]
                score_bytes = encode(score_case)
                if case != "rounded":
                    assert score_bytes.count(b'"bpm": 96.1') == 1
                    score_bytes = score_bytes.replace(b'"bpm": 96.1', b'"bpm": 96.100000000000001')
                clock_manifest["score"]["sha256"] = digest(score_bytes)
                clock_archive = write_fixture_package({"mimetype": members["mimetype"],
                    "manifest.json": encode(clock_manifest), score_path: score_bytes})
                (directory / f"visit-sidechain-plan-{case}.ostfp").write_bytes(clock_archive)
                clock_view = inspect_edition_ostfp(clock_archive, LIMITS)
                frames = [79, 24, 55, 55, 109, 23]
                if case == "duplicate-ordinal":
                    try:
                        clock_view.inspect_plan_source_ticks("fade-plan", frames, 48_000, 128)
                    except SdkError as failure:
                        assert failure.diagnostic.code == "SDK.INVALID_STRUCTURE", failure
                    else:
                        raise AssertionError("Plan source Tick query must refuse duplicate ordinals")
                    continue
                mapped = clock_view.inspect_plan_source_ticks("fade-plan", frames, 48_000, 128)
                fractions = [(point.source_tick.numerator, point.source_tick.denominator) for point in mapped]
                assert not clock_view.playback
                assert [(point.output_frame, point.visit_id, point.segment_index) for point in mapped] == [
                    (79, "fade-repeat", 1), (24, "fade-cut", 1), (55, "fade-repeat", 0),
                    (55, "fade-repeat", 0), (109, "fade-repeat", 1), (23, "fade-cut", 0)]
                decimal = [("48697700000000000257", "24000000000000000000"),
                           ("32288300000000000003", "16000000000000000000"),
                           ("106100000000000101", "7207500000000000075"),
                           ("106100000000000101", "7207500000000000075"),
                           ("71761700000000000497", "24000000000000000000"), ("368", "375")]
                rounded = [("486977", "240000"), ("322883", "160000"), ("1061", "72075"),
                           ("1061", "72075"), ("717617", "240000"), ("368", "375")]
                assert fractions == (rounded if case == "rounded" else decimal)
                assert clock_view.original.copy_bytes() == clock_archive
            plan_frames = [79, 0, 55, 24, 55, 109]
            points = view.inspect_plan_source_ticks("fade-plan", plan_frames, 48_000, 128)
            assert [point.output_frame for point in points] == plan_frames
            assert [(point.visit_id, point.segment_index, point.source_tick.numerator, point.source_tick.denominator)
                    for point in points] == [
                ("fade-repeat", 1, "507", "250"), ("fade-cut", 0, "0", "1"),
                ("fade-repeat", 0, "1", "75"), ("fade-cut", 1, "1009", "500"),
                ("fade-repeat", 0, "1", "75"), ("fade-repeat", 1, "747", "250")]
            exact = view.inspect_plan_source_ticks("fade-plan", [375, 875, 1250], 768_000, 128)
            assert [(point.visit_id, point.segment_index, point.source_tick.numerator, point.source_tick.denominator)
                    for point in exact] == [("fade-cut", 1, "2", "1"), ("fade-repeat", 0, "0", "1"), ("fade-repeat", 1, "2", "1")]
            assert not view.inspect_plan_source_ticks("fade-plan", [], 48_000, 0)
            for frames, rate, limit, code in (
                ([110], 48_000, 128, "SDK.INVALID_ARGUMENT"), ([1750], 768_000, 128, "SDK.INVALID_ARGUMENT"),
                ([0, -1], 48_000, 128, "SDK.INVALID_ARGUMENT"), ([0], 0, 128, "SDK.INVALID_ARGUMENT"),
                ([0], 48_000, 1, "SDK.RESOURCE_LIMIT"),
            ):
                try:
                    view.inspect_plan_source_ticks("fade-plan", frames, rate, limit)
                except SdkError as failure:
                    assert failure.diagnostic.code == code, failure
                else:
                    raise AssertionError(f"Plan source Tick query must refuse {code}")
            phase_production = json.loads(encode(production))
            phase_region = next(row for row in phase_production["audioRegions"] if row["id"] == "take-region")
            phase_region.update(startTick=1, sourceFrameCount=62, pitchPolicy="preserve")
            phase_archive = write_with_production(members.copy(), json.loads(encode(manifest)), phase_production)
            (directory / "visit-sidechain-fit-frame-query.ostfp").write_bytes(phase_archive)
            phase_view = inspect_edition_ostfp(phase_archive, LIMITS)
            native_production = json.loads(encode(production))
            native_region = next(row for row in native_production["audioRegions"] if row["id"] == "take-region")
            del native_region["pitchPolicy"]
            native_region.update(playbackMode="native", sourceFrameCount=57)
            native_archive = write_with_production(members.copy(), json.loads(encode(manifest)), native_production)
            (directory / "visit-sidechain-native-frame-query.ostfp").write_bytes(native_archive)
            native_view = inspect_edition_ostfp(native_archive, LIMITS)
            assert native_view.inspect_native_audio_region_placement("take-region", 64).sample_rate_hz == 44100
            frames = [79, 31, 55, 23, 24, 0, 30, 54, 109, 78, 55]
            plan_ticks = [point.source_tick for point in native_view.inspect_plan_source_ticks("fade-plan", frames, 48_000, 128)]
            # Independent 48 kHz Visit times use 375/16 and 500/16 frames per Tick.
            # Source time then scales by 147/160 for the bound 44.1 kHz crop.
            expected = [(143483, 2560), None, (2707, 512), (4181, 160), (35687, 640),
                        (5, 1), (7843, 128), None, None, (67631, 2560), (2707, 512)]
            native_frames = native_view.inspect_native_audio_region_frames("take-region", plan_ticks, 128)
            assert [(int(point.numerator), int(point.denominator)) if point else None for point in native_frames] == expected
            source = native_view.resolve_resource(PRODUCTION, "productionAsset", "take").copy_bytes()
            with wave.open(BytesIO(source), "rb") as wav:
                assert (wav.getframerate(), wav.getnchannels(), wav.getsampwidth()) == (44100, 2, 2)
                pcm = wav.readframes(wav.getnframes())

            def render_native_block(start, end):
                plan = native_view.inspect_plan_source_ticks("fade-plan", range(start, end), 48000, 256)
                points = native_view.inspect_native_audio_region_frames("take-region", [point.source_tick for point in plan], 256)
                frames = []
                for point in points:
                    if point is None:
                        frames.append(bytes(4))
                    else:
                        index = int(point.numerator) // int(point.denominator)
                        assert 5 <= index < 62
                        frames.append(pcm[index * 4:(index + 1) * 4])
                return b"".join(frames)

            expected_pcm = bytearray()
            for frame in range(110):
                shift = 0 if frame < 24 else 500 if frame < 55 else -875 if frame < 79 else -375
                index = 5 + (16 * frame + shift) * 147 // 2560
                expected_pcm.extend(struct.pack("<hh", 256 + 128 * index, -128 - 64 * index) if index < 62 else bytes(4))
            full = render_native_block(0, 110)
            assert full == expected_pcm
            for start, end in ((49, 88), (0, 19), (88, 110), (19, 49), (54, 56)):
                assert render_native_block(start, end) == full[start * 4:end * 4]
            (directory / "native-frame-query-python.pcm").write_bytes(full)
            assert native_view.inspect_native_audio_region_frames("take-region", [1, (10953, 4900), 3], 64) == (
                OstfpFrameFraction("13585", "512"), None, None)
            assert native_view.inspect_native_audio_region_frames("take-region", [], 0) == ()
            assert native_view.original.copy_bytes() == native_archive
            for project, name, ticks, budget, code in (
                (native_view, "absent", [0], 64, "SDK.UNRESOLVED_RESOURCE"),
                (phase_view, "take-region", [1], 64, "SDK.UNSUPPORTED_FORMAT"),
                (native_view, "take-region", [(1, 0)], 64, "SDK.INVALID_ARGUMENT"),
                (native_view, "take-region", [0, 1], 2, "SDK.RESOURCE_LIMIT"),
            ):
                try:
                    project.inspect_native_audio_region_frames(name, ticks, budget)
                except SdkError as failure:
                    assert failure.diagnostic.code == code, failure
                else:
                    raise AssertionError(f"Native frame batch must refuse {code}")
            decimal_archive = (directory / "visit-sidechain-plan-decimal.ostfp").read_bytes()
            decimal_view = inspect_edition_ostfp(decimal_archive, LIMITS)
            precise_tick, = decimal_view.inspect_plan_source_ticks("fade-plan", [24], 48_000, 128)
            assert phase_view.inspect_fit_audio_region_frames("take-region", [precise_tick.source_tick], 64) == (
                OstfpFrameFraction("624937300000000000093", "24000000000000000000"),)
            for tick, numerator, denominator in ((1, "5", "1"), (2, "77", "3"), (3, "139", "3")):
                phase = phase_view.inspect_fit_audio_region_frame("take-region", tick, 64)
                assert (phase.region_id, phase.channel_id, phase.document_path, phase.source_asset_id,
                        phase.source_tick, phase.pitch_policy) == ("take-region", "take-track", PRODUCTION, "take", tick, "preserve")
                assert (phase.source_frame.numerator, phase.source_frame.denominator) == (numerator, denominator)
            ticks = [(7, 2), 2, (3, 2), (2, 2), (6, 4), (9, 4)]
            positions = phase_view.inspect_fit_audio_region_frames("take-region", ticks, len(ticks) + 1)
            assert [(row.numerator, row.denominator) for row in positions] == [
                ("170", "3"), ("77", "3"), ("46", "3"), ("5", "1"), ("46", "3"), ("185", "6")]
            assert phase_view.inspect_fit_audio_region_frames("take-region", [], 0) == ()
            precision_denominator = 1 << 4094
            for batch, limit, code in (
                (ticks, len(ticks), "SDK.RESOURCE_LIMIT"),
                ([(1, 2)], 64, "SDK.INVALID_ARGUMENT"),
                ([2, (8, 2)], 64, "SDK.INVALID_ARGUMENT"),
                ([(2, 0)], 64, "SDK.INVALID_ARGUMENT"),
                ([(True, 2)], 64, "SDK.INVALID_ARGUMENT"),
                ([(2, 1 << 53)], 64, "SDK.INVALID_ARGUMENT"),
                ([OstfpFrameFraction("2", "0")], 64, "SDK.INVALID_ARGUMENT"),
                ([OstfpFrameFraction("2\n", "1")], 64, "SDK.INVALID_ARGUMENT"),
                ([OstfpFrameFraction("2", str(1 << 4096))], 64, "SDK.INVALID_ARGUMENT"),
                ([OstfpFrameFraction(str(2 * precision_denominator + 1), str(precision_denominator))],
                 64, "SDK.RESOURCE_LIMIT"),
            ):
                try:
                    phase_view.inspect_fit_audio_region_frames("take-region", batch, limit)
                except SdkError as failure:
                    assert failure.diagnostic.code == code, failure
                else:
                    raise AssertionError(f"Fit frame batch must refuse {code}")
            follow_rate = view.inspect_fit_audio_region_frame("take-region", 1, 64)
            assert (follow_rate.pitch_policy, follow_rate.source_frame.numerator, follow_rate.source_frame.denominator) == (
                "followRate", "26", "1")
            for region_id, tick, limit, code in (
                ("take-region", 0, 64, "SDK.INVALID_ARGUMENT"),
                ("take-region", 4, 64, "SDK.INVALID_ARGUMENT"),
                ("take-region", 2, 0, "SDK.RESOURCE_LIMIT"),
                ("room-region", 2, 64, "SDK.UNSUPPORTED_FORMAT"),
                ("absent-region", 2, 64, "SDK.UNRESOLVED_RESOURCE"),
            ):
                try:
                    phase_view.inspect_fit_audio_region_frame(region_id, tick, limit)
                except SdkError as failure:
                    assert failure.diagnostic.code == code, failure
                else:
                    raise AssertionError(f"Fit frame query must refuse {code}")
            assert phase_view.original.copy_bytes() == phase_archive
            for suffix, code in (("preserve", "SDK.UNSUPPORTED_FORMAT"), ("invalid-crop", "SDK.INVALID_STRUCTURE")):
                unsupported = json.loads(encode(production))
                region = next(row for row in unsupported["audioRegions"] if row["id"] == "take-region")
                if suffix == "preserve":
                    region["pitchPolicy"] = "preserve"
                else:
                    region["sourceStartFrame"] = 128
                bad = write_with_production(members.copy(), json.loads(encode(manifest)), unsupported)
                (directory / f"visit-sidechain-stereo-region-fir-fit-{suffix}.ostfp").write_bytes(bad)
                try:
                    clear(inspect_edition_ostfp(bad, LIMITS).original)
                except SdkError as failure:
                    assert failure.diagnostic.code == code, failure
                else:
                    raise AssertionError(f"Visit edit must refuse fit {suffix}")
        if label == "stereo-bus-three-region-automation":
            for suffix, code in (("managed", "SDK.INVALID_MANIFEST"), ("unrelated", "SDK.UNSUPPORTED_FORMAT")):
                unsupported = json.loads(encode(production))
                if suffix == "managed":
                    unsupported["automation"][0]["target"]["audioRegionId"] = "room-region"
                else:
                    third = next(channel for channel in unsupported["channels"] if channel["id"] == "third-track")
                    third["outputChannelId"] = "master"
                bad = write_with_production(members.copy(), json.loads(encode(manifest)), unsupported)
                (directory / f"visit-sidechain-stereo-bus-three-region-{suffix}.ostfp").write_bytes(bad)
                try:
                    clear(inspect_edition_ostfp(bad, LIMITS).original)
                except SdkError as failure:
                    assert failure.diagnostic.code == code, failure
                else:
                    raise AssertionError(f"Visit edit must refuse {suffix} Region automation")
        if label == "stereo-bus-three-post":
            shared = json.loads(encode(production))
            target = next(channel for channel in shared["channels"] if channel["id"] == "key-target")
            shared["channels"].append({**target, "id": "second-target", "deviceIds": ["second-comp"]})
            shared["devices"].append({**shared["devices"][0], "id": "second-comp"})
            shared["sidechainConnections"].append({**shared["sidechainConnections"][0], "id": "second-key",
                                                   "targetDeviceId": "second-comp", "tapPoint": "preFader"})
            shared_bytes = write_with_production(members.copy(), json.loads(encode(manifest)), shared)
            shared_view = inspect_edition_ostfp(shared_bytes, LIMITS)
            shared_after = clear(shared_view.original)
            reopened = inspect_edition_ostfp(shared_after.copy_bytes(), LIMITS)
            assert reopened.inspect_production_sidechain("second-key").tap_point == "preFader"
            assert reopened.inspect_production_sidechain("second-key").source_channel_id == "key-bus"
            assert reopened.inspect_production_sidechain("room-key").tap_point == "postFader"
            (directory / "visit-sidechain-stereo-bus-three-shared.ostfp").write_bytes(shared_bytes)
            (directory / "visit-sidechain-stereo-bus-three-shared-cleared.ostfp").write_bytes(shared_after.copy_bytes())
            expanded = json.loads(encode(production))
            extra_track = next(channel for channel in expanded["channels"] if channel["id"] == "third-track")
            expanded["channels"].extend({**extra_track, "id": f"budget-input-{index}"} for index in range(256))
            over_budget = write_with_production(members.copy(), json.loads(encode(manifest)), expanded)
            (directory / "visit-sidechain-stereo-bus-three-budget.ostfp").write_bytes(over_budget)
            try:
                clear(inspect_edition_ostfp(over_budget, LIMITS).original)
            except SdkError as failure:
                assert failure.diagnostic.code == "SDK.RESOURCE_LIMIT" and "routing check limit" in str(failure), failure
            else:
                raise AssertionError("Direct Bus inputs must count against the Visit routing budget")
        if label == "stereo-bus-pan-clip-post":
            dsp_path = "companions/dsp.json"
            changed = members.copy()
            dsp = json.loads(changed[dsp_path])
            next(graph for graph in dsp["graphs"] if graph["id"] == "bus-mix-clip")["nodes"][0]["algorithm"] = "tanh"
            changed[dsp_path] = encode(dsp)
            unrelated = json.loads(encode(production))
            key_bus = next(channel for channel in unrelated["channels"] if channel["id"] == detector_source)
            unrelated["channels"].append({**key_bus, "id": "unrelated-bus", "deviceIds": ["bus-mix-clip"]})
            key_bus["deviceIds"] = []
            for variant, test_members, test_production, message in (
                ("tanh", changed, production, "detector source effects"),
                ("unrelated", members.copy(), unrelated, "Audio Tracks or detector Buses"),
            ):
                unsupported = write_with_production(test_members, json.loads(encode(manifest)), test_production)
                (directory / f"visit-sidechain-stereo-bus-pan-clip-{variant}.ostfp").write_bytes(unsupported)
                try:
                    clear(inspect_edition_ostfp(unsupported, LIMITS).original)
                except SdkError as failure:
                    assert failure.diagnostic.code == "SDK.UNSUPPORTED_FORMAT" and message in str(failure), (variant, failure)
                else:
                    raise AssertionError(f"Visit editing must reject the {variant} Bus effect")
        if label == "stereo-bus-input-fir-post":
            for variant, code in (("unbound", "SDK.UNRESOLVED_RESOURCE"), ("budget", "SDK.RESOURCE_LIMIT")):
                test_members = members.copy()
                test_manifest = json.loads(encode(manifest))
                test_production = json.loads(encode(production))
                if variant == "unbound":
                    test_manifest["bindings"] = [row for row in test_manifest["bindings"] if row["resourceId"] != wav_kernel_id]
                else:
                    dsp_path = "companions/dsp.json"
                    dsp = json.loads(test_members[dsp_path])
                    graph = next(row for row in dsp["graphs"] if row["id"] == input_effect)
                    graph["nodes"][0]["kernel"]["frameCount"] = 256
                    test_members[dsp_path] = encode(dsp)
                    set_kernel_wave(test_members, test_manifest, test_production, kernel_wave(channels=2, padding=254))
                    next(asset for asset in test_production["assets"] if asset["id"] == wav_kernel_id)["frameCount"] = 258
                candidate = write_with_production(test_members, test_manifest, test_production)
                (directory / f"visit-sidechain-stereo-bus-input-fir-{variant}.ostfp").write_bytes(candidate)
                try:
                    clear(inspect_edition_ostfp(candidate, LIMITS).original)
                except SdkError as failure:
                    assert failure.diagnostic.code == code, (variant, failure)
                    if variant == "budget":
                        assert "DSP dependency" in str(failure)
                else:
                    raise AssertionError(f"Visit editing must reject the {variant} detector input FIR")
        if label == "stereo-bus-input-clip-post":
            dsp_path = "companions/dsp.json"
            unsupported_members = dict(members)
            changed_dsp = json.loads(members[dsp_path])
            next(graph for graph in changed_dsp["graphs"] if graph["id"] == "bus-input-clip")["nodes"][0]["algorithm"] = "tanh"
            unsupported_members[dsp_path] = encode(changed_dsp)
            unsupported = write_with_production(unsupported_members, json.loads(encode(manifest)), production)
            (directory / "visit-sidechain-stereo-bus-input-tanh.ostfp").write_bytes(unsupported)
            try:
                clear(inspect_edition_ostfp(unsupported, LIMITS).original)
            except SdkError as failure:
                assert failure.diagnostic.code == "SDK.UNSUPPORTED_FORMAT" and "detector source effects" in str(failure), failure
            else:
                raise AssertionError("Visit editing must reject an unsupported detector input effect")
        if label == "stereo-bus-pan-linear-post":
            target_automation = json.loads(encode(production))
            target_automation["automation"][1]["target"]["channelId"] = "key-target"
            unsupported = write_with_production(dict(members), json.loads(encode(manifest)), target_automation)
            (directory / "visit-sidechain-stereo-bus-automated-target.ostfp").write_bytes(unsupported)
            try:
                clear(inspect_edition_ostfp(unsupported, LIMITS).original)
            except SdkError as failure:
                assert failure.diagnostic.code == "SDK.UNSUPPORTED_FORMAT" and "gain, pan, and mute" in str(failure), failure
            else:
                raise AssertionError("Visit editing must refuse automation on the compressor's output track")
        if label == "stereo-bus-alternate":
            missing_input = json.loads(encode(production))
            missing_input["channels"].append({**next(channel for channel in missing_input["channels"] if channel["id"] == "key-bus"),
                                       "id": "nested-bus", "outputChannelId": "key-bus"})
            next(channel for channel in missing_input["channels"] if channel["id"] == "take-track")["outputChannelId"] = "nested-bus"
            unsupported = write_with_production(dict(members), json.loads(encode(manifest)), missing_input)
            (directory / "visit-sidechain-stereo-bus-nested.ostfp").write_bytes(unsupported)
            try:
                clear(inspect_edition_ostfp(unsupported, LIMITS).original)
            except SdkError as failure:
                assert failure.diagnostic.code == "SDK.UNSUPPORTED_FORMAT" and "two audio routes" in str(failure), failure
            else:
                raise AssertionError("Visit editing must refuse a nested Bus detector input")
        if bound_fir:
            assert view.resolve_resource("companions/dsp.json", "dspResource", coefficients_id).copy_bytes() == coefficients
        if wav_fir:
            assert view.resolve_resource(PRODUCTION, "productionAsset", wav_kernel_id).copy_bytes() == kernel_wave(channels=kernel_channels)
        if cleared_override:
            before = inspect_edition_ostfp(original.copy_bytes(), LIMITS)
            expected_production = json.loads(before.read_member(PRODUCTION).copy_bytes())
            expected_production["audioTakeGroups"][0]["visitSelections"] = []
            assert json.loads(view.read_member(PRODUCTION).copy_bytes()) == expected_production
            old_digest = before.read_member(PRODUCTION).identify().sha256.encode()
            new_digest = view.read_member(PRODUCTION).identify().sha256.encode()
            for path in view.member_paths:
                if path in {"manifest.json", PRODUCTION}:
                    continue
                expected = before.read_member(path).copy_bytes()
                if path in {"companions/dsp.json", "companions/expression.json"}:
                    expected = expected.replace(old_digest, new_digest)
                assert view.read_member(path).copy_bytes() == expected, path
        route = view.inspect_production_sidechain("room-key")
        assert route.source_pan == (bus_pan if bus else source_pan)
        assert view.inspect_production_sidechains("key-comp") == (route,)
        assert (route.source_channel_id, route.target_channel_id, route.target_device_id, route.target_port_id) == (
            detector_source, "key-target", "key-comp", "detector")
        assert (route.tap_point, route.follow_mute, route.source_muted, route.enabled, route.source_channels) == (
            tap, follow, bus_muted if bus else muted, enabled, detector_width)
        if send_input:
            saved = json.loads(view.read_member(PRODUCTION).copy_bytes())
            room_send, = next(row for row in saved["channels"] if row["id"] == "room-track")["sends"]
            assert (room_send["gainDb"], room_send["preFader"], room_send["enabled"]) == (half_gain_db, send_pre, send_enabled)
        device = next(device for device in view.portable_device_dependencies if device.device_id == "key-comp")
        assert (device.graph_id, device.status, device.routing.slot_status) == ("key-comp", "mapped", "mapped")
        port, = device.routing.sidechains
        assert (port.id, port.status) == ("room-key", "mapped" if enabled else "disabled")
        segments = []
        take_segments = []
        third_segments = []
        frame_pan = []
        frame_gain = []
        detector_gates = []
        inner_mutes = []
        third_region_gains = []
        elapsed = 0
        boundaries = [0, 375, 625, 875] if contiguous_send else [0, 375, 875, 1375]
        for visit_id in ("fade-cut", "fade-repeat"):
            visit = view.inspect_audio_visit("fade-plan", visit_id, 512)
            if cleared_override:
                group, = visit.groups
                assert (group.comp_id, group.source) == ("room-comp", "saved")
            spans = [(segment.source_start_tick, segment.source_end_tick, segment.visit_start_tick, index)
                     for index, segment in enumerate(visit.segments)]
            if contiguous:
                duration = 3 if contiguous_send else 2
                assert spans == [(0, duration, 0, 0)]
                # Query automation points inside a single saved Visit segment.
                spans = [(tick, tick + 1, tick, 0) for tick in range(duration)]
            for index, (start_tick, end_tick, visit_tick, segment_index) in enumerate(spans):
                point = view.inspect_visit_playback("fade-plan", visit_id, visit_tick, 512)
                if contiguous:
                    assert point.playback.source_tick == start_tick
                if automated_pan and not linear:
                    values = {value.parameter: value for value in view.inspect_production_automation(point.playback.source_tick)}
                    value = values["pan"]
                    expected_pan = 0.5 if index == 0 else -0.5
                    assert (point.playback.source_tick, value.value, value.source) == (2 * index, expected_pan, "static" if index == 0 else "held")
                    assert value.target_id == control_channel and value.parameter == "pan"
                    end = elapsed + boundaries[end_tick] - boundaries[start_tick]
                    count = (end + 15) // 16 - (elapsed + 15) // 16
                    frame_pan.extend([value.value] * count)
                    if automated_gain:
                        fader = values["gainDb"]
                        assert fader.target_id == control_channel
                        assert (fader.value, fader.source) == ((half_gain_db, "static") if index == 0 else (0, "held"))
                        frame_gain.extend([fader.value] * count)
                    elapsed = end
                edge, = (edge for edge in point.playback.routing.edges if edge.id == "room-key")
                effective_bus_mute = index > 0 if bus_mute_automated else bus_muted
                effective_room_mute = (index == 1 if simultaneous_send else index > 0) if track_mute_automated else muted
                if track_mute_automated:
                    lane, = (lane for lane in view.inspect_production_automation(point.playback.source_tick)
                             if lane.target_kind == "channel" and lane.target_id == "room-track" and lane.parameter == "mute")
                    assert (lane.target_id, lane.parameter, lane.value, lane.source) == (
                        "room-track", "mute", effective_room_mute, ("point" if contiguous else "held") if index else "static")
                effective_inner_mute = index > 0 if inner_mute_automated else inner_muted
                if inner_mute_automated:
                    lane, = view.inspect_production_automation(point.playback.source_tick)
                    assert (lane.target_id, lane.parameter, lane.value, lane.source) == (
                        "inner-bus", "mute", effective_inner_mute, "held" if index else "static")
                    end = elapsed + boundaries[end_tick] - boundaries[start_tick]
                    inner_mutes.extend([effective_inner_mute] * ((end + 15) // 16 - (elapsed + 15) // 16))
                    elapsed = end
                gate = expected_gate
                if bus_mute_automated:
                    lane, = view.inspect_production_automation(point.playback.source_tick)
                    assert (lane.target_id, lane.parameter, lane.value, lane.source) == (
                        detector_source, "mute", effective_bus_mute, "held" if index else "static")
                if detector_mute_automated:
                    detector_muted = effective_bus_mute if bus else effective_room_mute
                    gate = "muted" if detector_muted and follow else "passes"
                    end = elapsed + boundaries[end_tick] - boundaries[start_tick]
                    detector_gates.extend([gate == "passes"] * ((end + 15) // 16 - (elapsed + 15) // 16))
                    elapsed = end
                assert (edge.gate, edge.tap_point) == (gate, tap)
                master_path = point.playback.routing.master_path_channel_ids
                assert ("room-track" in master_path) is not (effective_room_mute or effective_bus_mute or effective_inner_mute)
                selected = {row.region_id for row in visit.slices if row.segment_index == segment_index
                            and row.region_id in {"room-region", "alternate-room-output"}}
                expected_region = "room-region" if visit_id == "fade-cut" or comp == "room-comp" else "alternate-room-output" if comp is not None else None
                assert selected == ({expected_region} if expected_region else set())
                room_gate = "passes" if detector_mute_automated else edge.gate
                interval = (start_tick, end_tick)
                if bus:
                    mix_bus = "inner-bus" if nested else detector_source
                    inputs = {row.source_channel_id: row.gate for row in point.playback.routing.edges
                              if row.kind == "output" and row.target_channel_id == mix_bus}
                    expected_inputs = {"take-track": "muted" if take_muted else "passes", "room-track": "muted" if effective_room_mute else "passes"}
                    if three_inputs:
                        if nested:
                            outer_inputs = {row.source_channel_id: row.gate for row in point.playback.routing.edges
                                            if row.kind == "output" and row.target_channel_id == detector_source}
                            assert outer_inputs == {"inner-bus": "muted" if effective_inner_mute else "passes", "third-track": "passes"}
                        else:
                            expected_inputs["third-track"] = "muted" if third_muted else "passes"
                        assert ("third-track" in master_path) is not (third_muted or effective_bus_mute)
                        assert any(row.segment_index == segment_index and row.region_id == "third-region" for row in visit.slices)
                        third_region_muted = third_muted
                        if third_automated:
                            gain, mute = view.inspect_production_automation(point.playback.source_tick)
                            assert (gain.target_kind, gain.target_id, gain.parameter, gain.value, gain.source) == (
                                "audioRegion", "third-region", "gainDb", half_gain_db, "held" if index else "point")
                            assert (mute.target_id, mute.parameter, mute.value, mute.source) == (
                                "third-region", "mute", index > 0, "held" if index else "static")
                            region = next(row for row in point.playback.regions if row.id == "third-region")
                            assert (region.selection, region.region_muted, region.channel_muted, region.status) == (
                                "ordinary", mute.value, False, "not-required" if mute.value else "bound")
                            third_region_muted = mute.value
                            end = elapsed + boundaries[end_tick] - boundaries[start_tick]
                            third_region_gains.extend([10 ** (gain.value / 20)] * ((end + 15) // 16 - (elapsed + 15) // 16))
                            elapsed = end
                        third_segments.append((*interval, set() if third_region_muted else {"third-region"}))
                    if send_input:
                        expected_inputs.pop("room-track")
                        send, = (row for row in point.playback.routing.edges if row.id == "room-send")
                        send_active = index > 0 if send_automated or simultaneous_send else send_enabled
                        room_gate = "disabled" if not send_active else "muted" if effective_room_mute else "passes"
                        if send_automated or simultaneous_send:
                            enable, = (lane for lane in view.inspect_production_automation(point.playback.source_tick)
                                       if lane.target_id == "room-send" and lane.parameter == "enabled")
                            enable_source = "point" if simultaneous_send and index == 1 else "held" if send_active else "static"
                            assert (enable.value, enable.source) == (send_active, enable_source)
                        assert (send.kind, send.source_channel_id, send.target_channel_id, send.gate, send.tap_point) == (
                            "send", "room-track", detector_source, room_gate, "preFader" if send_pre else "postFader")
                        main_output, = (row for row in point.playback.routing.edges
                                        if row.kind == "output" and row.source_channel_id == "room-track")
                        assert (main_output.target_channel_id, main_output.gate) == ("master", "muted" if effective_room_mute else "passes")
                    else:
                        room_gate = inputs["room-track"]
                    assert inputs == expected_inputs
                    assert ("key-bus" in master_path) is not effective_bus_mute
                    assert ("take-track" in master_path) is not (effective_bus_mute or effective_inner_mute or take_muted)
                    assert any(row.segment_index == segment_index and row.region_id == "take-region" for row in visit.slices)
                    take_segments.append((*interval, set() if take_muted else {"take-region"}))
                detector_regions = {"take-region"} if region_fir else selected
                if region_fir:
                    region = next(row for row in point.playback.regions if row.id == "take-region")
                    assert (region.channel_id, region.selection, region.region_muted, region.status) == (
                        detector_source, "ordinary", False, "bound")
                if layered_regions:
                    layer = next(row for row in point.playback.regions if row.id == "fit-layer-region")
                    layer_muted = mute_fit_layer and index > 0
                    assert (layer.channel_id, layer.selection, layer.region_muted, layer.channel_muted, layer.status) == (
                        detector_source, "ordinary", layer_muted, False, "not-required" if layer_muted else "bound")
                    if mute_fit_layer:
                        lane, = view.inspect_production_automation(point.playback.source_tick)
                        assert (lane.target_id, lane.parameter, lane.value, lane.source) == (
                            "fit-layer-region", "mute", layer_muted, "held" if index else "static")
                    if not layer_muted:
                        detector_regions.add("fit-layer-region")
                segments.append((*interval, detector_regions if room_gate == "passes" else set()))
        if third_automated:
            outside = view.inspect_production_automation(3)
            assert [(lane.source, lane.value) for lane in outside] == [("outside-region", None)] * 2
            assert len(third_region_gains) == 110
        source_ticks = [] if linear or send_automated or contiguous or region_fir_linear else None
        mix_source = detector_source if region_fir else "room-track"
        mixed, scale = mix_faded_overlap(view, boundaries, segments, channel_id=mix_source, source_ticks=source_ticks)
        if contiguous:
            for before, after in ((23, 24), (78, 79)):
                assert source_ticks[before] < 1 <= source_ticks[after]
            assert source_ticks[54] >= 1 > source_ticks[55]
            if contiguous_send:
                for before, after in ((39, 40), (93, 94)):
                    assert source_ticks[before] < 2 <= source_ticks[after]
        if linear:
            controls = [{value.parameter: value for value in view.inspect_production_automation(tick)} for tick in range(4)]
            if linear_boundaries:
                assert (controls[0]["pan"].source, controls[1]["pan"].source) == ("static", "point")
                assert (controls[2]["gainDb"].source, controls[3]["gainDb"].source) == ("point", "held")
            for source_tick in source_ticks:
                left = floor(source_tick)
                fraction = source_tick - left
                if linear_boundaries:
                    expected_pan = 0.5 if source_tick < 1 else -0.75 + (source_tick - 1) * 0.5
                    expected_fader = half_gain_db * (1 - min(source_tick, 2) / 2)
                else:
                    expected_pan = 0.5 - source_tick / 3
                    expected_fader = half_gain_db * (1 - source_tick / 3)
                for kind, target, expected_value in (("pan", frame_pan, expected_pan), ("gainDb", frame_gain, expected_fader)):
                    entry = controls[left][kind]
                    assert entry.target_id == control_channel
                    value = entry.value
                    if entry.source in ("point", "linear"):
                        value += (controls[left + 1][kind].value - value) * fraction
                    assert abs(value - expected_value) <= 1e-14
                    target.append(value)
            assert source_ticks[0] == 0 < source_ticks[55] < 1
            assert 2 < source_ticks[24] < 3 and 2 < source_ticks[79] < 3
        route_gain = 10 ** (route.gain_db / 20)
        gains = [route_gain] * 110
        if route.tap_point == "postFader":
            gain_values = frame_gain if automated_gain and not (input_automated or inner_automated) else [route.source_gain_db] * 110
            gains = [route_gain * 10 ** (gain_db / 20) for gain_db in gain_values]
        dry = tuple(sample / (scale * 32768) for frame in mixed for sample in frame[:detector_width])
        if bus:
            take, take_scale = mix_faded_overlap(view, boundaries, take_segments, channel_id="take-track")
            assert take_scale == scale and len(take) == len(mixed)
            if downmix:
                coefficient = 0.7071067811865476 if power_downmix else 0.5
                take = [((left + right) * coefficient,) for left, right in take]
            if three_inputs:
                third, third_scale = mix_faded_overlap(view, boundaries, third_segments, channel_id="third-track")
                assert third_scale == scale and len(third) == len(take)
                if third_automated:
                    third = [(left * gain, right * gain) for (left, right), gain in zip(third, third_region_gains, strict=True)]
                if not nested:
                    take = [(left, right + third_frame[1] / 2) for (left, right), third_frame in zip(take, third)]
            input_balance = [(0.5, 0.5)] * 110
            if power_pan:
                centered_gain = 0.5 * 0.7071067811865476
                input_balance = [(centered_gain, centered_gain)] * 110
            if send_input and not send_pre:
                input_balance = [(0.125, 0.25)] * 110
            if send_automated:
                controls = [next(lane for lane in view.inspect_production_automation(tick)
                                 if lane.target_id == "room-send" and lane.parameter == "gainDb") for tick in range(4)]
                input_balance = []
                for source_tick in source_ticks:
                    left = floor(source_tick)
                    control = controls[left]
                    db = control.value
                    if send_linear and control.source in {"point", "linear"}:
                        db += (controls[left + 1].value - db) * (source_tick - left)
                    expected_db = half_gain_db * (1 - source_tick / 3) if send_linear else half_gain_db if source_tick < 1 else 0
                    assert abs(db - expected_db) <= 1e-14
                    send_gain = 10 ** (db / 20)
                    input_balance.append((0.25 * send_gain, 0.5 * send_gain))
            if input_automated:
                input_gains = [10 ** (db / 20) for db in frame_gain]
                input_balance = [(gain * (1 - max(0, pan)), gain * (1 + min(0, pan)))
                                 for pan, gain in zip(frame_pan, input_gains)]
            dry = tuple((room_sample * input_balance[frame][channel] + take_sample) / (scale * 32768)
                        for frame, (room_frame, take_frame) in enumerate(zip(mixed, take))
                        for channel, (room_sample, take_sample) in enumerate(zip(room_frame[:channels], take_frame[:channels]))) if expected_gate == "passes" else (0,) * (110 * channels)
            if nested:
                slot, = view.inspect_production_device_chain("inner-bus")
                assert (slot.device_id, slot.enabled, slot.bypass) == ("inner-clip", True, False)
                inner = render_portable_dsp_serial(view, "inner-clip", struct.pack("<220d", *dry), render_options)
                assert inner["status"] == "complete" and inner["completedFrames"] == 110
                filtered = struct.unpack("<220d", inner["output"].copy_bytes())
                assert filtered == tuple(max(-1 / 64, min(1 / 64, sample)) for sample in dry)
                inner_balance = [(0.5, 0.25)] * 110
                if inner_automated:
                    inner_gains = [10 ** (db / 20) for db in frame_gain]
                    inner_balance = [(gain * (1 - max(0, pan)), gain * (1 + min(0, pan)))
                                     for pan, gain in zip(frame_pan, inner_gains)]
                if not inner_mute_automated:
                    inner_mutes = [inner_muted] * 110
                assert len(inner_mutes) == 110
                dry = tuple((0 if inner_mutes[index // 2] else sample * inner_balance[index // 2][index % 2]) +
                            (third[index // 2][1] / (2 * scale * 32768) if index % 2 else 0)
                            for index, sample in enumerate(filtered))
            if input_order:
                slots = view.inspect_production_device_chain("room-track")
                assert [(slot.device_id, slot.enabled, slot.bypass) for slot in slots] == [
                    (device_id, True, device_id == input_bypass) for device_id in input_order]
                scale_f64 = scale * 32768
                room_dry = tuple(sample / scale_f64 for frame in mixed for sample in frame)
                processed = room_dry
                for slot in slots:
                    if slot.bypass:
                        continue
                    input_options = {**render_options, "maxDelaySamples": 4} if input_fir else render_options
                    room_dsp = render_portable_dsp_serial(view, slot.device_id, struct.pack("<220d", *processed), input_options)
                    assert room_dsp["status"] == "complete" and room_dsp["completedFrames"] == 110
                    if input_fir:
                        previous = (0, 0) + processed[:-2]
                        expected = tuple(sample * fir_taps[index % 2][0] + previous[index] * fir_taps[index % 2][1]
                                         for index, sample in enumerate(processed))
                        for frame in (24, 55):
                            for ch in (0, 1):
                                assert expected[2 * frame + ch] != processed[2 * frame + ch] * fir_taps[ch][0]
                    elif slot.device_id == "bus-input-gain":
                        expected = tuple(sample * 4 for sample in processed)
                    else:
                        expected = tuple(max(-1 / 128, min(1 / 128, sample)) for sample in processed)
                    processed = struct.unpack("<220d", room_dsp["output"].copy_bytes())
                    assert processed == expected
                if any(not slot.bypass for slot in slots):
                    dry = tuple(processed[frame * 2 + ch] * input_balance[frame][ch] + take[frame][ch] / scale_f64
                                for frame in range(110) for ch in range(2))
        wet = dry
        if region_fir_linear:
            controls = [view.inspect_production_automation(tick)[0] for tick in range(4)]
            assert [(lane.target_kind, lane.target_id, lane.source, lane.value) for lane in controls] == [
                ("audioRegion", "take-region", "point", half_gain_db),
                ("audioRegion", "take-region", "linear", half_gain_db / 2),
                ("audioRegion", "take-region", "point", 0),
                ("audioRegion", "take-region", "outside-region", None),
            ]
            assert all(row.id != "take-region" for row in view.inspect_playback_at(3).regions)
            assert 0 < source_ticks[55] < 1 and 2 < source_ticks[24] < 3
            region_gains = []
            for position in source_ticks:
                left = floor(position)
                db = controls[left].value
                if left < 2:
                    db += (controls[left + 1].value - db) * (position - left)
                assert abs(db - half_gain_db * (1 - min(position, 2) / 2)) <= 1e-14
                region_gains.append(10 ** (db / 20))
            wet = tuple(sample * region_gains[index // channels] for index, sample in enumerate(dry))
        slots = view.inspect_production_device_chain(route.source_channel_id)
        assert [(slot.device_id, slot.enabled, slot.bypass) for slot in slots] == [
            (device_id, True, device_id == bypassed) for device_id in (["bus-mix-clip"] if bus_clip else source_order)]
        for slot in slots:
            if slot.bypass:
                continue
            source_device = next(device for device in view.portable_device_dependencies if device.device_id == slot.device_id)
            assert source_device.status == "mapped"
            source_options = {**render_options, "maxDelaySamples": 2 * channels} if fir else render_options
            source_result = render_portable_dsp_serial(view, source_device.graph_id, struct.pack(f"<{len(wet)}d", *wet), source_options)
            assert source_result["status"] == "complete" and source_result["completedFrames"] == 110
            actual = struct.unpack(f"<{len(wet)}d", source_result["output"].copy_bytes())
            if slot.device_id == "source-fir":
                previous = (0,) * channels + wet[:-channels]
                filtered = []
                for index, (sample, last) in enumerate(zip(wet, previous)):
                    now, lag = fir_taps[index % channels]
                    filtered.append(sample * now + last * lag)
                expected = tuple(filtered)
                for frame in (24, 55):
                    for channel in range(channels):
                        index = frame * channels + channel
                        assert expected[index] != wet[index] * fir_taps[channel][0]
                if region_fir_linear:
                    for frame in (2, 24, 55, 79):
                        for channel in range(channels):
                            index = frame * channels + channel
                            now, lag = fir_taps[channel]
                            post_effect = (dry[index] * now + dry[index - channels] * lag) * region_gains[frame]
                            assert abs(expected[index] - post_effect) > 1e-9, (label, frame, channel, expected[index], post_effect)
            elif slot.device_id == "source-gain":
                expected = tuple(sample * 4 for sample in wet)
            else:
                ceiling = 1 / 64 if bus_clip else 0.25
                expected = tuple(max(-ceiling, min(ceiling, sample)) for sample in wet)
            assert actual == expected
            wet = actual
        # The reference hosts use linear stereo balance. Production leaves the pan law to the host.
        balances = [(1, 1)] * 110
        if detector_width == 2 and route.tap_point == "postFader":
            pan_values = frame_pan if automated_pan and not (input_automated or inner_automated) else [route.source_pan] * 110
            balances = [(1 - max(0, pan), 1 + min(0, pan)) for pan in pan_values]
        if detector_mute_automated:
            assert len(detector_gates) == 110
            wet = [sample if detector_gates[index // channels] else 0 for index, sample in enumerate(wet)]
        samples = tuple(sample * gains[index // detector_width] * balances[index // detector_width][index % detector_width]
                        for index, sample in enumerate(wet))
        assert len(mixed) == 110
        results[label] = samples
        (directory / f"visit-sidechain-{label}.ostfp").write_bytes(archive)
        key = struct.pack(f"<{len(samples)}d", *samples)
        (directory / f"visit-sidechain-{label}.f64").write_bytes(key)
        options = {**render_options, "sidechain": {"portId": "detector", "inputF64le": key}}
        result = render_portable_dsp_serial(view, "key-comp", main, options)
        assert result["status"] == "complete" and result["completedFrames"] == 110
        assert result["sidechainIdentity"] == {"portId": "detector", "sha256": digest(key), "byteLength": len(key)}
        peaks = (max(map(abs, samples[index:index + detector_width])) for index in range(0, len(samples), detector_width))
        release = exp(-1 / release_frames) if release_frames else 0
        envelope = 0
        expected = []
        for peak in peaks:
            envelope = peak + release * max(0, envelope - peak)
            gain = 10 ** (-0.75 * max(0, 20 * log10(max(envelope, 1e-20)) - threshold_db) / 20)
            expected.extend(sample * gain for sample in main_frame)
        output = result["output"].copy_bytes()
        rendered[label] = struct.unpack(f"<{110 * channels}d", output)
        assert all(abs(actual - predict) <= 1e-14 for actual, predict in zip(rendered[label], expected))
        (directory / f"visit-sidechain-{label}-rendered.f64").write_bytes(output)
        if label == "stereo-mono-key-release-silent-repeat":
            assert samples[55:] == (0,) * 55 and rendered[label][110] < main_frame[0]
            assert all(left <= right for left, right in zip(rendered[label][110:-2:2], rendered[label][112::2]))
            assert rendered[label][-2:] == main_frame
            restarted = render_portable_dsp_serial(view, "key-comp", main[110 * 8:], {
                **render_options, "sidechain": {"portId": "detector", "inputF64le": key[55 * 8:]},
            })
            assert restarted["status"] == "complete" and restarted["completedFrames"] == 55
            assert restarted["output"].copy_bytes() == main[110 * 8:]
        if label == "pre-ignore-mute":
            absent = render_portable_dsp_serial(view, "key-comp", main, render_options)
            assert absent["output"].copy_bytes() == main and "sidechainIdentity" not in absent
            for port_id, payload in (("wrong", key), ("detector", key[:-8])):
                try:
                    render_portable_dsp_serial(view, "key-comp", main,
                                               {**render_options, "sidechain": {"portId": port_id, "inputF64le": payload}})
                except SdkError as failure:
                    assert failure.diagnostic.code == "SDK.INVALID_ARGUMENT", failure
                else:
                    raise AssertionError("An incorrectly supplied detector stream should be refused")
            nonfinite = bytearray(key)
            struct.pack_into("<d", nonfinite, 55 * 8, float("inf"))
            bad = render_portable_dsp_serial(view, "key-comp", main,
                                             {**render_options, "sidechain": {"portId": "detector", "inputF64le": nonfinite}})
            assert bad["status"] == "partial" and bad["failure"] == {"frame": 55, "channel": 0, "nodeId": "filter"}
            assert bad["output"].copy_bytes() == output[:55 * 8]
            dsp_path = "companions/dsp.json"
            dsp = json.loads(members[dsp_path])
            dsp["graphs"][0]["inputs"][1]["required"] = True
            dsp["graphs"][0]["tailFrames"] = 1
            members[dsp_path] = encode(dsp)
            next(doc for doc in manifest["documents"] if doc["path"] == dsp_path)["sha256"] = digest(members[dsp_path])
            members["manifest.json"] = encode(manifest)
            required = write_fixture_package(members)
            (directory / "visit-sidechain-required.ostfp").write_bytes(required)
            production["sidechainConnections"][0]["enabled"] = False
            disconnected = write_with_production(members, manifest, production)
            (directory / "visit-sidechain-disconnected.ostfp").write_bytes(disconnected)
            try:
                clear(ByteSequence.capture(disconnected, LIMITS.max_archive_bytes))
            except SdkError as failure:
                assert failure.diagnostic.code == "SDK.UNRESOLVED_RESOURCE", failure
            else:
                raise AssertionError("Visit editing must refuse a disconnected required detector")
            try:
                render_portable_dsp_serial(inspect_edition_ostfp(required, LIMITS), "key-comp", main, render_options)
            except SdkError as failure:
                assert failure.diagnostic.code == "SDK.UNRESOLVED_RESOURCE", failure
            else:
                raise AssertionError("A missing required detector stream should be refused")
            tailed = render_portable_dsp_serial(inspect_edition_ostfp(required, LIMITS), "key-comp", main,
                                               {**options, "includeTail": True, "maxFrames": 111, "maxNodeSamples": 222})
            assert tailed["status"] == "complete" and tailed["completedFrames"] == 111
            assert tailed["output"].copy_bytes() == output + bytes(8)
            try:
                render_portable_dsp_serial(view, "key-comp", main, {**options, "maxNodeSamples": 219})
            except SdkError as failure:
                assert failure.diagnostic.code == "SDK.RESOURCE_LIMIT", failure
            else:
                raise AssertionError("The detector read must count against the work limit")
        if label == "stereo-original":
            production["channels"].append({**room, "id": "mono-key", "audioChannels": 1})
            production["sidechainConnections"][0]["sourceChannelId"] = "mono-key"
            mismatch = write_with_production(members, manifest, production)
            (directory / "visit-sidechain-stereo-mismatch.ostfp").write_bytes(mismatch)
            mismatch_view = inspect_edition_ostfp(mismatch, LIMITS)
            assert mismatch_view.portable_device_dependencies[0].routing.sidechains[0].status == "width-mismatch"
            try:
                clear(mismatch_view.original)
            except SdkError as failure:
                assert failure.diagnostic.code == "SDK.UNSUPPORTED_FORMAT", failure
            else:
                raise AssertionError("Visit editing must refuse a mono source for a stereo detector")
        if label == "insert-pre":
            dsp_path = "companions/dsp.json"
            dsp = json.loads(members[dsp_path])
            source_graph = next(graph for graph in dsp["graphs"] if graph["id"] == "source-gain")
            source_graph["nodes"] = [{"id": "filter", "kind": "saturator", "channels": 1, "algorithm": "tanh",
                                      "drive": 1, "ceiling": 0.25, "mix": 1}]
            members[dsp_path] = encode(dsp)
            unsupported = write_with_production(members, manifest, production)
            (directory / "visit-sidechain-insert-unsupported.ostfp").write_bytes(unsupported)
            try:
                clear(inspect_edition_ostfp(unsupported, LIMITS).original)
            except SdkError as failure:
                assert failure.diagnostic.code == "SDK.UNSUPPORTED_FORMAT" and "detector source effects" in str(failure), failure
            else:
                raise AssertionError("Visit editing must refuse a tanh detector source effect")
        if label == "fir-post":
            dsp_path = "companions/dsp.json"
            dsp = json.loads(members[dsp_path])
            source_graph = next(graph for graph in dsp["graphs"] if graph["id"] == "source-fir")
            source_graph["nodes"][0]["kernel"]["coefficients"] = [1] * 512
            members[dsp_path] = encode(dsp)
            over_budget = write_with_production(members, manifest, production)
            (directory / "visit-sidechain-fir-budget.ostfp").write_bytes(over_budget)
            try:
                clear(inspect_edition_ostfp(over_budget, LIMITS).original)
            except SdkError as failure:
                assert failure.diagnostic.code == "SDK.RESOURCE_LIMIT" and "DSP dependency" in str(failure), failure
            else:
                raise AssertionError("The inline FIR coefficients must count against the Visit dependency budget")
        if label == "fir-resource-post":
            dsp_path = "companions/dsp.json"
            for case, code in (("unbound", "SDK.UNRESOLVED_RESOURCE"), ("count-mismatch", "SDK.INVALID_STRUCTURE"),
                               ("nonfinite", "SDK.INVALID_STRUCTURE")):
                broken_members = members.copy()
                broken_manifest = json.loads(members["manifest.json"])
                dsp = json.loads(members[dsp_path])
                if case == "unbound":
                    broken_manifest["bindings"] = [binding for binding in broken_manifest["bindings"] if binding["resourceId"] != coefficients_id]
                elif case == "count-mismatch":
                    source_graph = next(graph for graph in dsp["graphs"] if graph["id"] == "source-fir")
                    source_graph["nodes"][0]["kernel"]["coefficientCount"] = 3
                else:
                    broken_members[coefficients_path] = struct.pack("<2d", 1, float("nan"))
                    sha256 = digest(broken_members[coefficients_path])
                    next(row for row in dsp["resources"] if row["id"] == coefficients_id)["sha256"] = sha256
                    next(row for row in broken_manifest["assets"] if row["id"] == coefficients_id)["sha256"] = sha256
                broken_members[dsp_path] = encode(dsp)
                broken = write_with_production(broken_members, broken_manifest, production)
                (directory / f"visit-sidechain-fir-resource-{case}.ostfp").write_bytes(broken)
                view = inspect_edition_ostfp(broken, LIMITS)
                assert view.read_member(coefficients_path).byte_length == 16
                try:
                    clear(view.original)
                except SdkError as failure:
                    assert failure.diagnostic.code == code, (case, failure)
                else:
                    raise AssertionError(f"Visit editing must refuse the {case} coefficient resource")
        if label == "fir-wav-post":
            dsp_path = "companions/dsp.json"
            for case in ("range", "sample-rate", "width"):
                broken_members = members.copy()
                broken_manifest = json.loads(members["manifest.json"])
                broken_production = json.loads(members[PRODUCTION])
                if case == "range":
                    dsp = json.loads(members[dsp_path])
                    source_graph = next(graph for graph in dsp["graphs"] if graph["id"] == "source-fir")
                    source_graph["nodes"][0]["kernel"]["startFrame"] = 3
                    broken_members[dsp_path] = encode(dsp)
                else:
                    wav = kernel_wave(rate=44100) if case == "sample-rate" else kernel_wave(channels=2)
                    set_kernel_wave(broken_members, broken_manifest, broken_production, wav)
                broken = write_with_production(broken_members, broken_manifest, broken_production)
                (directory / f"visit-sidechain-fir-wav-{case}.ostfp").write_bytes(broken)
                try:
                    clear(inspect_edition_ostfp(broken, LIMITS).original)
                except SdkError as failure:
                    assert failure.diagnostic.code == "SDK.INVALID_STRUCTURE" and "Audio-asset FIR" in str(failure), (case, failure)
                else:
                    raise AssertionError(f"Visit editing must refuse the WAV kernel {case} mismatch")
        if label == "fir-wav-stereo-post":
            set_kernel_wave(members, manifest, production, kernel_wave())
            broken = write_with_production(members, manifest, production)
            (directory / "visit-sidechain-fir-wav-stereo-width.ostfp").write_bytes(broken)
            try:
                clear(inspect_edition_ostfp(broken, LIMITS).original)
            except SdkError as failure:
                assert failure.diagnostic.code == "SDK.INVALID_STRUCTURE" and "Audio-asset FIR" in str(failure), failure
            else:
                raise AssertionError("Visit editing must refuse a mono WAV for a parallel stereo kernel")
        if label == "fir-wav-stereo-pan-automation-post":
            for kind, code in (("unrelated-mute", "SDK.UNSUPPORTED_FORMAT"), ("missing-points", "SDK.INVALID_STRUCTURE")):
                broken = json.loads(members[PRODUCTION])
                lane = broken["automation"][0]
                if kind == "unrelated-mute":
                    lane["target"].update(parameter="mute", channelId="take-track")
                    lane["valueType"] = "boolean"
                    lane["points"] = [{"atTick": 1, "value": False}]
                else:
                    del lane["points"]
                unsupported = write_with_production(members.copy(), json.loads(members["manifest.json"]), broken)
                (directory / f"visit-sidechain-fir-wav-stereo-pan-automation-{kind}.ostfp").write_bytes(unsupported)
                try:
                    clear(inspect_edition_ostfp(unsupported, LIMITS).original)
                except SdkError as failure:
                    assert failure.diagnostic.code == code, failure
                else:
                    raise AssertionError(f"Visit editing must refuse {kind} pan automation")
        if label == "fir-wav-stereo-pan-automation-gain-post":
            unrelated = json.loads(members[PRODUCTION])
            unrelated["automation"][1]["target"]["channelId"] = "take-track"
            archive_with_other_fader = write_with_production(members.copy(), json.loads(members["manifest.json"]), unrelated)
            (directory / "visit-sidechain-fir-wav-stereo-pan-automation-gain-unrelated.ostfp").write_bytes(archive_with_other_fader)
            try:
                clear(inspect_edition_ostfp(archive_with_other_fader, LIMITS).original)
            except SdkError as failure:
                assert failure.diagnostic.code == "SDK.UNSUPPORTED_FORMAT", failure
            else:
                raise AssertionError("Visit editing must refuse a gain lane on an unrelated track")
    alternate = results["stereo-bus-alternate"]
    default = results["stereo-bus-default"]
    silent_repeat = results["stereo-bus-silent-repeat"]
    muted_room = results["stereo-bus-muted-room"]
    assert alternate[:110] == default[:110] == silent_repeat[:110] != muted_room[:110]
    before_mute = results["stereo-region-fir-layer-open"]
    layer_muted = results["stereo-region-fir-layer-muted"]
    native_only = results["stereo-region-fir-control"]
    # At a mute edge the shared FIR still contains the previous fit sample.
    assert layer_muted[:48] == before_mute[:48]
    assert layer_muted[48:50] != native_only[48:50]
    assert layer_muted[50:110] == native_only[50:110]
    assert layer_muted[110:112] != before_mute[110:112]
    assert layer_muted[112:158] == before_mute[112:158]
    assert layer_muted[158:160] != native_only[158:160]
    assert layer_muted[160:] == native_only[160:]
    assert layer_muted == results["stereo-region-fir-layer-muted-cleared"]
    assert results["stereo-region-fir-fit"] == results["stereo-region-fir-fit-cleared"]
    assert results["stereo-region-fir-fit"] != results["stereo-region-fir-linear"]
    assert results["stereo-region-fir-linear"] == results["stereo-region-fir-linear-cleared"]
    assert results["stereo-region-fir-linear"] != results["stereo-region-fir-control"]
    assert len({alternate[110:], default[110:], silent_repeat[110:]}) == 3
    for label, baseline, full_mix in (
        ("stereo-bus-three-region-automation", alternate, results["stereo-bus-three-post"]),
        ("stereo-bus-three-region-automation-cleared", default, results["stereo-bus-three-cleared"]),
    ):
        for index, (actual, independent, whole) in enumerate(zip(results[label], baseline, full_mix, strict=True)):
            region_gain = 0.5 if index < 48 or 110 <= index < 158 else 0
            assert abs(actual - (independent + (whole - independent) * region_gain)) <= 1e-14
    assert silent_repeat[110:] == muted_room[110:]
    assert all(any(muted_room[110 + channel::2]) for channel in range(2))
    assert results["stereo-bus-cleared"] == default
    assert rendered["stereo-bus-cleared"] == rendered["stereo-bus-default"]
    pre_bus = results["stereo-bus-pan-pre"]
    assert pre_bus == tuple(sample * 2 for sample in alternate)
    assert results["stereo-bus-pan-post"] == tuple(sample / (2 if index % 2 else 4) for index, sample in enumerate(pre_bus))
    assert results["stereo-bus-mute-auto-ignore"] == pre_bus
    followed = results["stereo-bus-mute-auto-follow"]
    assert followed[:48] == pre_bus[:48] and followed[48:110] == (0,) * 62
    assert followed[110:158] == pre_bus[110:158] and followed[158:] == (0,) * 62
    assert results["stereo-bus-mute-auto-cleared"] == tuple(
        sample * 2 if index < 48 or 110 <= index < 158 else 0 for index, sample in enumerate(default))
    assert results["stereo-bus-pan-muted-ignore"] == pre_bus
    assert results["stereo-bus-pan-muted-follow"] == (0,) * 220
    assert rendered["stereo-bus-pan-muted-follow"] == (0.25, 0.125) * 110
    assert results["stereo-bus-pan-muted-cleared"] == tuple(sample * 2 for sample in default)
    assert results["stereo-bus-pan-linear-pre"] == pre_bus
    step_bus = results["stereo-bus-pan-step-post"]
    for frame in range(110):
        first_segment = frame < 24 or 55 <= frame < 79
        factors = (0.25, 0.5) if first_segment else (1, 0.5)
        assert step_bus[2 * frame:2 * frame + 2] == tuple(pre_bus[2 * frame + ch] * factors[ch] for ch in range(2))
    linear_bus = results["stereo-bus-pan-linear-post"]
    assert linear_bus != step_bus
    assert results["stereo-bus-pan-linear-cleared"][:110] == linear_bus[:110]
    assert results["stereo-bus-pan-linear-cleared"][110:] != linear_bus[110:]
    input_pre = results["stereo-bus-input-pre"]
    input_post = results["stereo-bus-input-post"]
    assert input_post == tuple(sample / 2 for sample in input_pre)
    for index, actual in enumerate(input_pre):
        frame, channel = divmod(index, 2)
        take_only = 2 * muted_room[index]
        first_segment = frame < 24 or 55 <= frame < 79
        factor = (0.5, 1)[channel] if first_segment else (2, 1)[channel]
        assert abs(actual - (take_only + (pre_bus[index] - take_only) * factor)) <= 1e-14
    assert results["stereo-bus-input-cleared"][:110] == input_post[:110]
    assert results["stereo-bus-input-cleared"][110:] != input_post[110:]
    linear_input_pre = results["stereo-bus-input-linear-pre"]
    assert results["stereo-bus-input-linear-post"] == tuple(sample / 2 for sample in linear_input_pre)
    assert linear_input_pre != input_pre
    clip_pre = results["stereo-bus-input-clip-pre"]
    clip_post = results["stereo-bus-input-clip-post"]
    assert clip_post == tuple(sample / 2 for sample in clip_pre)
    assert results["stereo-bus-input-clip-bypassed"] == input_post
    wrong_order = []
    for index, value in enumerate(input_pre):
        take_only = 2 * muted_room[index]
        wrong_order.append(max(-1 / 128, min(1 / 128, value - take_only)) + take_only)
    assert any(abs(actual - wrong) > 1e-14 for actual, wrong in zip(clip_pre, wrong_order))
    assert results["stereo-bus-input-clip-cleared"][:110] == clip_post[:110]
    assert results["stereo-bus-input-clip-cleared"][110:] != clip_post[110:]
    fir_pre = results["stereo-bus-input-fir-pre"]
    fir_post = results["stereo-bus-input-fir-post"]
    fir_silent = results["stereo-bus-input-fir-silent"]
    assert fir_post == tuple(sample / 2 for sample in fir_pre)
    assert fir_silent[:110] == fir_post[:110]
    assert fir_silent[110:112] != muted_room[110:112]
    assert fir_silent[112:] == muted_room[112:]
    assert results["stereo-bus-input-fir-cleared"][:110] == fir_post[:110]
    assert results["stereo-bus-input-fir-cleared"][110:] != fir_post[110:]
    chain_pre = results["stereo-bus-input-chain-pre"]
    chain_post = results["stereo-bus-input-chain-post"]
    assert chain_post == tuple(sample / 2 for sample in chain_pre)
    assert results["stereo-bus-input-chain-reversed"] != chain_post
    assert results["stereo-bus-input-chain-bypass-gain"] == clip_post
    assert results["stereo-bus-input-chain-cleared"][:110] == chain_post[:110]
    assert results["stereo-bus-input-chain-cleared"][110:] != chain_post[110:]
    mix_clip = lambda sample: max(-1 / 64, min(1 / 64, sample))
    bus_clip_pre = results["stereo-bus-pan-clip-pre"]
    bus_clip_post = results["stereo-bus-pan-clip-post"]
    assert bus_clip_pre == tuple(map(mix_clip, pre_bus))
    assert bus_clip_post == tuple(sample / (2 if index % 2 else 4) for index, sample in enumerate(bus_clip_pre))
    assert results["stereo-bus-pan-clip-bypassed"] == results["stereo-bus-pan-post"]
    assert any(abs(actual - (mix_clip(pre_bus[index] - 2 * muted_room[index]) + mix_clip(2 * muted_room[index]))) > 1e-14
               for index, actual in enumerate(bus_clip_pre))
    assert results["stereo-bus-pan-clip-cleared"][:110] == bus_clip_post[:110]
    assert results["stereo-bus-pan-clip-cleared"][110:] != bus_clip_post[110:]
    three_pre = results["stereo-bus-three-pre"]
    three_post = results["stereo-bus-three-post"]
    assert three_post == tuple(sample / 2 for sample in three_pre)
    assert results["stereo-bus-three-muted"] == alternate
    for index, sample in enumerate(three_post):
        expected_third = muted_room[index] / 2 if index % 2 else 0
        assert abs(sample - (alternate[index] + expected_third)) <= 1e-14
        if index >= 110:
            assert abs(results["stereo-bus-three-silent"][index] - (muted_room[index] + expected_third)) <= 1e-14
            assert abs(results["stereo-bus-three-cleared"][index] - (default[index] + expected_third)) <= 1e-14
    assert results["stereo-bus-three-cleared"][:110] == three_post[:110]
    nested_post = results["stereo-bus-nested-post"]
    assert nested_post == tuple(sample / 2 for sample in results["stereo-bus-nested-pre"])
    for index, sample in enumerate(nested_post):
        unaffected = muted_room[index] / 2 if index % 2 else 0
        inner_scale = 8 if index % 2 else 4
        assert abs(sample - (mix_clip(pre_bus[index]) / inner_scale + unaffected)) <= 1e-14
        assert abs(results["stereo-bus-nested-muted"][index] - unaffected) <= 1e-14
        first_segment = index // 2 < 24 or 55 <= index // 2 < 79
        factor = 0.25 if index % 2 else 0.125 if first_segment else 0.5
        assert abs(results["stereo-bus-nested-automation"][index] - (mix_clip(pre_bus[index]) * factor + unaffected)) <= 1e-14
        if index >= 110:
            assert abs(results["stereo-bus-nested-silent"][index] -
                       (mix_clip(2 * muted_room[index]) / inner_scale + unaffected)) <= 1e-14
    for label, baseline in (("stereo-bus-nested-mute-auto", nested_post),
                            ("stereo-bus-nested-mute-auto-cleared", results["stereo-bus-nested-cleared"])):
        automated_mute = results[label]
        muted_inner = results["stereo-bus-nested-muted"]
        assert automated_mute == baseline[:48] + muted_inner[48:110] + baseline[110:158] + muted_inner[158:]
        assert any(automated_mute[49:110:2]) and any(automated_mute[159::2])
    assert results["stereo-bus-nested-cleared"][:110] == nested_post[:110]
    assert results["stereo-bus-nested-cleared"][110:] != nested_post[110:]
    assert results["stereo-bus-send-pre"] == three_post
    send_open = results["stereo-bus-send-contiguous-open"]
    send_off = results["stereo-bus-send-contiguous-disabled"]
    send_joint = results["stereo-bus-send-contiguous-joint"]
    assert send_joint == send_off[:80] + send_open[80:110] + send_off[110:188] + send_open[188:]
    for frame in (23, 24, 39, 40, 54, 55, 78, 79, 93, 94):
        at = frame * 2
        assert any(send_off[at:at + 2]) and send_open[at:at + 2] != send_off[at:at + 2]
    send_joint_cleared = results["stereo-bus-send-contiguous-joint-cleared"]
    assert send_joint_cleared[:188] == send_joint[:188]
    assert send_joint_cleared[188:] != send_joint[188:]
    assert results["stereo-track-mute-ignore"] == results["stereo-original"]
    direct_open = results["stereo-track-mute-contiguous-ignore"]
    direct_follow = results["stereo-track-mute-contiguous-follow"]
    mixed_open = results["stereo-bus-contiguous-open"]
    mixed_muted = results["stereo-bus-contiguous-muted"]
    for label, active, muted_result in (
        ("stereo-track-mute-contiguous-follow", direct_open, (0,) * 220),
        ("stereo-bus-contiguous-track-mute", mixed_open, mixed_muted),
    ):
        actual = results[label]
        assert actual == active[:48] + muted_result[48:110] + active[110:158] + muted_result[158:]
        for frame in (24, 55, 79):
            at = frame * 2
            assert active[at:at + 2] != muted_result[at:at + 2]
            assert active[at - 2:at] != muted_result[at - 2:at]
    direct_cleared = results["stereo-track-mute-contiguous-cleared"]
    assert direct_cleared[:110] == direct_follow[:110]
    assert direct_cleared[110:158] != direct_follow[110:158] and direct_cleared[158:] == (0,) * 62
    for label, active, muted_result in (
        ("stereo-track-mute-follow", results["stereo-original"], (0,) * 220),
        ("stereo-track-mute-cleared", results["stereo-cleared"], (0,) * 220),
        ("stereo-bus-track-mute", alternate, muted_room),
        ("stereo-bus-send-track-mute", three_post, results["stereo-bus-send-pre-muted"]),
    ):
        assert results[label] == active[:48] + muted_result[48:110] + active[110:158] + muted_result[158:]
    send_post = results["stereo-bus-send-post"]
    send_silent = results["stereo-bus-send-silent"]
    assert results["stereo-bus-send-muted"] == results["stereo-bus-send-disabled"]
    assert results["stereo-bus-send-pre-muted"] == results["stereo-bus-send-muted"]
    for index, sample in enumerate(send_post):
        unaffected = muted_room[index] * (1.5 if index % 2 else 1)
        factor = 0.5 if index % 2 else 0.25
        assert abs(sample - (unaffected + (three_post[index] - unaffected) * factor)) <= 1e-14
        assert abs(results["stereo-bus-send-muted"][index] - unaffected) <= 1e-14
        if index >= 110:
            assert abs(send_silent[index] - unaffected) <= 1e-14
            assert abs(results["stereo-bus-send-cleared"][index] -
                       (unaffected + (default[index] - muted_room[index]) * factor)) <= 1e-14
    assert results["stereo-bus-send-cleared"][:110] == send_post[:110]
    send_step = results["stereo-bus-send-auto-step"]
    send_linear_result = results["stereo-bus-send-auto-linear"]
    auto_silent = results["stereo-bus-send-auto-silent"]
    auto_cleared = results["stereo-bus-send-auto-cleared"]
    assert send_step != send_linear_result
    for index, sample in enumerate(send_step):
        frame = index // 2
        active = 24 <= frame < 55 or frame >= 79
        unaffected = muted_room[index] * (1.5 if index % 2 else 1)
        assert abs(sample - (unaffected + (2 * (send_post[index] - unaffected) if active else 0))) <= 1e-14
        if not active:
            assert abs(send_linear_result[index] - unaffected) <= 1e-14
        if frame >= 55:
            assert abs(auto_silent[index] - unaffected) <= 1e-14
    assert auto_cleared[:110] == send_linear_result[:110]
    assert auto_cleared[110:] != send_linear_result[110:]
    mono_bypass = results["mono-bus-clip-bypassed"]
    mono_pre = results["mono-bus-clip-pre"]
    mono_post = results["mono-bus-clip-post"]
    for index, sample in enumerate(mono_bypass):
        summed = results["mono-bus-mute-room"][index] + results["mono-bus-mute-take"][index]
        assert abs(sample - summed) <= 1e-14
        assert mono_pre[index] == mix_clip(sample * 2)
        assert mono_post[index] == mono_pre[index] / 2
        if index >= 55:
            assert results["mono-bus-clip-silent"][index] == mix_clip(2 * results["mono-bus-mute-room"][index]) / 2
    assert results["mono-bus-clip-cleared"][:55] == mono_post[:55]
    assert results["mono-bus-clip-cleared"][55:] != mono_post[55:]
    mixed_unity = results["stereo-bus-mixed-unity"]
    mixed_power = results["stereo-bus-mixed-power"]
    assert mixed_unity != mixed_power
    assert all(abs(power - (take_only + (unity - take_only) * 0.7071067811865476)) <= 1e-14
               for power, unity, take_only in zip(mixed_power, mixed_unity, muted_room))
    assert results["stereo-bus-mixed-silent"][110:] == muted_room[110:]
    assert results["stereo-bus-mixed-cleared"][:110] == mixed_unity[:110]
    assert results["stereo-bus-mixed-cleared"][110:] != mixed_unity[110:]
    downmix_average = results["mono-bus-downmix-average"]
    downmix_power = results["mono-bus-downmix-power"]
    assert downmix_average != downmix_power
    for frame, sample in enumerate(downmix_average):
        pair = muted_room[frame * 2:frame * 2 + 2]
        unaffected = results["mono-bus-mute-take"][frame]
        assert abs(sample - (unaffected + sum(pair) / 2)) <= 1e-14
        assert abs(downmix_power[frame] - (unaffected + sum(pair) * 0.7071067811865476)) <= 1e-14
        if frame >= 55:
            assert abs(results["mono-bus-downmix-silent"][frame] - sum(pair) / 2) <= 1e-14
    assert results["mono-bus-downmix-cleared"][:55] == downmix_average[:55]
    assert results["mono-bus-downmix-cleared"][55:] != downmix_average[55:]
    pre = results["pre-ignore-mute"]
    assert pre[0] == 1 / 64 and pre[55] < 0
    assert results["post-gain"] == tuple(sample / 2 for sample in pre)
    assert results["follow-mute"] == results["disabled"] == (0,) * 110
    assert results["silent-repeat"] == pre[:55] + (0,) * 55
    assert rendered["follow-mute"] == rendered["disabled"] == (0.25,) * 110
    assert rendered["silent-repeat"] == rendered["pre-ignore-mute"][:55] + (0.25,) * 55
    assert rendered["cleared"][:55] == rendered["pre-ignore-mute"][:55]
    assert results["cleared"][55:] != pre[55:] and rendered["cleared"][55:] != rendered["pre-ignore-mute"][55:]
    assert results["stereo-mono-key-open"] == pre
    assert results["stereo-mono-key-silent-repeat"] == pre[:55] + (0,) * 55
    assert results["stereo-mono-key-cleared"] == results["cleared"]
    assert rendered["stereo-mono-key-silent-repeat"][110:] == (0.25, 0.125) * 55
    assert rendered["stereo-mono-key-cleared"][110:] != rendered["stereo-mono-key-open"][110:]
    stereo = rendered["stereo-original"]
    assert rendered["stereo-cleared"][:110] == stereo[:110]
    assert rendered["stereo-silent-repeat"] == stereo[:110] + (0.25, 0.125) * 55
    for channel in range(2):
        assert rendered["stereo-cleared"][110 + channel::2] != stereo[110 + channel::2]
    assert all(left / 0.25 == right / 0.125 for left, right in zip(stereo[::2], stereo[1::2]))
    detector = results["stereo-original"]
    assert all(abs(left) > abs(right) for left, right in zip(detector[:110:2], detector[1:110:2]))
    assert all(abs(left) < abs(right) for left, right in zip(detector[110::2], detector[111::2]))
    assert results["insert-pre"] == tuple(sample * 4 for sample in pre)
    assert results["insert-post"] == tuple(sample * 2 for sample in pre)
    assert results["insert-bypassed"] == pre
    assert results["insert-silent-repeat"] == results["insert-pre"][:55] + (0,) * 55
    assert any(before != after for before, after in zip(rendered["insert-pre"], rendered["insert-bypassed"]))
    assert rendered["insert-cleared"][:55] == rendered["insert-pre"][:55]
    assert rendered["insert-cleared"][55:] != rendered["insert-pre"][55:]
    clipped = results["clip-post"]
    assert clipped == tuple(max(-0.25, min(0.25, sample * 4)) / 2 for sample in pre)
    assert any(sample != max(-0.25, min(0.25, raw * 2)) for sample, raw in zip(clipped, pre))
    assert results["clip-reversed"] == tuple(max(-0.25, min(0.25, sample)) * 2 for sample in pre)
    assert results["clip-reversed"] != clipped and results["clip-bypassed"] == results["insert-post"]
    assert rendered["clip-reversed"] != rendered["clip-post"]
    assert results["clip-silent-repeat"] == clipped[:55] + (0,) * 55
    assert rendered["clip-cleared"][:55] == rendered["clip-post"][:55]
    assert rendered["clip-cleared"][55:] != rendered["clip-post"][55:]
    filtered = results["fir-post"]
    assert filtered == tuple((sample + last * 0.75) / 2 for sample, last in zip(pre, (0, *pre[:-1])))
    silent = results["fir-silent-repeat"]
    assert silent[:55] == filtered[:55]
    assert silent[55] == pre[54] * 0.75 / 2 != 0 and silent[56:] == (0,) * 54
    assert rendered["fir-silent-repeat"][55] != 0.25, silent[55]
    assert rendered["fir-silent-repeat"][56:] == (0.25,) * 54
    assert rendered["fir-cleared"][:55] == rendered["fir-post"][:55]
    assert rendered["fir-cleared"][55:] != rendered["fir-post"][55:]
    for state in ("post", "silent-repeat", "cleared"):
        assert results[f"fir-resource-{state}"] == results[f"fir-{state}"]
        assert rendered[f"fir-resource-{state}"] == rendered[f"fir-{state}"]
        assert results[f"fir-wav-{state}"] == results[f"fir-{state}"]
        assert rendered[f"fir-wav-{state}"] == rendered[f"fir-{state}"]
    parallel = results["fir-wav-stereo-post"]
    shared = results["fir-wav-stereo-shared"]
    assert parallel[::2] == shared[::2] and parallel[1::2] != shared[1::2]
    assert results["fir-wav-stereo-silent-repeat"][:110] == parallel[:110]
    assert results["fir-wav-stereo-silent-repeat"][112:] == (0,) * 108
    assert all(results["fir-wav-stereo-silent-repeat"][index] != 0 for index in (110, 111))
    output = rendered["fir-wav-stereo-post"]
    assert all(left / 0.25 == right / 0.125 for left, right in zip(output[::2], output[1::2]))
    assert rendered["fir-wav-stereo-cleared"][:110] == output[:110]
    assert rendered["fir-wav-stereo-cleared"][110:] != output[110:]
    assert results["fir-wav-stereo-pan-pre"] == tuple(sample * 2 for sample in parallel)
    assert results["fir-wav-stereo-pan-post"] == tuple(sample * (0.5 if index % 2 == 0 else 1)
                                                      for index, sample in enumerate(parallel))
    panned = rendered["fir-wav-stereo-pan-post"]
    assert panned != output
    assert rendered["fir-wav-stereo-pan-cleared"][:110] == panned[:110]
    assert rendered["fir-wav-stereo-pan-cleared"][110:] != panned[110:]
    assert results["fir-wav-stereo-pan-automation-pre"] == results["fir-wav-stereo-pan-pre"]
    automated = results["fir-wav-stereo-pan-automation-post"]
    for index, (left, right) in enumerate(zip(parallel[::2], parallel[1::2])):
        expected = (left * 0.5, right) if index % 55 < 24 else (left, right * 0.5)
        assert automated[2 * index:2 * index + 2] == expected
    after = rendered["fir-wav-stereo-pan-automation-cleared"]
    before = rendered["fir-wav-stereo-pan-automation-post"]
    assert after[:110] == before[:110] and after[110:] != before[110:]
    prefix = "fir-wav-stereo-pan-automation-gain-"
    assert results[prefix + "pre"] == results["fir-wav-stereo-pan-automation-pre"]
    assert results[prefix + "post"] == tuple(sample * (1 if (index // 2) % 55 < 24 else 2)
                                             for index, sample in enumerate(automated))
    assert rendered[prefix + "post"] != before
    assert rendered[prefix + "cleared"][:110] == rendered[prefix + "post"][:110]
    assert rendered[prefix + "cleared"][110:] != rendered[prefix + "post"][110:]
    linear_prefix = prefix + "linear-"
    assert results[linear_prefix + "pre"] == results[prefix + "pre"]
    assert results[linear_prefix + "post"] != results[prefix + "post"]
    assert rendered[linear_prefix + "cleared"][:110] == rendered[linear_prefix + "post"][:110]
    assert rendered[linear_prefix + "cleared"][110:] != rendered[linear_prefix + "post"][110:]
    boundary_prefix = linear_prefix + "boundaries-"
    assert results[boundary_prefix + "pre"] == results[linear_prefix + "pre"]
    assert results[boundary_prefix + "post"] != results[linear_prefix + "post"]
    assert rendered[boundary_prefix + "cleared"][:110] == rendered[boundary_prefix + "post"][:110]
    assert rendered[boundary_prefix + "cleared"][110:] != rendered[boundary_prefix + "post"][110:]
    assert any(pre < post < 0.25 for pre, post in zip(rendered["pre-ignore-mute"], rendered["post-gain"]))


def check_reviewed_visit_chain(project, directory, order, default_pcm, alternate_pcm, silence_pcm):
    limits = OstfpLimits(250_000, LIMITS.max_members, 250_000)
    members = {name: project.read_member(name).copy_bytes() for name in project.member_paths}
    manifest = json.loads(members["manifest.json"])
    add_fixture_package_evidence(members, manifest)
    members["manifest.json"] = encode(manifest)
    original = ByteSequence.capture(write_fixture_package(members), limits.max_archive_bytes)
    (directory / "visit-chain-reviewed-input.ostfp").write_bytes(original.copy_bytes())
    for label, pcm in (("default", default_pcm), ("alternate", alternate_pcm), ("silence", silence_pcm)):
        (directory / f"visit-chain-reviewed-{label}.pcm").write_bytes(pcm)

    def review(operation):
        return ProductionWaveEvidenceReview(f"chain-before-{operation}", f"history/chain-before-{operation}.ostfp",
                                           {role: f"chain-{operation}-{role}" for role in ("generation", "reproducibility")}, 16_000)

    selected = stage_ostfp_audio_visit_comp_selection(original.copy_bytes(), original.identify(), limits,
                                                      "room-group", "fade-plan", "fade-repeat", "alternate-comp", 512,
                                                      review=review("set"))
    selected_identity = selected.identify()
    clear_review = review("clear")

    def clear(snapshot):
        return clear_ostfp_audio_visit_comp_selection(snapshot.copy_bytes(), selected_identity, limits,
                                                     "room-group", "fade-plan", "fade-repeat", 512, review=clear_review).copy_bytes()

    cleared = clear(selected)
    rival = stage_ostfp_audio_visit_comp_selection(selected.copy_bytes(), selected_identity, limits,
                                                   "room-group", "fade-plan", "fade-repeat", None, 512, review=review("silence"))
    assert restore_candidate_history_snapshot(cleared, limits, review("set").history_id, limits).output.copy_bytes() == original.copy_bytes()

    def verify(payload, state):
        view = inspect_edition_ostfp(payload, limits)
        comp_id, origin, expected = {"edited": ("room-comp", "saved", default_pcm),
                                     "original": ("alternate-comp", "visit", alternate_pcm),
                                     "rival": (None, "visit", silence_pcm)}[state]
        group, = view.inspect_audio_visit("fade-plan", "fade-repeat", 512).groups
        assert (group.comp_id, group.source) == (comp_id, origin)
        chain = view.inspect_production_device_chain("room-track")
        assert [slot.device_id for slot in chain] == order
        assert [slot.device_id for slot in chain if slot.bypass] == ["skip"]
        dsp_path = "companions/dsp.json"
        dsp = view.read_member(dsp_path)
        assert json.loads(dsp.copy_bytes())["productionSha256"] == view.read_member(PRODUCTION).identify().sha256
        for role in ("generation", "reproducibility"):
            evidence = json.loads(view.read_member(f"evidence/{role}.json").copy_bytes())
            assert next(doc for doc in evidence["subject"]["documents"] if doc["path"] == dsp_path)["sha256"] == dsp.identify().sha256
        assert view.read_member("recordings/alternate-room.wav").copy_bytes() == members["recordings/alternate-room.wav"]
        assert render_routed_visit_fixture(view) == expected

    verify(cleared, "edited")
    check_revision_guarded_recovery(directory / "visit-chain-reviewed-py.sqlite", selected.copy_bytes(), cleared,
                                    rival.copy_bytes(), clear_review.history_id, clear, verify, limits=limits)


def check_revision_guarded_recovery(database, archive, edited, rival, history_id, stage=None, verify=None, *, limits=LIMITS):
    def read(name):
        with closing(SqliteEfficientCheckpointStorage(database, limits.max_archive_bytes)) as storage:
            return storage.read(name)

    def write(name, revision, payload, operation_id=None):
        with closing(SqliteEfficientCheckpointStorage(database, limits.max_archive_bytes)) as storage:
            return storage.replace(name, revision, ByteSequence.capture(payload, limits.max_archive_bytes), operation_id)

    def receipt(name, revision, payload):
        with closing(SqliteEfficientCheckpointStorage(database, limits.max_archive_bytes)) as storage:
            return storage.read_save_receipt(name, revision, ByteSequence.capture(payload, limits.max_archive_bytes), "edit")

    for scenario in ("undo", "stale-save", "stale-undo"):
        seeded = write(scenario, None, archive)
        assert seeded.state == "saved"
        reviewed = read(scenario)
        assert reviewed.revision == seeded.revision and reviewed.bytes.copy_bytes() == archive
        candidate = stage(reviewed.bytes) if stage is not None else edited
        assert candidate == edited
        after_preview = read(scenario)
        assert after_preview.revision == reviewed.revision and after_preview.bytes.copy_bytes() == archive
        assert receipt(scenario, reviewed.revision, candidate) is None
        if scenario == "stale-save":
            current = write(scenario, seeded.revision, rival)
            assert write(scenario, reviewed.revision, candidate, "edit").state == "conflict"
            assert receipt(scenario, reviewed.revision, candidate) is None
        else:
            committed = write(scenario, reviewed.revision, candidate, "edit")
            assert committed.state == "saved"
            assert receipt(scenario, reviewed.revision, candidate) == committed
            saved = read(scenario)
            assert saved.revision == committed.revision and saved.bytes.copy_bytes() == edited
            if verify is not None:
                verify(saved.bytes.copy_bytes(), "edited")
            undo = (reviewed.bytes if history_id is None else
                    restore_candidate_history_snapshot(saved.bytes.copy_bytes(), limits, history_id, limits).output)
            assert undo.copy_bytes() == archive
            if scenario == "undo":
                current = write(scenario, committed.revision, undo.copy_bytes())
            else:
                current = write(scenario, committed.revision, rival)
                assert write(scenario, committed.revision, undo.copy_bytes()).state == "conflict"
            assert write(scenario, reviewed.revision, candidate, "edit") == committed
        latest = read(scenario)
        assert current.state == "saved" and latest.revision == current.revision
        assert latest.bytes.copy_bytes() == (archive if scenario == "undo" else rival)
        if verify is not None:
            verify(latest.bytes.copy_bytes(), "original" if scenario == "undo" else "rival")


def render_reference_pcm(project, placed):
    output_rate = 48_000
    positions = read_core_source_frame_positions(project.score.original.copy_bytes(),
        sorted({row.start.source_tick for row in placed}), output_rate, LIMITS.max_expanded_bytes, 64)
    starts = {row.source_tick: row.sample_frame for row in positions}
    rendered = bytearray(11_254 * 4)
    for row in placed:
        resource = project.resolve_resource(PRODUCTION, "productionAsset", row.source_asset_id).copy_bytes()
        with wave.open(BytesIO(resource), "rb") as source:
            assert source.getsampwidth() == 2 and source.getframerate() == row.sample_rate_hz
            channels = source.getnchannels()
            assert channels in (1, 2)
            source.setpos(row.source_start_frame)
            crop = source.readframes(row.source_frame_count)
        assert len(crop) == row.source_frame_count * channels * 2
        frames = (row.source_frame_count * output_rate + row.sample_rate_hz - 1) // row.sample_rate_hz
        for frame in range(frames):
            # Fixture policy: hold the preceding source sample, and duplicate mono to L/R.
            index = frame * row.sample_rate_hz // output_rate
            left = struct.unpack_from("<h", crop, index * channels * 2)[0]
            right = struct.unpack_from("<h", crop, index * channels * 2 + 2)[0] if channels == 2 else left
            struct.pack_into("<hh", rendered, (starts[row.start.source_tick] + frame) * 4, left, right)
    return rendered


def check_original_pcm(rendered):
    assert list(struct.iter_unpack("<hh", rendered[:36])) == [
        (256, -128), (256, -128), (384, -192), (512, -256), (640, -320),
        (768, -384), (896, -448), (1024, -512), (1152, -576),
    ]
    assert not any(rendered[36:45_000])
    assert list(struct.iter_unpack("<hh", rendered[45_000:])) == [(512, 512), (640, 640), (768, 768), (896, 896)]


def check_second_reviewed_binding(archive, first, take, room, original_history_id):
    first_project = inspect_edition_ostfp(first, LIMITS)
    try:
        first_project.inspect_native_audio_region_placements(("room-region", "take-region"), 64)
    except SdkError as failure:
        assert failure.diagnostic.code == "SDK.UNRESOLVED_RESOURCE"
    else:
        raise AssertionError("An unbound room region was accepted")
    review = ProductionWaveEvidenceReview("before-room", "history/before-room.ostfp",
                                          {"generation": "room-generation", "reproducibility": "room-reproducibility"}, 16_000)
    twice = bind_ostfp_production_wave(first, first_project.original.identify(), LIMITS, "room", "pkg-room",
                                      "recordings/room.wav", room, review=review).copy_bytes()
    reopened = inspect_edition_ostfp(twice, LIMITS)
    assert not reopened.unbound_resources
    placed = reopened.inspect_native_audio_region_placements(("room-region", "take-region"), 64)
    assert [(row.region_id, row.channel_id, row.source_asset_id, row.sample_rate_hz,
             row.source_start_frame, row.source_frame_count, row.start.sample_frame, row.end.sample_frame,
             row.end.numerator, row.end.denominator) for row in placed] == [
        ("room-region", "room-track", "room", 48000, 2, 4, 11250, 22500, "22500", "1"),
        ("take-region", "take-track", "take", 44100, 0, 8, 0, 10336, "165375", "16"),
    ]
    for resource, original in (("take", take), ("room", room)):
        assert reopened.resolve_resource(PRODUCTION, "productionAsset", resource).copy_bytes() == original
    evidence = json.loads(reopened.read_member("evidence/reproducibility.json").copy_bytes())
    assert evidence["id"] == "room-reproducibility" and evidence["assertion"] == "unknown"
    assert [row["resourceId"] for row in evidence["subject"]["bindings"]] == ["take", "room"]
    for identifier, expected in ((review.history_id, first), (original_history_id, archive)):
        assert restore_candidate_history_snapshot(twice, LIMITS, identifier, LIMITS).output.copy_bytes() == expected
    rendered = render_reference_pcm(reopened, placed)
    check_original_pcm(rendered)
    return twice, rendered


def check_room_crop(archive, edited, original_pcm):
    before = inspect_edition_ostfp(archive, LIMITS)
    reopened = inspect_edition_ostfp(edited, LIMITS)
    regions = ("room-region", "take-region")
    original_room, original_take = before.inspect_native_audio_region_placements(regions, 64)
    room, take = reopened.inspect_native_audio_region_placements(regions, 64)
    assert take == original_take
    assert (room.start, room.end, room.source_asset_id) == (original_room.start, original_room.end, original_room.source_asset_id)
    assert (room.source_start_frame, room.source_frame_count) == (3, 3)
    expected = before.read_member(PRODUCTION).copy_bytes().replace(b'"sourceStartFrame": 2', b'"sourceStartFrame": 3')
    expected = expected.replace(b'"sourceFrameCount": 4', b'"sourceFrameCount": 3')
    assert reopened.read_member(PRODUCTION).copy_bytes() == expected
    for name in before.member_paths:
        if name not in ("manifest.json", PRODUCTION, "evidence/generation.json", "evidence/reproducibility.json"):
            assert before.read_member(name).copy_bytes() == reopened.read_member(name).copy_bytes()
    assert restore_candidate_history_snapshot(edited, LIMITS, "before-room-crop", LIMITS).output.copy_bytes() == archive
    rendered = render_reference_pcm(reopened, (room, take))
    assert rendered[:45_000] == original_pcm[:45_000]
    assert list(struct.iter_unpack("<hh", rendered[45_000:])) == [(640, 640), (768, 768), (896, 896), (0, 0)]
    return rendered


def check_reviewed_companion_crop(bound, review):
    before = inspect_edition_ostfp(bound, LIMITS)
    candidate = stage_ostfp_native_audio_region_crop(bound, before.original.identify(), LIMITS, "take-region", 1, 6, 64, review=review)
    after = inspect_edition_ostfp(candidate.copy_bytes(), LIMITS)
    production = after.read_member(PRODUCTION)
    expression = after.read_member("companions/expression.json")
    assert json.loads(expression.copy_bytes())["productionSha256"] == production.identify().sha256
    assert after.read_member("companions/dsp.json").copy_bytes() == before.read_member("companions/dsp.json").copy_bytes()
    manifest = json.loads(after.read_member("manifest.json").copy_bytes())
    declarations = [doc for doc in manifest["documents"] if doc["role"] not in ("generation", "reproducibility")]
    assert [doc["role"] for doc in declarations] == ["dsp", "expression", "productionSession"]
    for role in ("generation", "reproducibility"):
        evidence = json.loads(after.read_member(f"evidence/{role}.json").copy_bytes())
        assert evidence["id"] == review.new_ids[role]
        assert evidence["subject"]["documents"] == declarations
        assert evidence["subject"]["history"][-1]["sha256"] == before.original.identify().sha256
        if role == "reproducibility":
            assert evidence["assertion"] == "unknown"
    assert restore_candidate_history_snapshot(candidate.copy_bytes(), LIMITS, review.history_id, LIMITS).output.copy_bytes() == bound
    for member in ("shared/evidence.bin", TARGET_PATH):
        assert after.read_member(member).copy_bytes() == before.read_member(member).copy_bytes()
    return candidate.copy_bytes()


def check_room_move(archive, original_pcm):
    before = inspect_edition_ostfp(archive, LIMITS)
    identity = before.original.identify()
    review = ProductionWaveEvidenceReview("before-room-move", "history/before-room-move.ostfp",
        {"generation": "move-generation", "reproducibility": "move-reproducibility"}, 16_000)
    unchanged = stage_ostfp_native_audio_region_move(archive, identity, LIMITS, "room-region", 480, 64, review=review)
    assert unchanged.copy_bytes() == archive
    for bad_start in (-1, (1 << 53) - 1):
        try:
            stage_ostfp_native_audio_region_move(archive, identity, LIMITS, "room-region", bad_start, 64, review=review)
        except SdkError as error:
            assert error.diagnostic.code == "SDK.INVALID_ARGUMENT"
        else:
            raise AssertionError("Accepted invalid move")
    moved = stage_ostfp_native_audio_region_move(archive, identity, LIMITS, "room-region", 240, 64, review=review)
    after = inspect_edition_ostfp(moved.copy_bytes(), LIMITS)
    room, take = after.inspect_native_audio_region_placements(("room-region", "take-region"), 64)
    assert take == before.inspect_native_audio_region_placement("take-region", 64)
    assert (room.start.source_tick, room.end.source_tick, room.source_start_frame, room.source_frame_count) == (240, 720, 2, 4)
    assert after.read_member(PRODUCTION).copy_bytes() == before.read_member(PRODUCTION).copy_bytes().replace(
        b'"startTick": 480', b'"startTick": 240')
    assert restore_candidate_history_snapshot(moved.copy_bytes(), LIMITS, review.history_id, LIMITS).output.copy_bytes() == archive
    rendered = render_reference_pcm(after, (room, take))
    assert rendered[:22_500] == original_pcm[:22_500]
    assert rendered[22_500:22_516] == original_pcm[45_000:]
    assert not any(rendered[22_516:])
    return rendered


def check_faded_overlap(bound, room):
    source = bind_ostfp_production_wave(bound.copy_bytes(), bound.identify(), LIMITS, "room", "pkg-room", "recordings/room.wav", room)
    before = inspect_edition_ostfp(source.copy_bytes(), LIMITS)
    moved = stage_ostfp_native_audio_region_move(source.copy_bytes(), source.identify(), LIMITS, "room-region", 0, 64)
    after = inspect_edition_ostfp(moved.copy_bytes(), LIMITS)
    moved_room, take = after.inspect_native_audio_region_placements(("room-region", "take-region"), 64)
    assert moved_room.start.source_tick == take.start.source_tick == 0
    assert moved_room.end.source_tick == take.end.source_tick == 480
    assert (moved_room.source_start_frame, moved_room.source_frame_count) == (2, 4)
    previous = before.read_member(PRODUCTION).copy_bytes()
    assert after.read_member(PRODUCTION).copy_bytes() == previous.replace(b'"startTick": 480', b'"startTick": 0')
    assert after.read_member("recordings/room.wav").copy_bytes() == room
    assert after.read_member(TARGET_PATH).copy_bytes() == before.read_member(TARGET_PATH).copy_bytes()
    return moved.copy_bytes()


def mix_faded_overlap(project, expected_boundaries, source_segments=None, *, channel_id=None, source_ticks=None):
    """Return unquantized fixture samples in units of 1 / scale PCM16."""
    production = json.loads(project.read_member(PRODUCTION).copy_bytes())
    region_ids = tuple(region["id"] for region in production["audioRegions"]
                       if region["id"] in {"take-region", "room-region", "alternate-room-output", "third-region", "fit-layer-region"}
                       and (channel_id is None or region["channelId"] == channel_id))
    by_id = {row["id"]: row for row in production["audioRegions"]}
    native_ids = tuple(identifier for identifier in region_ids if by_id[identifier]["playbackMode"] == "native")
    placed = {position.region_id: position for position in project.inspect_native_audio_region_placements(native_ids, 64)}
    duration = len(expected_boundaries) - 1
    positions = read_core_source_frame_positions(project.score.original.copy_bytes(), tuple(range(duration + 1)),
                                                  48_000, LIMITS.max_expanded_bytes, 64)
    stride = 16  # Both fixture tempo maps have exact boundaries on this subframe grid.
    assert all(stride % int(row.denominator) == 0 for row in positions)
    boundaries = [int(row.numerator) * (stride // int(row.denominator)) for row in positions]
    assert boundaries == expected_boundaries
    widths = [end - start for start, end in zip(boundaries, boundaries[1:])]
    unit = prod(set(widths)) * prod({length for region in production["audioRegions"]
                                    for length in (region["fadeInTicks"], region["fadeOutTicks"]) if length})
    source_positions = []
    visit_start = 0
    for start, end, *selection in source_segments or [(0, duration)]:
        first, last = boundaries[start], boundaries[end]
        visit_end = visit_start + last - first
        audible = selection[0] if selection else None
        source_positions.extend((first + output_frame * stride - visit_start, audible) for output_frame in
                                range((visit_start + stride - 1) // stride, (visit_end + stride - 1) // stride))
        visit_start = visit_end
    phases = []
    for at, _ in source_positions:
        tick = next(index for index in range(duration) if boundaries[index + 1] > at)
        width = widths[tick]
        phases.append((tick * width + at - boundaries[tick], width))
    if source_ticks is not None:
        source_ticks.extend(numerator / denominator for numerator, denominator in phases)
    mixed = [[0, 0] for _ in source_positions]
    for region_id in region_ids:
        row = by_id[region_id]
        position = placed.get(region_id)
        assert (row["startTick"], row["durationTicks"], row["gainDb"]) == (0, duration, 0)
        if position is None:
            assert row["playbackMode"] == "fit" and row["pitchPolicy"] == "followRate"
            assert (row["sourceStartFrame"], row["sourceFrameCount"]) == (5, 63)
        else:
            assert position.start.source_tick == 0 and position.end.source_tick == duration
        # Slice selection supplies the effective gate for each Visit.
        assert not row["mute"] or source_segments is not None
        resource = project.resolve_resource(PRODUCTION, "productionAsset", row["sourceAssetId"]).copy_bytes()
        with wave.open(BytesIO(resource), "rb") as wav:
            sample_rate = wav.getframerate()
            assert wav.getsampwidth() == 2
            if position:
                assert sample_rate == position.sample_rate_hz
            channels = wav.getnchannels()
            wav.setpos(row["sourceStartFrame"])
            crop = wav.readframes(row["sourceFrameCount"])
            assert len(crop) == row["sourceFrameCount"] * channels * 2
        fit_frames = None
        if position is None:
            plan = project.inspect_plan_source_ticks("fade-plan", range(len(phases)), 48_000, len(phases) + 128)
            ticks = [(int(point.source_tick.numerator), int(point.source_tick.denominator)) for point in plan]
            assert all(n * expected_d == expected_n * d
                       for (n, d), (expected_n, expected_d) in zip(ticks, phases, strict=True))
            fit_frames = project.inspect_fit_audio_region_frames(region_id, [point.source_tick for point in plan], len(ticks) + 64)
        expected_fit_frames = {0: 5, 23: 25, 24: 47, 54: 67, 55: 5, 79: 47, 109: 67}
        for frame, (at, audible) in enumerate(source_positions):
            if audible is not None and region_id not in audible:
                continue
            tick = next(index - 1 for index, boundary in enumerate(boundaries) if boundary > at)
            width = widths[tick]
            tick_numerator = tick * width + at - boundaries[tick]
            # The reference fit renderer floors the selected frame phase.
            source_frame = (at * sample_rate // (stride * 48_000) if position else
                            row["sourceFrameCount"] * tick_numerator // (duration * width))
            assert source_frame < row["sourceFrameCount"]
            if fit_frames is not None:
                exact = fit_frames[frame]
                source_index = int(exact.numerator) // int(exact.denominator)
                assert source_index == row["sourceStartFrame"] + source_frame
                if frame in expected_fit_frames:
                    assert source_index == expected_fit_frames[frame]
                source_frame = source_index - row["sourceStartFrame"]
            values = struct.unpack_from("<" + "h" * channels, crop, source_frame * channels * 2)
            fade_in = unit // row["fadeInTicks"] // width * tick_numerator if row["fadeInTicks"] else unit
            fade_out = unit // row["fadeOutTicks"] // width * (duration * width - tick_numerator) if row["fadeOutTicks"] else unit
            weight = min(unit, fade_in, fade_out)
            mixed[frame][0] += values[0] * weight
            mixed[frame][1] += values[-1] * weight
    return mixed, unit


def render_faded_overlap(project, expected_boundaries, source_segments=None):
    mixed, scale = mix_faded_overlap(project, expected_boundaries, source_segments)
    return [tuple((sample * 2 + scale) // (2 * scale) for sample in pair) for pair in mixed]


def render_routed_visit_fixture(project):
    segments = []
    for visit_id in ("fade-cut", "fade-repeat"):
        visit = project.inspect_audio_visit("fade-plan", visit_id, 512)
        assert [row.entry for row in visit.segments] == ["visit-entry", "hard-cut"]
        segments.extend((segment.source_start_tick, segment.source_end_tick,
                         {row.region_id for row in visit.slices if row.segment_index == index})
                        for index, segment in enumerate(visit.segments))
    boundaries = [0, 375, 875, 1375]
    room, room_scale = mix_faded_overlap(project, boundaries, segments, channel_id="room-track")
    dry, dry_scale = mix_faded_overlap(project, boundaries, segments, channel_id="take-track")
    assert len(room) == len(dry) == 110 and all(left == right for left, right in room)
    wet = tuple(left / (room_scale * 32768) for left, _ in room)
    count = len(wet)
    graph_ids = {device.device_id: device.graph_id for device in project.portable_device_dependencies if device.status == "mapped"}
    for slot in project.inspect_production_device_chain("room-track"):
        if not slot.enabled or slot.bypass:
            continue
        graph_id = graph_ids[slot.device_id]
        result = render_portable_dsp_serial(project, graph_id, struct.pack(f"<{count}d", *wet),
            {"sampleRateHz": 48000, "channels": 1, "includeTail": False, "maxFrames": count,
             "maxNodeSamples": count * 2, "maxDelaySamples": 2})
        assert result["status"] == "complete" and result["completedFrames"] == count
        actual = struct.unpack(f"<{count}d", result["output"].copy_bytes())
        if graph_id == "fixed-kernel":
            previous = (0, *wet[:-1])
            expected = tuple(-current / 64 - last * 5 / 256 for current, last in zip(wet, previous))
            if any(wet):
                assert all(previous[index] != 0 and actual[index] != -wet[index] / 64 for index in (24, 55))
        elif graph_id == "clip":
            expected = tuple(max(-1 / 16, min(1 / 16, sample)) for sample in wet)
        else:
            gain = {"boost": 4, "skip": 0}[graph_id]
            expected = tuple(sample * gain for sample in wet)
        assert actual == expected
        wet = actual
    return b"".join(struct.pack("<hh", *(floor(value / dry_scale + filtered * 32768 + 0.5) for value in frame))
                    for frame, filtered in zip(dry, wet))


def check_precise_manifest_edits(region_archive, visit_archive, directory):
    def prepare(name, archive):
        project = inspect_edition_ostfp(archive, LIMITS)
        members = {path: project.read_member(path).copy_bytes() for path in project.member_paths}
        manifest = members["manifest.json"].rstrip()
        members["manifest.json"] = manifest[:-1] + b',"metadata":{"amount":0.50000000000000000001}}'
        source = ByteSequence.capture(write_fixture_package(members), LIMITS.max_archive_bytes)
        (directory / f"precise-{name}-input.ostfp").write_bytes(source.copy_bytes())
        return source

    def check_manifest(before, after):
        original = inspect_edition_ostfp(before.copy_bytes(), LIMITS)
        edited = inspect_edition_ostfp(after.copy_bytes(), LIMITS)
        old_pin = original.read_member(PRODUCTION).identify().sha256.encode("ascii")
        new_pin = edited.read_member(PRODUCTION).identify().sha256.encode("ascii")
        assert old_pin != new_pin
        assert edited.read_member("manifest.json").copy_bytes() == (
            original.read_member("manifest.json").copy_bytes().replace(old_pin, new_pin, 1)
        )

    region = prepare("region", region_archive)
    cropped = stage_ostfp_native_audio_region_crop(region.copy_bytes(), region.identify(), LIMITS, "take-region", 1, 6, 64)
    moved = stage_ostfp_native_audio_region_move(cropped.copy_bytes(), cropped.identify(), LIMITS, "take-region", 240, 64)
    check_manifest(region, cropped)
    check_manifest(cropped, moved)
    (directory / "precise-region-result.ostfp").write_bytes(moved.copy_bytes())
    check_native_region_wave_layout(cropped.copy_bytes(), directory)

    visit = prepare("visit", visit_archive)
    selected = stage_ostfp_audio_visit_comp_selection(visit.copy_bytes(), visit.identify(), LIMITS,
                                                      "room-group", "fade-plan", "fade-repeat", "alternate-comp", 512)
    cleared = clear_ostfp_audio_visit_comp_selection(selected.copy_bytes(), selected.identify(), LIMITS,
                                                     "room-group", "fade-plan", "fade-repeat", 512)
    check_manifest(visit, selected)
    check_manifest(selected, cleared)
    (directory / "precise-visit-result.ostfp").write_bytes(cleared.copy_bytes())


def check_native_region_wave_layout(archive, directory):
    project = inspect_edition_ostfp(archive, LIMITS)
    members = {path: project.read_member(path).copy_bytes() for path in project.member_paths}
    placement = project.inspect_native_audio_region_placement("take-region", 64)
    production = json.loads(members[PRODUCTION])
    asset_index = next(i for i, asset in enumerate(production["assets"]) if asset["id"] == placement.source_asset_id)
    asset = production["assets"][asset_index]
    original_asset = dict(asset)
    operations = (
        (stage_ostfp_native_audio_region_crop, (2, 4)),
        (stage_ostfp_native_audio_region_crop, (placement.source_start_frame, placement.source_frame_count)),
        (stage_ostfp_native_audio_region_move, (240,)),
    )
    cases = []
    for label, field, value in (
        ("short-count", "frameCount", original_asset["frameCount"] - 1),
        ("long-count", "frameCount", original_asset["frameCount"] + 1),
        ("wrong-channels", "audioChannels", 1 if original_asset["audioChannels"] == 2 else 2),
    ):
        asset.update(original_asset)
        asset[field] = value
        manifest = json.loads(members["manifest.json"])
        changed = encode(production)
        descriptor = next(row for row in manifest["documents"] if row["path"] == PRODUCTION)
        descriptor["sha256"] = digest(changed)
        bad = write_fixture_package({**members, PRODUCTION: changed, "manifest.json": encode(manifest)})
        snapshot = inspect_edition_ostfp(bad, LIMITS)
        assert snapshot.read_member(TARGET_PATH).copy_bytes() == members[TARGET_PATH]
        pointer = f"/assets/{asset_index}/{field}"
        for operation, args in operations:
            mutable = bytearray(bad)
            try:
                operation(mutable, snapshot.original.identify(), LIMITS, "take-region", *args, 64)
            except SdkError as error:
                assert (error.diagnostic.code, error.pointer) == ("SDK.INVALID_STRUCTURE", pointer), error
            else:
                raise AssertionError(f"{operation.__name__} accepted a mismatched WAV layout: {label}")
            assert mutable == bad
        path = f"native-region-{label}.ostfp"
        (directory / path).write_bytes(bad)
        cases.append({"path": path, "pointer": pointer})
    (directory / "native-region-layout.json").write_bytes(encode(cases))


def main():
    take, room = pcm_wav(2, 44100), pcm_wav(1, 48000)
    mix_inputs = []
    mix_outputs = {}
    alternate_room = pcm_wav(1, 48000, 128, scale=-1)
    for label, tempo, frames, boundaries, checks in (
        ("overlap-render", False, 64, [0, 375, 750],
         {0: (512, 512), 1: (651, 635), 23: (6345, 2011), 24: (6496, 1999), 46: (449, 134)}),
        ("tempo-fade-render", True, 128, [0, 375, 875, 1375],
         {0: (512, 512), 23: (4901, 2734), 24: (5148, 2802), 54: (13880, 4196), 55: (14066, 4182), 85: (649, 188)}),
    ):
        mix_take, mix_room = pcm_wav(2, 44100, frames), pcm_wav(1, 48000, frames)
        mix_input = fixture(mix_take, mix_room, frame_count=frames, overlap_render=True, tempo_change=tempo)
        mix_identity = inspect_edition_ostfp(mix_input, LIMITS).original.identify()
        mix_bound = bind_ostfp_production_wave(mix_input, mix_identity, LIMITS, "take", "pkg-take", TARGET_PATH, mix_take)
        mix_full = bind_ostfp_production_wave(mix_bound.copy_bytes(), mix_bound.identify(), LIMITS, "room", "pkg-room", "recordings/room.wav", mix_room)
        mix_moved = stage_ostfp_native_audio_region_move(mix_full.copy_bytes(), mix_full.identify(), LIMITS, "room-region", 0, 64)
        mix_project = inspect_edition_ostfp(mix_moved.copy_bytes(), LIMITS)
        pcm = render_faded_overlap(mix_project, boundaries)
        assert len(pcm) == max(checks) + 1 and all(pcm[frame] == expected for frame, expected in checks.items())
        mix_inputs.append((label, mix_input, mix_identity, LIMITS, "take", "pkg-take", TARGET_PATH, mix_take, None))
        mix_outputs[label] = (mix_room, b"".join(struct.pack("<hh", *pair) for pair in pcm))
        if tempo:
            visit = mix_project.inspect_audio_visit("fade-plan", "fade-cut", 256)
            source_segments = [(segment.source_start_tick, segment.source_end_tick) for segment in visit.segments]
            assert source_segments == [(0, 1), (2, 3)]
            assert [segment.entry for segment in visit.segments] == ["visit-entry", "hard-cut"]
            resumed = {row.region_id: row for row in visit.slices if row.segment_index == 1}
            assert all(row.region_start_offset_ticks == 2 and row.phase.status == "integrated" for row in resumed.values())
            assert (resumed["take-region"].phase.start.numerator, resumed["take-region"].phase.start.denominator) == ("25725", "512")
            assert (resumed["room-region"].phase.start.numerator, resumed["room-region"].phase.start.denominator) == ("907", "16")
            cut = render_faded_overlap(mix_project, boundaries, source_segments)
            assert len(cut) == 55 and cut[:24] == pcm[:24]
            assert cut[24] == (13952, 4148) and cut[-1] == (476, 138)
            cut_pcm = b"".join(struct.pack("<hh", *pair) for pair in cut)
            route = mix_project.inspect_performance_plan_route("fade-plan")
            assert [(row["visitId"], row["sourceTick"], row["performanceTick"]) for row in route["visits"]] == [
                ("fade-cut", 0, 0), ("fade-repeat", 0, 2),
            ]
            assert mix_project.inspect_audio_visit("fade-plan", "fade-repeat", 256) == visit
            plan_segments = [segment for item in route["visitSegments"] for segment in item["segments"]]
            assert [(row["sourceStartTick"], row["performanceStartTick"], row["durationTicks"]) for row in plan_segments] == [
                (0, 0, 1), (2, 1, 1), (0, 2, 1), (2, 3, 1),
            ]
            repeat_pcm = render_faded_overlap(mix_project, boundaries,
                [(row["sourceStartTick"], row["sourceStartTick"] + row["durationTicks"]) for row in plan_segments])
            assert len(repeat_pcm) == 110 and repeat_pcm[:55] == cut
            assert [repeat_pcm[index] for index in (55, 79, 109)] == [(514, 511), (13935, 4044), (260, 75)]
            repeated_pcm = b"".join(struct.pack("<hh", *pair) for pair in repeat_pcm)
            for case, alternate, repeated_comp, repeated_region, samples in (
                ("selective-repeat-render", None, None, None, [(2, -1), (6594, -3297), (123, -61)]),
                ("alternate-repeat-render", alternate_room, "alternate-comp", "alternate-room-output",
                 [(-510, -513), (-746, -10638), (-14, -198)]),
            ):
                selective = fixture(mix_take, mix_room, frame_count=frames, overlap_render=True, tempo_change=True,
                                    mute_repeated_room=alternate is None, alternate_room=alternate)
                identity = inspect_edition_ostfp(selective, LIMITS).original.identify()
                bound = bind_ostfp_production_wave(selective, identity, LIMITS, "take", "pkg-take", TARGET_PATH, mix_take)
                full = bind_ostfp_production_wave(bound.copy_bytes(), bound.identify(), LIMITS,
                                                 "room", "pkg-room", "recordings/room.wav", mix_room)
                if alternate is not None:
                    full = bind_ostfp_production_wave(full.copy_bytes(), full.identify(), LIMITS,
                                                     "alternate-room", "pkg-alternate", "recordings/alternate-room.wav", alternate)
                    repeat_base = full
                    repeat_identity = full.identify()
                    repeat_candidate = stage_repeated_room_selection(full, repeat_identity, repeated_comp)
                    repeat_rival = stage_repeated_room_selection(full, repeat_identity, None)
                    full = ByteSequence.capture(repeat_candidate, LIMITS.max_archive_bytes)
                project = inspect_edition_ostfp(full.copy_bytes(), LIMITS)
                selected_segments = []
                for visit_id, comp_id, origin, output in (("fade-cut", "room-comp", "saved", "room-region"),
                                                           ("fade-repeat", repeated_comp, "visit", repeated_region)):
                    selected = project.inspect_audio_visit("fade-plan", visit_id, 512)
                    group, = selected.groups
                    assert (group.group_id, group.comp_id, group.source) == ("room-group", comp_id, origin)
                    for index, segment in enumerate(selected.segments):
                        audible = {row.region_id for row in selected.slices if row.segment_index == index}
                        assert audible == ({"take-region", output} if output else {"take-region"})
                        selected_segments.append((segment.source_start_tick, segment.source_end_tick, audible))
                selective_pcm = render_faded_overlap(project, boundaries, selected_segments)
                assert len(selective_pcm) == 110 and selective_pcm[:55] == repeat_pcm[:55]
                assert [selective_pcm[i] for i in (55, 79, 109)] == samples
                assert project.read_member("recordings/room.wav").copy_bytes() == mix_room
                if alternate is not None:
                    assert project.read_member("recordings/alternate-room.wav").copy_bytes() == alternate
                    point = project.inspect_visit_playback("fade-plan", "fade-repeat", 1, 512)
                    selected = next(region for region in point.playback.regions if region.id == repeated_region)
                    assert not selected.region_muted and selected.status == "bound"
                    default = {region.id: region for region in project.inspect_playback_at(point.playback.source_tick).regions}
                    assert not default["room-region"].region_muted and default[repeated_region].region_muted
                mix_inputs.append((case, selective, identity, LIMITS, "take", "pkg-take", TARGET_PATH, mix_take, None))
                mix_outputs[case] = (mix_room, b"".join(struct.pack("<hh", *pair) for pair in selective_pcm))
    fade_cases = []
    for label, options, error in (
        ("faded-overlap", {"fades": (60, 120)}, None),
        ("invalid-fade", {"fades": (300, 200)}, "SDK.INVALID_STRUCTURE"),
        ("managed-take", {"managed_take": True}, "SDK.UNSUPPORTED_FORMAT"),
    ):
        original = fixture(take, room, **options)
        identity = inspect_edition_ostfp(original, LIMITS).original.identify()
        bound = bind_ostfp_production_wave(original, identity, LIMITS, "take", "pkg-take", TARGET_PATH, take)
        if error is None:
            expected_overlap = check_faded_overlap(bound, room)
        else:
            try:
                stage_ostfp_native_audio_region_move(bound.copy_bytes(), bound.identify(), LIMITS, "take-region", 240, 64)
            except SdkError as failure:
                assert failure.diagnostic.code == error
                if label == "invalid-fade":
                    assert failure.pointer == "/audioRegions/0/fadeOutTicks"
            else:
                raise AssertionError(f"Accepted {label} move")
        fade_cases.append((label, original, identity, LIMITS, "take", "pkg-take", TARGET_PATH, take, None))
    source = fixture(take, room)
    project = inspect_edition_ostfp(source, LIMITS)
    expected = project.original.identify()
    candidate = bind_ostfp_production_wave(source, expected, LIMITS, "take", "pkg-take", TARGET_PATH, take).copy_bytes()
    reopened = inspect_edition_ostfp(candidate, LIMITS)
    assert [item.resource_id for item in reopened.unbound_resources] == ["room"]
    assert reopened.resolve_resource(PRODUCTION, "productionAsset", "take").copy_bytes() == take
    placement = reopened.inspect_native_audio_region_placement("take-region", 64)
    assert (placement.sample_rate_hz, placement.source_frame_count) == (44100, 8)
    cropped_plain = stage_ostfp_native_audio_region_crop(candidate, reopened.original.identify(), LIMITS, "take-region", 1, 6, 64)
    plain_after = inspect_edition_ostfp(cropped_plain.copy_bytes(), LIMITS)
    assert "history" not in json.loads(plain_after.read_member("manifest.json").copy_bytes())
    assert plain_after.inspect_native_audio_region_placement("take-region", 64).source_start_frame == 1
    assert all(reopened.read_member(name).copy_bytes() == project.read_member(name).copy_bytes()
               for name in project.member_paths if name != "manifest.json")
    shared = fixture(take, room, companions=True)
    shared_project = inspect_edition_ostfp(shared, LIMITS)
    shared_expected = shared_project.original.identify()
    shared_candidate = bind_ostfp_production_wave(shared, shared_expected, LIMITS, "take", "pkg-take", TARGET_PATH, take).copy_bytes()
    shared_reopened = inspect_edition_ostfp(shared_candidate, LIMITS)
    cropped_shared = stage_ostfp_native_audio_region_crop(
        shared_candidate, shared_reopened.original.identify(), LIMITS, "take-region", 1, 6, 64)
    cropped_shared_project = inspect_edition_ostfp(cropped_shared.copy_bytes(), LIMITS)
    old_pin = shared_reopened.read_member(PRODUCTION).identify().sha256.encode()
    new_pin = cropped_shared_project.read_member(PRODUCTION).identify().sha256.encode()
    assert new_pin != old_pin
    for role in ("expression", "dsp"):
        path = f"companions/{role}.json"
        original_bytes = shared_reopened.read_member(path).copy_bytes()
        assert cropped_shared_project.read_member(path).copy_bytes() == original_bytes.replace(old_pin, new_pin)
        assert cropped_shared_project.resolve_resource(path, role + "Resource", "shared").copy_bytes() == (
            shared_reopened.read_member("shared/evidence.bin").copy_bytes()
        )
    assert cropped_shared_project.resolve_resource(PRODUCTION, "productionAsset", "take").copy_bytes() == take
    with_lane = fixture(take, room, companions=True, expression_lane=True)
    lane_expected = inspect_edition_ostfp(with_lane, LIMITS).original.identify()
    lane_bound = bind_ostfp_production_wave(with_lane, lane_expected, LIMITS, "take", "pkg-take", TARGET_PATH, take)
    try:
        stage_ostfp_native_audio_region_crop(lane_bound.copy_bytes(), lane_bound.identify(), LIMITS, "take-region", 1, 6, 64)
    except SdkError as error:
        assert error.diagnostic.code == "SDK.UNSUPPORTED_FORMAT"
    else:
        raise AssertionError("Crop accepted a companion with an active Expression lane")
    assert all(shared_reopened.read_member(name).copy_bytes() == shared_project.read_member(name).copy_bytes()
               for name in shared_project.member_paths if name != "manifest.json")
    for role in ("expression", "dsp"):
        assert shared_reopened.resolve_resource(f"companions/{role}.json", role + "Resource", "shared").copy_bytes() == (
            shared_project.read_member("shared/evidence.bin").copy_bytes()
        )
    opaque = fixture(take, room, opaque=True)
    opaque_expected = inspect_edition_ostfp(opaque, LIMITS).original.identify()
    active = fixture(take, room, active_evidence=True)
    active_expected = inspect_edition_ostfp(active, LIMITS).original.identify()
    history = fixture(take, room, companions=True, archived=active)
    history_project = inspect_edition_ostfp(history, LIMITS)
    history_expected = history_project.original.identify()
    history_candidate = bind_ostfp_production_wave(history, history_expected, LIMITS, "take", "pkg-take", TARGET_PATH, take).copy_bytes()
    history_reopened = inspect_edition_ostfp(history_candidate, LIMITS)
    assert history_reopened.history == history_project.history
    restored = restore_candidate_history_snapshot(history_candidate, LIMITS, "reviewed", LIMITS)
    assert restored.output.copy_bytes() == active and restored.output_identity == active_expected
    assert history_reopened.resolve_resource(PRODUCTION, "productionAsset", "take").copy_bytes() == take
    reviewed = ProductionWaveEvidenceReview("before-bind", "history/before-bind.ostfp",
                                            {"generation": "bound-generation", "reproducibility": "bound-reproducibility"}, 16_000)
    mixed = fixture(take, room, companions=True, active_evidence=True, pin_dsp=False)
    mixed_expected = inspect_edition_ostfp(mixed, LIMITS).original.identify()
    mixed_bound = bind_ostfp_production_wave(mixed, mixed_expected, LIMITS, "take", "pkg-take", TARGET_PATH, take, review=reviewed)
    mixed_review = ProductionWaveEvidenceReview("before-mixed-crop", "history/before-mixed-crop.ostfp",
        {"generation": "mixed-crop-generation", "reproducibility": "mixed-crop-reproducibility"}, 16_000)
    mixed_cropped = check_reviewed_companion_crop(mixed_bound.copy_bytes(), mixed_review)
    tempo_source = fixture(take, room, active_evidence=True, tempo_change=True)
    tempo_identity = inspect_edition_ostfp(tempo_source, LIMITS).original.identify()
    tempo_bound = bind_ostfp_production_wave(tempo_source, tempo_identity, LIMITS, "take", "pkg-take", TARGET_PATH, take, review=reviewed)
    move_review = ProductionWaveEvidenceReview("before-tempo-move", "history/before-tempo-move.ostfp",
                                               {"generation": "tempo-move-generation", "reproducibility": "tempo-move-reproducibility"}, 16_000)

    def stage_tempo_move(snapshot, start=241):
        return stage_ostfp_native_audio_region_move(snapshot.copy_bytes(), snapshot.identify(), LIMITS,
                                                   "take-region", start, 64, review=move_review).copy_bytes()

    tempo_moved = stage_tempo_move(tempo_bound)
    tempo_reopened = inspect_edition_ostfp(tempo_moved, LIMITS)
    placed = tempo_reopened.inspect_native_audio_region_placement("take-region", 64)
    assert (placed.start.source_tick, placed.end.source_tick, placed.source_start_frame, placed.source_frame_count) == (241, 721, 0, 8)
    positions = read_core_source_frame_positions(tempo_reopened.score.original.copy_bytes(), (241, 721), 48_000, LIMITS.max_expanded_bytes, 64)
    assert [(row.numerator, row.denominator, row.sample_frame) for row in positions] == [
        ("90375", "16", 5648), ("75125", "4", 18781),
    ]
    tempo_pcm = render_reference_pcm(tempo_reopened, (placed,))
    assert not any(tempo_pcm[:5648 * 4]) and not any(tempo_pcm[5657 * 4:])
    review_request = (active, active_expected, LIMITS, "take", "pkg-take", TARGET_PATH, take)
    reviewed_candidate = bind_ostfp_production_wave(*review_request, review=reviewed).copy_bytes()
    rebound = inspect_edition_ostfp(reviewed_candidate, LIMITS)
    new_evidence = json.loads(rebound.read_member("evidence/reproducibility.json").copy_bytes())
    assert new_evidence["assertion"] == "unknown" and new_evidence["id"] == "bound-reproducibility"
    assert new_evidence["subject"]["bindings"][-1]["resourceId"] == "take"
    assert new_evidence["subject"]["history"][-1]["sha256"] == active_expected.sha256
    assert json.loads(rebound.read_member("evidence/generation.json").copy_bytes())["id"] == "bound-generation"
    assert rebound.resolve_resource(PRODUCTION, "productionAsset", "take").copy_bytes() == take
    assert restore_candidate_history_snapshot(reviewed_candidate, LIMITS, reviewed.history_id, LIMITS).output.copy_bytes() == active
    twice, rendered = check_second_reviewed_binding(active, reviewed_candidate, take, room, reviewed.history_id)
    assert tempo_pcm[5648 * 4:5657 * 4] == rendered[:36]
    moved_pcm = check_room_move(twice, rendered)
    crop_review = ProductionWaveEvidenceReview("before-room-crop", "history/before-room-crop.ostfp",
                                               {"generation": "crop-generation", "reproducibility": "crop-reproducibility"}, 16_000)
    twice_identity = inspect_edition_ostfp(twice, LIMITS).original.identify()
    def stage_room_crop(snapshot):
        staged = stage_ostfp_native_audio_region_crop(snapshot.copy_bytes(), snapshot.identify(),
                                                      LIMITS, "room-region", 3, 3, 64, review=crop_review).copy_bytes()
        placement = inspect_edition_ostfp(staged, LIMITS).inspect_native_audio_region_placement("room-region", 64)
        assert (placement.source_start_frame, placement.source_frame_count) == (3, 3)
        return staged

    cropped = stage_room_crop(ByteSequence.capture(twice, LIMITS.max_archive_bytes))
    winning_crop = stage_ostfp_native_audio_region_crop(twice, twice_identity, LIMITS, "room-region",
                                                        4, 2, 64, review=crop_review).copy_bytes()
    unchanged = stage_ostfp_native_audio_region_crop(twice, twice_identity, LIMITS, "room-region", 2, 4, 64, review=crop_review)
    assert unchanged.copy_bytes() == twice
    for identity, start, count, review, code in (
        (active_expected, 3, 3, crop_review, "SDK.STALE_ARTIFACT"),
        (twice_identity, 3, 3, None, "SDK.UNSUPPORTED_FORMAT"),
        (twice_identity, 1, 0, crop_review, "SDK.INVALID_ARGUMENT"),
        (twice_identity, 7, 2, crop_review, "SDK.INVALID_ARGUMENT"),
    ):
        try:
            stage_ostfp_native_audio_region_crop(twice, identity, LIMITS, "room-region", start, count, 64, review=review)
        except SdkError as error:
            assert error.diagnostic.code == code
        else:
            raise AssertionError(f"Expected crop rejection {code}")
    crop_pcm = check_room_crop(twice, cropped, rendered)

    wrong_project = fixture(take, room, project_id="different-project")
    wrong_metadata = fixture(take, room, frame_count=9)
    bad_cases = [
        ("stale-project", wrong_project, expected, LIMITS, "take", "pkg-take", TARGET_PATH, take, "SDK.STALE_ARTIFACT"),
        ("wrong-audio", source, expected, LIMITS, "take", "pkg-take", TARGET_PATH, room, "SDK.INVALID_ARGUMENT"),
        ("wrong-layout", wrong_metadata, inspect_edition_ostfp(wrong_metadata, LIMITS).original.identify(),
         LIMITS, "take", "pkg-take", TARGET_PATH, take, "SDK.INVALID_ARGUMENT"),
        ("already-bound", candidate, reopened.original.identify(), LIMITS, "take", "another", "duplicate.wav", take, "SDK.UNRESOLVED_RESOURCE"),
        ("duplicate-id", candidate, reopened.original.identify(), LIMITS, "room", "pkg-take", "room.wav", room, "SDK.INVALID_ARGUMENT"),
        ("duplicate-path", candidate, reopened.original.identify(), LIMITS, "room", "room", TARGET_PATH.upper(), room, "SDK.INVALID_ARGUMENT"),
        ("archive-limit", source, expected, OstfpLimits(len(source), 16, 100_000), "take", "pkg-take", TARGET_PATH, take, "SDK.RESOURCE_LIMIT"),
        ("opaque-companion", opaque, opaque_expected, LIMITS, "take", "pkg-take", TARGET_PATH, take, "SDK.UNSUPPORTED_FORMAT"),
        ("active-evidence", active, active_expected, LIMITS, "take", "pkg-take", TARGET_PATH, take, "SDK.UNSUPPORTED_FORMAT"),
    ]
    review_cases = {
        "reviewed-evidence": (reviewed, None),
        "missing-evidence-id": (ProductionWaveEvidenceReview(reviewed.history_id, reviewed.history_path,
                                {"generation": "new-generation"}, 16_000), "SDK.INVALID_ARGUMENT"),
        "history-path-conflict": (ProductionWaveEvidenceReview(reviewed.history_id, TARGET_PATH,
                                   reviewed.new_ids, 16_000), "SDK.INVALID_ARGUMENT"),
        "evidence-limit": (ProductionWaveEvidenceReview(reviewed.history_id, reviewed.history_path,
                          reviewed.new_ids, 1), "SDK.RESOURCE_LIMIT"),
    }
    with TemporaryDirectory() as tmp:
        directory = Path(tmp)
        (directory / "room-source.wav").write_bytes(room)
        for label, (mix_room, _) in mix_outputs.items():
            (directory / f"{label}-room.wav").write_bytes(mix_room)
        (directory / "alternate-room.wav").write_bytes(alternate_room)
        check_precise_manifest_edits(candidate, repeat_base.copy_bytes(), directory)
        (directory / "repeat-comp-candidate.ostfp").write_bytes(repeat_candidate)
        sdk_alternate, sdk_silent, sdk_cleared, sdk_rival = check_visit_comp_writer(
            repeat_base, ByteSequence.capture(with_lane, LIMITS.max_archive_bytes))
        check_visit_comp_media_recovery(repeat_base, sdk_silent, directory)
        check_visit_comp_companions(mix_take, mix_room, alternate_room, directory)
        (directory / "repeat-comp-sdk-alternate.ostfp").write_bytes(sdk_alternate.copy_bytes())
        (directory / "repeat-comp-sdk-silent.ostfp").write_bytes(sdk_silent.copy_bytes())
        (directory / "repeat-comp-sdk-cleared.ostfp").write_bytes(sdk_cleared.copy_bytes())

        def verify_visit_comp_save(archive, state):
            project = inspect_edition_ostfp(archive, LIMITS)
            comp, source, pcm = {
                "edited": ("room-comp", "saved", repeated_pcm),
                "original": (None, "visit", mix_outputs["selective-repeat-render"][1]),
                "rival": ("alternate-comp", "visit", mix_outputs["alternate-repeat-render"][1]),
            }[state]
            segments = []
            for visit_id, expected_comp, expected_source in (("fade-cut", "room-comp", "visit"), ("fade-repeat", comp, source)):
                visit = project.inspect_audio_visit("fade-plan", visit_id, 512)
                group, = visit.groups
                assert (group.group_id, group.comp_id, group.source) == ("room-group", expected_comp, expected_source)
                segments.extend((row.source_start_tick, row.source_end_tick,
                                 {part.region_id for part in visit.slices if part.segment_index == index})
                                for index, row in enumerate(visit.segments))
            replayed = render_faded_overlap(project, [0, 375, 875, 1375], segments)
            assert b"".join(struct.pack("<hh", *pair) for pair in replayed) == pcm

        def clear_reviewed_silence(snapshot):
            return clear_ostfp_audio_visit_comp_selection(snapshot.copy_bytes(), sdk_silent.identify(), LIMITS,
                                                         "room-group", "fade-plan", "fade-repeat", 512).copy_bytes()

        (directory / "repeat-comp-default.pcm").write_bytes(repeated_pcm)
        (directory / "repeat-comp-silence.pcm").write_bytes(mix_outputs["selective-repeat-render"][1])
        (directory / "repeat-comp-alternate.pcm").write_bytes(mix_outputs["alternate-repeat-render"][1])
        check_revision_guarded_recovery(directory / "repeat-comp-public-py.sqlite", sdk_silent.copy_bytes(),
                                        sdk_cleared.copy_bytes(), sdk_rival.copy_bytes(), None,
                                        clear_reviewed_silence, verify_visit_comp_save)
        try:
            stage_repeated_room_selection(ByteSequence.capture(repeat_rival, LIMITS.max_archive_bytes),
                                          repeat_identity, "alternate-comp")
        except SdkError as failure:
            assert failure.diagnostic.code == "SDK.STALE_ARTIFACT"
        else:
            raise AssertionError("Staged a Visit selection against a stale artifact identity")
        check_revision_guarded_recovery(directory / "repeat-comp-save-py.sqlite", repeat_base.copy_bytes(), repeat_candidate,
                                        repeat_rival, "before-repeat-comp",
                                        lambda snapshot: stage_repeated_room_selection(snapshot, repeat_identity, "alternate-comp"))
        (directory / "room-crop.ostfp").write_bytes(cropped)
        check_revision_guarded_recovery(directory / "wave-binding-py.sqlite", active, reviewed_candidate, wrong_project, reviewed.history_id)
        check_revision_guarded_recovery(directory / "crop-save-py.sqlite", twice, cropped, winning_crop,
                                        "before-room-crop", stage_room_crop)
        check_revision_guarded_recovery(directory / "tempo-move-py.sqlite", tempo_bound.copy_bytes(), tempo_moved,
                                        stage_tempo_move(tempo_bound, 720), move_review.history_id, stage_tempo_move)
        cases = []
        for name, archive, expected_identity, limits, resource, asset, path, wav, error in [
                ("correct", source, expected, LIMITS, "take", "pkg-take", TARGET_PATH, take, None),
                ("companions", shared, shared_expected, LIMITS, "take", "pkg-take", TARGET_PATH, take, None),
                ("companion-lane", with_lane, lane_expected, LIMITS, "take", "pkg-take", TARGET_PATH, take, None),
                ("reviewed-companions", mixed, mixed_expected, LIMITS, "take", "pkg-take", TARGET_PATH, take, None),
                ("tempo-move", tempo_source, tempo_identity, LIMITS, "take", "pkg-take", TARGET_PATH, take, None),
                *mix_inputs,
                ("history", history, history_expected, LIMITS, "take", "pkg-take", TARGET_PATH, take, None), *fade_cases, *bad_cases,
                *((label, *review_request, error) for label, (_, error) in review_cases.items())]:
            request = (archive, expected_identity, limits, resource, asset, path, wav)
            review = reviewed if name in ("reviewed-companions", "tempo-move") else review_cases.get(name, (None, None))[0]
            if error:
                try:
                    bind_ostfp_production_wave(*request, review=review)
                except SdkError as failure:
                    assert failure.diagnostic.code == error, (name, failure)
                else:
                    raise AssertionError(f"Accepted {name}")
            (directory / f"{name}.ostfp").write_bytes(archive)
            (directory / f"{name}.wav").write_bytes(wav)
            cases.append({"name": name, "expected": {"sha256": expected_identity.sha256, "byteLength": expected_identity.byte_length},
                          "limits": {"maxArchiveBytes": limits.max_archive_bytes, "maxMembers": limits.max_members,
                                     "maxExpandedBytes": limits.max_expanded_bytes},
                          "resource": resource, "asset": asset, "path": path, "error": error,
                          "review": {"historyId": review.history_id, "historyPath": review.history_path, "newIds": review.new_ids,
                                     "maxDocumentBytes": review.max_document_bytes} if review else None})
        (directory / "cases.json").write_bytes(encode(cases))
        timeout_seconds = int(environ.get("OSTF_DISTRIBUTION_TIMEOUT_MS", "180000")) / 1000
        subprocess.run([sys.argv[1], str(Path(__file__).with_suffix(".mjs")), sys.argv[2], directory],
                       check=True, timeout=timeout_seconds)
        assert rendered == (directory / "reopened-regions-js.pcm").read_bytes()
        assert crop_pcm == (directory / "room-crop-js.pcm").read_bytes()
        assert moved_pcm == (directory / "room-move-js.pcm").read_bytes()
        assert tempo_pcm == (directory / "tempo-move-js.pcm").read_bytes()
        assert expected_overlap == (directory / "faded-overlap-js.ostfp").read_bytes()
        for label, (_, pcm) in mix_outputs.items():
            assert pcm == (directory / f"{label}-js.pcm").read_bytes()
        assert cut_pcm == (directory / "tempo-cut-js.pcm").read_bytes()
        assert repeated_pcm == (directory / "tempo-repeat-js.pcm").read_bytes()
        mixed_peer = inspect_edition_ostfp((directory / "mixed-crop-js.ostfp").read_bytes(), LIMITS)
        mixed_local = inspect_edition_ostfp(mixed_cropped, LIMITS)
        for member in (PRODUCTION, "companions/expression.json", "companions/dsp.json", "shared/evidence.bin", TARGET_PATH):
            assert mixed_peer.read_member(member).copy_bytes() == mixed_local.read_member(member).copy_bytes()
        for label, result in (("correct", candidate), ("companions", shared_candidate),
                              ("companion-lane", lane_bound.copy_bytes()), ("history", history_candidate),
                              ("reviewed-evidence", reviewed_candidate)):
            with ZipFile(BytesIO(result)) as py, ZipFile(directory / f"{label}-bound-js.ostfp") as js:
                assert set(py.namelist()) == set(js.namelist())
                rewritten = {"manifest.json", "evidence/generation.json", "evidence/reproducibility.json"} if label == "reviewed-evidence" else set()
                assert all(py.read(name) == js.read(name) for name in py.namelist() if name not in rewritten)
                if rewritten:
                    for path in rewritten - {"manifest.json"}:
                        assert json.loads(py.read(path)) == json.loads(js.read(path))
                    manifests = [json.loads(archive.read("manifest.json")) for archive in (py, js)]
                    for manifest in manifests:
                        for document in manifest["documents"]:
                            if document["path"] in rewritten:
                                del document["sha256"]  # Member digests were independently verified by each reader.
                    assert manifests[0] == manifests[1]
        if bundle := environ.get("OSTF_VISIT_SIDECHAIN_WAV_BUNDLE"):
            sys.path.insert(0, str(ROOT / "examples/sdk/tools-editing"))
            from check_visit_sidechain_wave import export_fixture

            source = directory / "visit-sidechain-stereo-mono-key-release-silent-repeat"
            export_fixture(source.with_suffix(".ostfp").read_bytes(), source.with_suffix(".f64").read_bytes(),
                           source.with_name(f"{source.name}-rendered.f64").read_bytes(), Path(bundle))
        if library := environ.get("OSTF_VISIT_SIDECHAIN_C_LIBRARY"):
            evidence = check_native_visit_sidechain(directory, Path(library).resolve(strict=True))
            if report := environ.get("OSTF_VISIT_SIDECHAIN_REPORT"):
                with Path(report).open("x", encoding="utf-8") as output:
                    json.dump(evidence, output, indent=2)
                    output.write("\n")
            print("PASS native stereo Visit PCM, mono detector and explicit matrix under three block partitions")
    print("PASS Production WAV binding: reviewed crop, Visit Comp edits, matching 48 kHz PCM, revision-checked save and Undo, and refusals")


if __name__ == "__main__":
    main()
