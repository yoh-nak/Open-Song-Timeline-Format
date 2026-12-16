# SPDX-License-Identifier: MIT
"""Replay native-host sidechain saves from an OSTFP and the prepared inputs."""

from argparse import ArgumentParser
from importlib import import_module
import json
from os.path import lexists
from pathlib import Path
from struct import iter_unpack, pack
from tempfile import TemporaryDirectory

from ostf_sdk import SDK_VERSION, OstfpNativeSidechainPort, SdkError
from preset_map_inputs import unique_object

routing_check = import_module("replay-sidechain-dawproject-receiver")
packet_clock = import_module("check-wasapi-packet-clock")
direct = import_module("replay-direct-sidechain-auditions")
from check_sidechain_daw_wave import MAX_CAPTURE_RECEIPT_BYTES, MAX_PLAYBACK_BYTES, compare_playback, compare_samples, read_wave
from prepare_native_sidechain_host_inputs import LIMITS, REFERENCE_VST3_PRESET, bounded_file, identity, prepare_host_inputs
from receive_ostfp_sidechain import read_reviewed_preset, require_compatible_receipt_version

FORMAT = "OSTF-NativeSidechainHostRouting-1"
PHASES = ("active", "detached", "undo", "reopened")
INPUT_NAMES = ("program.wav", "detector.wav", "device-state.bin")


PLAYBACK_FORMAT = "OSTF-NativeSidechainHostPlayback-1"
PLAYBACK_LIMITS = {
    "playback.json": 65536,
    **{f"{phase}-process.json": MAX_CAPTURE_RECEIPT_BYTES for phase in PHASES},
    **{f"{phase}-process.f32le": MAX_PLAYBACK_BYTES for phase in PHASES},
}
VST3_STEREO_LIMITS = {"reference-receipt.json": 65536, "reference-active.f32le": 8192 * 8}
VST3_LAYOUT_LIMITS = {f"{phase}-vst3-layout.jsonl": 16384 for phase in PHASES}
VST3_INPUT_LIMITS = {"active-vst3-input.json": 512 * 1024, "active-vst3-input.f32le": 65536 * 16}


def verify_playback(files, temporary, observation, clock, reference):
    playback = json.loads(files["playback.json"], object_pairs_hook=unique_object)
    if (playback.get("format") != PLAYBACK_FORMAT or playback.get("routing") != identity(files["routing.json"])
            or set(playback["phases"]) != set(PHASES)):
        raise ValueError("The playback record does not identify all four saved routing phases.")
    detached_pcm, active_pcm = reference
    captures = {}
    for phase in PHASES:
        entry = playback["phases"][phase]
        data = files[f"{phase}-process.f32le"]
        facts = files[f"{phase}-process.json"]
        if (entry["project"] != observation["phases"][phase]["project"] or entry["pcm"] != identity(data)
                or entry["capture"] != identity(facts) or type(entry["startFrame"]) is not int):
            raise ValueError(f"{phase}: playback does not identify the project, process capture and alignment.")
        pcm, receipt = (temporary / f"{phase}-process.{suffix}" for suffix in ("f32le", "json"))
        pcm.write_bytes(data)
        receipt.write_bytes(facts)
        compared = compare_playback(clock, pcm, receipt, entry["startFrame"], detached_pcm if phase == "detached" else active_pcm)
        if not compared["matches"]:
            raise ValueError(f"{phase}: live playback PCM differs from the OSTFP reference.")
        trace = json.loads(facts, object_pairs_hook=unique_object)
        if "packetClock" in trace:
            begin, end = compared["captureFrameRange"]
            clock_report = packet_clock.inspect(trace, data, (begin, end - 1))
            compared["packetClock"] = {
                "packets": clock_report["packets"],
                "deviceClockAdvances": clock_report["deviceClockAdvances"],
                "qpcAdvances": clock_report["qpcAdvances"],
                "anchors": clock_report["anchors"],
            }
        captures[phase] = compared
    if captures["reopened"]["processId"] == captures["active"]["processId"]:
        raise ValueError("Reopened live playback must be captured from a fresh host process.")
    return {"method": "process-loopback", "captures": captures}


def verified_preparation(files, *, external_preset=None):
    receipt = json.loads(files["receipt.json"], object_pairs_hook=unique_object)
    source = files["source.ostfp"]
    clock = receipt["clock"]
    graph = receipt.get("portableGraph")
    recorded = receipt.get("verifiedPreset")
    if recorded is not None and external_preset is None:
        raise ValueError("The recorded external preset requires local authorization for replay.")
    if external_preset is not None and (recorded is None or recorded.get("assetId") != external_preset[0]):
        raise ValueError("The authorized preset ID differs from the recorded preparation.")
    expected, prepared = prepare_host_inputs(
        source, receipt["connection"]["id"], OstfpNativeSidechainPort(**receipt["port"]),
        receipt["program"]["channels"], clock["sampleRateHz"], clock["frames"],
        expected_sha256=receipt["archive"]["sha256"],
        export_reference_preset=REFERENCE_VST3_PRESET in files,
        graph_id=graph["graphId"] if graph is not None else None,
        external_preset=external_preset,
    )
    require_compatible_receipt_version(receipt.get("sdkVersion"))
    if receipt != {**expected, "sdkVersion": receipt["sdkVersion"]} or any(
            files.get(name) != data for name, data in prepared.items()):
        raise ValueError("The saved receipt or prepared input bytes differ from the source OSTFP.")
    return receipt


def verify_vst3_inputs(files, receipt, active, encoding):
    pcm = files.get("active-vst3-input.f32le")
    raw = files.get("active-vst3-input.json")
    if pcm is None or raw is None or active.get("inputCapture") != {"pcm": identity(pcm), "trace": identity(raw)}:
        raise ValueError("The active VST3 input trace or captured PCM differs from its identity.")
    trace = json.loads(raw, object_pairs_hook=unique_object)
    clock = receipt["clock"]
    if (trace["format"] != "OSTF-Vst3SidechainInputs-1" or trace["processId"] != active["processId"]
            or trace["sampleRateHz"] != clock["sampleRateHz"] or trace["omitted"] != 0
            or type(trace["frames"]) is not int or len(pcm) != trace["frames"] * 16
            or not 1 <= len(trace["blocks"]) <= 4096):
        raise ValueError("The VST3 input trace does not identify a complete observation from the active process.")
    _, _, program, detector = direct.prepare(
        files["source.ostfp"], receipt["connection"]["id"], OstfpNativeSidechainPort(**receipt["port"]),
        2, clock["sampleRateHz"], clock["frames"])
    expected = list(zip(program[::2], program[1::2], detector, strict=True))
    actual = list(iter_unpack("<ffff", pcm))
    onset = next(index for index, (left, right, _) in enumerate(expected) if left != 0 or right != 0)
    observed = next((index for index, (left, right, _, _) in enumerate(actual) if left != 0 or right != 0), -1)
    start = observed - onset
    end = start + len(expected)
    if start < 0 or end > len(actual):
        raise ValueError("The VST3 input trace does not contain the complete active program.")
    cursor = 0
    for row in trace["blocks"]:
        count = row["frames"]
        if row["offset"] != cursor or type(count) is not int or not 0 < count <= len(actual) - cursor:
            raise ValueError("VST3 input callback records must cover the trace without gaps or overlaps.")
        if cursor < end and cursor + count > start and (row["accepted"] is not True or row["detectorChannels"] != 2):
            raise ValueError("The active VST3 input was not processed on the stereo detector transport.")
        cursor += count
    if cursor != len(actual):
        raise ValueError("VST3 input callback records do not cover the captured frames.")
    extra_signal_frames = 0
    for (left, right, primary), frame in zip(expected, actual[start:end], strict=True):
        extra = primary if encoding == "duplicate" else 0.0
        if frame != (left, right, primary, extra):
            raise ValueError("An active VST3 input sample differs from its saved program or detector transport.")
        extra_signal_frames += extra != 0
    if encoding == "duplicate" and not extra_signal_frames:
        raise ValueError("The replicated VST3 detector capture must contain a nonzero detector signal.")
    return {"encoding": encoding, "frames": len(expected), "extraSignalFrames": extra_signal_frames}


def verify_vst3_stereo(observation, files, receipt):
    stereo = observation["nativeVst3Stereo"]
    phases = stereo["phases"]
    if (receipt["port"]["format"] != "vst3" or receipt["program"]["channels"] != 2
            or receipt["detector"]["channels"] != 1 or set(phases) != set(PHASES)):
        raise ValueError("Expected a saved stereo VST3 program and a mono detector in all four phases.")
    for key in ("hostExecutable", "module"):
        direct.evidence.receipt_identity(stereo[key])
    state = files["device-state.bin"].hex()
    detector_transport = stereo.get("detectorTransportChannels", 1)
    if type(detector_transport) is not int or detector_transport not in (1, 2) or (
            detector_transport == 1 and any(name in files for name in VST3_LAYOUT_LIMITS)):
        raise ValueError("The detector transport must identify the mono route or its recorded silent padding.")
    padded = detector_transport == 2
    encoding = stereo.get("auxiliaryEncoding", "silent-padding" if padded else "mono")
    if encoding not in (("silent-padding", "duplicate") if padded else ("mono",)):
        raise ValueError("The declared auxiliary encoding differs from the VST3 transport width.")
    for name, phase in phases.items():
        if (type(phase["processId"]) is not int or not 0 < phase["processId"] < 2**32
                or phase["programChannels"] != 2 or phase["detectorChannels"] != 1
                or phase["componentStateHex"] != state or phase["controllerStateHex"] != state):
            raise ValueError(f"{name}: the observed stereo program, mono detector or VST3 state differs.")
        if padded:
            key = f"{name}-vst3-layout.jsonl"
            raw = files.get(key)
            if raw is None or phase.get("busNegotiation") != identity(raw):
                raise ValueError(f"{name}: the padded detector needs its original VST3 layout log.")
            rows = [json.loads(line, object_pairs_hook=unique_object) for line in raw.splitlines()]
            if not 1 <= len(rows) <= 64 or any(
                    type(row["processId"]) is not int or row["processId"] != phase["processId"]
                    or type(row["accepted"]) is not bool for row in rows):
                raise ValueError(f"{name}: the layout log does not identify the observed process.")
            accepted = [row for row in rows if row["accepted"]]
            if (not accepted or accepted[-1]["inputs"] != [2, 2] or accepted[-1]["outputs"] != [2]
                    or (encoding == "silent-padding" and
                        (phase.get("inputPinMasks") != [1, 2, 4, 0] or phase.get("outputPinMasks") != [1, 2]))):
                raise ValueError(f"{name}: the VST3 layout or silent auxiliary pin differs from the padded route.")
    pids = {name: phase["processId"] for name, phase in phases.items()}
    process_count = len(set(pids.values()))
    if pids["reopened"] in {pids["active"], pids["detached"], pids["undo"]} or (
            process_count != 2 and (not padded or process_count != 4)):
        raise ValueError("Expected a distinct reopen process and consistent Apply, detach and Undo captures.")
    reference = json.loads(files["reference-receipt.json"], object_pairs_hook=unique_object)
    reference_pcm = files["reference-active.f32le"]
    verified = direct.verify_case(reference, files["source.ostfp"], reference_pcm, None)
    if (reference["binaries"]["module"] != stereo["module"] or reference["port"] != receipt["port"]
            or reference["clock"] != receipt["clock"] or reference["status"] != "auditioned"
            or "activeBusLayout" not in reference["live"]):
        raise ValueError("The native reference must use the same module, route and clock with active bus readback.")
    if not any(left != 0 and right != 0 and left != right for left, right in iter_unpack("<ff", reference_pcm)):
        raise ValueError("The measured VST3 reference must exercise two distinct program channels.")
    measured_input = None
    if encoding == "duplicate" or any(name in files for name in VST3_INPUT_LIMITS):
        if not padded:
            raise ValueError("This VST3 input trace verifies the two-channel detector transport only.")
        measured_input = verify_vst3_inputs(files, receipt, phases["active"], encoding)
    return {"processes": pids, "referencePcm": verified["pcm"], "module": stereo["module"],
            "hostExecutable": stereo["hostExecutable"],
            "programChannels": 2, "detectorChannels": 1,
            **({"detectorTransportChannels": 2} if padded else {}),
            **({"silentPaddingPin": 3} if encoding == "silent-padding" else {}),
            **({"inputComparison": measured_input} if measured_input is not None else {})}


def replay(directory, *, require_vst3_stereo=False, preset_file=None):
    limits = {
        "source.ostfp": LIMITS.max_archive_bytes,
        "receipt.json": 65536,
        "routing.json": 65536,
        "device-state.bin": LIMITS.max_archive_bytes,
        "program.wav": 1024 * 1024,
        "detector.wav": 1024 * 1024,
        **{f"{phase}.wav": 1024 * 1024 for phase in PHASES},
        **{f"{phase}.project": 8 * 1024 * 1024 for phase in PHASES},
    }
    if lexists(directory / REFERENCE_VST3_PRESET):
        limits[REFERENCE_VST3_PRESET] = 128
    if any(lexists(directory / name) for name in PLAYBACK_LIMITS):
        limits.update(PLAYBACK_LIMITS)
    if require_vst3_stereo or any(lexists(directory / name) for name in VST3_STEREO_LIMITS):
        limits.update(VST3_STEREO_LIMITS)
    if any(lexists(directory / name) for name in VST3_LAYOUT_LIMITS):
        limits.update(VST3_LAYOUT_LIMITS)
    if any(lexists(directory / name) for name in VST3_INPUT_LIMITS):
        limits.update(VST3_INPUT_LIMITS)
    files = {name: bounded_file(routing_check.evidence.evidence_file(directory, name), limit)
             for name, limit in limits.items()}
    declared = json.loads(files["receipt.json"], object_pairs_hook=unique_object)
    preset = read_reviewed_preset(files["source.ostfp"], declared["archive"]["sha256"], preset_file)
    receipt = verified_preparation(files, external_preset=preset)
    observation = json.loads(files["routing.json"], object_pairs_hook=unique_object)
    source = files["source.ostfp"]
    clock = receipt["clock"]
    if (observation.get("format") != FORMAT or observation.get("archive") != receipt["archive"]
            or observation.get("clock") != clock or observation.get("preparation") != identity(files["receipt.json"])):
        raise ValueError("The routing observation identifies a different OSTFP, preparation or playback range.")
    stereo = None
    tap = "postFader"
    if "nativeVst3Stereo" in observation or require_vst3_stereo:
        stereo = verify_vst3_stereo(observation, files, receipt)
        tap = receipt["connection"]["tap_point"]

    with TemporaryDirectory() as temporary:
        snapshot = Path(temporary)
        bounces = {phase: snapshot / f"{phase}.wav" for phase in PHASES}
        projects = {phase: snapshot / f"{phase}.project" for phase in PHASES}
        for path in (*bounces.values(), *projects.values()):
            path.write_bytes(files[path.name])
        reference = routing_check.checker.reference_pcm(
            source, receipt, output_layout=observation.get("hostOutputLayout", "stereo"), external_preset=preset,
        )
        result = routing_check.checker.compare_captures(source, receipt, bounces=bounces, projects=projects,
                                                        reference=reference)
        host = routing_check.verify_phases(observation, receipt, result, PHASES, tap_point=tap)
        if not result["matches"]:
            raise ValueError("The receiver bounces differ from the detached or active PCM references.")
        playback = verify_playback(files, snapshot, observation, clock, reference) if "playback.json" in files else None
        if stereo is not None:
            measured = {phase: compare_samples(clock, bounces[phase], files["reference-active.f32le"])
                        for phase in ("active", "undo", "reopened")}
            if any(not capture["matches"] for capture in measured.values()):
                raise ValueError("The native VST3 captures differ from the measured reference-host output.")
            stereo["referenceComparison"] = measured
    return {
        "scope": "native-sidechain-host-import-evidence",
        "sdkVersion": SDK_VERSION,
        "host": host,
        "clock": clock,
        "routingEvidence": "receiver-reported-with-artifact-identities",
        **({"portableGraph": receipt["portableGraph"]} if "portableGraph" in receipt else {}),
        **({"verifiedPreset": receipt["verifiedPreset"]} if "verifiedPreset" in receipt else {}),
        **({"hostOutputLayout": observation["hostOutputLayout"]} if "hostOutputLayout" in observation else {}),
        "comparison": result,
        **({"playback": playback} if playback is not None else {}),
        **({"nativeVst3Stereo": stereo} if stereo is not None else {}),
        "inputs": {name: identity(payload) for name, payload in files.items()},
    }, files


def compare_vst3_stereo_hosts(first, peer, first_directory, peer_directory, *, compare_detector_transports=False):
    left, right = (result["nativeVst3Stereo"] for result in (first, peer))
    fixture = ("source.ostfp", "receipt.json", "device-state.bin", "reference-active.f32le")
    if (first["host"] == peer["host"] or left["hostExecutable"] == right["hostExecutable"]
            or any(first["inputs"][name] != peer["inputs"][name] for name in fixture)):
        raise ValueError("Expected two distinct hosts using the same saved OSTFP and measured reference PCM.")
    if compare_detector_transports:
        if {left.get("detectorTransportChannels", 1), right.get("detectorTransportChannels", 1)} != {1, 2}:
            raise ValueError("A detector transport comparison requires a mono route and a measured silent-padding route.")
    elif left["module"] != right["module"]:
        raise ValueError("The two hosts must identify the same VST3 module for a same-binary comparison.")
    comparisons = {}
    for phase in PHASES:
        observations = [read_wave(directory / f"{phase}.wav", 2, max_bytes=1024 * 1024)
                        for directory in (first_directory, peer_directory)]
        for result, (rate, _, wave, encoding) in zip((first, peer), observations, strict=True):
            if (rate != result["clock"]["sampleRateHz"] or encoding != "float32"
                    or wave != result["inputs"][f"{phase}.wav"]):
                raise ValueError(f"{phase}: the paired playback PCM differs from its verified capture.")
        a, b = (row[1] for row in observations)
        maximum = max(abs(x - y) for x, y in zip(a, b, strict=True))
        if maximum > 2 ** -22:
            raise ValueError(f"{phase}: the two VST3 host bounces exceed Float32 tolerance.")
        comparisons[phase] = {"frames": len(a) // 2, "maxAbsoluteError": maximum,
                              "float32ByteEqual": pack(f"<{len(a)}f", *a) == pack(f"<{len(b)}f", *b)}
    return comparisons


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--retain", type=Path)
    parser.add_argument("--external-preset", nargs=2, metavar=("ASSET_ID", "FILE"),
                        help="Reauthorize the recorded external preset from a local file")
    parser.add_argument("--require-vst3-stereo", action="store_true", help="Require stereo VST3 state, route and reopen evidence.")
    parser.add_argument("--peer", type=Path, help="Compare a second independent host using the same stereo VST3 fixture.")
    parser.add_argument("--compare-detector-transports", action="store_true",
                        help="Compare mono and padded layouts, with separately identified reference modules.")
    args = parser.parse_args()
    if args.compare_detector_transports and args.peer is None:
        parser.error("--compare-detector-transports requires --peer.")
    try:
        result, files = replay(args.directory, require_vst3_stereo=args.require_vst3_stereo or args.peer is not None,
                               preset_file=args.external_preset)
        if args.peer is not None:
            peer, _ = replay(args.peer, require_vst3_stereo=True, preset_file=args.external_preset)
            comparisons = compare_vst3_stereo_hosts(result, peer, args.directory, args.peer,
                                                     compare_detector_transports=args.compare_detector_transports)
            result = {"scope": "paired-native-vst3-stereo-reopen", "first": result, "peer": peer,
                      "moduleComparison": "separate-detector-transports" if args.compare_detector_transports else "same-binary",
                      "phaseComparison": comparisons}
        if args.retain is not None:
            args.retain.mkdir()
            for name, data in files.items():
                (args.retain / name).write_bytes(data)
    except (AttributeError, KeyError, OSError, TypeError, ValueError, SdkError) as error:
        parser.exit(1, f"Could not replay native sidechain host evidence: {error}\n")
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
