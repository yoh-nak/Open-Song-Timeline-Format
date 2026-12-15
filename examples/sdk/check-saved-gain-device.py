# SPDX-License-Identifier: MIT
"""Replay the saved gain callback and a paired Windows process/endpoint capture."""

from argparse import ArgumentParser
from fractions import Fraction
from hashlib import sha256
from importlib import import_module
from io import BytesIO
import json
from math import fsum, isfinite
from pathlib import Path
from struct import iter_unpack, pack
import wave

from preset_map_inputs import read_bounded, unique_object


callback = import_module("check-saved-gain-callback")
packets = import_module("check-wasapi-packet-clock")


def audible_range(pcm):
    first = last = None
    for frame, pair in enumerate(iter_unpack("<ff", pcm)):
        if not all(map(isfinite, pair)):
            raise ValueError("The capture contains nonfinite PCM.")
        if any(pair):
            if first is None:
                first = frame
            last = frame
    return None if first is None else (first, last + 1)


def compare_outputs(process, process_pcm, endpoint, endpoint_pcm):
    process_clock = packets.inspect(process, process_pcm)
    endpoint_clock = packets.inspect(endpoint, endpoint_pcm)
    process_time, endpoint_time = process["packetClock"], endpoint["packetClock"]
    rate = process_clock["sampleRateHz"]
    if (endpoint_clock["processId"] != process_clock["processId"] or endpoint_clock["sampleRateHz"] != rate
            or process_time["captureReadyQpc"] != endpoint_time["captureReadyQpc"]
            or process_time["qpcFrequencyHz"] != endpoint_time["qpcFrequencyHz"]):
        raise ValueError("Expected paired process and endpoint streams at the same capture rate and start clock.")

    window = audible_range(process_pcm)
    endpoint_window = audible_range(endpoint_pcm)
    if window is None:
        raise ValueError("The process capture has no signal to compare.")
    start, end = window
    process_anchor, = packets.inspect(process, process_pcm, [start])["anchors"]
    if process_anchor["packetQpc100ns"] is None:
        raise ValueError("The first process signal has no verified timestamp.")
    process_integrity = packets.compare_master(process, process_pcm, process_anchor, process_pcm,
                                               start, window, require_continuity=True)
    if not process_integrity["continuity"]["matches"]:
        raise ValueError("The process signal does not have a continuous packet clock.")
    master_packet = process_anchor["packetCopiedFrame"]
    qpc = process_anchor["packetQpc100ns"]
    for copied, count, flags, _, timestamp, *_ in endpoint_time["rows"]:
        if flags & packets.TIMESTAMP_ERROR:
            continue
        master_frame = master_packet + round(Fraction((timestamp - qpc) * rate, packets.TICKS_PER_SECOND))
        left = max(master_frame, start)
        if left < min(master_frame + count, end):
            anchor = {"packetQpc100ns": timestamp, "packetCopiedFrame": copied,
                      "copiedFrame": copied + left - master_frame}
            comparison = packets.compare_master(endpoint, endpoint_pcm, anchor, process_pcm, left, window,
                                                require_continuity=True)
            break
    else:
        raise ValueError("No endpoint packet overlaps the process signal on the shared clock.")
    return {"sampleRateHz": rate, "processId": process_clock["processId"],
            "processPcmSha256": process_clock["pcmSha256"], "endpointPcmSha256": endpoint_clock["pcmSha256"],
            "processSignalRange": window, "endpointSignalRange": endpoint_window, "comparison": comparison}


def read_document(path):
    return json.loads(read_bounded(path, 1_048_576), object_pairs_hook=unique_object)


def verify_signal_clock(trace, pcm, window):
    if window is None:
        return None
    anchor, = packets.inspect(trace, pcm, [window[0]])["anchors"]
    try:
        return packets.compare_master(trace, pcm, anchor, pcm, window[0], window, require_continuity=True)
    except ValueError as error:
        return {"refusal": str(error)}


def inspect_endpoint_signal(trace, pcm, window, clock):
    if window is None:
        return None
    start, end = window
    rows = [row for row in trace["packetClock"]["rows"] if row[0] < end and row[0] + row[1] > start]
    invalid = [row[0] for row in rows if row[2] & packets.TIMESTAMP_ERROR]
    discontinuities = [row[0] for row in rows if row[0] and row[2] & packets.DISCONTINUITY]
    differences = []
    for previous, current in zip(rows, rows[1:]):
        if (previous[2] | current[2]) & packets.TIMESTAMP_ERROR:
            continue
        difference = current[3] - previous[3] - previous[1]
        if difference:
            differences.append({"copiedFrame": current[0], "differenceFrames": difference})
    qpc_steps = [item for item in clock["qpcStepsAtLeastOneFrame"] if start < item["copiedFrame"] < end]
    observed = pcm[start * packets.STRIDE:end * packets.STRIDE]
    return {
        "activePcmSha256": sha256(observed).hexdigest(),
        "peakAmplitude": max(abs(sample) for sample, in iter_unpack("<f", observed)),
        "devicePositionContinuous": (not invalid and not discontinuities and not differences) if len(rows) > 1 else None,
        "devicePositionDifferences": differences, "discontinuityBoundaries": discontinuities,
        "invalidTimestampBoundaries": invalid, "qpcStepsAtLeastOneFrame": qpc_steps,
    }


def inspect_amplitude_scale(reference, observed):
    if not reference or len(reference) != len(observed):
        return None
    energy = fsum(sample * sample for sample, in iter_unpack("<f", reference))
    if not energy:
        return None
    scale = fsum(expected * measured for (expected,), (measured,) in
                 zip(iter_unpack("<f", reference), iter_unpack("<f", observed), strict=True)) / energy
    residual = max(abs(measured - scale * expected) for (expected,), (measured,) in
                   zip(iter_unpack("<f", reference), iter_unpack("<f", observed), strict=True))
    return {"scale": scale, "maximumAbsoluteResidual": residual}


def compare_playback_levels(trace, window, reference, observed):
    levels = trace["playbackLevels"]
    if (not isinstance(levels, dict) or levels.get("version") != 1 or type(levels.get("unavailable")) is not int
            or levels["unavailable"] < 0 or not isinstance(levels.get("rows"), list) or len(levels["rows"]) > 8192):
        raise ValueError("Invalid endpoint playback level observation.")
    rows = levels["rows"]
    previous_end = 0
    for row in rows:
        if (not isinstance(row, list) or len(row) != 6 or any(type(value) is not int for value in row[:2])
                or not previous_end <= row[0] <= row[1] < 2**63
                or type(row[2]) not in (float, int) or not -1000 <= row[2] <= 100
                or type(row[4]) not in (float, int) or not 0 <= row[4] <= 1
                or type(row[3]) is not bool or type(row[5]) is not bool):
            raise ValueError("Invalid endpoint playback level sample.")
        previous_end = row[1]
    details = {"samplesObserved": len(rows), "unavailableSamples": levels["unavailable"]}
    if levels["unavailable"] or not rows:
        return {**details, "status": "levels-unavailable"}
    if window is None or not reference or len(reference) != len(observed):
        return {**details, "status": "incomparable-signal"}

    clock = trace["packetClock"]
    frequency = clock.get("qpcFrequencyHz")
    if type(frequency) is not int or frequency <= 0:
        return {**details, "status": "unbracketed-signal"}
    positions = []
    for frame in window[0], window[1] - 1:
        copied, _, flags, _, qpc, *_ = next(row for row in clock["rows"] if row[0] <= frame < row[0] + row[1])
        if not qpc or flags & packets.TIMESTAMP_ERROR:
            return {**details, "status": "unbracketed-signal"}
        seconds = Fraction(qpc, packets.TICKS_PER_SECOND) + Fraction(frame - copied, trace["sampleRateHz"])
        positions.append(seconds * frequency)
    start, end = positions
    before = max((i for i, row in enumerate(rows) if row[1] <= start), default=-1)
    after = next((i for i, row in enumerate(rows) if row[0] >= end), len(rows))
    if start > end or before < 0 or after == len(rows) or before >= after:
        return {**details, "status": "unbracketed-signal"}

    interval = rows[before:after + 1]
    levels_seen = {tuple(row[2:]) for row in interval}
    details["bracketingLevelSamples"] = len(interval)
    if len(levels_seen) != 1:
        return {**details, "status": "levels-changed"}
    endpoint_db, endpoint_mute, session_scalar, session_mute = levels_seen.pop()
    scale = 0 if endpoint_mute or session_mute else 10 ** (endpoint_db / 20) * session_scalar
    error = 0.0
    byte_exact = True
    for offset, ((expected,), (measured,)) in enumerate(
            zip(iter_unpack("<f", reference), iter_unpack("<f", observed), strict=True)):
        predicted = expected * scale
        error = max(error, abs(predicted - measured))
        byte_exact &= abs(predicted) < 3.4028235e38 and pack("<f", predicted) == observed[offset * 4:offset * 4 + 4]
    return {**details, "status": "compared", "endpointMasterDb": endpoint_db, "endpointMuted": endpoint_mute,
            "sessionVolumeScalar": session_scalar, "sessionMuted": session_mute, "predictedScale": scale,
            "pcmSamplesCompared": len(reference) // 4, "maximumAbsoluteError": error,
            "predictedFloat32ByteExact": byte_exact}


def verify_control(capture, wave_path, *, stream_name=None):
    """Check a known input at the capture rate before comparing captured device output."""
    source = read_bounded(wave_path, 96000 * 4 * 10 + 65536)
    with wave.open(BytesIO(source)) as stream:
        rate = stream.getframerate()
        if (stream.getnchannels(), stream.getsampwidth()) != (2, 2) or rate not in callback.RATES:
            raise ValueError("Expected a stereo PCM16 control WAV at a supported rate.")
        pcm16 = stream.readframes(stream.getnframes())
        if len(pcm16) != stream.getnframes() * 4:
            raise ValueError("The control WAV is truncated.")
    reference = b"".join(pack("<f", sample / 32768) for sample, in iter_unpack("<h", pcm16))
    signal = audible_range(reference)
    if signal is None:
        raise ValueError("Expected a non-silent control WAV.")
    start, end = signal
    reference = reference[start * packets.STRIDE:end * packets.STRIDE]

    traces, captures, diagnostics = {}, {}, {}
    names = (stream_name,) if stream_name else ("process", "endpoint")
    for name in names:
        trace = read_document(capture / f"{name}.json")
        captured = read_bounded(capture / f"{name}.f32le", rate * 10 * packets.STRIDE)
        clock = packets.inspect(trace, captured)
        if clock["sampleRateHz"] != rate:
            raise ValueError("The capture rate differs from the control WAV rate.")
        region = audible_range(captured)
        active = captured[region[0] * packets.STRIDE:region[1] * packets.STRIDE] if region is not None else b""
        diagnostics[name] = {"pcmSha256": clock["pcmSha256"], "capturedFrames": clock["copiedFrames"],
                             "signalRange": region, "onsetAlignedSignalExact": active == reference,
                             "reportedDiscontinuities": trace["discontinuities"],
                             "reportedTimestampErrors": trace["timestampErrors"]}
        if stream_name == "endpoint":
            diagnostics[name]["activeSignal"] = inspect_endpoint_signal(trace, captured, region, clock)
            diagnostics[name]["amplitudeScaleFit"] = inspect_amplitude_scale(reference, active)
            if "playbackLevels" in trace:
                diagnostics[name]["playbackLevelComparison"] = compare_playback_levels(trace, region, reference, active)
        traces[name], captures[name] = trace, captured
    result = {"scope": "windows-shared-endpoint-pcm16-control", "sampleRateHz": rate,
              "controlWaveSha256": sha256(source).hexdigest(), "sourceSignalFrames": end - start,
              "captures": diagnostics}
    if stream_name:
        row = diagnostics[stream_name]
        continuity = verify_signal_clock(traces[stream_name], captures[stream_name], row["signalRange"])
        matched = bool(row["onsetAlignedSignalExact"] and continuity
                       and continuity.get("continuity", {}).get("matches"))
        if stream_name == "endpoint":
            result["sourcePeakAmplitude"] = max(abs(sample) for sample, in iter_unpack("<f", reference))
        return {**result, "standalonePacketComparison": continuity, "status": "matched" if matched else "refused"}
    try:
        paired = compare_outputs(traces["process"], captures["process"], traces["endpoint"], captures["endpoint"])
        match = paired["comparison"]["continuity"]["matches"]
    except ValueError as error:
        paired, match = {"refusal": str(error)}, False
    return {**result, "pairedComparison": paired,
            "status": "matched" if match and all(row["onsetAlignedSignalExact"] for row in diagnostics.values()) else "refused"}


def compare_stream_reference(trace, pcm, reference, project_rate, origin, *, stream_name="process"):
    clock = packets.inspect(trace, pcm)
    received_rate = clock["sampleRateHz"]
    window = audible_range(pcm)
    reference_window = audible_range(reference)
    if reference_window is None:
        raise ValueError("Expected a non-silent project reference.")
    continuity = verify_signal_clock(trace, pcm, window)
    left, right = reference_window
    expected = reference[left * packets.STRIDE:right * packets.STRIDE]
    observed = b"" if window is None else pcm[window[0] * packets.STRIDE:window[1] * packets.STRIDE]
    exact = None
    first_difference = None
    if window is None:
        status = "no-signal"
    elif received_rate != project_rate:
        status = "rate-mismatch"
    else:
        exact = observed == expected
        if not exact:
            status = "pcm-mismatch"
            first_difference = next((index for index, pair in enumerate(zip(observed, expected)) if pair[0] != pair[1]),
                                    min(len(observed), len(expected))) // packets.STRIDE
        elif not continuity or not continuity.get("continuity", {}).get("matches"):
            status = "clock-refused"
        else:
            status = "matched"
    endpoint_details = {}
    if stream_name == "endpoint":
        endpoint_details = {
            "activeSignal": inspect_endpoint_signal(trace, pcm, window, clock),
            "amplitudeScaleFit": inspect_amplitude_scale(expected, observed) if received_rate == project_rate else None,
        }
        if "playbackLevels" in trace:
            same_rate_reference = expected if received_rate == project_rate else b""
            endpoint_details["playbackLevelComparison"] = compare_playback_levels(trace, window, same_rate_reference, observed)
    return {"status": status, "projectSampleRateHz": project_rate, "captureSampleRateHz": received_rate,
            "projectSignalRange": [origin + frame for frame in reference_window], f"{stream_name}SignalRange": window,
            "onsetAlignedSignalExact": exact, "firstDifferenceFrameFromSignalOnset": first_difference,
            "projectSignalSha256": sha256(expected).hexdigest(), f"{stream_name}SignalSha256": sha256(observed).hexdigest(),
            "packetComparison": continuity, f"{stream_name}PcmSha256": clock["pcmSha256"], **endpoint_details}


def verify(series, capture, endpoint_control, rate, origin, *, process_only=False, endpoint_only=False, callback_index=0):
    observation = read_document(endpoint_control)
    if (observation["status"] != "observed" or observation["sampleRateHz"] != rate
            or observation["channels"] != 2 or observation["preparedPcmMatched"] is not True):
        raise ValueError("Expected a separate shared-endpoint control at the project rate.")
    mix_rate = observation["endpointMixRateHz"]
    if observation["sharedModeRateConversion"] is not (mix_rate != rate):
        raise ValueError("The reference control's rate conversion disagrees with its measured rates.")
    stem = f"basic-graph-{callback_index}"
    graph = callback.verify(series, capture / f"{stem}.json", capture / f"{stem}.f32",
                            rate=rate, origin=origin)
    endpoint_facts = {"clientSampleRateHz": rate, "endpointMixRateHz": mix_rate,
                      "sharedModeRateConversion": observation["sharedModeRateConversion"],
                      "sha256": sha256(read_bounded(endpoint_control, 1_048_576)).hexdigest()}
    if process_only or endpoint_only:
        stream_name = "endpoint" if endpoint_only else "process"
        trace = read_document(capture / f"{stream_name}.json")
        if endpoint_only and trace["sampleRateHz"] != mix_rate:
            raise ValueError("The isolated capture must use the observed endpoint mix rate.")
        pcm = read_bounded(capture / f"{stream_name}.f32le", max(callback.RATES) * 10 * packets.STRIDE)
        _, _, _, reference = callback.fixture(series, origin, rate=rate)
        comparison_name = "endpointStandaloneComparison" if endpoint_only else "processComparison"
        comparison = compare_stream_reference(trace, pcm, reference, rate, origin, stream_name=stream_name)
        if endpoint_only:
            receipt_fields = ("processId", "frames", "packets", "discontinuities", "timestampErrors",
                              "sessionChecks", "sessionPollIntervalMs", "longestSessionCheckQpcTicks")
            comparison["captureReceipt"] = {key: trace[key] for key in receipt_fields if key in trace}
        return {"scope": f"saved-gain-windows-{stream_name}-observation", "callback": graph, "projectOrigin": origin,
                "separateReferenceEndpointControl": endpoint_facts,
                comparison_name: comparison}
    process, endpoint = (read_document(capture / f"{name}.json") for name in ("process", "endpoint"))
    if any(row["sampleRateHz"] != mix_rate for row in (process, endpoint)):
        raise ValueError("The paired captures must use the observed endpoint mix rate.")
    pcm = [read_bounded(capture / f"{name}.f32le", mix_rate * 10 * packets.STRIDE) for name in ("process", "endpoint")]
    comparison = compare_outputs(process, pcm[0], endpoint, pcm[1])
    return {"scope": "saved-gain-windows-shared-endpoint-observation",
            "callback": graph, "projectOrigin": origin,
            "separateReferenceEndpointControl": endpoint_facts,
            "endpointComparison": comparison}


def compare_process_peers(first, second):
    """Require matching project reference and independent exact process observations."""
    scope = "saved-gain-windows-process-observation"
    if any(report["scope"] != scope for report in (first, second)):
        raise ValueError("Expected two standalone process observations.")
    a, b = (report["processComparison"] for report in (first, second))
    if first == second:
        raise ValueError("The same process capture was supplied twice.")
    if (first["projectOrigin"] != second["projectOrigin"]
            or first["callback"]["projectPcmSha256"] != second["callback"]["projectPcmSha256"]
            or a["projectSampleRateHz"] != b["projectSampleRateHz"]
            or a["projectSignalSha256"] != b["projectSignalSha256"]):
        raise ValueError("The captures do not cover the same project schedule and signal.")
    matched = a["status"] == b["status"] == "matched" and a["processSignalSha256"] == b["processSignalSha256"]
    return {"scope": "saved-gain-standalone-process-pair", "status": "matched" if matched else "refused",
            "projectSampleRateHz": a["projectSampleRateHz"], "projectSignalSha256": a["projectSignalSha256"],
            "observations": [first, second]}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("series", nargs="?", type=Path)
    parser.add_argument("capture", nargs="?", type=Path)
    parser.add_argument("endpoint_control", nargs="?", type=Path)
    parser.add_argument("--control", nargs=2, metavar=("CAPTURE", "PCM16_WAV"), type=Path,
                        help="Replay a paired capture of a known WAV at the endpoint mix rate")
    parser.add_argument("--control-stream", choices=("process", "endpoint"),
                        help="Replay only the indicated standalone stream with --control")
    parser.add_argument("--rate", type=int, choices=callback.RATES)
    parser.add_argument("--origin", type=int, default=callback.ORIGIN)
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument("--process-only", action="store_true", help="Verify the callback and a standalone process capture")
    scope.add_argument("--endpoint-only", action="store_true", help="Verify the callback and an isolated endpoint capture")
    parser.add_argument("--callback-index", type=int, default=0, help="Index of the retained basic-graph trace pair")
    parser.add_argument("--peer", type=Path, help="Compare a second standalone capture with --process-only")
    parser.add_argument("--peer-callback-index", type=int, default=0, help="Index of the trace pair in the peer capture")
    args = parser.parse_args()
    if min(args.callback_index, args.peer_callback_index) < 0:
        parser.error("Callback indices must be nonnegative.")
    if (args.peer and not args.process_only) or (args.peer_callback_index and not args.peer):
        parser.error("A peer capture requires --process-only, and --peer-callback-index requires --peer.")
    if args.control_stream and not args.control:
        parser.error("--control-stream requires --control.")
    if args.control:
        if (any((args.series, args.capture, args.endpoint_control, args.rate, args.process_only, args.endpoint_only,
                 args.callback_index))
                or args.origin != callback.ORIGIN):
            parser.error("--control takes only a capture directory and a control WAV.")
    elif not all((args.series, args.capture, args.endpoint_control, args.rate)):
        parser.error("Pass SERIES CAPTURE ENDPOINT_CONTROL and --rate, or use --control.")
    try:
        if args.control:
            result = verify_control(*args.control, stream_name=args.control_stream)
            matched = result["status"] == "matched"
        else:
            result = verify(args.series, args.capture, args.endpoint_control, args.rate, args.origin,
                            process_only=args.process_only, endpoint_only=args.endpoint_only,
                            callback_index=args.callback_index)
            if args.peer:
                peer = verify(args.series, args.peer, args.endpoint_control, args.rate, args.origin,
                              process_only=True, callback_index=args.peer_callback_index)
                result = compare_process_peers(result, peer)
                matched = result["status"] == "matched"
            elif args.process_only or args.endpoint_only:
                name = "endpointStandaloneComparison" if args.endpoint_only else "processComparison"
                matched = result[name]["status"] == "matched"
            else:
                matched = result["endpointComparison"]["comparison"]["continuity"]["matches"]
    except (ValueError, KeyError, TypeError, OSError, EOFError, wave.Error) as error:
        parser.exit(2, f"{error}\n")
    print(json.dumps(result, indent=2))
    return 0 if matched else 1


if __name__ == "__main__":
    raise SystemExit(main())
