# SPDX-License-Identifier: MIT
"""Replay two DAW-authored transport moves and the superseded preparation."""

from argparse import ArgumentParser
from importlib import import_module
import json
from pathlib import Path
from shutil import copyfile
from tempfile import TemporaryDirectory

from device_playback_evidence import PACKETS, identity, verify_output
from vst3_device_activity import inspect_activity


LIVE = import_module("check-vst3-live-handoff-device")
DEVICE = LIVE.DEVICE
DECISIONS = "trace/host-seek-handoff.json"
FILES = (*LIVE.FILES[:-1], DECISIONS)


def preparation_prefixes(handoff):
    requests = handoff["decisions"][:2]
    if "preparations" not in handoff:
        return [row["targetFrame"] for row in requests]
    preparations = handoff["preparations"]
    if handoff["preparationOmitted"] != 0 or len(preparations) != 2:
        raise ValueError("Expected a complete worker preparation trace.")
    for request, preparation, status in zip(requests, preparations, ("cancelled", "published"), strict=True):
        frames = preparation["preparedFrames"]
        if (preparation["generation"] != request["requestedGeneration"]
                or preparation["targetFrame"] != request["targetFrame"] or preparation["slot"] != 2
                or preparation["status"] != status or type(frames) is not int
                or (status == "cancelled" and not 0 < frames < request["targetFrame"])
                or (status == "published" and frames != request["targetFrame"])):
            raise ValueError("Expected partial cancellation and a complete preparation for the latest move.")
    return [row["preparedFrames"] for row in preparations]


def schedule(handoff, pid, blocks, *, allow_missed=False):
    cancelled = "preparations" in handoff
    if (handoff["format"] != "OSTF-Vst3HostSeekHandoff-1" or handoff["processId"] != pid
            or handoff["sampleRateHz"] != DEVICE.RATE or handoff["receipts"] != (1 if cancelled else 2)
            or handoff["omitted"] != 0):
        raise ValueError("Expected the required reclaimed, untruncated receipts from the DAW process.")
    decisions = handoff["decisions"]
    statuses = [row["status"] for row in decisions]
    prefix = ["requested", "requested"]
    if not cancelled:
        prefix.append("stale-seek-generation")
    if (statuses[:-1] != prefix
            or statuses[-1] not in (("accepted", "seek-target-missed-boundary") if allow_missed else ("accepted",))):
        raise ValueError("Expected the second DAW move to supersede the first preparation.")
    first, second, *_ = decisions
    terminal = decisions[-1]
    minimum = handoff.get("minimumPreparationFrames", 0)
    if type(minimum) is not int or not 0 <= minimum <= DEVICE.RATE // 2:
        raise ValueError("Invalid minimum preparation duration.")
    positions = [row["renderFrame"] for row in decisions]
    if sorted(set(positions)) != positions or any(frame not in blocks for frame in positions):
        raise ValueError("A decision lacks an ordered audio-block boundary.")
    for request, host_frame in ((first, 17760), (second, 10128)):
        size = blocks[request["renderFrame"]]
        lead = max(12, (minimum + size - 1) // size) * size
        if (request["hostFrame"] != host_frame
                or request["targetFrame"] != host_frame + lead):
            raise ValueError("The DAW move or the preparation window differs from the fixture.")
    for row in decisions[2:]:
        host = second["hostFrame"] + row["renderFrame"] - second["renderFrame"]
        if row["hostFrame"] != host or row["targetFrame"] != second["targetFrame"]:
            raise ValueError("A decision was not aligned with the latest DAW clock.")
    if first["renderFrame"] == first["hostFrame"] or second["hostFrame"] == (
        first["hostFrame"] + second["renderFrame"] - first["renderFrame"]
    ):
        raise ValueError("Expected two DAW transport discontinuities.")
    accepted = terminal["status"] == "accepted"
    if ((accepted and terminal["hostFrame"] != terminal["targetFrame"])
            or (not accepted and terminal["hostFrame"] <= terminal["targetFrame"])):
        raise ValueError("Expected two transport discontinuities and adoption at the exact latest boundary.")
    for index, row in enumerate(decisions):
        adopted = accepted and row is terminal
        if (row["requestedGeneration"] != (2 if index == 0 else 3) or row["sourceBefore"] != row["renderFrame"]
                or row["sourceAfter"] != (row["targetFrame"] if adopted else row["sourceBefore"])
                or row["activeGeneration"] != (3 if adopted else 1) or row["slot"] != (2 if adopted else 1)):
            raise ValueError("A preparation changed the wrong generation, position or processor slot.")
    return [(0, 0), (terminal["renderFrame"], terminal["targetFrame"])] if accepted else [(0, 0)]


def read_host_seek(root, adapter, receiver, *, allow_missed=False):
    host = json.loads(PACKETS.read_bounded(root / "host-observation.json", 16384))
    process, = host["processes"]
    pid = process["pid"]
    receipt = json.loads(PACKETS.read_bounded(root / "process.json", 3 * 1024 * 1024))
    if (host["module"] != adapter or host["receiver"] != receiver or host["nullAudio"] is not False
            or host["sampleRateHz"] != DEVICE.RATE or host["projectStartFrame"] != DEVICE.PROJECT_START
            or process["project"] != identity(root / "saved.project")
            or host["openedProject"] != identity(root / "opened.project")
            or pid != receipt["processId"] or pid != receipt["endpoint"]["processId"]):
        raise ValueError("The observation does not identify the DAW, project and binaries.")
    activity_path = root / DEVICE.ACTIVITY
    activity = json.loads(PACKETS.read_bounded(activity_path, 1024 * 1024))
    clock = 0
    blocks = {}
    for row in activity["rows"]:
        if type(row[1]) is not int or not 0 < row[1] <= 8192:
            raise ValueError("Invalid callback block size.")
        blocks[clock] = row[1]
        clock += row[1]
    handoff_path = root / DECISIONS
    handoff = json.loads(PACKETS.read_bounded(handoff_path, 16384))
    starts = schedule(handoff, pid, blocks, allow_missed=allow_missed)
    timeline = LIVE.RESTART.Timeline(DEVICE.RATE)
    rows, expected, ranges, peak, pcm = LIVE.read_audio(root, activity["rows"], starts, timeline)
    if activity["pcmOmitted"] != 0 or activity["pcmFrameCount"] * 8 != len(pcm):
        raise ValueError("Incomplete callback PCM.")
    LIVE.note_trace(root, timeline, ranges, preparation_prefixes(handoff))
    observation = {"host": host["host"], "processId": pid, "project": process["project"],
                   "handoff": identity(handoff_path), "decisions": handoff["decisions"],
                   "callbackPcm": identity(root / LIVE.RESTART.CALLBACK_PCM), "callbackMaxAbsoluteError": peak}
    if "minimumPreparationFrames" in handoff:
        observation["minimumPreparationFrames"] = handoff["minimumPreparationFrames"]
    if "preparations" in handoff:
        observation["preparations"] = handoff["preparations"]
    return observation, {**activity, "rows": rows}, receipt, expected, pcm


def verify(root, adapter, receiver):
    observation, activity, receipt, expected, _ = read_host_seek(root, adapter, receiver)
    streams = {}
    for name, capture in (("process", receipt), ("endpoint", receipt["endpoint"])):
        comparison = verify_output(root / f"{name}.f32le", capture, expected, endpoint=name == "endpoint",
                                   sample_rate=DEVICE.RATE, tolerance=DEVICE.TOLERANCE, require_match=False)
        comparison["matchesCallbackReference"] = (
            comparison["maxAbsoluteError"] <= DEVICE.TOLERANCE and not comparison["flaggedPacketsInActiveWindow"]
        )
        streams[name] = comparison
    matches = all(stream["matchesCallbackReference"] for stream in streams.values())
    timing = inspect_activity(activity, identity(root / DEVICE.ACTIVITY), observation["processId"], 0, len(expected) // 2,
                              DEVICE.RATE, {"events": [{"frame": row["renderFrame"]} for row in observation["decisions"]]},
                              receipt if matches else None, streams if matches else None)
    return {**observation, "streams": streams, "activity": timing}


def replay(root):
    adapter, receiver = identity(root / DEVICE.ADAPTER), identity(root / DEVICE.MODULE)
    hosts = {role: verify(root / role, adapter, receiver) for role in DEVICE.ROLES}
    first, peer = hosts.values()
    if any(first[key] == peer[key] for key in ("host", "processId", "project")):
        raise ValueError("Expected independent DAW processes and projects.")
    if not any(all(stream["matchesCallbackReference"] for stream in host["streams"].values())
               for host in hosts.values()):
        raise ValueError("Expected at least one DAW with both digital streams matching the callback reference.")
    return {"format": "OSTF-Vst3HostSeekDeviceReplay-1", "scope": "daw-authored-transport-discontinuities",
            "adapter": adapter, "receiver": receiver, "hosts": hosts}


def retain_evidence(root, destination, report, members, verify_bundle):
    if destination.exists():
        raise FileExistsError(destination)
    with TemporaryDirectory(prefix=".vst3-host-seek-", dir=destination.parent) as temporary:
        staged = Path(temporary) / "evidence"
        for name in (Path(DEVICE.ADAPTER), Path(DEVICE.MODULE), *members):
            target = staged / name
            target.parent.mkdir(parents=True, exist_ok=True)
            copyfile(root / name, target)
        if verify_bundle(staged) != report:
            raise ValueError("The DAW host seek evidence changed during retention.")
        staged.rename(destination)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--retain", type=Path)
    args = parser.parse_args()
    try:
        report = replay(args.directory)
        if args.retain:
            members = (Path(role) / name for role in DEVICE.ROLES for name in FILES)
            retain_evidence(args.directory, args.retain, report, members, replay)
        print(json.dumps(report, indent=2))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not verify VST3 DAW host seek: {error}\n")


if __name__ == "__main__":
    main()
