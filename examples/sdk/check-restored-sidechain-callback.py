# SPDX-License-Identifier: MIT
"""Compare a restored sidechain's live callback PCM with a reference render."""

from argparse import ArgumentParser
from hashlib import sha256
from importlib import import_module
import json
from math import isfinite
from pathlib import Path
from struct import iter_unpack, unpack_from
import sys

CAPTURE = import_module("check-clap-sidechain-device-callback")


def verify_wasapi(trace, selected, reference, paths, rate, project_start):
    """Compare an isolated stereo signal at the observed endpoint volume."""
    receipt_path, process_path, endpoint_path = paths
    receipt = json.loads(CAPTURE.PACKETS.read_bounded(receipt_path, 8 * 1024 * 1024))
    spans = CAPTURE.CALLBACK.callback_qpc_spans(trace, selected)
    if spans is None:
        raise ValueError("Expected callback QPC spans for a WASAPI comparison.")
    if unpack_from("<ff", reference) == (0.0, 0.0):
        raise ValueError("Expected a reference that starts with a nonzero stereo frame.")
    results = {}
    samples = tuple(value for (value,) in iter_unpack("<f", reference))
    if not all(isfinite(value) for value in samples):
        raise ValueError("Expected finite reference samples.")
    levels = import_module("check-vst3-sidechain-marked-wasapi")
    frame_count = len(reference) // 8
    for kind, observed, path in (("process", receipt, process_path), ("endpoint", receipt["endpoint"], endpoint_path)):
        pcm = CAPTURE.PACKETS.read_bounded(path, CAPTURE.MAX_CAPTURE_BYTES)
        CAPTURE.PACKETS.inspect(observed, pcm)
        clock = observed["packetClock"]
        if (observed["sampleRateHz"] != rate or observed["processId"] != spans["processId"]
                or clock["version"] != 2 or clock["qpcFrequencyHz"] != spans["frequencyHz"]):
            raise ValueError("WASAPI and callback traces must share process, sample rate and QPC frequency.")
        start = next((i for i, pair in enumerate(iter_unpack("<ff", pcm)) if pair != (0.0, 0.0)), -1)
        end = start + frame_count
        if not 0 < start < end < observed["frames"]:
            raise ValueError(f"Expected a complete {kind} capture bounded by silence.")
        if any(value != 0 for (value,) in iter_unpack("<f", pcm[end * 8:])):
            raise ValueError(f"Unexpected signal after the {kind} comparison window.")
        data = pcm[start * 8:end * 8]
        db, gain = levels.observed_endpoint_level(observed, start, end) if kind == "endpoint" else (0, 1)
        if kind == "process" and data != reference:
            raise ValueError("The WASAPI process PCM differs from the reference.")
        values = tuple(value for (value,) in iter_unpack("<f", data))
        if not all(isfinite(value) for value in values):
            raise ValueError(f"Non-finite samples in the {kind} comparison window.")
        error = max(abs(value - expected * gain) for value, expected in zip(values, samples, strict=True))
        if error > 2 ** -22:
            raise ValueError(f"The {kind} PCM exceeds the observed-level tolerance.")
        packet_rows = clock["rows"]
        relevant = [row for row in packet_rows if row[0] < end and row[0] + row[1] > start]
        invalid = CAPTURE.PACKETS.DISCONTINUITY | CAPTURE.PACKETS.TIMESTAMP_ERROR
        if not relevant or any(row[2] & invalid for row in relevant):
            raise ValueError(f"Discontinuous or unclocked packets in the {kind} comparison window.")
        anchors = []
        for frame, packet, callback in ((0, relevant[0], spans["windows"][0]),
                                        (frame_count - 1, relevant[-1], spans["windows"][-1])):
            anchors.append({"projectFrame": project_start + frame, "copiedFrame": start + frame,
                            "callbackStartQpc": callback[3], "packetStartFrame": packet[0],
                            "packetQpc100ns": packet[4], "packetAcquiredQpc": packet[5]})
        results[kind] = {"frames": frame_count, "gain": gain, "endpointDb": db,
                         "byteEqual": data == reference, "maxAbsoluteError": error,
                         "pcmSha256": sha256(data).hexdigest(), "qpcFrequencyHz": spans["frequencyHz"], "anchors": anchors}
    return results


def verify_waits(trace, selected, path, *, sampled):
    tools = str(Path(__file__).resolve().parent / "tools-editing")
    if tools not in sys.path:
        sys.path.insert(0, tools)
    checker = import_module("check_sidechain_wait_trace")
    qpc = CAPTURE.CALLBACK.callback_qpc_spans(trace, selected)
    if qpc is None:
        raise ValueError("Expected callback QPC spans for wait correlation.")
    external = json.loads(checker.bounded_file(path, 4 * 1024 * 1024))
    return checker.match_playback_observation(qpc, selected, external, sampled=sampled)


def verify(trace_path, reference_path, rate, start, wasapi=None, wait_trace=None, wait_samples=None):
    reference = CAPTURE.PACKETS.read_bounded(reference_path, CAPTURE.MAX_CAPTURE_BYTES)
    if rate <= 0 or not reference or len(reference) % 8:
        raise ValueError("Expected a positive sample rate and complete stereo Float32 frames.")
    frames = len(reference) // 8
    trace, _, selected, pcm = CAPTURE.read_playback_window(trace_path, rate, start, frames)
    if pcm != reference:
        raise ValueError("Callback PCM differs from the reference render.")
    resources = CAPTURE.CALLBACK.callback_resources(trace, selected)
    if resources["status"] == "not-measured":
        raise ValueError("Expected a calibrated callback resource observation.")
    result = {
        "scope": "processor-callback-pcm",
        "sampleRateHz": rate,
        "projectFrameWindow": [start, start + frames],
        "pcmSha256": sha256(pcm).hexdigest(),
        "callbackCount": len(selected),
        "blockSizes": sorted({size for _, _, size, _, _ in selected}),
        "maxCallbackNs": max(duration for _, _, _, duration, _ in selected),
        "callsExceedingBlockDuration": sum(
            duration * rate > size * 1_000_000_000 for _, _, size, duration, _ in selected
        ),
        "resources": resources,
    }

    if wasapi is not None:
        result["wasapi"] = verify_wasapi(trace, selected, reference, wasapi, rate, start)
    if wait_trace is not None or wait_samples is not None:
        result["waitObservation"] = verify_waits(
            trace, selected, wait_trace if wait_trace is not None else wait_samples,
            sampled=wait_samples is not None,
        )
    return result


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("trace_path", type=Path)
    parser.add_argument("reference_path", type=Path)
    parser.add_argument("--rate", type=int, required=True)
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--wasapi", type=Path, nargs=3, metavar=("RECEIPT", "PROCESS_PCM", "ENDPOINT_PCM"))
    wait = parser.add_mutually_exclusive_group()
    wait.add_argument("--wait-trace", type=Path, help="Normalized wait and file I/O intervals with controls.")
    wait.add_argument("--wait-samples", type=Path, help="Independent Windows wait-chain sampling receipt.")
    parser.add_argument("--peer-trace", type=Path, help="Compare a second callback trace against the same PCM.")
    parser.add_argument("--peer-start", type=int, help="Project start frame in the second trace.")
    args = parser.parse_args()
    if args.peer_start is not None and args.peer_trace is None:
        parser.error("--peer-start requires --peer-trace")
    try:
        result = verify(args.trace_path, args.reference_path, args.rate, args.start,
                        args.wasapi, args.wait_trace, args.wait_samples)
        deadline_misses = result["callsExceedingBlockDuration"]
        if args.peer_trace is not None:
            if args.trace_path.samefile(args.peer_trace):
                raise ValueError("Expected a distinct peer callback trace.")
            peer_start = args.start if args.peer_start is None else args.peer_start
            peer = verify(args.peer_trace, args.reference_path, args.rate, peer_start)
            if result["pcmSha256"] != peer["pcmSha256"]:
                raise ValueError("Callback traces differ.")
            deadline_misses += peer["callsExceedingBlockDuration"]
            result = {"scope": "processor-callback-pcm-pair", "primary": result, "peer": peer}
        print(json.dumps(result, indent=2))
        return int(deadline_misses > 0)
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not verify the restored sidechain callbacks: {error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
