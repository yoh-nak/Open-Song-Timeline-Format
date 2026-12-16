# SPDX-License-Identifier: MIT
"""Prepare and verify a 44.1 kHz stereo CLAP sidechain acceptance fixture."""

from argparse import ArgumentParser
from array import array
from hashlib import sha256, shake_256
from importlib import import_module
import json
from math import isfinite
from pathlib import Path
from struct import iter_unpack, pack
from subprocess import SubprocessError
import sys
from tempfile import TemporaryDirectory

from adoption_bundle_inventory import file_identity

RATE = 44100
FRAMES = 8191
ORIGIN = 4096
SETTINGS = {"thresholdDb": -18, "ratio": 4, "releaseFrames": 2205}
TOLERANCE = 2 ** -22


def pcm(samples):
    return pack(f"<{len(samples)}f", *samples)


def fixture():
    graphs = import_module("check-dsp-parameter-contract")
    sys.path.insert(0, str(graphs.HERE / "tools-editing"))
    from check_clap_sidechain_evidence import reference_sidechain_frames
    from check_sidechain_daw_wave import float_wave

    def markers(label, bias):
        return [((bias + (value >> 1) % 8) / 32) * (-1 if value & 1 else 1)
                for value in shake_256(label).digest(FRAMES)]

    stereo = list(zip(markers(b"OSTF left program 44100", 9), markers(b"OSTF right program 44100", 19), strict=True))
    symbols = shake_256(b"OSTF mono detector 44100").digest(FRAMES)
    detector = [(value & 7) / 8 if 1024 <= frame < 4096 or 6144 <= frame < 7168 else 0.0
                for frame, value in enumerate(symbols)]
    expected = list(reference_sidechain_frames(stereo, detector, {**SETTINGS, "thresholdDbFs": SETTINGS["thresholdDb"]}))
    program = [sample for frame in stereo for sample in frame]
    profile = json.loads((graphs.HERE / "dsp-parameter-contract.json").read_bytes())
    archive, graph, _, options = graphs.make_sidechain_case(
        {}, profile, {"program": program, "monoDetector": detector}, rate=RATE, processor=SETTINGS)
    options["maxNodeSamples"] = 2 * len(program)
    expected_pcm = pcm([sample for frame in expected for sample in frame])
    members = {"graph.ostfp": archive, "program.wav": float_wave(pcm(program), 2, RATE),
               "detector.wav": float_wave(pcm(detector), 1, RATE),
               "expected.wav": float_wave(expected_pcm, 2, RATE)}
    manifest = {"format": "OSTF-ClapStereoSidechainFixture-1", "sampleRateHz": RATE, "frames": FRAMES,
                "projectStartFrame": ORIGIN, "programChannels": 2, "detectorChannels": 1,
                "settings": SETTINGS, "graphId": graph,
                "files": {name: identity(data) for name, data in members.items()}}
    members["fixture.json"] = (json.dumps(manifest, indent=2) + "\n").encode()
    return members, stereo, detector, expected_pcm, options, graph


def identity(data):
    return {"byteLength": len(data), "sha256": sha256(data).hexdigest()}


def check_pcm(actual, expected):
    if len(actual) * 4 != len(expected):
        raise ValueError("Expected complete stereo PCM over the fixture window.")
    errors = [0.0, 0.0]
    for index, (sample, (reference,)) in enumerate(zip(actual, iter_unpack("<f", expected), strict=True)):
        channel = index % 2
        if not isfinite(sample) or abs(sample - reference) > TOLERANCE:
            raise ValueError(f"PCM mismatch at relative frame {index // 2}, channel {channel + 1}.")
        errors[channel] = max(errors[channel], abs(sample - reference))
    observed = pcm(actual)
    return {"maxAbsoluteErrorByChannel": errors, "float32ByteEqual": observed == expected, **identity(observed)}


def verify_saved_graph_outputs(data):
    members, stereo, _, expected, options, graph = data
    graphs = import_module("check-dsp-parameter-contract")
    program = [sample for frame in stereo for sample in frame]
    python = graphs.render(members["graph.ostfp"], graph, program, options)
    with TemporaryDirectory(prefix="ostf-clap-stereo-") as temporary:
        directory = Path(temporary)
        (directory / "graph.ostfp").write_bytes(members["graph.ostfp"])
        javascript, = graphs.render_javascript(
            directory, [{"path": "graph.ostfp", "graph": graph, "samples": program, "options": options}],
            expected_sdk_version=graphs.SDK_VERSION)
    results = {}
    for name, rendered in (("python", python), ("javascript", javascript)):
        if rendered["status"] != "complete":
            raise ValueError(f"{name} did not render the saved graph: {rendered}.")
        results[name] = check_pcm(rendered["pcm"], expected)
    return graphs.SDK_VERSION, results


def verify_reference(data, library, probe, module):
    members, stereo, detector, expected, _, _ = data
    graphs = import_module("check-dsp-parameter-contract")
    sys.path.insert(0, str(graphs.NATIVE))
    from portable_dsp_compressor import Compressor
    from portable_dsp_native import ABI_VERSION
    from clap_sidechain_reference_host import open_sidechain

    sdk_version, results = verify_saved_graph_outputs(data)
    program = [sample for frame in stereo for sample in frame]
    keyed = [(*frame, key) for frame, key in zip(stereo, detector, strict=True)]
    command = [probe.resolve(strict=True), module.resolve(strict=True), "--sidechain-parameter-session", str(RATE)]
    with (open_sidechain(command) as host,
          Compressor(library, sample_rate_hz=RATE, max_block_frames=FRAMES, channels=2,
                     threshold_db=SETTINGS["thresholdDb"], ratio=SETTINGS["ratio"],
                     release_frames=SETTINGS["releaseFrames"]) as compressor):
        observed = {row["id"]: row["value"] for row in host.snapshot()["parameters"]}
        if observed != {"threshold": SETTINGS["thresholdDb"], "ratio": SETTINGS["ratio"]}:
            raise ValueError("The CLAP host did not load the reference controls.")
        port = host.detector_port("compressor")
        for block_size in (FRAMES, 383, 512):
            compressor.reset()
            blocks = [keyed[offset:offset + block_size] for offset in range(0, FRAMES, block_size)]
            native = array("f")
            for offset in range(0, FRAMES, block_size):
                end = min(offset + block_size, FRAMES)
                block = array("f", program[2 * offset:2 * end])
                compressor.process_sidechain(block, array("f", detector[offset:end]))
                native.extend(block)
            results[f"abi-{block_size}"] = check_pcm(native, expected)
            results[f"clap-{block_size}"] = check_pcm([sample for frame in host.render_blocks(blocks) for sample in frame],
                                                      expected)
    if any(len({result["sha256"] for name, result in results.items() if name.startswith(prefix)}) != 1
           for prefix in ("abi-", "clap-")):
        raise ValueError("Float32 processor output changes with block partitioning.")
    return {"scope": "offline-and-reference-host", "sdkVersion": sdk_version, "abiVersion": ABI_VERSION,
            "sampleRateHz": RATE, "frames": FRAMES, "absoluteTolerance": TOLERANCE,
            "detectorPort": port.port_id, "detectorChannels": port.channels,
            "binaryIdentities": {name: identity(path.read_bytes()) for name, path in
                                 (("library", library), ("referenceHost", probe), ("module", module))},
            "fixture": identity(members["fixture.json"]), "comparisons": results}


def verify_callback(data, trace_path):
    report, _ = read_verified_callback(data, trace_path)
    return report


def read_verified_callback(data, trace_path):
    capture = import_module("check-clap-sidechain-device-callback")
    trace, path, blocks, samples = capture.read_playback_window(trace_path, RATE, ORIGIN, FRAMES)
    results = check_pcm([value for value, in iter_unpack("<f", samples)], data[3])
    timings = capture.CALLBACK.callback_qpc_spans(trace, blocks)
    report = {"scope": "processor-window", "sampleRateHz": RATE, "projectWindow": [ORIGIN, ORIGIN + FRAMES],
            "fixture": identity(data[0]["fixture.json"]), "trace": identity(trace_path.read_bytes()),
            "callbackPcm": file_identity(path),
            "callbackCount": len(blocks), "blockSizes": sorted({row[2] for row in blocks}),
            "maxCallbackNs": max(row[3] for row in blocks),
            "callsExceedingBlockDuration": sum(duration * RATE > size * 1_000_000_000 for _, _, size, duration, _ in blocks),
            "resources": capture.CALLBACK.callback_resources(trace, blocks), "qpc": timings, "comparison": results}
    return report, samples


def callback_partition(callback):
    start, end = callback["projectWindow"]
    cursor = start
    partition = []
    for position, frames, *_ in callback["qpc"]["windows"]:
        left, right = max(start, position), min(end, position + frames)
        if right <= left:
            continue
        if left != cursor:
            raise ValueError("A callback gap or overlap interrupts the stereo fixture.")
        partition.append(right - left)
        cursor = right
    if cursor != end:
        raise ValueError("Callback blocks do not cover the entire stereo fixture.")
    return partition


def compare_native_callback(data, callback, samples, library):
    graphs = import_module("check-dsp-parameter-contract")
    sys.path.insert(0, str(graphs.NATIVE))
    try:
        from portable_dsp_compressor import Compressor
        from portable_dsp_native import ABI_VERSION
    finally:
        sys.path.pop(0)

    _, stereo, detector, _, _, _ = data
    partition = callback_partition(callback)
    if identity(samples)["sha256"] != callback["comparison"]["sha256"]:
        raise ValueError("The callback PCM differs from its verified processor window.")

    with Compressor(library, sample_rate_hz=RATE, max_block_frames=max(partition), channels=2,
                    threshold_db=SETTINGS["thresholdDb"], ratio=SETTINGS["ratio"],
                    release_frames=SETTINGS["releaseFrames"]) as compressor:
        def render(program, sidechain):
            compressor.reset()
            output = array("f")
            start = 0
            for size in partition:
                end = start + size
                block = array("f", (sample for frame in program[start:end] for sample in frame))
                compressor.process_sidechain(block, array("f", sidechain[start:end]))
                output.extend(block)
                start = end
            return output

        observed = check_pcm(render(stereo, detector), samples)
        controls = {}
        for label, program, sidechain in (
                ("program-channels-swapped", [(right, left) for left, right in stereo], detector),
                ("detector-disconnected", stereo, [0.0] * len(detector)),
                ("detector-one-frame-late", stereo, [0.0, *detector[:-1]])):
            output = render(program, sidechain)
            mismatch = next((index for index, (actual, (reference,)) in
                             enumerate(zip(output, iter_unpack("<f", samples), strict=True))
                             if abs(actual - reference) > TOLERANCE), None)
            if mismatch is None:
                raise ValueError(f"The measured callback window cannot distinguish {label}.")
            controls[label] = {"firstDifferingFrame": mismatch // 2, "channel": mismatch % 2 + 1}

    return {"abiVersion": ABI_VERSION, "partition": partition, "comparison": observed,
            "absoluteTolerance": TOLERANCE, "routingControls": controls}


def compare_callbacks(first, peer):
    if not all(first[key] == peer[key] for key in ("fixture", "sampleRateHz", "projectWindow")):
        raise ValueError("Expected both processor windows to use the same fixture, rate and transport range.")
    if (first["qpc"] is None or peer["qpc"] is None
            or first["qpc"]["processId"] == peer["qpc"]["processId"] or first["trace"] == peer["trace"]):
        raise ValueError("Expected distinct calibrated processor captures.")
    return {"sameFloat32Pcm": first["comparison"]["sha256"] == peer["comparison"]["sha256"],
            "bothReferenceByteExact": first["comparison"]["float32ByteEqual"] and peer["comparison"]["float32ByteEqual"]}


def bind_device_clocks(callback, process, endpoint, ready):
    qpc = callback["qpc"]
    if qpc is None or not qpc["windows"]:
        raise ValueError("The processor trace has no calibrated callback clock for the fixture.")
    frequency, launched = ready["qpcFrequencyHz"], ready["captureReadyQpc"]
    if (type(frequency) is not int or frequency != qpc["frequencyHz"] or
            type(launched) is not int or not 0 < launched <= qpc["windows"][0][3]):
        raise ValueError("The capture-ready clock must precede the measured processor window.")
    for stream in (process, endpoint):
        clock = stream["packetClock"]
        if (stream["processId"] != qpc["processId"] or clock["version"] != 2
                or clock["qpcFrequencyHz"] != frequency or clock["captureReadyQpc"] != launched):
            raise ValueError("The processor, process and endpoint observations must share the observed process and launch clock.")


def read_device_capture(directory):
    device = import_module("check-saved-gain-device")
    receipt_path = directory / "process.json"
    ready_path = directory / "ready.json"
    process = device.read_document(receipt_path)
    endpoint = process["endpoint"]
    ready = device.read_document(ready_path)
    process_pcm, endpoint_pcm = (device.packets.read_bounded(directory / f"{kind}.f32le", 96000 * 10 * device.packets.STRIDE)
                                 for kind in ("process", "endpoint"))
    return process, endpoint, ready, process_pcm, endpoint_pcm


def assess_device_capture(capture, directory, expected):
    device = import_module("check-saved-gain-device")
    packets = device.packets
    process, endpoint, ready, process_pcm, endpoint_pcm = capture
    reports = {}
    for name, receipt, audio in (("process", process, process_pcm), ("endpoint", endpoint, endpoint_pcm)):
        reports[name] = device.compare_stream_reference(receipt, audio, expected, RATE, ORIGIN, stream_name=name)
        window = reports[name][f"{name}SignalRange"]
        clock = packets.inspect(receipt, audio, [] if window is None else [window[0], window[-1] - 1],
                                device_window=window)
        reports[name]["signalPacketAnchors"] = clock["anchors"]
        reports[name]["devicePositionContinuity"] = clock.get("devicePositionWindow", {"status": "no-signal"})
        reports[name]["captureClock"] = {key: clock[key] for key in
                                         ("copiedFrames", "packets", "deviceClockAdvances", "qpcAdvances",
                                          "timestampInvalidPackets")}
        reports[name]["discontinuities"] = receipt["discontinuities"]
    if process["sampleRateHz"] == endpoint["sampleRateHz"]:
        try:
            pair = device.compare_outputs(process, process_pcm, endpoint, endpoint_pcm)
            pair["status"] = ("matched" if pair["comparison"]["continuity"]["matches"]
                              else "digital-pcm-or-continuity-mismatch")
        except packets.PacketTimestampOverlap as error:
            pair = {"status": "digital-clock-refused", "issueCode": "packet-timestamp-overlap", "reason": str(error)}
        except ValueError as error:
            pair = {"status": "digital-clock-refused", "reason": str(error)}
        process_range = reports["process"]["processSignalRange"]
        endpoint_range = reports["endpoint"]["endpointSignalRange"]
        if process_range is not None and endpoint_range is not None:
            start, end = process_range
            left, right = endpoint_range
            compare_signals = import_module("check-saved-gain-rate-control").compare_output_signals
            pair["onsetAlignedDiagnostic"] = compare_signals(
                process_pcm[start * packets.STRIDE:end * packets.STRIDE],
                endpoint_pcm[left * packets.STRIDE:right * packets.STRIDE],
            )
    else:
        pair = {"status": "capture-rate-mismatch"}
    return {"processId": process["processId"], "launchClock": ready, "streams": reports,
            "digitalComparison": pair,
            "captureReceipts": {"processAndEndpoint": identity((directory / "process.json").read_bytes()),
                                "captureReady": identity((directory / "ready.json").read_bytes())}}


def verify_device_capture(callback, directory, expected, control_directory=None, expected_wave=None):
    capture = read_device_capture(directory)
    process, endpoint, ready, *_ = capture
    bind_device_clocks(callback, process, endpoint, ready)
    report = {"format": "OSTF-ClapStereoSidechainDeviceEvidence-1", "callback": callback,
              **assess_device_capture(capture, directory, expected)}
    if control_directory is not None:
        report["playbackControl"] = compare_playback_control(
            report, capture, directory, control_directory, expected, expected_wave)
    return report


def compare_playback_control(active, active_capture, active_directory, directory, expected, expected_wave):
    device = import_module("check-saved-gain-device")
    waveform = import_module("check-saved-gain-rate-control")
    control = device.read_document(directory / "control.json")
    playback = device.read_document(active_directory / "device.json")
    if (control["format"] != "OSTF-ClapStereoSidechainPlaybackControl-1" or type(control["effectCount"]) is not int
            or (control["sampleRateHz"], control["projectStartFrame"], control["frames"], control["effectCount"])
            != (RATE, ORIGIN, FRAMES, 0) or control["device"] != playback):
        raise ValueError("Expected an effect-free control on the same selected device at the fixture rate and position.")
    if (control["source"] != identity(expected_wave)
            or device.packets.read_bounded(directory / "program.wav", len(expected_wave)) != expected_wave):
        raise ValueError("The playback control must use the verified processor output WAV.")
    name = control["projectFile"]
    if not name or name in (".", "..") or any(c in name for c in "/\\:"):
        raise ValueError("Expected a local saved control project basename.")
    if identity(device.packets.read_bounded(directory / name, 4 * 1024 * 1024)) != control["project"]:
        raise ValueError("The saved control project differs from the recorded identity.")
    captured = read_device_capture(directory)
    process, endpoint, ready, *_ = captured
    if (process["processId"] == active["processId"] or process["processId"] != control["processId"]
            or ready["captureReadyQpc"] == active["launchClock"]["captureReadyQpc"]):
        raise ValueError("Expected a separate observed control process and launch.")
    for receipt in (process, endpoint):
        clock = receipt["packetClock"]
        if (receipt["processId"] != control["processId"] or clock["version"] != 2 or
                clock["qpcFrequencyHz"] != ready["qpcFrequencyHz"] or clock["captureReadyQpc"] != ready["captureReadyQpc"]):
            raise ValueError("The control recordings must share their declared process and launch clock.")
    observed = assess_device_capture(captured, directory, expected)
    cross_run = {}
    for name, active_pcm, control_pcm in zip(("process", "endpoint"), active_capture[-2:], captured[-2:], strict=True):
        first, second = active["streams"][name], observed["streams"][name]
        if first["captureSampleRateHz"] != second["captureSampleRateHz"]:
            cross_run[name] = {"status": "capture-rate-mismatch"}
            continue
        first_window, second_window = first[f"{name}SignalRange"], second[f"{name}SignalRange"]
        if first_window is None or second_window is None:
            cross_run[name] = {"status": "no-signal"}
            continue
        a, b = first_window
        c, d = second_window
        stride = device.packets.STRIDE
        cross_run[name] = {"status": "onset-aligned-diagnostic", "sampleRateHz": first["captureSampleRateHz"],
                           "maximumAbsoluteTolerance": waveform.ABSOLUTE_TOLERANCE,
                           **waveform.compare_output_signals(active_pcm[a * stride:b * stride],
                                                             control_pcm[c * stride:d * stride])}
    return {"observation": control, "capture": observed, "activeToControl": cross_run,
            "packetTimestampOverlapReproduced": all(
                row["digitalComparison"].get("issueCode") == "packet-timestamp-overlap"
                for row in (active, observed))}


def verify_fixture_files(directory, members):
    for name, content in members.items():
        path = directory / name
        if path.stat().st_size != len(content) or path.read_bytes() != content:
            raise ValueError(f"Fixture member differs from its expected bytes: {name}.")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--prepare", action="store_true")
    modes.add_argument("--reference", nargs=3, type=Path, metavar=("ABI_LIBRARY", "CLAP_HOST", "CLAP_MODULE"))
    modes.add_argument("--callback", type=Path, metavar="TRACE_JSON")
    parser.add_argument("--device-capture", type=Path, metavar="DIRECTORY",
                        help="Compare paired process and endpoint loopback using their recorded rates and clock.")
    parser.add_argument("--playback-control", type=Path, metavar="DIRECTORY",
                        help="Check whether a separate effect-free playback reproduces the same capture findings.")
    parser.add_argument("--peer-callback", type=Path, metavar="TRACE_JSON",
                        help="Compare a second calibrated processor capture over the same project interval.")
    args = parser.parse_args()
    if args.device_capture is not None and args.callback is None:
        parser.error("--device-capture requires --callback.")
    if args.playback_control is not None and args.device_capture is None:
        parser.error("--playback-control requires --device-capture.")
    if args.peer_callback is not None and args.callback is None:
        parser.error("--peer-callback requires --callback.")
    try:
        data = fixture()
        if args.prepare:
            args.directory.mkdir()
            for name, content in data[0].items():
                (args.directory / name).write_bytes(content)
            return 0
        verify_fixture_files(args.directory, data[0])
        result = verify_reference(data, *args.reference) if args.reference else verify_callback(data, args.callback)
        first = result
        if args.device_capture is not None:
            result = verify_device_capture(result, args.device_capture, data[3],
                                           args.playback_control, data[0]["expected.wav"])
        if args.peer_callback is not None:
            peer = verify_callback(data, args.peer_callback)
            if args.device_capture is None:
                result = {"format": "OSTF-ClapStereoSidechainProcessorPair-1", "callback": first}
            result["peerCallback"] = peer
            result["processorComparison"] = compare_callbacks(first, peer)
        print(json.dumps(result, indent=2, allow_nan=False))
    except (AssertionError, KeyError, OSError, RuntimeError, SubprocessError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not verify stereo sidechain: {error}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
