"""Verify the saved CLAP replay fixture and optional host PCM without loading a plug-in."""

from argparse import ArgumentParser
from hashlib import sha256
from io import BytesIO
import json
from math import exp, isclose, isfinite, log10
from pathlib import Path
import struct
import wave
from zipfile import ZipFile

from preflight_editing_profile import sdk
from ostf_sdk import OstfpNativeSidechainPort
from native_plugin_state_package import LIMITS, PRODUCTION, mix_native_regions

HERE = Path(__file__).resolve().parent
RATE = 48_000
NATIVE_CLAP_RATES = (44_100, RATE)
PROCESSOR = {"thresholdDbFs": -18, "ratio": 4, "attackFrames": 0, "releaseFrames": 2400}
SAVED_PROCESSOR = {**PROCESSOR, "thresholdDbFs": -12, "ratio": 2}
NATIVE_OBSERVATION = "OSTF-CLAP-Native-Detector-Observation-1"
NATIVE_OBSERVATION_LAYOUT = "OSTF-CLAP-Native-Detector-Observation-2"
NATIVE_REOPEN_REQUEST = "OSTF-CLAP-Native-Reopen-1"
NATIVE_HOST_REOPEN = "OSTF-CLAP-Native-Host-Reopen-1"
REFERENCE_PLUGIN = "org.ostf.portable-dsp.sidechain-preview"
REFERENCE_PORT = "clap-port.2"


def identity(data):
    return {"byteLength": len(data), "sha256": sha256(data).hexdigest()}


def verify_retained_reference_binaries(directory, reference):
    """Bind the retained native binaries to the replay receipt without loading them."""
    if not isinstance(reference, dict) or reference.keys() != {"probe", "module"}:
        raise ValueError("Expected identities for the CLAP probe and module.")
    for role, expected in reference.items():
        path = directory / role
        if not path.is_file():
            raise ValueError(f"Missing retained CLAP reference {role}.")
        if identity(path.read_bytes()) != expected:
            raise ValueError(f"Retained CLAP reference {role} differs from the replay receipt.")
    return reference


def read_saved_sidechain_automation_evidence(directory, sample_rate):
    evidence = directory / str(sample_rate)
    saved = evidence / "source.ostfp"
    output = evidence / "output.f32le"
    receipt = json.loads((evidence / "curve.json").read_bytes())
    frames = receipt["frames"]
    if (receipt["format"] != "OSTF-CLAP-Saved-Sidechain-Curve-1" or type(receipt["sampleRate"]) is not int
            or receipt["sampleRate"] != sample_rate
            or type(frames) is not int or not 1 <= frames <= 8192):
        raise ValueError("Invalid saved sidechain evidence header")
    events = receipt["events"]
    if not isinstance(events, list) or not 1 <= len(events) <= frames:
        raise ValueError("Invalid saved sidechain event list")
    prior = -1
    for event in events:
        if not isinstance(event, dict) or event.keys() != {"frameOffset", "thresholdDbFs", "ratio"}:
            raise ValueError("Invalid saved sidechain event fields")
        offset = event["frameOffset"]
        if type(offset) is not int or not prior < offset < frames or (prior == -1 and offset != 0):
            raise ValueError("Invalid saved sidechain event frame offset")
        for value in (event["thresholdDbFs"], event["ratio"]):
            if type(value) is not int and not (type(value) is float and isfinite(value)):
                raise ValueError("Invalid saved sidechain event value")
        prior = offset
    if saved.stat().st_size > LIMITS.max_archive_bytes:
        raise ValueError("Saved sidechain OSTFP exceeds the archive limit")
    archive = saved.read_bytes()
    if receipt["archive"] != identity(archive):
        raise ValueError("Saved sidechain OSTFP identity differs from the evidence")
    if output.stat().st_size != frames * 8:
        raise ValueError("Saved sidechain PCM length differs from the evidence")
    pcm = output.read_bytes()
    if receipt["capture"] != {"encoding": "float32le-interleaved", "channels": 2, **identity(pcm)}:
        raise ValueError("Saved sidechain PCM identity or layout differs from the evidence")
    return receipt, archive, pcm


def pcm_layout(channels, sample_rate=RATE):
    return {"sampleRate": sample_rate, "channelLayout": "mono" if channels == 1 else "stereo-lr"}


def pack_stereo(pcm):
    return b"".join(struct.pack("<ff", *frame) for frame in pcm)


def _inspect_routed_fixture(archive, channel_id, device_id):
    package = sdk.inspect_edition_ostfp(archive, LIMITS)
    production = json.loads(package.read_member(PRODUCTION).copy_bytes())
    slot, = [item for item in package.inspect_production_device_chain(channel_id) if item.device_id == device_id]
    assert slot.role == "effect" and slot.enabled and not slot.bypass
    assert slot.plugin["format"] == "clap" and slot.state.status == "bound" and slot.state_bytes
    link, = [row for row in production["sidechainConnections"] if row["targetDeviceId"] == device_id]
    routing = package.production_routing
    assert not routing.issues and routing.cycle_status == "not-detected"
    assert any(edge.kind == "sidechain" and edge.id == link["id"] and edge.source_channel_id == link["sourceChannelId"]
               and edge.target_channel_id == channel_id and edge.enabled == link["enabled"] for edge in routing.edges)
    return package, production, slot, link


def _input_region(package, production, owner, channels):
    channel, = [row for row in production["channels"] if row["id"] == owner]
    assert channel["audioChannels"] == channels, "Saved source channel count differs from reference input"
    region, = [row for row in production["audioRegions"] if row["channelId"] == owner]
    assert region["startTick"] == 0 and region["gainDb"] == 0 and not region["mute"]
    asset_id = region["sourceAssetId"]
    start, frames = region["sourceStartFrame"], region["sourceFrameCount"]
    resource = package.resolve_resource(PRODUCTION, "productionAsset", asset_id).copy_bytes()
    with wave.open(BytesIO(resource), "rb") as wav:
        assert (wav.getnchannels(), wav.getsampwidth(), wav.getframerate()) == (channels, 2, RATE)
        wav.setpos(start)
        crop = wav.readframes(frames)
    assert len(crop) == frames * channels * 2
    return {"assetId": asset_id, "start": start, "frames": frames, "channels": channels, "crop": identity(crop)}, crop


def inspect_inputs(archive, channel_id, device_id):
    package, production, slot, link = _inspect_routed_fixture(archive, channel_id, device_id)
    assert link["enabled"] and link["tapPoint"] == "preFader" and not link["followMute"] and link["gainDb"] == 0
    program, dry = _input_region(package, production, channel_id, 2)
    detector, key = _input_region(package, production, link["sourceChannelId"], 1)
    assert program["frames"] == detector["frames"]
    return {"format": "clap", "pluginId": slot.plugin["pluginId"], "channelId": channel_id, "deviceId": device_id,
            "state": identity(slot.state_bytes.copy_bytes()), "route": link,
            "program": program, "detector": detector}, dry, key


def check_pcm(pcm, dry, key, processor=PROCESSOR):
    frames = len(key) // 2
    assert len(key) == frames * 2 and len(dry) == frames * 4 and len(pcm) == frames * 8, "unexpected PCM length"
    _check_stereo_output(pcm, _pcm16_stereo(dry), (sample / 32768 for (sample,) in struct.iter_unpack("<h", key)), processor)


def _pcm16_stereo(data):
    return ((left / 32768, right / 32768) for left, right in struct.iter_unpack("<hh", data))


def reference_sidechain_frames(dry, key_samples, processor, *, reset_before=()):
    envelope = 0.0
    release = exp(-1 / processor["releaseFrames"])
    slope = 1 - 1 / processor["ratio"]
    resets = frozenset(reset_before)
    for frame, ((left, right), key_sample) in enumerate(zip(dry, key_samples, strict=True)):
        if frame in resets:
            envelope = 0.0
        peak = abs(key_sample)
        envelope = peak if peak > envelope else release * envelope + (1 - release) * peak
        level = 20 * log10(max(envelope, 1e-20))
        gain = 10 ** (-slope * max(0, level - processor["thresholdDbFs"]) / 20)
        yield left * gain, right * gain


def _check_stereo_output(pcm, dry, key_samples, processor):
    reference = reference_sidechain_frames(dry, key_samples, processor)
    for index, ((left, right), (out_left, out_right)) in enumerate(zip(
            reference, struct.iter_unpack("<ff", pcm), strict=True)):
        assert isclose(out_left, left, rel_tol=1e-7, abs_tol=1e-8), (index, "left", out_left)
        assert isclose(out_right, right, rel_tol=1e-7, abs_tol=1e-8), (index, "right", out_right)


def _native_input(package, production, channel_id, frames, channels, sample_rate):
    samples, crops = mix_native_regions(package, production, channel_id, frames, channels, sample_rate=sample_rate)
    normalized = tuple(sample / 32768 for sample in samples)
    return {"encoding": "float32le", "frames": frames, "channels": channels, "crops": crops,
            "mixed": identity(struct.pack(f"<{len(samples)}f", *normalized))}, normalized


def _read_verified_native_detector_audio(directory, *, include_inputs=False):
    observed = json.loads((directory / "observation.json").read_bytes())
    assert observed["format"] in (NATIVE_OBSERVATION, NATIVE_OBSERVATION_LAYOUT), "unexpected native detector observation format"
    has_layout = observed["format"] == NATIVE_OBSERVATION_LAYOUT
    rate = observed["capture"]["sampleRate"] if has_layout else RATE
    assert type(rate) is int and rate in NATIVE_CLAP_RATES, "unsupported native sample rate"
    archive = (directory / "project.ostfp").read_bytes()
    assert observed["openedArchive"] == identity(archive), "archive identity mismatch"
    selection = observed["device"]
    channel_id, device_id = selection["channelId"], selection["deviceId"]
    package, production, slot, link = _inspect_routed_fixture(archive, channel_id, device_id)
    state = slot.state_bytes.copy_bytes()
    # This is the exact default state of the reference module, with fixed attack and release.
    threshold_steps = (PROCESSOR["thresholdDbFs"] + 120) * 256
    ratio_steps = (PROCESSOR["ratio"] - 1) * 64
    assert state == struct.pack("<8sHH", b"PDSC\x01\0\0\0", threshold_steps, ratio_steps), "fixture compressor state differs"
    port = OstfpNativeSidechainPort(device_id, "clap", REFERENCE_PLUGIN, REFERENCE_PORT, 1)
    binding = "matched" if link["enabled"] else "disabled"
    assert package.inspect_native_sidechain_binding(link["id"], port) == binding, "fixture detector port differs"
    assert selection == {"format": "clap", "pluginId": REFERENCE_PLUGIN, "channelId": channel_id,
                         "deviceId": device_id, "state": identity(state)}, "device observation differs"
    if observed["program"].get("encoding") == "float32le":
        frames = observed["program"]["frames"]
        assert type(frames) is int and 0 < frames <= rate, "invalid native input frame count"
        program, program_samples = _native_input(package, production, channel_id, frames, 2, rate)
        stereo = iter(program_samples)
        dry = zip(stereo, stereo, strict=True)
    else:
        assert rate == RATE, "a non-default rate requires native program placement"
        program, legacy_program = _input_region(package, production, channel_id, 2)
        frames = program["frames"]
        dry = _pcm16_stereo(legacy_program)
    if has_layout:
        program.update(pcm_layout(2, rate))
        program.setdefault("encoding", "pcm16le")
    assert observed["program"] == program, "program crop differs"
    route, = package.inspect_production_sidechains(device_id)
    active_assets = {region["sourceAssetId"] for region in production["audioRegions"]
                     if region["channelId"] == route.source_channel_id and not region["mute"]}
    unbound_assets = sorted(resource.resource_id for resource in package.unbound_resources
                            if resource.document_path == PRODUCTION and resource.resource_kind == "productionAsset"
                            and resource.resource_id in active_assets)
    if unbound_assets:
        assert has_layout and not route.enabled, "Enabled detector has an unbound source asset"
        detector = {"encoding": "float32le", "frames": frames, "channels": 1, "unboundSourceAssetIds": unbound_assets}
        normalized = (0.0,) * frames
    else:
        detector, normalized = _native_input(package, production, route.source_channel_id, frames, 1, rate)
    if not route.enabled or route.tap_point != "preFader" or route.gain_db or route.follow_mute or route.source_gain_db or route.source_muted:
        assert has_layout, "route processing needs an explicit native observation"
        routed_db = route.gain_db + (route.source_gain_db if route.tap_point == "postFader" else 0)
        gain = 10 ** (routed_db / 20)
        silent = not route.enabled or (route.follow_mute and route.source_muted)
        normalized = (0.0,) * frames if silent else tuple(sample * gain for sample in normalized)
        detector["routeProcessing"] = {"tapPoint": route.tap_point, "gainDb": route.gain_db, "followMute": route.follow_mute,
                                       "sourceGainDb": route.source_gain_db, "sourceMuted": route.source_muted,
                                       "routed": identity(struct.pack(f"<{frames}f", *normalized))}
        if not route.enabled:
            detector["routeProcessing"]["enabled"] = False
    detector.update(sourceChannelId=link["sourceChannelId"], routeId=link["id"], livePortId=REFERENCE_PORT)
    if has_layout:
        detector.update(pcm_layout(1, rate))
    assert observed["detector"] == detector, "native detector crop or mixed identity differs"
    pcm = (directory / "output.f32le").read_bytes()
    capture = identity(pcm)
    if has_layout:
        capture.update(pcm_layout(2, rate), frames=frames, channels=2, encoding="float32le-interleaved")
    assert observed["capture"] == capture and len(pcm) == frames * 8, "native output identity, layout or length differs"
    if include_inputs:
        dry = tuple(dry)
    _check_stereo_output(pcm, dry, normalized, {**PROCESSOR, "releaseFrames": (rate + 19) // 20})
    inputs = (pack_stereo(dry), struct.pack(f"<{frames}f", *normalized)) if include_inputs else (None, None)
    return observed, archive, pcm, *inputs


def read_verified_native_detector(directory):
    observation, archive, pcm, _, _ = _read_verified_native_detector_audio(directory)
    return observation, archive, pcm


def read_verified_native_detector_inputs(directory):
    """Return the checked observation and output plus stereo program and mono detector Float32 bytes."""
    observation, _, pcm, program, detector = _read_verified_native_detector_audio(directory, include_inputs=True)
    return observation, pcm, program, detector


def verify_native_detector_evidence(directory):
    observed, _, _ = read_verified_native_detector(directory)
    return observed["detector"]["frames"]


def native_reopen_request(observation, archive):
    if observation["format"] != NATIVE_OBSERVATION_LAYOUT or observation["program"]["encoding"] != "float32le":
        raise ValueError("Native reopen requires an observation with explicit native main and detector layouts")
    device = observation["device"]
    return {"format": NATIVE_REOPEN_REQUEST, "openedArchive": identity(archive),
            "channelId": device["channelId"], "deviceId": device["deviceId"],
            "frames": observation["capture"]["frames"], "sampleRate": observation["capture"]["sampleRate"],
            "programLayout": observation["program"]["channelLayout"],
            "detectorLayout": observation["detector"]["channelLayout"]}


def inspect_native_host_reopen(reference, directory, host_name, host_build):
    if not all(isinstance(value, str) and value.strip() for value in (host_name, host_build)):
        raise ValueError("Native reopen needs a host name and build")
    expected, archive, reference_pcm = reference
    request_bytes = (directory / "request.json").read_bytes()
    request = native_reopen_request(expected, archive)
    if json.loads(request_bytes) != request:
        raise ValueError("Native reopen request differs from the reference archive or layout")
    actual, reopened, pcm = read_verified_native_detector(directory)
    if reopened != archive or any(actual[key] != expected[key] for key in ("format", "device", "program", "detector")):
        raise ValueError("Host adapter changed the submitted inputs or their layout")
    receipt = {"format": NATIVE_HOST_REOPEN, "request": identity(request_bytes),
               "capture": actual["capture"], "host": {"name": host_name, "build": host_build},
               "byteIdenticalToReference": pcm == reference_pcm}
    return receipt, request, reopened, pcm


def verify_native_host_reopen(reference, directory):
    declared = json.loads((directory / "capture.json").read_bytes())
    receipt, request, archive, pcm = inspect_native_host_reopen(
        reference, directory, declared["host"]["name"], declared["host"]["build"],
    )
    if type(declared.get("byteIdenticalToReference")) is not bool or declared != receipt:
        raise ValueError("Native reopen receipt differs from the verified request or capture")
    return receipt, request, archive, pcm


def save_replay_evidence(directory, archive, channel_id, device_id, pcm, probe, module, *, processor=PROCESSOR):
    assert processor in (PROCESSOR, SAVED_PROCESSOR), "unsupported fixture processor"
    inputs, dry, key = inspect_inputs(archive, channel_id, device_id)
    samples = pack_stereo(pcm)
    check_pcm(samples, dry, key, processor)
    receipt = {"format": "OSTF-CLAP-Sidechain-Replay-1", "archive": identity(archive), "inputs": inputs,
               "processor": processor, "output": {"encoding": "float32le-interleaved", "sampleRate": RATE,
                                                    "channels": 2, "frames": len(pcm), **identity(samples)},
               "reference": {"probe": identity(Path(probe).read_bytes()), "module": identity(Path(module).read_bytes())}}
    directory.mkdir()
    (directory / "release.ostfp").write_bytes(archive)
    (directory / "reference.f32le").write_bytes(samples)
    (directory / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")


def _read_verified_replay(directory):
    receipt = json.loads((directory / "receipt.json").read_text(encoding="utf-8"))
    assert receipt["format"] == "OSTF-CLAP-Sidechain-Replay-1" and receipt["processor"] in (PROCESSOR, SAVED_PROCESSOR)
    archive = (directory / "release.ostfp").read_bytes()
    assert identity(archive) == receipt["archive"], "archive identity mismatch"
    inputs, dry, key = inspect_inputs(archive, receipt["inputs"]["channelId"], receipt["inputs"]["deviceId"])
    assert inputs == receipt["inputs"], "saved state, route or input identity mismatch"
    pcm = (directory / "reference.f32le").read_bytes()
    assert receipt["output"] == {"encoding": "float32le-interleaved", "sampleRate": RATE, "channels": 2,
                                 "frames": inputs["program"]["frames"], **identity(pcm)}, "PCM receipt mismatch"
    check_pcm(pcm, dry, key, receipt["processor"])
    return receipt, dry, key, pcm


def verify_replay_evidence(directory, host_pcm=None):
    receipt, dry, key, _ = _read_verified_replay(directory)
    if host_pcm is not None:
        check_pcm(host_pcm.read_bytes(), dry, key, receipt["processor"])
    return receipt["output"]["frames"]


def _check_processor_transition(before, after):
    assert (before["processor"], after["processor"]) == (PROCESSOR, SAVED_PROCESSOR), "saved processor transition differs"
    assert before["reference"] == after["reference"], "reference host binaries changed"


def _check_archive_transition(before_bytes, after_bytes, initial_inputs, saved_inputs):
    assert initial_inputs["state"] != saved_inputs["state"], "native state did not change"
    assert {**initial_inputs, "state": saved_inputs["state"]} == saved_inputs, "saved audio inputs or routing changed"

    def read_members(data):
        with ZipFile(BytesIO(data)) as bundle:
            return {name: bundle.read(name) for name in bundle.namelist()}

    original, saved = read_members(before_bytes), read_members(after_bytes)
    assert set(original) == set(saved), "archive members differ"
    production = json.loads(original[PRODUCTION])
    device, = [device for device in production["devices"] if device["id"] == initial_inputs["deviceId"]]
    manifest = json.loads(original["manifest.json"])
    binding, = [row for row in manifest["bindings"] if row["documentPath"] == PRODUCTION and
                row["resourceKind"] == "productionAsset" and row["resourceId"] == device["stateAssetId"]]
    asset, = [row for row in manifest["assets"] if row["id"] == binding["assetId"]]
    changed = {name for name in original if original[name] != saved[name]}
    assert changed == {"manifest.json", PRODUCTION, asset["path"]}, "unrelated archive member was changed"
    resource, = [row for row in production["assets"] if row["id"] == device["stateAssetId"]]
    state = saved_inputs["state"]
    resource.update(sha256=state["sha256"], byteLength=state["byteLength"])
    assert json.loads(saved[PRODUCTION]) == production, "unrelated Production data changed"
    asset.update(sha256=state["sha256"], sizeBytes=state["byteLength"])
    document, = [row for row in manifest["documents"] if row["path"] == PRODUCTION]
    document["sha256"] = identity(saved[PRODUCTION])["sha256"]
    assert json.loads(saved["manifest.json"]) == manifest, "unrelated Manifest data changed"


def verify_saved_reopen(directory):
    reopened_directory = directory / "after-save"
    before, _, _, before_pcm = _read_verified_replay(directory)
    after, _, _, after_pcm = _read_verified_replay(reopened_directory)
    _check_processor_transition(before, after)
    assert before["archive"] != after["archive"] and before_pcm != after_pcm
    _check_archive_transition((directory / "release.ostfp").read_bytes(), (reopened_directory / "release.ostfp").read_bytes(),
                              before["inputs"], after["inputs"])
    return before["output"]["frames"]


def _check_routing_observation(source, replay, capture_identity):
    saved = replay["inputs"]
    route = saved["route"]
    expected = {
        "format": "OSTF-CLAP-Sidechain-Route-Observation-1",
        "openedArchive": replay["archive"],
        "capture": capture_identity,
        "device": {name: saved[name] for name in ("format", "pluginId", "channelId", "deviceId", "state")},
        "program": saved["program"],
        "detector": {**saved["detector"], "sourceChannelId": route["sourceChannelId"],
                     "routeId": route["id"], "livePortId": route["targetPortId"]},
    }
    observed = json.loads(source)
    if observed != expected:
        raise ValueError("Host routing observation differs from the saved route, state, input slices or capture")
    return {"status": "matches-fixture", **identity(source)}


def make_host_capture_receipt(directory, host_pcm, opened_archive, host_name, host_build, routing_observation=None,
                              *, saved_archive=None):
    if not all(isinstance(value, str) and value.strip() for value in (host_name, host_build)):
        raise ValueError("A host name and build are required")
    receipt, dry, key, reference = _read_verified_replay(directory)
    input_data = opened_archive.read_bytes()
    archive_identity = identity(input_data)
    if archive_identity != receipt["archive"]:
        raise ValueError("The supplied host input archive differs from the reference OSTFP")
    saved_identity = None
    if saved_archive is not None:
        after, dry, key, reference = _read_verified_replay(directory / "after-save")
        _check_processor_transition(receipt, after)
        saved_data = saved_archive.read_bytes()
        saved_identity = identity(saved_data)
        target = receipt["inputs"]
        saved_inputs, _, _ = inspect_inputs(saved_data, target["channelId"], target["deviceId"])
        _check_archive_transition(input_data, saved_data, target, saved_inputs)
        if saved_inputs != after["inputs"]:
            raise ValueError("The supplied saved archive differs from the expected CLAP state and routing")
        receipt = {**after, "archive": saved_identity}
    observed = host_pcm.read_bytes()
    check_pcm(observed, dry, key, receipt["processor"])
    capture_identity = identity(observed)
    result = {
        "format": "OSTF-CLAP-Sidechain-Host-Capture-1",
        "host": {"name": host_name, "build": host_build},
        "suppliedInputArchive": archive_identity,
        "referenceOutput": identity(reference),
        "capture": {"encoding": "float32le-interleaved", "sampleRate": RATE, "channels": 2,
                    "frames": receipt["output"]["frames"], **capture_identity},
        "comparison": {"pcmMatchesFixture": True, "byteIdenticalToReference": observed == reference,
                       "projectRoutingRestoration": "unverified"},
    }
    if routing_observation is not None:
        result["routingObservation"] = _check_routing_observation(routing_observation.read_bytes(), receipt, capture_identity)
    if saved_identity is not None:
        result["suppliedSavedArchive"] = saved_identity
        result["comparison"]["savedArchiveTransition"] = "matches-fixture"
    return result


def verify_host_capture_receipt(directory, host_pcm, opened_archive, capture_receipt, routing_observation=None,
                                *, saved_archive=None):
    supplied = json.loads(capture_receipt.read_text(encoding="utf-8"))
    host = supplied["host"]
    actual = make_host_capture_receipt(directory, host_pcm, opened_archive, host["name"], host["build"], routing_observation,
                                       saved_archive=saved_archive)
    if supplied != actual:
        raise ValueError("Host capture receipt differs from the verified comparison")
    return actual


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--host-pcm", type=Path, help="also compare interleaved stereo Float32 LE without a header")
    parser.add_argument("--verify-saved-reopen", action="store_true", help="also compare the after-save replay bundle")
    parser.add_argument("--verify-native-regions", action="store_true", help="verify a multi-Region detector bundle offline")
    receipts = parser.add_mutually_exclusive_group()
    receipts.add_argument("--write-host-receipt", type=Path, help="save a capture comparison to a new JSON file")
    receipts.add_argument("--verify-host-receipt", type=Path, help="recheck a saved capture comparison")
    parser.add_argument("--opened-archive", type=Path, help="input OSTFP supplied by the capturing host")
    parser.add_argument("--host-saved-archive", type=Path, help="edited OSTFP reopened for the supplied PCM capture")
    parser.add_argument("--host-routing-observation", type=Path, help="compare a supplied runtime route report with the fixture")
    parser.add_argument("--host-name")
    parser.add_argument("--host-build")
    args = parser.parse_args()
    if args.verify_native_regions:
        if args.verify_saved_reopen or any(value is not None for value in (
            args.host_pcm, args.write_host_receipt, args.verify_host_receipt, args.opened_archive,
            args.host_saved_archive, args.host_routing_observation, args.host_name, args.host_build,
        )):
            parser.error("--verify-native-regions is a separate comparison")
        frames = verify_native_detector_evidence(args.directory)
        print(f"Verified native detector crops, mixed signal and {frames} stereo output frames.")
        return
    if args.write_host_receipt or args.verify_host_receipt:
        if args.verify_saved_reopen:
            parser.error("--verify-saved-reopen is a separate comparison")
        if args.host_pcm is None or args.opened_archive is None:
            parser.error("host receipts require --host-pcm and --opened-archive")
        if args.write_host_receipt:
            if not args.host_name or not args.host_build:
                parser.error("--write-host-receipt requires --host-name and --host-build")
            result = make_host_capture_receipt(args.directory, args.host_pcm, args.opened_archive,
                                               args.host_name, args.host_build, args.host_routing_observation,
                                               saved_archive=args.host_saved_archive)
            with args.write_host_receipt.open("x", encoding="utf-8") as output:
                json.dump(result, output, indent=2)
                output.write("\n")
        else:
            if args.host_name is not None or args.host_build is not None:
                parser.error("--verify-host-receipt reads the host name and build from the receipt")
            result = verify_host_capture_receipt(args.directory, args.host_pcm, args.opened_archive,
                                                 args.verify_host_receipt, args.host_routing_observation,
                                                 saved_archive=args.host_saved_archive)
        print(f"Verified {result['capture']['frames']} host PCM frames. Project routing restoration remains unverified.")
        if "routingObservation" in result:
            print("The host routing observation matches the saved fixture.")
        if "suppliedSavedArchive" in result:
            print("The supplied saved archive and reopened audio match the expected edit.")
        return
    if any(value is not None for value in (args.opened_archive, args.host_name, args.host_build,
                                           args.host_routing_observation, args.host_saved_archive)):
        parser.error("capture metadata requires --write-host-receipt or --verify-host-receipt")
    frames = verify_replay_evidence(args.directory, args.host_pcm)
    print(f"Verified {frames} stereo frames and the saved CLAP state, route and WAV slices.")
    if args.verify_saved_reopen:
        frames = verify_saved_reopen(args.directory)
        print(f"Verified the saved state transition and reopened stereo output at {frames} frames per capture.")


if __name__ == "__main__":
    main()
