# SPDX-License-Identifier: MIT
"""Replay an authored retained-audio handoff using the public OSTFP reader."""

import argparse
from copy import copy
from importlib import import_module
from io import BytesIO
import json
from pathlib import Path
import struct
from zipfile import ZipFile, ZipInfo

from ostf_sdk import (
    SDK_VERSION, SdkError, inspect_edition_ostfp, inspect_supplied_ostfp_external_asset,
    inspect_ostfp_tools_edit_scope, inspect_ostfp_velocity_edit_scope,
    migrate_draft_ostfp_to_candidate, migrate_ostfp_to_native_draft,
)

from ostfp_handoff_preview import (
    COVERAGE, LIMITS, digest, encode_mono_pcm16, export_preview, inspect_preview, inspect_subjects, mono_pcm16, prepare_preview,
)


STATE_PATH = "assets/example-native-state.bin"
PRESET = b"OSTF synthetic preset transfer example\n"
AUDIO_URI = "https://example.invalid/ostf-source.wav"
MISSING_MEMBER_CASES = {"input": "assets/source.wav", "retained": "assets/retained.wav", "state": STATE_PATH}


def encode(document):
    return json.dumps(document, ensure_ascii=False, separators=(",", ":")).encode("utf-8")


def replace_pcm_asset(manifest, production, changes, path, pcm, sample_rate_hz=48000):
    payload = changes[path] = encode_mono_pcm16(pcm, sample_rate_hz)
    asset = next(row for row in manifest["assets"] if row["path"] == path)
    resource = next(row for row in production["assets"] if row["uri"] == path)
    asset["sha256"] = resource["sha256"] = digest(payload)
    asset["sizeBytes"] = resource["byteLength"] = len(payload)
    resource["frameCount"] = len(pcm) // 2
    if sample_rate_hz != 48000:
        resource["sampleRateHz"] = sample_rate_hz


def linear_gain_units(frame, rate_factor):
    if frame < 12000 * rate_factor:
        return 22384 * rate_factor + frame
    if frame < 18000 * rate_factor:
        return 34384 * rate_factor + 2 * (frame - 12000 * rate_factor)
    return 46384 * rate_factor - 2 * (frame - 18000 * rate_factor)


def native_gain_reference_96k(project):
    """Author expected Float32 bytes for the dry signal through the bound gain only."""
    encoded = project.read_member("assets/source.wav").copy_bytes()
    frames, pcm = mono_pcm16(encoded, 96000)
    if frames != 60018:
        raise ValueError("Unexpected source extent for the 96 kHz gain fixture.")
    samples = pcm[11 * 2:(11 + 60000) * 2]
    stereo = BytesIO()
    for frame, (sample,) in enumerate(struct.iter_unpack("<h", samples)):
        value = sample * linear_gain_units(frame, 2) / (32768 * 131072)
        stereo.write(struct.pack("<ff", value, value))
    return {
        "scope": "authored-native-linear-gain",
        "sampleRateHz": 96000,
        "archiveIdentity": project.original.identify().as_dict(),
        "activeFloat32Sha256": digest(stereo.getvalue()),
        "automationPlan": {"clock": "project-audio-frame", "parameter": {"delivery": "sample-hold-per-frame"},
                           "segments": [{"startFrame": 24000, "endFrame": 48000,
                                         "startGain": 22384 / 65536, "endGain": 34384 / 65536},
                                        {"startFrame": 48000, "endFrame": 60000,
                                         "startGain": 34384 / 65536, "endGain": 46384 / 65536},
                                        {"startFrame": 60000, "endFrame": 84000,
                                         "startGain": 46384 / 65536, "endGain": 22384 / 65536}]},
    }


def add_external_audio(manifest, production, audio, *, asset_id, on_missing, start_tick, frame_count):
    identity = digest(audio)
    manifest["externalAssets"].append({
        "id": asset_id, "uri": AUDIO_URI, "purpose": "audioSource", "sha256": identity,
        "authorizationRequired": True, "onMissing": on_missing,
    })
    total_frames, _ = mono_pcm16(audio)
    retained = next(row for row in production["channels"] if row["id"] == "retained")
    production["channels"].append({**retained, "id": "external-track"})
    source = next(row for row in production["audioRegions"] if row["id"] == "source-region")
    production["audioRegions"].append({
        **source, "id": "external-region", "channelId": "external-track", "sourceAssetId": "external-wave",
        "startTick": start_tick, "durationTicks": 240, "sourceStartFrame": 17, "sourceFrameCount": frame_count,
    })
    production["assets"].append({
        "id": "external-wave", "uri": AUDIO_URI, "purpose": "audioSource", "mediaType": "audio/wav",
        "sha256": identity, "byteLength": len(audio), "frameCount": total_frames, "sampleRateHz": 48000, "audioChannels": 1,
    })


def make_project(migrated, *, state=None, graph_gain=None, change_input=False,
                 measured_fixture=False, with_delay=False, with_tempo_change=False, with_media_offsets=False,
                 with_filter=False, automation_interpolation=None,
                 native_preflight_rate=None, require_preset=False, required_audio=None, playback_preset=None,
                 playback_state=None, effect_format="clap", linear_sample_rate=48000, optional_audio=None):
    if linear_sample_rate != 48000 and (
            automation_interpolation != "linear" or linear_sample_rate not in (44100, 96000)):
        raise ValueError("Alternate rates are defined for the linear acceptance fixture only.")
    manifest = json.loads(migrated.read_member("manifest.json").copy_bytes())
    production = json.loads(migrated.read_member("production.json").copy_bytes())
    dsp = json.loads(migrated.read_member("dsp.json").copy_bytes())
    if native_preflight_rate is not None:
        from native_dsp_preflight import reference_graph
        dsp["graphs"].extend(reference_graph(processor, native_preflight_rate, 2)
                             for processor in ("gain-filter-delay", "mono-sidechain-compressor"))
    device, = production["devices"]
    if with_filter:
        effect = import_module("place-external-ostfp-audio")
        device["plugin"] = {"format": "clap", "pluginId": effect.GAIN_PLUGIN}
        if state is None:
            state = effect.GAIN_HEADER + struct.pack("<f", 0.75)
    if state is None:
        state = b"OSTF synthetic native settings\x00"
    device["stateAssetId"] = "native-state"
    production["assets"].append({
        "id": "native-state", "uri": STATE_PATH, "purpose": "pluginState",
        "sha256": digest(state), "byteLength": len(state), "mediaType": "application/octet-stream",
    })
    manifest["assets"].append({
        "id": "packaged-native-state", "path": STATE_PATH, "purpose": "pluginState",
        "sha256": digest(state), "sizeBytes": len(state), "mediaType": "application/octet-stream",
    })
    manifest["bindings"].append({
        "documentPath": "production.json", "resourceKind": "productionAsset",
        "resourceId": "native-state", "assetId": "packaged-native-state",
    })
    changes = {STATE_PATH: state}
    manifest["externalAssets"] = [{
        "id": "required-preset" if require_preset else "optional-preset",
        "uri": "https://example.invalid/ostf-synthetic-preset",
        "purpose": "pluginPreset", "sha256": digest(PRESET if playback_preset is None else playback_preset),
        "authorizationRequired": True, "onMissing": "fail" if require_preset else "warn",
    }]
    if required_audio is not None:
        add_external_audio(manifest, production, required_audio, asset_id="required-audio", on_missing="fail",
                           start_tick=240, frame_count=12000)
    if playback_preset is not None:
        effect = import_module("place-external-ostfp-audio")
        asset_path = "assets/gain-state.bin"
        channel = next(row for row in production["channels"] if row["id"] == "external-track")
        channel["deviceIds"] = ["external-gain"]
        if effect_format in ("clap", "vst3"):
            channel["audioChannels"] = 2
            next(row for row in production["channels"] if row["id"] == channel["outputChannelId"])["audioChannels"] = 2
        production["devices"].append({
            "id": "external-gain", "role": "effect", "enabled": True, "bypass": False,
            "rendererSelection": "native", "onUnavailable": "reportAndPreserve",
            "plugin": {"format": effect_format,
                       "pluginId": {"clap": effect.GAIN_PLUGIN, "vst3": effect.VST3_GAIN_PLUGIN,
                                    "au": effect.AU_GAIN_PLUGIN}[effect_format]},
            "stateAssetId": "external-gain-state",
        })
        data = playback_preset if playback_state is None else playback_state
        fields = {"purpose": "pluginState", "sha256": digest(data), "mediaType": "application/octet-stream"}
        production["assets"].append({"id": "external-gain-state", "uri": asset_path, "byteLength": len(data), **fields})
        manifest["assets"].append({"id": "gain-state-member", "path": asset_path, "sizeBytes": len(data), **fields})
        manifest["bindings"].append({
            "documentPath": "production.json", "resourceKind": "productionAsset", "resourceId": "external-gain-state",
            "assetId": "gain-state-member",
        })
        changes[asset_path] = data
    if graph_gain is not None:
        dsp["graphs"][0]["nodes"][0]["gain"] = graph_gain
    if change_input:
        archived = next(row for row in manifest["assets"] if row["id"] == "package-source-audio")
        source = next(row for row in production["assets"] if row["id"] == "source-audio")
        path = archived["path"]
        new_input = bytearray(migrated.read_member(path).copy_bytes())
        new_input[-1] ^= 1
        changes[path] = bytes(new_input)
        archived["sha256"] = source["sha256"] = digest(new_input)
    if automation_interpolation:
        if not all((measured_fixture, with_delay, with_tempo_change, with_media_offsets, with_filter)):
            raise ValueError("The saved gain fixture requires the cropped gain/filter/delay graph and tempo change.")
        if automation_interpolation not in ("step", "linear"):
            raise ValueError("Expected step or linear gain automation.")
        graph, = dsp["graphs"]
        node = graph["nodes"][0]
        graph["sampleRateHz"] = linear_sample_rate
        node["gain"] = 1
        graph["parameters"] = [{
            "id": "input-level", "nodeId": node["id"], "field": "gain", "minimum": 0, "maximum": 1,
            "scale": "linear", "quantization": "continuous",
        }]
        points = ([(120, 0.25), (720, 46384 / 65536), (1200, 22384 / 65536)]
                  if automation_interpolation == "linear" else [(120, 0.5), (480, 1), (720, 0.25), (1200, 0)])
        production["automation"] = [{
            "id": "input-gain-steps" if automation_interpolation == "step" else "input-gain-linear",
            "interpolation": automation_interpolation, "valueType": "number",
            "target": {"kind": "device", "deviceId": device["id"], "parameterId": "input-level"},
            "points": [{"atTick": tick, "value": value} for tick, value in points],
        }]
    if measured_fixture:
        _, pcm = mono_pcm16(migrated.read_member("assets/source.wav").copy_bytes())
        if with_tempo_change:
            score_path = manifest["score"]["path"]
            score = json.loads(migrated.read_member(score_path).copy_bytes())
            score["timeline"]["tempoChanges"] = [{"at": 0, "bpm": 120}, {"at": 480, "bpm": 240}]
            changes[score_path] = encode(score)
            new_digest = digest(changes[score_path])
            manifest["score"]["sha256"] = production["score"]["sha256"] = dsp["score"]["sha256"] = new_digest
            # A half second at 120 BPM plus a quarter second at 240 BPM.
            if linear_sample_rate == 96000:
                pcm = b"".join(pcm[index:index + 2] * 2 for index in range(0, 60_000, 2))
            frames = {44100: 27_563, 48000: 30_000 if with_media_offsets else 36_000,
                      96000: 60_000}[linear_sample_rate]
            pcm = pcm[:frames * 2]
            dry = struct.pack("<h", -32700) * 11 + pcm + struct.pack("<h", 32700) * 7 if with_media_offsets else pcm
            replace_pcm_asset(manifest, production, changes, "assets/source.wav", dry, linear_sample_rate)
            for region in production["audioRegions"]:
                region["sourceFrameCount"] = frames
                if with_media_offsets:
                    region["startTick"] = 240
                    region["sourceStartFrame"] = 11 if region["id"] == "source-region" else 19
        # Integer oracle. The two interior steps are 12000 and 18000 frames
        # after the cropped start; the exclusive end never contributes.
        output = bytearray()
        previous_scaled = 0
        rate_factor = 2 if linear_sample_rate == 96000 else 1
        for frame, (sample,) in enumerate(struct.iter_unpack("<h", pcm)):
            gain_units, base = 3, 4
            if automation_interpolation == "step":
                gain_units = 2 if frame < 12000 else 4 if frame < 18000 else 1
            elif automation_interpolation == "linear":
                base = 65536 * rate_factor
                gain_units = linear_gain_units(frame, rate_factor)
            scaled = gain_units * sample
            numerator = scaled + previous_scaled if with_filter else scaled
            divisor = base * 2 if with_filter else base
            whole, fraction = divmod(numerator, divisor)
            result = whole + (2 * fraction > divisor or (2 * fraction == divisor and whole % 2 == 1))
            output.extend(struct.pack("<h", result))
            previous_scaled = scaled
        if linear_sample_rate == 44100:
            # This negative fixture has fractional coverage. The retained waveform is
            # deliberately unreviewed and must be refused before DSP comparison.
            output = bytearray(frames * 2)
        if with_delay:
            graph, = dsp["graphs"]
            graph["compensationFrames"] = 3
            graph["tailFrames"] = 7
            graph["nodes"].append({"id": "delay", "kind": "delay", "channels": 1, "delayFrames": 7})
            graph["connections"][-1]["to"] = {"kind": "node", "id": "delay", "port": "in"}
            graph["connections"].append({"from": {"kind": "node", "id": "delay"}, "to": {"kind": "output"}})
            if with_filter:
                graph["tailFrames"] += 1
                graph["nodes"].insert(1, {"id": "average", "kind": "biquad", "channels": 1,
                                          "b0": 0.5, "b1": 0.5, "b2": 0, "a1": 0, "a2": 0})
                edge = graph["connections"][-2]
                delay_input = edge["to"]
                edge["to"] = {"kind": "node", "id": "average", "port": "in"}
                graph["connections"].insert(-1, {"from": {"kind": "node", "id": "average"}, "to": delay_input})
            # Seven raw delay frames minus three presentation-offset frames
            # leave four zeros at the start of the authored interval.
            output = bytearray(8) + output[:-8]
        alternative, = dsp["renderAlternatives"]
        if with_media_offsets:
            alternative["coverage"]["startTick"] = 240
            output = struct.pack("<h", 31000) * 19 + output + struct.pack("<h", -31000) * 5
        replace_pcm_asset(manifest, production, changes, "assets/retained.wav", output, linear_sample_rate)
        expectation = ("Authored PCM16 expectation for gain, averaging filter and delay. " if with_filter else
                       "Authored PCM16 expectation for the portable three-quarter gain graph. ")
        if automation_interpolation:
            expectation = ("Authored PCM16 expectation for saved gain steps, averaging filter and delay. "
                           if automation_interpolation == "step"
                           else "Authored PCM16 expectation for saved linear gain, averaging filter and delay. ")
        if linear_sample_rate == 44100:
            expectation = "Negative fixture with fractional audio-frame coverage. "
        alternative["description"] = expectation + "The native plug-in's relationship to this audio remains unassessed."
    if optional_audio is not None:
        coverage = dsp["renderAlternatives"][0]["coverage"]
        add_external_audio(manifest, production, optional_audio, asset_id="optional-audio", on_missing="warn",
                           start_tick=coverage["startTick"] + coverage["durationTicks"] + 240, frame_count=6000)
    production_bytes = encode(production)
    dsp["productionSha256"] = digest(production_bytes)
    changes.update({"production.json": production_bytes, "dsp.json": encode(dsp)})
    for document in manifest["documents"]:
        if document["path"] in changes:
            document["sha256"] = digest(changes[document["path"]])
    changes["manifest.json"] = encode(manifest)
    stream = BytesIO()
    with ZipFile(stream, "w") as archive:
        for path in dict.fromkeys((*migrated.member_paths, *changes)):
            data = changes[path] if path in changes else migrated.read_member(path).copy_bytes()
            entry = ZipInfo(path)
            # ZipInfo otherwise records a different creator OS on POSIX and Windows.
            entry.create_system = 0
            archive.writestr(entry, data)
    return stream.getvalue()


def export_missing_member_controls(destination, source):
    from ostf_sdk import preflight_edition_ostfp

    cases = {}
    with ZipFile(BytesIO(source)) as original:
        assets = json.loads(original.read("manifest.json"))["assets"]
        for case, path in MISSING_MEMBER_CASES.items():
            index, target = next((index, row["id"]) for index, row in enumerate(assets) if row["path"] == path)
            incomplete = BytesIO()
            with ZipFile(incomplete, "w") as damaged:
                for member in original.infolist():
                    if member.filename != path:
                        damaged.writestr(copy(member), original.read(member))
            payload = incomplete.getvalue()
            report = preflight_edition_ostfp(payload, LIMITS, external_assets={"required-preset": PRESET})
            expected = {"code": "SDK.INVALID_MANIFEST", "cause": f'Declared member "{path}" is absent from the ZIP.',
                        "memberPath": "manifest.json", "pointer": f"/assets/{index}/path", "targetId": target}
            if (report["findings"] != [expected] or report["operations"]["preview"]["status"] != "blocked"
                    or report["operations"]["preserve"]["status"] != "ready"
                    or report["originalIdentity"] != {"sha256": digest(payload), "byteLength": len(payload)}):
                raise AssertionError(report)
            (destination / f"missing-{case}.ostfp").write_bytes(payload)
            cases[case] = report
    return cases


def export_multi_asset_controls(destination, migrated):
    from ostf_sdk import preflight_edition_ostfp, validate_edition_ostfp

    pcm = b"".join(struct.pack("<h", ((frame * 257) % 32749) - 16374) for frame in range(12032))
    audio = encode_mono_pcm16(pcm)
    package = make_project(migrated, require_preset=True, required_audio=audio)
    batch_identity = {"sha256": digest(package), "byteLength": len(package)}
    supplied = {"required-preset": PRESET, "required-audio": audio}
    cases = {}
    for name, assets, code, pointer in (
        ("authorized", supplied, None, None),
        ("missingAudio", {"required-preset": PRESET}, "SDK.UNRESOLVED_RESOURCE", "/externalAssets/1"),
        ("wrongAudio", {"required-preset": PRESET, "required-audio": PRESET}, "SDK.STALE_ARTIFACT",
         "/externalAssets/1/sha256"),
    ):
        assessment = preflight_edition_ostfp(package, LIMITS, external_assets=assets)
        if (assessment["operations"]["read"]["status"] != ("blocked" if code else "ready")
                or assessment["operations"]["preserve"]["status"] != "ready"
                or assessment["originalIdentity"] != batch_identity):
            raise AssertionError(assessment)
        if code:
            finding, = assessment["findings"]
            if (finding["code"], finding["memberPath"], finding["targetId"], finding["pointer"]) != (
                    code, "manifest.json", "required-audio", pointer):
                raise AssertionError(finding)
        elif assessment["findings"] != [{
            "code": "unbound-resource", "cause": "The document resource has no local package binding.",
            "memberPath": "production.json", "targetId": "external-wave",
        }]:
            raise AssertionError(assessment)
        cases[name] = assessment
    mixed = {"required-audio": PRESET, "undeclared": audio, "required-preset": audio}
    for name, assets, expected in (
        ("missingBoth", {}, [
            ("SDK.UNRESOLVED_RESOURCE", "required-preset", "/externalAssets/0"),
            ("SDK.UNRESOLVED_RESOURCE", "required-audio", "/externalAssets/1"),
        ]),
        ("wrongBatch", mixed, [
            ("SDK.STALE_ARTIFACT", "required-preset", "/externalAssets/0/sha256"),
            ("SDK.STALE_ARTIFACT", "required-audio", "/externalAssets/1/sha256"),
            ("SDK.UNRESOLVED_RESOURCE", "undeclared", "/externalAssets"),
        ]),
    ):
        assessment = preflight_edition_ostfp(package, LIMITS, external_assets=assets)
        found = [(finding["code"], finding["targetId"], finding["pointer"]) for finding in assessment["findings"]
                 if finding["memberPath"] == "manifest.json"]
        if (found != expected or len(assessment["findings"]) != len(expected)
                or assessment["operations"]["read"]["status"] != "blocked"
                or assessment["operations"]["preview"]["status"] != "blocked"
                or assessment["operations"]["offlineRender"]["status"] != "blocked"
                or assessment["operations"]["preserve"]["status"] != "ready"
                or assessment["retainedAudioCandidates"]
                or assessment["originalIdentity"] != batch_identity):
            raise AssertionError(assessment)
        preview, payload, opened = inspect_preview(package, {}, COVERAGE, external_assets=assets)
        if (preview.get("code") != "HANDOFF_PREVIEW_BLOCKED" or preview["findings"] != assessment["findings"]
                or payload is not None or opened is not None):
            raise AssertionError(preview)
        first_code, _, first_pointer = expected[0]
        validation = validate_edition_ostfp(package, LIMITS, external_assets=assets)
        if (validation.project is not None or validation.error is None
                or (validation.error.code, validation.error_pointer) != (first_code, first_pointer)):
            raise AssertionError(validation)
        try:
            inspect_edition_ostfp(package, LIMITS, external_assets=assets)
        except SdkError as error:
            if (error.diagnostic.code, error.pointer) != (first_code, first_pointer):
                raise
        else:
            raise AssertionError("An invalid external-asset batch was opened.")
        cases[name] = assessment
    (destination / "required-assets.ostfp").write_bytes(package)
    (destination / "external-audio.wav").write_bytes(audio)
    return cases, audio, package


def export_preset_playback(destination, migrated):
    receiver = import_module("place-external-ostfp-audio")
    pcm = b"".join(struct.pack("<h", 2 * (((frame * 257) % 16381) - 8190)) for frame in range(12032))
    audio = encode_mono_pcm16(pcm)
    half = receiver.GAIN_HEADER + struct.pack("<f", 0.5)
    unity = receiver.GAIN_HEADER + struct.pack("<f", 1.0)
    results = {}
    vst_half = receiver.VST3_GAIN_HEADER + struct.pack("<d", 0.5)
    vst_unity = receiver.VST3_GAIN_HEADER + struct.pack("<d", 1.0)

    def vst_preset(raw, identifier=receiver.VST3_GAIN_PLUGIN):
        return (struct.pack("<4sI32sQ", b"VST3", 1, identifier.encode("ascii"), 80) + raw * 2
                + struct.pack("<4sI4sQQ4sQQ", b"List", 2, b"Comp", 48, 16, b"Cont", 64, 16))

    for name, effect_format, preset, saved, expected in (
        ("half", "clap", half, half, 0.5),
        ("unity", "clap", unity, unity, 1.0),
        ("conflict", "clap", half, unity, "SDK.STALE_ARTIFACT"),
        ("vst3-half", "vst3", vst_preset(vst_half), vst_half, 0.5),
        ("vst3-unity", "vst3", vst_preset(vst_unity), vst_unity, 1.0),
        ("vst3-conflict", "vst3", vst_preset(vst_half), vst_unity, "SDK.STALE_ARTIFACT"),
        ("vst3-wrong-class", "vst3", vst_preset(vst_half, "0" * 32), vst_half, "SDK.UNSUPPORTED_FORMAT"),
    ):
        archive = make_project(migrated, require_preset=True, required_audio=audio, playback_preset=preset,
                               playback_state=saved, effect_format=effect_format)
        supplied = {"required-audio": audio, "required-preset": preset}
        try:
            report = receiver.placement(archive, supplied, digest(archive), "required-audio", "external-region",
                                        effect_format=effect_format)
        except SdkError as error:
            if error.diagnostic.code != expected:
                raise
            report = {"code": error.diagnostic.code, "cause": error.diagnostic.message}
        else:
            if report["effect"]["expectedLinearGain"] != expected:
                raise AssertionError(report)
        (destination / f"effect-{name}.ostfp").write_bytes(archive)
        suffix = "bin" if effect_format == "clap" else "vstpreset"
        (destination / f"effect-{name}.{suffix}").write_bytes(preset)
        results[name] = report
    (destination / "effect-audio.wav").write_bytes(audio)
    return results


def check_required_preset_reader(archive):
    try:
        inspect_edition_ostfp(archive, LIMITS)
    except SdkError as error:
        if error.diagnostic.code != "SDK.UNRESOLVED_RESOURCE":
            raise
        return {"missingCode": error.diagnostic.code,
                "archiveIdentity": {"sha256": digest(archive), "byteLength": len(archive)}}
    raise AssertionError("The edition reader opened an archive without its required external preset.")


def check_required_preset_preflight(archive):
    from ostf_sdk import preflight_edition_ostfp

    missing = preflight_edition_ostfp(archive, LIMITS)
    wrong = preflight_edition_ostfp(archive, LIMITS, external_assets={"required-preset": b"different"})
    authorized = preflight_edition_ostfp(archive, LIMITS, external_assets={"required-preset": PRESET})
    if [result["operations"]["read"]["status"] for result in (missing, wrong, authorized)] != ["blocked", "blocked", "ready"]:
        raise AssertionError("Unexpected external preset preflight statuses.")
    if [result["findings"][0]["code"] for result in (missing, wrong)] != ["SDK.UNRESOLVED_RESOURCE", "SDK.STALE_ARTIFACT"]:
        raise AssertionError("Unexpected external preset preflight diagnostics.")
    if any(result["originalIdentity"]["sha256"] != digest(archive) for result in (missing, wrong, authorized)):
        raise AssertionError("External preset preflight did not preserve the archive identity.")
    return {"missing": missing, "wrong": wrong, "authorized": authorized}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path, help="5.4 example 05-dsp-fallback.ostfp")
    parser.add_argument("--export", type=Path, help="New directory for the archives and expected report")
    parser.add_argument("--released-reader", action="store_true", help="Exercise the public SDK 1.0 reader contract")
    parser.add_argument("--with-portable-replay", action="store_true", help="Include the exact Portable DSP PCM16 fixture")
    parser.add_argument("--with-missing-members", action="store_true", help="Include three damaged OSTFP controls")
    parser.add_argument("--with-preset-playback", action="store_true", help="Include CLAP and VST3 gain preset recall fixtures")
    parser.add_argument("--native-preflight-rate", type=int, choices=(44100, 48000, 96000),
                        help="Include a project with both prepared WASAPI graph configurations")
    args = parser.parse_args()
    if (args.with_portable_replay or args.with_missing_members or args.with_preset_playback
            or args.native_preflight_rate is not None) and not args.export:
        parser.error("Additional acceptance fixtures require --export.")
    if args.released_reader and (args.with_portable_replay or args.with_missing_members or args.with_preset_playback
                                 or args.native_preflight_rate is not None):
        parser.error("Run the additional preflight fixtures with the development reader.")
    baseline = args.baseline.read_bytes()
    draft = migrate_ostfp_to_native_draft(baseline, LIMITS)
    migrated = migrate_draft_ostfp_to_candidate(draft.output.copy_bytes(), LIMITS).inspection
    archive = make_project(migrated)
    project = inspect_edition_ostfp(archive, LIMITS)
    _, _, expected, _ = inspect_subjects(project)
    positive, _ = prepare_preview(project, expected, COVERAGE)
    if positive["status"] != "retained-audio" or positive["unresolvedExternalAssetIds"] != ["optional-preset"]:
        raise AssertionError(positive)
    local_preset = inspect_supplied_ostfp_external_asset(project, "optional-preset", PRESET, 4096)
    try:
        inspect_supplied_ostfp_external_asset(project, "optional-preset", b"different", 4096)
    except SdkError as error:
        if error.diagnostic.code != "SDK.STALE_ARTIFACT":
            raise
    else:
        raise AssertionError("A wrong external preset was accepted.")
    required_archive = make_project(migrated, require_preset=True)
    changes = {
        "settings": (make_project(migrated, state=b"changed synthetic settings"), COVERAGE),
        "dsp": (make_project(migrated, graph_gain=0.5), COVERAGE),
        "input": (make_project(migrated, change_input=True), COVERAGE),
        "requestedCoverage": (archive, {**COVERAGE, "durationTicks": 961}),
    }
    refusals = {}
    for name, (candidate, request) in changes.items():
        result, _ = prepare_preview(inspect_edition_ostfp(candidate, LIMITS), expected, request)
        if result["status"] != "refused" or name not in result["changedSubjects"]:
            raise AssertionError(result)
        refusals[name] = result
    if project.original.copy_bytes() != archive or args.baseline.read_bytes() != baseline:
        raise AssertionError("A handoff acceptance check rewrote the source.")
    report = {
        "sdkVersion": SDK_VERSION, "baselineSha256": digest(baseline), "subjects": expected, "preview": positive,
        "suppliedPreset": local_preset["identity"], "wrongPreset": "SDK.STALE_ARTIFACT", "refusals": refusals,
    }
    if args.released_reader:
        report["requiredPresetReader"] = check_required_preset_reader(required_archive)
    else:
        report["requiredPresetPreflight"] = check_required_preset_preflight(required_archive)
    if args.export:
        args.export.mkdir()
        (args.export / "handoff.ostfp").write_bytes(archive)
        (args.export / "required-preset.ostfp").write_bytes(required_archive)
        for name in ("settings", "dsp", "input"):
            (args.export / f"changed-{name}.ostfp").write_bytes(changes[name][0])
        (args.export / "external-preset.bin").write_bytes(PRESET)
    if args.export and not args.released_reader:
        batch, external_audio, external_archive = export_multi_asset_controls(args.export, migrated)
        report["requiredAssetsPreflight"] = batch
        authorized_assets = {"required-preset": PRESET, "required-audio": external_audio}
        edit_scope = inspect_ostfp_tools_edit_scope(
            external_archive, LIMITS, candidate=True, external_assets=authorized_assets)
        if (not edit_scope.package_review_required or edit_scope != inspect_ostfp_velocity_edit_scope(
                external_archive, LIMITS, candidate=True, external_assets=authorized_assets)):
            raise AssertionError("Asset recovery must retain the package edit review requirement.")
        report["requiredAssetsEditScope"] = {
            "archiveIdentity": edit_scope.archive_identity.as_dict(),
            "packageReviewRequired": edit_scope.package_review_required,
            "reviews": [{"documentPath": row.document_path, "role": row.role, "reasons": list(row.reasons)}
                        for row in edit_scope.reviews],
        }
        for inputs, code, pointer in (
            ({}, "SDK.UNRESOLVED_RESOURCE", "/externalAssets/0"),
            ({"required-preset": external_audio, "required-audio": external_audio},
             "SDK.STALE_ARTIFACT", "/externalAssets/0/sha256"),
        ):
            try:
                inspect_ostfp_tools_edit_scope(external_archive, LIMITS, candidate=True, external_assets=inputs)
            except SdkError as error:
                if (error.diagnostic.code, error.pointer) != (code, pointer):
                    raise
            else:
                raise AssertionError("An invalid input entered the edit scope.")
        reopened = inspect_edition_ostfp(external_archive, LIMITS, external_assets=authorized_assets)
        _, _, reviewed, retained = inspect_subjects(reopened)
        recovered, payload, _ = inspect_preview(external_archive, reviewed, COVERAGE, external_assets=authorized_assets)
        if (recovered["status"] != "refused" or recovered["code"] != "HANDOFF_OVERLAPPING_REGION"
                or recovered["targetId"] != "external-region" or payload is not None
                or reopened.original.copy_bytes() != external_archive):
            raise AssertionError(recovered)
        report["requiredAssetsRecovery"] = {
            "archiveIdentity": batch["authorized"]["originalIdentity"], "retainedWaveIdentity": retained.identify().as_dict(),
            "coverage": reviewed["coverage"],
            "verifiedExternalAssets": [
                {"id": name, "identity": inspect_supplied_ostfp_external_asset(
                    reopened, name, data, LIMITS.max_expanded_bytes)["identity"]}
                for name, data in sorted(authorized_assets.items())
            ],
            "previewRefusal": {key: recovered[key] for key in ("code", "targetId", "memberPath", "pointer")},
        }
        placement_report = import_module("place-external-ostfp-audio").placement(
            external_archive, {"required-preset": PRESET, "required-audio": external_audio},
            batch["authorized"]["originalIdentity"]["sha256"],
            "required-audio", "external-region")
        if (placement_report["targetFrameRange"], placement_report["sourceFrameRange"]) != (
                [12000, 24000], [17, 12017]):
            raise AssertionError(placement_report)
        report["externalAudioPlacement"] = placement_report
        if args.with_preset_playback:
            report["externalEffectPlayback"] = export_preset_playback(args.export, migrated)
        if args.with_missing_members:
            report["missingMemberPreflight"] = export_missing_member_controls(args.export, required_archive)
        required_project = inspect_edition_ostfp(required_archive, LIMITS, external_assets={"required-preset": PRESET})
        _, _, required_subjects, _ = inspect_subjects(required_project)
        required_receipt = encode({"subjects": required_subjects})
        (args.export / "required-preset-report.json").write_bytes(required_receipt)
        required_preview = export_preview(required_archive, required_subjects, COVERAGE,
                                          args.export / "required-preset.wav", external_preset=PRESET)
        if required_preview["status"] != "retained-audio" or required_preview["unresolvedExternalAssetIds"]:
            raise AssertionError(required_preview)
        report["requiredPresetPreview"] = {**required_preview, "receiptSha256": digest(required_receipt)}
        if args.native_preflight_rate is not None:
            (args.export / "native-preflight.ostfp").write_bytes(
                make_project(migrated, native_preflight_rate=args.native_preflight_rate))
        if args.with_portable_replay:
            (args.export / "wrong-external-preset.bin").write_bytes(PRESET + b"\x00")
            optional_audio_project = make_project(migrated, measured_fixture=True, with_delay=True,
                                                  with_tempo_change=True, with_media_offsets=True, with_filter=True,
                                                  optional_audio=external_audio)
            optional_audio_open = inspect_edition_ostfp(optional_audio_project, LIMITS)
            _, _, optional_audio_subjects, _ = inspect_subjects(optional_audio_open)
            (args.export / "portable-optional-audio.ostfp").write_bytes(optional_audio_project)
            (args.export / "portable-optional-audio-report.json").write_bytes(encode({"subjects": optional_audio_subjects}))
            for name, delayed, tempo_change, offsets, required, filtered, interpolation in (
                ("portable-replay", False, False, False, False, False, None),
                ("portable-delay-replay", True, False, False, False, False, None),
                ("portable-tempo-replay", True, True, False, False, False, None),
                ("portable-offset-replay", True, True, True, False, False, None),
                ("portable-offset-required-preset", True, True, True, True, False, None),
                ("portable-filter-delay-replay", True, True, True, False, True, None),
                ("portable-automated-replay", True, True, True, False, True, "step"),
                ("portable-linear-replay", True, True, True, False, True, "linear"),
                ("portable-linear-required-preset", True, True, True, True, True, "linear"),
                ("portable-linear-replay-96000", True, True, True, False, True, "linear"),
                ("portable-linear-refused-44100", True, True, True, False, True, "linear"),
            ):
                rate = 96000 if name.endswith("-96000") else 44100 if name.endswith("-44100") else 48000
                measured = make_project(migrated, measured_fixture=True, with_delay=delayed,
                                        with_tempo_change=tempo_change, with_media_offsets=offsets, require_preset=required,
                                        with_filter=filtered, automation_interpolation=interpolation, linear_sample_rate=rate)
                supplied = {"required-preset": PRESET} if required else None
                measured_project = inspect_edition_ostfp(measured, LIMITS, external_assets=supplied)
                _, _, measured_subjects, _ = inspect_subjects(measured_project)
                (args.export / f"{name}.ostfp").write_bytes(measured)
                (args.export / f"{name}-report.json").write_text(
                    json.dumps({"subjects": measured_subjects}, indent=2) + "\n", encoding="utf-8", newline="\n")
                if rate == 96000:
                    (args.export / f"{name}-native-reference.json").write_text(
                        json.dumps(native_gain_reference_96k(measured_project), indent=2) + "\n",
                        encoding="utf-8", newline="\n")
    output = json.dumps(report, indent=2)
    if args.export:
        (args.export / "report.json").write_text(output + "\n", encoding="utf-8", newline="\n")
    print(output)


if __name__ == "__main__":
    main()
