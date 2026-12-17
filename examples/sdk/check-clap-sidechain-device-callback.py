# SPDX-License-Identifier: MIT
"""Bind measured CLAP processor calls to the marked device playback fixture."""

from argparse import ArgumentParser
from bisect import bisect_right
from importlib import import_module
import json
from pathlib import Path
from struct import iter_unpack, pack

CALLBACK = import_module("check-native-linear-gain-playback")
PACKETS = import_module("check-wasapi-packet-clock")
MAX_CAPTURE_BYTES = 8 * 1024 * 1024


def read_playback_window(trace_path, rate, start, frames, *, allow_pcm_prefix=False):
    if type(start) is not int or start < 0:
        raise ValueError("Expected a nonnegative fixture start frame.")
    end = start + frames
    trace = json.loads(PACKETS.read_bounded(trace_path, 2 * 1024 * 1024))
    if trace.get("sampleRate") != rate:
        raise ValueError(f"Expected a {rate} Hz processor callback; observed {trace.get('sampleRate')} Hz.")
    if "playingTimeline" not in trace:
        raise ValueError("The trace has no playing position evidence to locate the fixture window.")
    pcm_name = trace["callbackPcm"]["file"]
    if Path(pcm_name).name != pcm_name or not pcm_name.endswith(".f32"):
        raise ValueError("Expected a sibling Float32 callback recording.")
    pcm = PACKETS.read_bounded(trace_path.with_name(pcm_name), MAX_CAPTURE_BYTES)
    playing = CALLBACK.playing_callbacks(trace, pcm, rate, allow_pcm_prefix=allow_pcm_prefix)
    selected = [row for row in playing if row[0] + row[2] > start and row[0] < end]
    if (not selected or selected[-1][0] + selected[-1][2] < end
            or any(status != 1 for _, _, _, _, status in selected)):
        raise ValueError("Expected successful playing callbacks covering the marked fixture.")
    first = playing[0][1]
    samples = pcm[(first + start) * 8:(first + end) * 8]
    return trace, trace_path.with_name(pcm_name), selected, samples


def verify(directory, module, project, trace_path):
    CLAP = import_module("check-clap-sidechain-marked-wasapi")
    inputs, expected = CLAP.fixture()
    digital = CLAP.verify(directory, module, project, inputs, expected)
    observation = json.loads(PACKETS.read_bounded(directory / "host-observation.json", 16384))
    start = observation["projectStartFrame"]
    trace, pcm_path, selected, samples = read_playback_window(trace_path, CLAP.RATE, start, CLAP.FRAMES)
    stereo = b"".join(pack("<ff", sample, 0.0) for (sample,) in iter_unpack("<f", expected))
    if samples != stereo:
        raise ValueError("Callback PCM differs from the marked stereo reference.")
    resources = CALLBACK.callback_resources(trace, selected)
    spans = CALLBACK.callback_qpc_spans(trace, selected)
    if resources["status"] == "not-measured" or spans is None or spans["processId"] != digital["processId"]:
        raise ValueError("Expected calibrated callback observations from the captured host process.")
    packet_receipt = json.loads(PACKETS.read_bounded(directory / "process.json", 3 * 1024 * 1024))
    anchors = {}
    callback_positions = [row[0] for row in spans["windows"]]
    for kind, receipt in (("process", packet_receipt), ("endpoint", packet_receipt["endpoint"])):
        packet_clock = receipt["packetClock"]
        if packet_clock["qpcFrequencyHz"] != spans["frequencyHz"]:
            raise ValueError("The callback and packet acquisition QPC frequencies differ.")
        packets = packet_clock["rows"]
        copied_positions = [row[0] for row in packets]
        markers = digital[kind]["markers"]
        anchors[kind] = []
        for position in ("firstMatchedPosition", "lastMatchedPosition"):
            source, copied = markers[position]
            frame = start + source
            block = spans["windows"][bisect_right(callback_positions, frame) - 1]
            packet = packets[bisect_right(copied_positions, copied) - 1]
            anchors[kind].append({"referenceFrame": source, "projectFrame": frame, "copiedFrame": copied,
                                  "callbackProjectFrame": block[0], "callbackStartQpc": block[3],
                                  "packetCopiedFrame": packet[0], "packetFlags": packet[2],
                                  "packetQpc100ns": (None if packet[2] & PACKETS.TIMESTAMP_ERROR else packet[4]),
                                  "packetAcquiredQpc": packet[5]})
    identity = CLAP.MARKED.BASE.TRACE["PROBE"]["identity"]
    return {"format": "OSTF-ClapSidechainDeviceCallbacks-1", "scope": "marked-processor-window-and-digital-loopback",
            "window": [start, start + CLAP.FRAMES], "callbackCount": len(selected),
            "blockSizes": sorted({size for _, _, size, _, _ in selected}),
            "maxCallbackNs": max(duration for _, _, _, duration, _ in selected),
            "callsExceedingBlockDuration": sum(duration * CLAP.RATE > size * 1_000_000_000
                                               for _, _, size, duration, _ in selected),
            "resources": resources, "qpc": spans, "packetAnchors": anchors, "trace": identity(trace_path),
            "callbackPcm": identity(pcm_path), "digitalCapture": digital}


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("directory", "module", "project", "trace_path"):
        parser.add_argument(name, type=Path)
    try:
        result = verify(**vars(parser.parse_args()))
        print(json.dumps(result, indent=2))
        return int(not result["digitalCapture"]["process"]["conforms"]
                   or not result["digitalCapture"]["endpoint"]["conforms"]
                   or result["callsExceedingBlockDuration"] > 0)
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not verify CLAP device callbacks: {error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
