# SPDX-License-Identifier: MIT
"""Compare a fixed, prepared VST3 seek with continuous callback audio."""

from argparse import ArgumentParser
from importlib import import_module
import json
from math import isfinite
from pathlib import Path
from shutil import copyfile
from struct import iter_unpack
from tempfile import TemporaryDirectory

from device_playback_evidence import PACKETS, identity
from vst3_device_activity import inspect_activity

RESTART = import_module("check-vst3-native-id-restart")
DEVICE = RESTART.DEVICE
from check_stacked_note_daw import read_vst3_capture


RATES = (44100, 48000)
PHASES = ("continuous", "seek")


def verify(root, adapter, receiver, timeline, origin, target):
    host = json.loads(PACKETS.read_bounded(root / "host-observation.json", 16384))
    process, = host["processes"]
    project = identity(root / "opened.project")
    if (host["module"] != adapter or host["receiver"] != receiver or host["transportPasses"] != 1
            or host["sampleRateHz"] != timeline.rate or host["preparedSeekFrame"] != origin
            or host["projectStartFrame"] != timeline.lead or host["frames"] != timeline.frames
            or host["openedProject"] != project or process["project"] != identity(root / "saved.project")
            or type(host["nullAudio"]) is not bool or not host["audioBackend"]):
        raise ValueError("The prepared seek does not identify the recorded project, clock and modules.")
    activity_path = root / DEVICE.ACTIVITY
    activity = json.loads(PACKETS.read_bounded(activity_path, 1024 * 1024))
    pcm_path = root / RESTART.CALLBACK_PCM
    pcm = PACKETS.read_bounded(pcm_path, 131072 * 8)
    rows = activity["rows"]
    end = timeline.lead + timeline.frames
    if not rows or rows[0][0] != origin or rows[-1][0] + rows[-1][1] < end:
        raise ValueError("Actual processor positions do not cover the prepared seek window.")
    recorded_frames = rows[-1][0] + rows[-1][1] - origin
    if activity["pcmOmitted"] != 0 or activity["pcmFrameCount"] != recorded_frames or len(pcm) != recorded_frames * 8:
        raise ValueError("The callback PCM does not cover the recorded processor positions.")
    trace = read_vst3_capture(root / "trace/notes-0.json", timeline.rate, project_start=timeline.lead, project_end=end)
    RESTART.check_authored_trace(trace, timeline, end)
    live_events = {**trace, "events": [event for event in trace["events"] if event["frame"] >= origin]}
    timing = inspect_activity(activity, identity(activity_path), process["pid"], origin, end - origin,
                              timeline.rate, live_events, origin=origin)
    wanted = timeline.expected_mix()[origin:end]
    peak = 0.0
    for pair, frame in zip(iter_unpack("<ff", pcm[:(end - origin) * 8]), wanted, strict=True):
        if any(not isfinite(sample) for sample in pair):
            raise ValueError("Non-finite VST3 seek audio.")
        peak = max(peak, *(abs(sample - frame) for sample in pair))
    if peak > DEVICE.TOLERANCE:
        raise ValueError("VST3 seek waveform differs from the independent continuous reference.")
    start = (target - origin) * 8
    suffix = pcm[start:(end - origin) * 8]
    return {"host": host["host"], "processId": process["pid"], "openedProject": project,
            "audioBackend": host["audioBackend"], "nullAudio": host["nullAudio"],
            "firstCallbackFrame": origin, "maxAbsoluteError": peak, "activity": timing,
            "trace": identity(root / "trace/notes-0.json"), "callbackPcm": identity(pcm_path)}, suffix


def replay(root):
    adapter, receiver = identity(root / DEVICE.ADAPTER), identity(root / DEVICE.MODULE)
    rates = {}
    hosts_by_role = {}
    processes = set()
    for rate in RATES:
        timeline = RESTART.Timeline(rate)
        target = RESTART.convert_frame(16000, rate)
        comparison = {}
        recordings = []
        for role in DEVICE.ROLES:
            control, seek = [verify(root / str(rate) / role / phase, adapter, receiver, timeline, origin, target)
                             for phase, origin in zip(PHASES, (0, target), strict=True)]
            if (control[0]["host"] != seek[0]["host"] or control[0]["openedProject"] != seek[0]["openedProject"]
                    or control[0]["audioBackend"] != seek[0]["audioBackend"] or control[1] != seek[1]):
                raise ValueError("Prepared seek and continuous playback do not agree for one host.")
            if hosts_by_role.setdefault(role, seek[0]["host"]) != seek[0]["host"]:
                raise ValueError("One comparison role changed its host executable between rates.")
            for report, pcm in (control, seek):
                if report["processId"] in processes:
                    raise ValueError("Expected a separate process for each prepared and continuous run.")
                processes.add(report["processId"])
                recordings.append(pcm)
            comparison[role] = dict(zip(PHASES, (control[0], seek[0]), strict=True))
        exact = all(pcm == recordings[0] for pcm in recordings)
        if not exact:
            raise ValueError("The two DAWs did not produce identical prepared-seek output at the same rate.")
        rates[str(rate)] = {"targetFrame": target, "comparedFrames": timeline.lead + timeline.frames - target,
                            "bothHostsAndPhasesPcmByteEqual": exact, "hosts": comparison}
    if hosts_by_role["primary"] == hosts_by_role["peer"]:
        raise ValueError("The prepared seek comparison requires two different hosts.")
    return {"format": "OSTF-Vst3PreparedSeekReplay-1", "scope": "prepared-before-callback",
            "adapter": adapter, "receiver": receiver, "rates": rates}


def retain(root, destination, report):
    if destination.exists():
        raise FileExistsError(destination)
    with TemporaryDirectory(prefix=".vst3-prepared-seek-", dir=destination.parent) as temporary:
        staged = Path(temporary) / "evidence"
        captures = (Path(str(rate)) / role / phase / name for rate in RATES for role in DEVICE.ROLES
                    for phase in PHASES for name in RESTART.CALLBACK_FILES)
        for name in (Path(DEVICE.ADAPTER), Path(DEVICE.MODULE), *captures):
            target = staged / name
            target.parent.mkdir(parents=True, exist_ok=True)
            copyfile(root / name, target)
        if replay(staged) != report:
            raise ValueError("Prepared seek evidence changed during retention.")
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
        parser.exit(1, f"Could not verify VST3 prepared seek: {error}\n")


if __name__ == "__main__":
    main()
