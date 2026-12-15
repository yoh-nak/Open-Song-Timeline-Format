# SPDX-License-Identifier: MIT
"""Compare a host master tap and its process capture to an OSTFP-derived reference."""

from argparse import ArgumentParser
from importlib import import_module
from itertools import groupby
import json
from math import isfinite
from pathlib import Path
from struct import iter_unpack

from ostf_sdk import SdkError
from preset_map_inputs import unique_object

native = import_module("replay-native-sidechain-host")
callback = import_module("check-held-note-loop-capture")
wave = native.routing_check.checker
from check_sidechain_daw_wave import compare_frames


def first_signal(pcm):
    return next((frame for frame, pair in enumerate(iter_unpack("<ff", pcm)) if any(pair)), None)


def compare_stream(pcm, reference, clock):
    frames = clock["frames"]
    reference_onset = first_signal(reference)
    if len(reference) != 8 * frames or reference_onset is None:
        raise ValueError("Expected a non-silent stereo Float32 reference window.")
    onset = first_signal(pcm)
    if onset is None:
        return {"status": "no-signal" if pcm else "empty", "pcm": native.identity(pcm)}
    start = onset - reference_onset
    if not 0 <= start <= len(pcm) // 8 - frames:
        return {"status": "window-outside-capture", "firstSignalFrame": onset, "pcm": native.identity(pcm)}
    window = pcm[8 * start:8 * (start + frames)]
    actual = tuple(sample for (sample,) in iter_unpack("<f", window))
    if not all(isfinite(sample) for sample in actual):
        raise ValueError("Observed PCM is not finite.")
    measured = compare_frames(
        clock, clock["sampleRateHz"], actual, native.identity(pcm), "float32", reference,
    )

    def classify(row):
        observed, expected = row[1]
        if max(abs(a - b) for a, b in zip(observed, expected, strict=True)) <= wave.TOLERANCE:
            return "match"
        return "unexpected-silence" if not any(observed) else "different"

    spans = []
    pairs = zip(iter_unpack("<ff", window), iter_unpack("<ff", reference), strict=True)
    for kind, group in groupby(enumerate(pairs), key=classify):
        begin, _ = next(group)
        end = begin + sum(1 for _ in group) + 1
        if kind != "match":
            spans.append({"kind": kind, "startFrame": begin, "endFrameExclusive": end})
    return {"status": "match" if measured["matches"] else "mismatch", "windowStartFrame": start,
            "comparison": measured, "differences": spans}


def observe_packet_stream(receipt_path, pcm_path, expected, clock):
    receipt_bytes = native.bounded_file(receipt_path, native.MAX_CAPTURE_RECEIPT_BYTES)
    capture = json.loads(receipt_bytes, object_pairs_hook=unique_object)
    pcm = native.bounded_file(pcm_path, native.MAX_PLAYBACK_BYTES)
    if capture["sampleRateHz"] != clock["sampleRateHz"]:
        raise ValueError("The observed capture uses a different sample rate.")
    observed = compare_stream(pcm, expected, clock)
    start = observed.get("windowStartFrame")
    anchors = () if start is None else (start, start + clock["frames"] - 1)
    packet = native.packet_clock.inspect(capture, pcm, anchors)
    return observed, capture, native.identity(receipt_bytes), {
        key: packet[key] for key in
        ("deviceClockAdvances", "qpcAdvances", "anchors", "packets", "timestampInvalidPackets")
    }


def diagnose(reference_directory, master_trace, master_pcm, process_receipt, process_pcm, host_project,
             *, endpoint_receipt=None, endpoint_pcm=None, capture_kind="process"):
    if (endpoint_receipt is None) != (endpoint_pcm is None):
        raise ValueError("Supply both endpoint PCM and its packet receipt.")
    if capture_kind not in ("process", "endpoint") or (capture_kind == "endpoint" and endpoint_receipt is not None):
        raise ValueError("Supply one isolated endpoint capture, or a process capture with an optional paired endpoint.")
    _, files = native.replay(reference_directory)
    receipt = json.loads(files["receipt.json"], object_pairs_hook=unique_object)
    clock = receipt["clock"]
    _, expected = wave.reference_pcm(files["source.ostfp"], receipt)
    trace_bytes = native.bounded_file(master_trace, native.MAX_CAPTURE_RECEIPT_BYTES)
    trace = json.loads(trace_bytes, object_pairs_hook=unique_object)
    if trace["sampleRate"] != clock["sampleRateHz"]:
        raise ValueError("The master tap uses a different sample rate.")
    master = compare_stream(callback.read_callback_pcm(master_pcm, trace["callbackPcm"]), expected, clock)
    observed, capture, capture_id, packet = observe_packet_stream(process_receipt, process_pcm, expected, clock)
    result = {
        "format": "OSTF-NativeSidechainMasterPlaybackObservation-1",
        "archive": receipt["archive"], "clock": clock,
        "hostProject": wave.host_artifact_identity(host_project),
        "masterTrace": native.identity(trace_bytes), f"{capture_kind}Receipt": capture_id,
        "alignment": "first-nonzero-frame-in-each-stream",
        "master": master, capture_kind: observed, "packetClock": packet,
        "receiverReported": {"discontinuities": capture["discontinuities"], "timestampErrors": capture["timestampErrors"]},
    }
    if endpoint_receipt is not None:
        output, endpoint, endpoint_id, endpoint_clock = observe_packet_stream(endpoint_receipt, endpoint_pcm, expected, clock)
        if endpoint["processId"] != capture["processId"]:
            raise ValueError("The endpoint receipt names a different target process.")
        result["endpoint"] = {**output, "receipt": endpoint_id, "packetClock": endpoint_clock,
                              "receiverReported": {"discontinuities": endpoint["discontinuities"],
                                                   "timestampErrors": endpoint["timestampErrors"]}}
    return result


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("reference_directory", "master_trace", "master_pcm", "process_receipt", "process_pcm", "host_project"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--capture-kind", choices=("process", "endpoint"), default="process",
                        help="Interpret the primary PCM and packet receipt as an endpoint-only capture")
    parser.add_argument("--endpoint-receipt", type=Path)
    parser.add_argument("--endpoint-pcm", type=Path)
    try:
        result = diagnose(**vars(parser.parse_args()))
    except (KeyError, OSError, TypeError, ValueError, SdkError) as error:
        parser.exit(1, f"Could not compare master tap and process PCM: {error}\n")
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
