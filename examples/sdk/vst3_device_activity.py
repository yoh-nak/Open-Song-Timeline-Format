# SPDX-License-Identifier: MIT
"""Validate a bounded Debug-CRT, process I/O and QPC observation."""

from bisect import bisect_right
import json

from device_playback_evidence import PACKETS, identity


def verify_activity(path, pid, start, frames, rate, note_trace, receipt, streams):
    activity = json.loads(PACKETS.read_bounded(path, 1024 * 1024))
    return inspect_activity(activity, identity(path), pid, start, frames, rate, note_trace, receipt, streams)


def inspect_activity(activity, provenance, pid, start, frames, rate, note_trace, receipt=None, streams=None, *, origin=0):
    frequency = activity["qpcFrequency"]
    controls = [activity[key] for key in ("controlAllocations", "controlFrees", "controlReadOperations")]
    if (activity["format"] != "OSTF-Vst3DeviceProcessActivity-1" or activity["processId"] != pid
            or activity["calibrated"] is not True or type(activity["omitted"]) is not int or activity["omitted"] != 0
            or type(frequency) is not int or frequency <= 0
            or any(type(value) is not int or value <= 0 for value in controls)):
        raise ValueError("Expected calibrated, untruncated VST3 process activity for the recorded process.")
    end = start + frames
    rows = activity["rows"]
    previous_frame, previous_tick = origin, 0
    selected = []
    for row in rows:
        if (not isinstance(row, list) or len(row) != 11 or row[10] is not True
                or any(type(value) is not int or value < 0 for value in row[:10])):
            raise ValueError("Invalid VST3 processor observation row.")
        frame, size, thread, first, last, *_ = row
        if (frame != previous_frame or not 0 < size <= 8192 or not thread
                or first <= 0 or first < previous_tick or last <= first):
            raise ValueError("VST3 processor frames or clock spans are not contiguous and ordered.")
        previous_frame, previous_tick = frame + size, last
        if frame < end and frame + size > start:
            selected.append(row)
    if not selected or selected[0][0] > start or selected[-1][0] + selected[-1][1] < end:
        raise ValueError("VST3 processor observations do not cover the complete playback window.")
    positions = [row[0] for row in selected]
    for event in note_trace["events"]:
        frame = event["frame"]
        index = bisect_right(positions, frame) - 1
        if index < 0 or frame >= selected[index][0] + selected[index][1]:
            raise ValueError("A VST3 note event falls outside the observed processor spans.")
    if any(row[5] or row[6] for row in selected):
        raise ValueError("The Debug CRT observed allocation or free in the VST3 processor window.")
    if any((row[4] - row[3]) * rate > row[1] * frequency for row in selected):
        raise ValueError("A measured VST3 processor call exceeded its audio block duration.")
    anchors = {}
    captures = () if receipt is None else (("process", receipt), ("endpoint", receipt["endpoint"]))
    for name, capture in captures:
        clock = capture["packetClock"]
        if clock["qpcFrequencyHz"] != frequency:
            raise ValueError("VST3 process and WASAPI acquisition clocks use different frequencies.")
        packets = clock["rows"]
        positions_pcm = [row[0] for row in packets]
        anchors[name] = []
        for offset, block in ((0, selected[0]), (frames - 1, selected[-1])):
            copied = streams[name]["captureStartFrame"] + offset
            index = bisect_right(positions_pcm, copied) - 1
            if index < 0:
                raise ValueError("A VST3 playback anchor has no matching WASAPI packet.")
            packet = packets[index]
            if copied >= packet[0] + packet[1] or block[4] > packet[5]:
                raise ValueError("A VST3 callback did not precede acquisition of its recorded audio.")
            anchors[name].append({"projectFrame": start + offset, "copiedFrame": copied,
                                  "callbackStartQpc": block[3], "callbackEndQpc": block[4],
                                  "packetAcquiredQpc": packet[5]})
    return {"scope": "inner-vst3-process-call", "trace": provenance, "callbackCount": len(selected),
            "blockSizes": sorted({row[1] for row in selected}), "threadIds": sorted({row[2] for row in selected}),
            "maxCallbackNs": max((row[4] - row[3]) * 1_000_000_000 // frequency for row in selected),
            "debugCrt": {"allocations": 0, "frees": 0, "controlAllocations": controls[0], "controlFrees": controls[1]},
            "hostProcessIo": {"reads": sum(row[7] for row in selected), "writes": sum(row[8] for row in selected),
                              "other": sum(row[9] for row in selected), "controlReads": controls[2]},
            "qpcFrequencyHz": frequency, "packetAnchors": anchors}
