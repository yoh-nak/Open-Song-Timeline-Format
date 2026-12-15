# SPDX-License-Identifier: MIT
"""Retain the two pressure playback routes and the native-delivery loss control."""

from argparse import ArgumentParser
from importlib import import_module
import json
from pathlib import Path
import re
from shutil import copyfile
from struct import iter_unpack
from tempfile import TemporaryDirectory

CHECK = import_module("check-instrument-pressure-device-playback")
ROUTES = {"first": "native-pressure", "peer": "isolated-instance-gain", "loss": "native-pressure-not-delivered"}
MODULE = "portable_dsp_sine_native_clap.clap"
ARCHIVE = "required-preset.ostfp"
PRESET = "required-state.bin"
FILES = ("first.project", "host-observation.json", "process.json", "process.f32le", "endpoint.f32le",
         "state-0.b64", "state-1.b64", "solo-second.wav", "offline.wav")
TRACES = ("trace/first.json", "trace/second.json")
retained = CHECK.MARKED.BASE.TRACE["PROBE"]["retained"]


def member_names(directory):
    names = [MODULE, ARCHIVE, PRESET, "loss/pressure-input.json"]
    for role in ROUTES:
        names.extend(f"{role}/{name}" for name in FILES)
        for name in TRACES:
            entry = f"{role}/{name}"
            trace = json.loads(CHECK.PACKETS.read_bounded(retained(directory, entry), 1024 * 1024))
            pcm = trace["callbackPcm"]["file"]
            if not re.fullmatch(r"notes-[0-9]+\.f32", pcm):
                raise ValueError("Expected a retained instrument callback PCM file.")
            names.extend((entry, f"{role}/trace/{pcm}"))
    return names


def compare_streams(directory, first, peer, kind, peer_role):
    windows = []
    for role, report in (("first", first), (peer_role, peer)):
        start = report[kind]["captureStartFrame"] * 8
        pcm = CHECK.PACKETS.read_bounded(directory / role / f"{kind}.f32le", 8 * 1024 * 1024)
        windows.append(pcm[start:start + CHECK.FRAMES * 8])
    return max(abs(left - right) for (left,), (right,) in zip(
        *(iter_unpack("<f", window) for window in windows), strict=True))


def replay(directory):
    members = {name: retained(directory, name) for name in member_names(directory)}
    runs = {}
    for role, route in ROUTES.items():
        runs[role] = CHECK.verify(directory / role, members[MODULE], members[f"{role}/first.project"],
                                  members[ARCHIVE], members[PRESET], members[f"{role}/solo-second.wav"],
                                  members[f"{role}/offline.wav"], [members[f"{role}/{trace}"] for trace in TRACES])
        report = runs[role]
        host = report["host"]
        if (type(host["byteLength"]) is not int or host["byteLength"] <= 0
                or not re.fullmatch(r"[a-f0-9]{64}", host["sha256"])):
            raise ValueError("Invalid recorded DAW executable identity.")
        if report["route"] != route or not report["process"]["canonicalPcmByteEqual"]:
            raise ValueError("A retained instrument trial differs from its expected route or process PCM.")
    first, peer, loss = (runs[role] for role in ROUTES)
    if (first["host"]["sha256"] == peer["host"]["sha256"] or loss["host"] != peer["host"]
            or len({report["processId"] for report in runs.values()}) != len(ROUTES)):
        raise ValueError("Expected independent DAWs and a separate native-delivery control from the peer.")
    expressed = {kind: compare_streams(directory, first, peer, kind, "peer") for kind in ("process", "endpoint")}
    untreated = {kind: compare_streams(directory, first, loss, kind, "loss") for kind in ("process", "endpoint")}
    if any(error > CHECK.TOLERANCE for error in expressed.values()) or any(
            error <= CHECK.TOLERANCE for error in untreated.values()):
        raise ValueError("Expected agreement across the expressed routes and an audible loss control.")
    return {"format": "OSTF-InstrumentPressureDeviceReplay-1", "scope": "retained-isolated-instance-device-playback",
            "expressedRoutesMaxAbsoluteError": expressed, "nativePressureLossMaxAbsoluteDifference": untreated,
            "runs": runs}


def retain(directory, destination, report):
    if destination.exists():
        raise FileExistsError(destination)
    with TemporaryDirectory(prefix=".instrument-pressure-", dir=destination.parent) as temporary:
        staged = Path(temporary) / "evidence"
        for name in member_names(directory):
            target = staged / name
            target.parent.mkdir(parents=True, exist_ok=True)
            copyfile(retained(directory, name), target)
        if replay(staged) != report:
            raise ValueError("Instrument device evidence changed while retaining it.")
        staged.rename(destination)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--retain", type=Path)
    args = parser.parse_args()
    try:
        report = replay(args.directory)
        if args.retain is not None:
            retain(args.directory, args.retain, report)
        print(json.dumps(report, indent=2))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not replay instrument pressure device evidence: {error}\n")


if __name__ == "__main__":
    main()
