# SPDX-License-Identifier: MIT
"""Compare one simultaneous processor, DAW master and WASAPI capture per buffer size."""

from argparse import ArgumentParser
from importlib import import_module
from itertools import groupby
import json
from math import isfinite
from pathlib import Path
from struct import iter_unpack

from device_playback_evidence import MARKED, PACKETS, identity
from vst3_device_activity import inspect_activity


SEEK = import_module("check-vst3-host-seek-device")
DEVICE = SEEK.DEVICE
BUFFER_SIZES = (256, 512, 1024)
RECOVERY = "recovery-256"
CANCELLATION = "cancel-256"
CANCELLATION_PEER = "cancel-peer"
CAPTURE_FILES = (*SEEK.FILES, "device.tsv", "master-tap.f32le")


def decode(data):
    if len(data) % PACKETS.STRIDE:
        raise ValueError("Expected complete stereo Float32 frames.")
    pcm = list(iter_unpack("<ff", data))
    if any(not isfinite(sample) for frame in pcm for sample in frame):
        raise ValueError("Invalid sample in master or capture.")
    return pcm


def audible_window(pcm):
    audible = [i for i, pair in enumerate(pcm) if max(map(abs, pair)) > DEVICE.TOLERANCE]
    if not audible:
        raise ValueError("The capture has no audible samples.")
    return audible[0], audible[-1] + 1


def difference(reference, measured, gain=1.0):
    errors = [max(abs(actual - intended * gain) for actual, intended in zip(out, source, strict=True))
              for out, source in zip(measured, reference, strict=True)]
    spans = []
    for different, items in groupby(enumerate(errors), key=lambda item: item[1] > DEVICE.TOLERANCE):
        if different:
            start, _ = next(items)
            end = max((index for index, _ in items), default=start)
            spans.append([start, end + 1])
    return {"maxAbsoluteError": max(errors), "differentFrames": sum(end - start for start, end in spans),
            "differenceSpans": spans}


def observe_stream(path, receipt, master, window, decisions, *, endpoint):
    data = PACKETS.read_bounded(path, 8 * 1024 * 1024)
    measured = decode(data)
    start, end = window
    onset, _ = audible_window(measured)
    align = onset - start
    if align < 0 or align + len(master) > len(measured):
        raise ValueError("The loopback does not cover the aligned master window.")
    if receipt["sampleRateHz"] != DEVICE.RATE or receipt["packetClock"]["version"] != 2:
        raise ValueError("The loopback lacks a 48 kHz acquisition clock.")
    db, gain = MARKED.observed_endpoint_level(receipt, align + start, align + end) if endpoint else (0.0, 1.0)
    comparison = difference(master, measured[align:align + len(master)], gain)
    anchors = {row["renderFrame"] for row in decisions}
    anchors.update(point for first, last in comparison["differenceSpans"] for point in (first, last - 1))
    clock = PACKETS.inspect(receipt, data, [align + frame for frame in sorted(anchors)])
    for row in clock["anchors"]:
        row["masterFrame"] = row["copiedFrame"] - align
    return {**comparison, "alignmentFrames": align, "outputLevelDb": db, "pcm": identity(path),
            "packetClock": clock}


def verify(root, block, adapter, receiver):
    device = PACKETS.read_bounded(root / "device.tsv", 1024).decode().strip().split("\t")
    if len(device) != 4 or device[1:] != ["WASAPI", str(DEVICE.RATE), str(block)]:
        raise ValueError("The DAW did not report the requested buffer size and device mode.")
    observation, activity, receipt, _, callback = SEEK.read_host_seek(root, adapter, receiver, allow_missed=True)
    path = root / "master-tap.f32le"
    data = PACKETS.read_bounded(path, 131072 * PACKETS.STRIDE)
    master = decode(data)
    reference = decode(callback)
    if len(master) != len(reference):
        raise ValueError("The simultaneous master tap does not cover the callback window.")
    master_comparison = difference(reference, master)
    if master_comparison["differentFrames"]:
        raise ValueError("The master tap differs from the instrument before loopback.")
    decisions = observation["decisions"]
    timing = inspect_activity(activity, identity(root / DEVICE.ACTIVITY), observation["processId"], 0, len(master),
                              DEVICE.RATE, {"events": [{"frame": row["renderFrame"]} for row in decisions]})
    if timing["blockSizes"] != [block]:
        raise ValueError("Observed callback sizes do not match the reported device buffer.")
    window = audible_window(reference)
    streams = {name: observe_stream(root / f"{name}.f32le", capture, master, window, decisions,
                                    endpoint=name == "endpoint")
               for name, capture in (("process", receipt), ("endpoint", receipt["endpoint"]))}
    return {**observation, "hostVersion": device[0], "master": {**master_comparison, "frames": len(master),
                                                               "pcm": identity(path)},
            "activity": timing, "streams": streams}


def replay(root):
    adapter, receiver = identity(root / DEVICE.ADAPTER), identity(root / DEVICE.MODULE)
    reports = {str(block): verify(root / str(block), block, adapter, receiver) for block in BUFFER_SIZES}
    if (len({row["processId"] for row in reports.values()}) != len(BUFFER_SIZES)
            or any(row["host"] != reports["512"]["host"] for row in reports.values())):
        raise ValueError("Expected distinct sessions from the same DAW build.")
    result = {"format": "OSTF-Vst3HostSeekMasterReplay-1", "adapter": adapter, "receiver": receiver, "captures": reports}
    process_ids = {row["processId"] for row in reports.values()}
    for directory, field in ((RECOVERY, "recovery"), (CANCELLATION, "cancellation")):
        recovery_root = root / directory
        if not recovery_root.exists():
            continue
        newer_adapter = identity(recovery_root / DEVICE.ADAPTER)
        newer_receiver = identity(recovery_root / DEVICE.MODULE)
        recovered = verify(recovery_root, 256, newer_adapter, newer_receiver)
        baseline = reports["256"]
        minimum = recovered.get("minimumPreparationFrames", 0)
        cancelled = "preparations" in recovered
        expected_policy = (minimum > 12 * 256 and not cancelled) if directory == RECOVERY else (minimum == 0 and cancelled)
        if (baseline["decisions"][-1]["status"] != "seek-target-missed-boundary"
                or recovered["decisions"][-1]["status"] != "accepted"
                or not expected_policy
                or recovered["host"] != baseline["host"]
                or recovered["processId"] in process_ids):
            raise ValueError("Expected a fresh 256-frame recovery run after a missed preparation boundary.")
        process_ids.add(recovered["processId"])
        result[field] = {"adapter": newer_adapter, "receiver": newer_receiver, "capture": recovered}
    peer_root = root / CANCELLATION_PEER
    if peer_root.exists():
        first = result.get("cancellation")
        if first is None:
            raise ValueError("A second cancellation host requires the 256-frame capture.")
        peer = SEEK.verify(peer_root, first["adapter"], first["receiver"])
        if ("preparations" not in peer or peer.get("minimumPreparationFrames", 0) != 0
                or peer["host"] == first["capture"]["host"] or peer["processId"] in process_ids
                or not all(stream["matchesCallbackReference"] for stream in peer["streams"].values())):
            raise ValueError("Expected an independent cancellation host with matching digital output.")
        result["cancellationPeer"] = peer
    return result


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--retain", type=Path)
    args = parser.parse_args()
    try:
        report = replay(args.directory)
        if args.retain:
            members = [Path(str(size)) / name for size in BUFFER_SIZES for name in CAPTURE_FILES]
            if "recovery" in report:
                members.extend(Path(RECOVERY) / name for name in (*CAPTURE_FILES, DEVICE.ADAPTER, DEVICE.MODULE))
            if "cancellation" in report:
                members.extend(Path(CANCELLATION) / name for name in (*CAPTURE_FILES, DEVICE.ADAPTER, DEVICE.MODULE))
            if "cancellationPeer" in report:
                members.extend(Path(CANCELLATION_PEER) / name for name in SEEK.FILES)
            SEEK.retain_evidence(args.directory, args.retain, report, members, replay)
        print(json.dumps(report, indent=2))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not verify simultaneous host seek capture: {error}\n")


if __name__ == "__main__":
    main()
