# SPDX-License-Identifier: MIT
"""Replay digital playback and fresh reopen of the same-instance VST3 ID fixture."""

from argparse import ArgumentParser
import json
from pathlib import Path
from re import fullmatch
from shutil import copyfile
from struct import iter_unpack
import sys
from tempfile import TemporaryDirectory

from device_playback_evidence import PACKETS, identity, verify_output
from vst3_device_activity import verify_activity

sys.path.insert(0, str(Path(__file__).resolve().parent / "tools-editing"))
from check_stacked_note_daw import read_vst3_capture
from check_vst3_native_identity import FRAMES, RATE, TOLERANCE, assess, reference_voice


PROJECT_START = 12000
ADAPTER = "portable_dsp_vst3_device_id_fixture.clap"
MODULE = "portable_dsp_vst3_note_module.vst3"
PHASES = ("first", "reopen")
ROLES = ("primary", "peer")
STREAMS = ("process", "endpoint")
RUN_FILES = ("host-observation.json", "process.json", "process.f32le", "endpoint.f32le", "trace/notes-0.json")
PROJECTS = ("saved.project", "opened.project")
LEGACY_PROJECTS = ("first.rpp", "template.rpp")
ACTIVITY = "trace/device-process-0.json"
EXPECTED = tuple(sample for frame in range(FRAMES) for sample in (
    reference_voice(frame, 0, 4800, .5, expression_gain=.5) + reference_voice(frame, 2400, 7200, .75),) * 2)


def verify_host(root, adapter, module, project_names, measured):
    saved_name, opened_name = project_names
    traces, windows, runs = [], [], []
    for phase in PHASES:
        directory = root / phase
        observation = json.loads(PACKETS.read_bounded(directory / "host-observation.json", 16384))
        host = observation["host"]
        process, = observation["processes"]
        pid = process["pid"]
        if (type(host["byteLength"]) is not int or host["byteLength"] <= 0
                or not fullmatch(r"[a-f0-9]{64}", host["sha256"]) or type(pid) is not int or pid <= 0):
            raise ValueError("Invalid recorded host executable or process identity.")
        if (observation["module"] != adapter or observation["receiver"] != module
                or observation["openedProject"] != identity(directory / opened_name)
                or process["project"] != identity(directory / saved_name)
                or observation["nullAudio"] is not False or observation["sampleRateHz"] != RATE
                or observation["frames"] != FRAMES or observation["projectStartFrame"] != PROJECT_START):
            raise ValueError("The capture does not identify the device fixture and project.")
        trace = read_vst3_capture(directory / "trace/notes-0.json", RATE,
                                  project_start=PROJECT_START, project_end=PROJECT_START + FRAMES)
        if trace["processModes"] != [0] or trace["excludedEvents"]:
            raise ValueError("Expected all fixture events in VST3 realtime mode.")
        traces.append({**trace, "events": [{**event, "frame": event["frame"] - PROJECT_START}
                                           for event in trace["events"]]})
        receipt = json.loads(PACKETS.read_bounded(directory / "process.json", 3 * 1024 * 1024))
        if pid != receipt["processId"] or pid != receipt["endpoint"]["processId"]:
            raise ValueError("Both loopbacks must identify the observed host process.")
        streams, pcm = {}, {}
        for name, capture in (("process", receipt), ("endpoint", receipt["endpoint"])):
            path = directory / f"{name}.f32le"
            record = verify_output(path, capture, EXPECTED, endpoint=name == "endpoint",
                                   sample_rate=RATE, tolerance=TOLERANCE)
            start = record["captureStartFrame"] * 8
            pcm[name] = PACKETS.read_bounded(path, 8 * 1024 * 1024)[start:start + FRAMES * 8]
            streams[name] = record
        windows.append(pcm)
        run = {"host": host, "processId": pid, "savedProject": process["project"],
               "openedProject": observation["openedProject"], **streams}
        if measured:
            run["processActivity"] = verify_activity(directory / ACTIVITY, pid, PROJECT_START, FRAMES, RATE,
                                                     trace, receipt, streams)
        runs.append(run)
    first, reopened = runs
    if (first["host"] != reopened["host"] or first["processId"] == reopened["processId"]
            or first["savedProject"] != reopened["openedProject"]):
        raise ValueError("Expected a separate process reopening the exact saved device project.")
    delivery = assess(*traces, *(window["process"] for window in windows), first["savedProject"])
    return {"delivery": delivery, "runs": runs}, windows


def compare_playback(observations):
    reports = [run for report, _ in observations for run in report["runs"]]
    windows = [window for _, host_windows in observations for window in host_windows]
    result = {}
    for name in STREAMS:
        gains = [10 ** (report[name]["outputLevelDb"] / 20) for report in reports]
        same = all(window[name] == windows[0][name] for window in windows)
        error = 0.0
        for frame in zip(*(iter_unpack("<f", window[name]) for window in windows), strict=True):
            samples = [sample / gain for (sample,), gain in zip(frame, gains, strict=True)]
            error = max(error, max(samples) - min(samples))
        if error > TOLERANCE:
            raise ValueError(f"The four {name} windows differ beyond the allowed level-adjusted tolerance.")
        result[name] = {"samePcmBytes": same, "levelAdjustedMaxAbsoluteDifference": error,
                        "absoluteTolerance": TOLERANCE, "framesPerWindow": FRAMES}
    return result


def layout(root):
    roles = ROLES if any((root / role).exists() for role in ROLES) else ("",)
    projects = LEGACY_PROJECTS if roles == ("",) and not (root / "first" / PROJECTS[0]).exists() else PROJECTS
    return roles, projects


def verify(root, require_activity=False):
    adapter, module = identity(root / ADAPTER), identity(root / MODULE)
    roles, projects = layout(root)
    present = [(root / role / phase / ACTIVITY).is_file() for role in roles for phase in PHASES]
    measured = any(present)
    if (measured or require_activity) and not all(present):
        raise ValueError("Expected a VST3 processor activity report for every playback phase.")
    metadata = {"projectStartFrame": PROJECT_START, "adapter": adapter, "receiver": module}
    if roles == ("",):
        report, _ = verify_host(root, adapter, module, projects, measured)
        return {"format": "OSTF-Vst3NativeIdDeviceReplay-1", "scope": "host-clock-adapter-device-playback",
                **metadata, **report}
    observations = [verify_host(root / role, adapter, module, projects, measured) for role in roles]
    primary, peer = (report for report, _ in observations)
    first, other = (report["runs"][0] for report in (primary, peer))
    if (first["host"]["sha256"] == other["host"]["sha256"]
            or first["savedProject"]["sha256"] == other["savedProject"]["sha256"]):
        raise ValueError("Expected distinct host binaries and saved projects.")
    if len({run["processId"] for report in (primary, peer) for run in report["runs"]}) != 4:
        raise ValueError("Expected four distinct recorded playback processes.")
    return {"format": "OSTF-Vst3NativeIdDevicePairReplay-1", "scope": "independent-host-clock-adapter-device-playback",
            **metadata, "hosts": dict(zip(roles, (primary, peer), strict=True)),
            "comparison": compare_playback(observations)}


def retain(root, destination, result):
    if destination.exists():
        raise FileExistsError(destination)
    with TemporaryDirectory(prefix=".vst3-device-ids-", dir=destination.parent) as temporary:
        staged = Path(temporary) / "evidence"
        roles, projects = layout(root)
        phases = [Path(role) / phase for role in roles for phase in PHASES]
        members = [phase / name for phase in phases for name in (*projects, *RUN_FILES)]
        members.extend(phase / ACTIVITY for phase in phases if (root / phase / ACTIVITY).is_file())
        for name in (Path(ADAPTER), Path(MODULE), *members):
            target = staged / name
            target.parent.mkdir(parents=True, exist_ok=True)
            copyfile(root / name, target)
        if verify(staged) != result:
            raise ValueError("Device evidence changed during retention.")
        staged.rename(destination)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--retain", type=Path)
    parser.add_argument("--require-activity", action="store_true")
    args = parser.parse_args()
    try:
        result = verify(args.directory, args.require_activity)
        if args.retain:
            retain(args.directory, args.retain, result)
        print(json.dumps(result, indent=2))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not replay VST3 native IDs at the device: {error}\n")


if __name__ == "__main__":
    main()
