# SPDX-License-Identifier: MIT
"""Replay and retain passing and shifted VST3 sidechain device captures."""

from argparse import ArgumentParser
from importlib import import_module
import json
from pathlib import Path
from shutil import copyfile
from tempfile import TemporaryDirectory

CHECK = import_module("check-vst3-sidechain-marked-wasapi")
HOSTS = import_module("compare-vst3-sidechain-marked-wasapi-hosts")
MODULE = "ostf_vst3_sidechain_fixture.vst3"
CASES = ("intact", "shifted")
HOST_CASES = ("first", "peer", "start-fade")
FILES = ("first.project", "host-observation.json", "program.wav", "detector.wav", "expected-left.wav",
         "process.json", "process.f32le", "endpoint.f32le", "trace/vst3-sidechain-0.json", "trace/vst3-sidechain-0.f32le")
retained = CHECK.BASE.TRACE["PROBE"]["retained"]


def public_files(two_hosts):
    cases = HOST_CASES if two_hosts else CASES
    return [MODULE, *(f"{case}/{name}" for case in cases for name in FILES)]


def replay(directory, *, two_hosts=False):
    for name in public_files(two_hosts):
        retained(directory, name)
    inputs, expected = CHECK.fixture()
    if two_hosts:
        return replay_hosts(directory, inputs, expected)
    reports, hosts = {}, {}
    for case in CASES:
        folder = directory / case
        observation = json.loads(CHECK.BASE.PACKETS.read_bounded(folder / "host-observation.json", 16384))
        hosts[case] = observation["host"]
        reports[case] = CHECK.verify_capture(folder, directory / MODULE, folder / "first.project", inputs, expected)
    intact, shifted = (reports[case] for case in CASES)
    if hosts["intact"] != hosts["shifted"] or intact["processor"]["processId"] == shifted["processor"]["processId"]:
        raise ValueError("Expected two separate DAW runs of the same build.")
    if (not intact["processConforms"] or not intact["endpointConformsAtObservedLevel"]
            or shifted["processConforms"] or shifted["endpointConformsAtObservedLevel"]
            or not shifted["processClock"]["positionShifts"] or not shifted["endpointClock"]["positionShifts"]):
        raise ValueError("Expected an intact run and a distinct run with observed shifts in both captures.")
    return {"format": "OSTF-Vst3SidechainMarkedWasapiPair-1", "scope": "retained-digital-observations",
            "host": hosts["intact"], "captures": reports}


def replay_hosts(directory, inputs, expected):
    reports = {case: HOSTS.verify_host(directory / case, directory / case / "first.project", directory / MODULE,
                                      inputs, expected) for case in HOST_CASES}
    result = HOSTS.compare_reports({role: reports[role] for role in ("first", "peer")})
    fade = reports["start-fade"]
    if (not result["processLoopbackConformsInBoth"] or not result["endpointConformsAtObservedLevelInBoth"]
            or fade["binary"] != reports["peer"]["binary"]
            or fade["projectStartFrame"] != 0 or reports["peer"]["projectStartFrame"] <= 0
            or len({report["processor"]["processId"] for report in reports.values()}) != len(HOST_CASES)
            or fade["processConforms"] or fade["endpointConformsAtObservedLevel"]
            or not all(comparison and comparison["matchesOneBlockLinearRamp"]
                       for comparison in fade["leadingRampComparison"].values())):
        raise ValueError("Expected two matching hosts and a separate one-block start fade from the peer.")
    return {"format": "OSTF-Vst3SidechainMarkedWasapiHostsReplay-1", "scope": "retained-digital-observations",
            "comparison": result, "startFade": fade}


def retain(directory, destination, report, *, two_hosts=False):
    if destination.exists():
        raise FileExistsError(destination)
    with TemporaryDirectory(prefix=".marked-wasapi-", dir=destination.parent) as temporary:
        staged = Path(temporary) / "evidence"
        for name in public_files(two_hosts):
            target = staged / name
            target.parent.mkdir(parents=True, exist_ok=True)
            copyfile(retained(directory, name), target)
        if replay(staged, two_hosts=two_hosts) != report:
            raise ValueError("Marked WASAPI evidence changed while retaining it.")
        staged.rename(destination)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--two-hosts", action="store_true", help="Verify two matching hosts and a separate start fade.")
    parser.add_argument("--retain", type=Path, help="Copy the verified evidence into a new directory.")
    args = parser.parse_args()
    try:
        report = replay(args.directory, two_hosts=args.two_hosts)
        if args.retain is not None:
            retain(args.directory, args.retain, report, two_hosts=args.two_hosts)
        print(json.dumps(report, indent=2))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not replay marked WASAPI evidence: {error}\n")


if __name__ == "__main__":
    main()
