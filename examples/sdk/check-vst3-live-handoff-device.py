# SPDX-License-Identifier: MIT
"""Replay the two scheduled VST3 handoffs inside a running DAW."""

from argparse import ArgumentParser
from collections import Counter
from importlib import import_module
import json
from math import isfinite
from pathlib import Path
from shutil import copyfile
from struct import iter_unpack
from tempfile import TemporaryDirectory

from device_playback_evidence import PACKETS, identity, verify_output
from vst3_device_activity import inspect_activity

RESTART = import_module("check-vst3-native-id-restart")
DEVICE = RESTART.DEVICE
DECISIONS = "trace/live-seek-handoff.json"
NOTES = ("trace/notes-0.json", "trace/notes-1.json")
FILES = (*DEVICE.PROJECTS, *DEVICE.RUN_FILES, NOTES[1], DEVICE.ACTIVITY, RESTART.CALLBACK_PCM, DECISIONS)


def schedule(handoff, pid):
    if (handoff["format"] != "OSTF-Vst3LiveSeekHandoff-1" or handoff["processId"] != pid
            or handoff["sampleRateHz"] != DEVICE.RATE or handoff["receipts"] != 2):
        raise ValueError("Expected two reclaimed handoff receipts for the recorded DAW process.")
    decisions = handoff["decisions"]
    if len(decisions) != 4:
        raise ValueError("Expected a wait and acceptance for each scheduled switch.")
    starts = [(0, 0)]
    for index, (request, eligible, target) in enumerate(((14400, 15360, 16000), (21600, 22560, 14400))):
        wait, accepted = decisions[2 * index:2 * index + 2]
        host, source = starts[-1]
        for truth, row, generation, slot in ((False, wait, 1 + index, 1 + index),
                                             (True, accepted, 2 + index, 2 - index)):
            frame = row["hostFrame"]
            previous = source + frame - host
            if (type(frame) is not int or row["sourceBefore"] != previous
                    or row["sourceAfter"] != (target if truth else previous)
                    or row["status"] != ("accepted" if truth else "seek-target-not-ready")
                    or row["generation"] != generation or row["slot"] != slot):
                raise ValueError("A handoff changed the wrong source frame, generation or slot.")
        if not host < request <= wait["hostFrame"] < accepted["hostFrame"] or accepted["hostFrame"] < eligible:
            raise ValueError("Expected each handoff to wait for its scheduled preparation.")
        starts.append((accepted["hostFrame"], target))
    return starts


def read_audio(root, rows, starts, timeline):
    pcm = PACKETS.read_bounded(root / RESTART.CALLBACK_PCM, 131072 * 8)
    positions = {row[0]: row[1] for row in starts}
    host = source = 0
    ordered = []
    matched = set()
    for row in rows:
        if host in positions:
            source = positions[host]
            matched.add(host)
        if row[0] != source:
            raise ValueError("A callback does not start at the accepted source position.")
        ordered.append([host, *row[1:]])
        host += row[1]
        source += row[1]
    if matched != positions.keys() or len(pcm) != host * 8:
        raise ValueError("The callback PCM does not match the complete handoff block inventory.")
    ends = [left for left, _ in starts[1:]] + [host]
    ranges = [(source, right - left) for (left, source), right in zip(starts, ends, strict=True)]
    reference = timeline.expected_mix()
    expected = [reference[frame] if frame < len(reference) else 0.0
                for source, count in ranges for frame in range(source, source + count)]
    final_frame, final_source = starts[-1]
    end = final_frame + max(0, len(reference) - final_source)
    if end > len(expected):
        raise ValueError("The final adopted voice was not played through its scheduled releases and tail.")
    peak = 0.0
    for (left, right), target in zip(iter_unpack("<ff", pcm), expected, strict=True):
        if not isfinite(left) or not isfinite(right):
            raise ValueError("Callback audio contains a non-finite sample.")
        peak = max(peak, abs(left - target), abs(right - target))
    if peak > DEVICE.TOLERANCE:
        raise ValueError("The live handoff callback output differs from the independent waveform.")
    return ordered, tuple(value for sample in expected[:end] for value in (sample, sample)), ranges, peak, pcm


def note_trace(root, timeline, ranges, prefixes=(16000, 14400)):
    # Actual playback ranges and the two silent prefixes sent before adoption.
    expected = Counter((frame, kind, note) for source, count in [*ranges, *((0, end) for end in prefixes)]
                       for frame, kind, note in timeline.events if source <= frame < source + count)
    actual = Counter()
    for name in NOTES:
        trace = json.loads(PACKETS.read_bounded(root / name, 1024 * 1024))
        if trace["sampleRate"] != timeline.rate or trace["omitted"] != 0:
            raise ValueError("Expected complete VST3 traces from both processor slots.")
        for event in trace["events"]:
            frame = event["projectBlockFrame"] + event["offset"]
            kind, note = event["type"], event["noteId"]
            address = (-1, -1, 0) if kind == 4 else (0, 69, -1)
            value = (.5 if note == 17 else .75) if kind == 0 else (.125 if kind == 4 else 0)
            if ((event["channel"], event["key"], event["expressionTypeId"]) != address
                    or event["bus"] != 0 or event["blockError"] != 0 or event["processMode"] != 0
                    or event["value"] != value):
                raise ValueError("A native VST3 event has an unexpected address or processing result.")
            actual[frame, kind, note] += 1
    if actual != expected:
        raise ValueError("The native note IDs and events do not match the adopted playback and prepared prefixes.")


def verify(root, adapter, receiver):
    host = json.loads(PACKETS.read_bounded(root / "host-observation.json", 16384))
    process, = host["processes"]
    pid = process["pid"]
    receipt = json.loads(PACKETS.read_bounded(root / "process.json", 3 * 1024 * 1024))
    if (host["module"] != adapter or host["receiver"] != receiver or host["nullAudio"] is not False
            or host["sampleRateHz"] != DEVICE.RATE or host["projectStartFrame"] != DEVICE.PROJECT_START
            or process["project"] != identity(root / "saved.project")
            or host["openedProject"] != identity(root / "opened.project")
            or pid != receipt["processId"] or pid != receipt["endpoint"]["processId"]):
        raise ValueError("The handoff observation does not identify its project, binaries and capture process.")
    handoff_path = root / DECISIONS
    handoff = json.loads(PACKETS.read_bounded(handoff_path, 16384))
    starts = schedule(handoff, pid)
    activity_path = root / DEVICE.ACTIVITY
    activity = json.loads(PACKETS.read_bounded(activity_path, 1024 * 1024))
    timeline = RESTART.Timeline(DEVICE.RATE)
    host_rows, expected, ranges, peak, pcm = read_audio(root, activity["rows"], starts, timeline)
    if activity["pcmOmitted"] != 0 or activity["pcmFrameCount"] * 8 != len(pcm):
        raise ValueError("Incomplete live handoff callback PCM.")
    for decision in handoff["decisions"]:
        if not any(row[0] == decision["hostFrame"] for row in host_rows):
            raise ValueError("A handoff decision was not made at an observed DAW block boundary.")
    note_trace(root, timeline, ranges)
    streams = {name: verify_output(root / f"{name}.f32le", capture, expected, endpoint=name == "endpoint",
                                  sample_rate=DEVICE.RATE, tolerance=DEVICE.TOLERANCE)
               for name, capture in (("process", receipt), ("endpoint", receipt["endpoint"]))}
    # Validate monotonic callback spans in the DAW output clock while preserving the source map above.
    timing = inspect_activity({**activity, "rows": host_rows}, identity(activity_path), pid, 0, len(expected) // 2,
                              DEVICE.RATE, {"events": [{"frame": row["hostFrame"]} for row in handoff["decisions"]]},
                              receipt, streams)
    suffix = pcm[starts[-1][0] * 8:len(expected) * 4]
    return {"host": host["host"], "processId": pid, "project": process["project"],
            "handoff": identity(handoff_path), "decisions": handoff["decisions"],
            "callbackPcm": identity(root / RESTART.CALLBACK_PCM), "callbackMaxAbsoluteError": peak,
            "streams": streams, "activity": timing}, suffix


def replay(root):
    adapter, receiver = identity(root / DEVICE.ADAPTER), identity(root / DEVICE.MODULE)
    first, peer = (verify(root / role, adapter, receiver) for role in DEVICE.ROLES)
    if (first[0]["host"] == peer[0]["host"] or first[0]["processId"] == peer[0]["processId"]
            or first[0]["project"] == peer[0]["project"] or first[1] != peer[1]):
        raise ValueError("Expected independent DAWs with matching output after the second handoff.")
    return {"format": "OSTF-Vst3LiveHandoffDeviceReplay-1", "scope": "scripted-handoffs-during-daw-playback",
            "adapter": adapter, "receiver": receiver, "backwardSuffixPcmByteEqual": True,
            "hosts": dict(zip(DEVICE.ROLES, (first[0], peer[0]), strict=True))}


def retain(root, destination, report):
    if destination.exists():
        raise FileExistsError(destination)
    with TemporaryDirectory(prefix=".vst3-live-handoff-", dir=destination.parent) as temporary:
        staged = Path(temporary) / "evidence"
        members = (Path(role) / name for role in DEVICE.ROLES for name in FILES)
        for name in (Path(DEVICE.ADAPTER), Path(DEVICE.MODULE), *members):
            target = staged / name
            target.parent.mkdir(parents=True, exist_ok=True)
            copyfile(root / name, target)
        if replay(staged) != report:
            raise ValueError("The live handoff evidence changed during retention.")
        staged.rename(destination)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--retain", type=Path)
    args = parser.parse_args()
    try:
        report = replay(args.directory)
        if args.retain:
            retain(args.directory, args.retain, report)
        print(json.dumps(report, indent=2))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not verify VST3 live handoff: {error}\n")


if __name__ == "__main__":
    main()
