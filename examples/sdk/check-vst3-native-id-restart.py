# SPDX-License-Identifier: MIT
"""Replay a live stop and restart of one loaded VST3 note-ID fixture."""

from argparse import ArgumentParser
from dataclasses import dataclass
from importlib import import_module
import json
from math import isfinite
from pathlib import Path
from re import fullmatch
from shutil import copyfile
from struct import iter_unpack
from tempfile import TemporaryDirectory

from device_playback_evidence import MARKED, PACKETS, identity
from vst3_device_activity import inspect_activity

DEVICE = import_module("check-vst3-native-id-device")
from check_stacked_note_daw import normalize_vst3_capture


LEAD = DEVICE.PROJECT_START
PREFIX = 3632
EVENTS = [(0, 0, 17), (2400, 0, 23), (3600, 4, 17), (4800, 1, 17), (7200, 1, 23)]
CAPTURE_FILES = (*DEVICE.PROJECTS, *DEVICE.RUN_FILES, DEVICE.ACTIVITY)
CALLBACK_PCM = "trace/device-process-0.f32le"
CALLBACK_FILES = (*DEVICE.PROJECTS, "host-observation.json", "trace/notes-0.json", DEVICE.ACTIVITY, CALLBACK_PCM)


def convert_frame(frame, rate):
    return (frame * rate + DEVICE.RATE // 2) // DEVICE.RATE


@dataclass(frozen=True)
class Timeline:
    rate: int

    @property
    def lead(self):
        return convert_frame(LEAD, self.rate)

    @property
    def frames(self):
        return convert_frame(DEVICE.FRAMES, self.rate)

    @property
    def events(self):
        return [(convert_frame(LEAD + frame, self.rate), kind, note) for frame, kind, note in EVENTS]

    def expected_mix(self):
        _, second, volume, first_release, second_release = (position - self.lead
                                                            for position, _, _ in self.events)
        return [0.0] * self.lead + [
            DEVICE.reference_voice(frame, 0, first_release, .5, expression_gain=.5, rate=self.rate,
                                   expression_frame=volume)
            + DEVICE.reference_voice(frame, second, second_release, .75, rate=self.rate)
            for frame in range(self.frames)
        ]


def audio_windows(directory, name, receipt):
    pcm = PACKETS.read_bounded(directory / f"{name}.f32le", 8 * 1024 * 1024)
    PACKETS.inspect(receipt, pcm)
    frames = list(iter_unpack("<ff", pcm))
    if any(not isfinite(value) for frame in frames for value in frame):
        raise ValueError("Restart audio includes a non-finite sample.")
    active = [i for i, frame in enumerate(frames) if max(map(abs, frame)) > 1e-9]
    gaps = [(left, right) for left, right in zip(active, active[1:]) if right - left > 4096]
    if len(gaps) != 1 or gaps[0][1] - gaps[0][0] < LEAD:
        raise ValueError("Expected two auditions with a silent restart interval.")
    first_end, second = gaps[0]
    # A4's initial zero sample precedes the first nonzero sample in both passes.
    starts = (active[0] - 1, second - 1)
    if (starts[0] < 1 or first_end - starts[0] < PREFIX or starts[1] + DEVICE.FRAMES >= len(frames)
            or active[-1] >= starts[1] + DEVICE.FRAMES):
        raise ValueError("Expected a complete restart and a prefix containing the Volume change.")
    reports = []
    for start, length in zip(starts, (PREFIX, DEVICE.FRAMES), strict=True):
        level, gain = (MARKED.observed_endpoint_level(receipt, start, start + length)
                       if name == "endpoint" else (0.0, 1.0))
        error = max(abs(sample - DEVICE.EXPECTED[index * 2 + channel] * gain)
                    for index, frame in enumerate(frames[start:start + length])
                    for channel, sample in enumerate(frame))
        flags = PACKETS.DISCONTINUITY | PACKETS.TIMESTAMP_ERROR
        if error > DEVICE.TOLERANCE or any(row[0] < start + length and row[0] + row[1] > start and row[2] & flags
                                           for row in receipt["packetClock"]["rows"]):
            raise ValueError("A restart audio window differs from the independent waveform.")
        reports.append({"captureStartFrame": start, "comparedFrames": length,
                        "maxAbsoluteError": error, "outputLevelDb": level})
    return reports, pcm[starts[1] * 8:(starts[1] + DEVICE.FRAMES) * 8]


def split_traces(path, stop, end, timeline):
    trace = json.loads(PACKETS.read_bounded(path, 1024 * 1024))
    phases = ([], [])
    previous = -1
    for event in trace["events"]:
        origin = event["blockFrame"] - event["projectBlockFrame"]
        ordered_frame = event["blockFrame"] + event["offset"]
        if origin not in (0, stop) or ordered_frame < previous:
            raise ValueError("The VST3 trace does not identify the same instrument across two transport passes.")
        previous = ordered_frame
        phases[origin == stop].append(event)
    reports = []
    provenance = identity(path)
    for entries, exclusive in zip(phases, (stop, end), strict=True):
        scoped = normalize_vst3_capture({**trace, "events": entries}, path.name, provenance["sha256"], timeline.rate,
                                       project_start=timeline.lead, project_end=exclusive)
        check_authored_trace(scoped, timeline, exclusive)
        reports.append(scoped)
    return reports


def check_authored_trace(trace, timeline, exclusive):
    if trace["processModes"] != [0] or trace["excludedEvents"]:
        raise ValueError("Expected only accepted live VST3 events within each pass.")
    expected = [(frame, kind, note) for frame, kind, note in timeline.events if frame < exclusive]
    events = trace["events"]
    if [(event["frame"], event["type"], event["noteId"]) for event in events] != expected:
        raise ValueError("The fixture did not preserve the authored VST3 note addresses.")
    for event in events:
        kind = event["type"]
        address = (-1, -1, 0) if kind == 4 else (0, 69, -1)
        value = (.5 if event["noteId"] == 17 else .75) if kind == 0 else (.125 if kind == 4 else 0)
        if ((event["channel"], event["key"], event["expressionTypeId"]) != address or event["bus"] != 0
                or event["value"] != value or event["blockError"] != 0):
            raise ValueError("A note event has an unexpected value, address or processing result.")


def verify(root, adapter, receiver, callback_only=False):
    host = json.loads(PACKETS.read_bounded(root / "host-observation.json", 16384))
    process, = host["processes"]
    if callback_only:
        rate = host["sampleRateHz"]
        if (type(rate) is not int or rate not in (44100, DEVICE.RATE)
                or type(host["nullAudio"]) is not bool
                or not isinstance(host["audioBackend"], str) or not host["audioBackend"].strip()):
            raise ValueError("Expected a named audio backend and a supported fixture rate.")
        receipt = None
    else:
        rate = DEVICE.RATE
        receipt = json.loads(PACKETS.read_bounded(root / "process.json", 3 * 1024 * 1024))
    timeline = Timeline(rate)
    pid = process["pid"]
    executable = host["host"]
    if (type(pid) is not int or pid <= 0 or type(executable["byteLength"]) is not int
            or executable["byteLength"] <= 0 or not fullmatch(r"[a-f0-9]{64}", executable["sha256"])):
        raise ValueError("Invalid recorded host executable or process identity.")
    if (host["module"] != adapter or host["receiver"] != receiver
            or (not callback_only and host["nullAudio"] is not False)
            or host["transportPasses"] != 2 or host["sampleRateHz"] != rate
            or host["projectStartFrame"] != timeline.lead or host["frames"] != timeline.frames
            or process["project"] != identity(root / "saved.project")
            or host["openedProject"] != identity(root / "opened.project")
            or (receipt is not None and (pid != receipt["processId"] or pid != receipt["endpoint"]["processId"]))):
        raise ValueError("The restart observation does not match one device-backed host process and project.")
    activity_path = root / DEVICE.ACTIVITY
    activity = json.loads(PACKETS.read_bounded(activity_path, 1024 * 1024))
    reset, ending = activity["resets"]
    if any(len(row) != 11 or row[10] is not True or any(type(n) is not int or n < 0 for n in row[:10])
           for row in (reset, ending)):
        raise ValueError("Invalid transport reset observation.")
    stop = reset[0]
    minimum_stop = timeline.events[2][0] + 2 if callback_only else LEAD + PREFIX
    if not minimum_stop <= stop <= timeline.events[-1][0] or ending[0] < timeline.lead + timeline.frames:
        raise ValueError("Expected a reset during active notes and a complete subsequent playback.")
    rows = activity["rows"]
    split = next((index for index, row in enumerate(rows[1:], 1) if row[0] == 0), 0)
    if not split or len(rows) <= split or rows[split - 1][0] + rows[split - 1][1] != stop:
        raise ValueError("The reset does not separate two processor passes.")
    for boundary, before, after in ((reset, rows[split - 1], rows[split]), (ending, rows[-1], None)):
        if (boundary[1] != 0 or not boundary[2] or boundary[5] or boundary[6]
                or boundary[0] != before[0] + before[1] or not before[4] <= boundary[3] < boundary[4]
                or (after is not None and boundary[4] > after[3])):
            raise ValueError("A reset has inconsistent timing or observed Debug CRT activity.")
    traces = split_traces(root / "trace/notes-0.json", stop, ending[0], timeline)
    provenance = identity(activity_path)
    if callback_only:
        report, pcm = callback_capture(root, timeline, activity, stop, ending[0])
        counts = (stop, timeline.lead + timeline.frames)
        activities = [
            inspect_activity({**activity, "rows": phase_rows}, provenance, pid, 0, count, rate, trace)
            for phase_rows, count, trace in zip((rows[:split], rows[split:]), counts, traces, strict=True)
        ]
    else:
        report, pcm, activities = digital_capture(root, receipt, activity, provenance, pid, traces, split)
    return {**report, "host": host["host"], "processId": pid, "savedProject": process["project"],
            "stoppedAtProjectFrame": stop,
            "activeNoteIdsAtStop": [note for release, kind, note in timeline.events if kind == 1 and release >= stop],
            "resetNs": (reset[4] - reset[3]) * 1_000_000_000 // activity["qpcFrequency"],
            "resetHostIo": dict(zip(("reads", "writes", "other"), reset[7:10], strict=True)),
            "trace": identity(root / "trace/notes-0.json"), "activity": activities}, pcm


def digital_capture(root, receipt, activity, provenance, pid, traces, split):
    streams, pcm = {}, {}
    for name, stream_receipt in (("process", receipt), ("endpoint", receipt["endpoint"])):
        streams[name], pcm[name] = audio_windows(root, name, stream_receipt)
    activities = []
    rows = activity["rows"]
    for index, (phase_rows, count) in enumerate(zip((rows[:split], rows[split:]), (PREFIX, DEVICE.FRAMES), strict=True)):
        phase_trace = {**traces[index], "events": [event for event in traces[index]["events"]
                                                  if event["frame"] < LEAD + count]}
        activities.append(inspect_activity({**activity, "rows": phase_rows}, provenance, pid,
                                           LEAD, count, DEVICE.RATE, phase_trace, receipt,
                                           {name: value[index] for name, value in streams.items()}))
    return {"audio": streams}, pcm, activities


def callback_capture(root, timeline, activity, stop, end):
    path = root / CALLBACK_PCM
    data = PACKETS.read_bounded(path, 131072 * 8)
    if (type(activity["pcmOmitted"]) is not int or activity["pcmOmitted"] != 0
            or type(activity["pcmFrameCount"]) is not int or activity["pcmFrameCount"] != stop + end
            or len(data) != (stop + end) * 8):
        raise ValueError("Expected complete callback audio for both transport passes.")
    expected = timeline.expected_mix()
    windows = []
    for offset, count in ((0, stop), (stop, timeline.lead + timeline.frames)):
        pcm = data[offset * 8:(offset + count) * 8]
        peak = 0.0
        for frame, pair in enumerate(iter_unpack("<ff", pcm)):
            if not all(isfinite(value) for value in pair):
                raise ValueError("Callback audio contains non-finite samples.")
            peak = max(peak, *(abs(value - expected[frame]) for value in pair))
        if peak > DEVICE.TOLERANCE:
            raise ValueError("A callback audio window differs from the independent waveform.")
        windows.append({"comparedFrames": count, "maxAbsoluteError": peak})
    start = stop + timeline.lead
    return {"callbackPcm": identity(path), "audio": windows}, data[start * 8:(start + timeline.frames) * 8]


def replay(root, callback_only=False):
    adapter, module = identity(root / DEVICE.ADAPTER), identity(root / DEVICE.MODULE)
    first, peer = (verify(root / role, adapter, module, callback_only) for role in DEVICE.ROLES)
    if (first[0]["host"] == peer[0]["host"] or first[0]["processId"] == peer[0]["processId"]
            or first[0]["savedProject"] == peer[0]["savedProject"]):
        raise ValueError("Expected two independently captured hosts.")
    reports = dict(zip(DEVICE.ROLES, (first[0], peer[0]), strict=True))
    if callback_only:
        hosts = [json.loads(PACKETS.read_bounded(root / role / "host-observation.json", 16384))
                 for role in DEVICE.ROLES]
        if hosts[0]["sampleRateHz"] != hosts[1]["sampleRateHz"]:
            raise ValueError("Callback pair must share one sample rate.")
        for report, host in zip(reports.values(), hosts, strict=True):
            report.update(audioBackend=host["audioBackend"], nullAudio=host["nullAudio"])
        return {"format": "OSTF-Vst3CallbackRestartReplay-1", "scope": "inner-vst3-output-before-device",
                "sampleRateHz": hosts[0]["sampleRateHz"], "adapter": adapter, "receiver": module,
                "hosts": reports, "restartCallbackPcmByteEqual": first[1] == peer[1]}
    return {"format": "OSTF-Vst3DeviceRestartReplay-1", "adapter": adapter, "receiver": module, "hosts": reports,
            "restartPcmByteEqual": {name: first[1][name] == peer[1][name] for name in DEVICE.STREAMS}}


def retain(root, destination, report, callback_only=False):
    if destination.exists():
        raise FileExistsError(destination)
    with TemporaryDirectory(prefix=".vst3-device-restart-", dir=destination.parent) as temporary:
        staged = Path(temporary) / "evidence"
        captures = (Path(role) / name for role in DEVICE.ROLES for name in (CALLBACK_FILES if callback_only else CAPTURE_FILES))
        for name in (Path(DEVICE.ADAPTER), Path(DEVICE.MODULE), *captures):
            target = staged / name
            target.parent.mkdir(parents=True, exist_ok=True)
            copyfile(root / name, target)
        if replay(staged, callback_only) != report:
            raise ValueError("Restart evidence changed during retention.")
        staged.rename(destination)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--retain", type=Path)
    parser.add_argument("--callback-only", action="store_true")
    args = parser.parse_args()
    try:
        report = replay(args.directory, args.callback_only)
        if args.retain:
            retain(args.directory, args.retain, report, args.callback_only)
        print(json.dumps(report, indent=2))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not verify live VST3 restart: {error}\n")


if __name__ == "__main__":
    main()
