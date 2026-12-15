# SPDX-License-Identifier: MIT
"""Compare a saved-gain endpoint capture with a separately played Float32 control."""

from argparse import ArgumentParser
from hashlib import sha256
from importlib import import_module
import json
from pathlib import Path
from struct import iter_unpack, pack
import wave as pcm_wave

device = import_module("check-saved-gain-device")
wave = import_module("check-retained-dawproject-capture")
ABSOLUTE_TOLERANCE = 1e-8


def write_wave(path, pcm, rate):
    body = (b"WAVEfmt " + pack("<IHHIIHH", 16, 3, 2, rate, rate * 8, 8, 32)
            + b"fact" + pack("<II", 4, len(pcm) // 8) + b"data" + pack("<I", len(pcm)) + pcm)
    with path.open("xb") as target:
        target.write(b"RIFF" + pack("<I", len(body)) + body)


def prepare_native(series, output, rate, origin, reference):
    if not 0 <= origin < 2 * rate or len(reference) > (2 * rate - origin) * 8:
        raise ValueError("The reference must fit in the two-second project window.")
    device.callback.prepare(series, output, rate=rate, origin=origin)
    with pcm_wave.open(str(output / "dry.wav"), "rb") as dry:
        pcm16 = dry.readframes(2 * rate)
    input_pcm = b"".join(pack("<f", sample / 32768) for sample, in iter_unpack("<h", pcm16))
    padded = (bytes(8 * origin) + reference).ljust(len(input_pcm), bytes(1))
    (output / "input.f32le").write_bytes(input_pcm)
    (output / "expected.f32le").write_bytes(padded)
    (output / "control.f32le").write_bytes(reference)


def compare_output_signals(active, control):
    if not active or len(active) != len(control):
        return {"sameFrameCount": len(active) == len(control), "byteExact": None, "maximumAbsoluteError": None,
                "withinTolerance": False}
    error = max(abs(left - right) for (left,), (right,) in
                zip(iter_unpack("<f", active), iter_unpack("<f", control), strict=True))
    return {"sameFrameCount": True, "byteExact": active == control, "maximumAbsoluteError": error,
            "withinTolerance": error <= ABSOLUTE_TOLERANCE}


def observe_endpoint(directory, output_rate):
    trace = device.read_document(directory / "endpoint.json")
    pcm = device.read_bounded(directory / "endpoint.f32le", output_rate * 10 * device.packets.STRIDE)
    clock = device.packets.inspect(trace, pcm)
    if clock["sampleRateHz"] != output_rate:
        raise ValueError("Both endpoint observations must use the measured output rate.")
    region = device.audible_range(pcm)
    continuity = device.verify_signal_clock(trace, pcm, region)
    observed = b"" if region is None else pcm[region[0] * device.packets.STRIDE:region[1] * device.packets.STRIDE]
    return trace["processId"], observed, {
        "signalRange": region, "pcmSha256": clock["pcmSha256"], "signalSha256": sha256(observed).hexdigest(),
        "packetComparison": continuity,
    }


def verify(args, reference):
    active = device.verify(args.series, args.active, args.endpoint_probe, args.rate, args.origin, endpoint_only=True,
                           callback_index=args.callback_index)
    output_rate = active["endpointStandaloneComparison"]["captureSampleRateHz"]
    if output_rate == args.rate:
        raise ValueError("A rate-conversion comparison requires different source and endpoint rates.")
    control_bytes = device.read_bounded(args.control_input, len(reference) + 65536)
    if args.control_raw:
        source_pcm = control_bytes
    else:
        _, source_pcm = wave.float32_wave(control_bytes, 2, args.rate)
    if source_pcm != reference:
        raise ValueError("The control source must contain the complete project-rate reference PCM.")
    active_pid, active_signal, active_output = observe_endpoint(args.active, output_rate)
    control_pid, control_signal, control_output = observe_endpoint(args.control, output_rate)
    if active_pid == control_pid:
        raise ValueError("Use separate processes for the active project and the pre-rendered control.")
    result = compare_output_signals(active_signal, control_signal)
    packet_coverage = all((output["packetComparison"] or {}).get("continuity", {}).get("matches")
                          for output in (active_output, control_output))
    control_digest = "controlRawSha256" if args.control_raw else "controlWaveSha256"
    return {
        "scope": "saved-gain-shared-endpoint-rate-control", "sourceRateHz": args.rate, "captureRateHz": output_rate,
        control_digest: sha256(control_bytes).hexdigest(), "controlReferencePcmSha256": sha256(reference).hexdigest(),
        "sourceCallback": active["callback"], "directComparisonStatus": active["endpointStandaloneComparison"]["status"],
        "active": active_output, "preRenderedControl": control_output, "comparison": result,
        "maximumAbsoluteTolerance": ABSOLUTE_TOLERANCE, "packetCoverageMatches": packet_coverage,
        "status": "matched" if packet_coverage and result["withinTolerance"] else "refused",
    }


def main():
    parser = ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    prepare_parser = actions.add_parser("prepare")
    native_parser = actions.add_parser("prepare-native")
    verify_parser = actions.add_parser("verify")
    for action in (prepare_parser, native_parser, verify_parser):
        action.add_argument("series", type=Path)
        action.add_argument("control_input", type=Path)
        action.add_argument("--rate", type=int, choices=device.callback.RATES, required=True)
        action.add_argument("--origin", type=int, required=True)
    for name in ("active", "control", "endpoint_probe"):
        verify_parser.add_argument(name, type=Path)
    verify_parser.add_argument("--callback-index", type=int, default=0)
    verify_parser.add_argument("--control-raw", action="store_true", help="The control input is stereo Float32 LE PCM")
    args = parser.parse_args()
    try:
        *_, reference = device.callback.fixture(args.series, args.origin, rate=args.rate)
        if args.action == "prepare":
            write_wave(args.control_input, reference, args.rate)
            return 0
        if args.action == "prepare-native":
            prepare_native(args.series, args.control_input, args.rate, args.origin, reference)
            return 0
        report = verify(args, reference)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f"{error}\n")
    print(json.dumps(report, indent=2))
    return int(report["status"] != "matched")


if __name__ == "__main__":
    raise SystemExit(main())
