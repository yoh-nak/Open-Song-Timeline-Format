# SPDX-License-Identifier: MIT
"""Replay two independent hosts' offline sidechain exports and the saved Undo evidence."""

from argparse import ArgumentParser
import json
from pathlib import Path
import re
from runpy import run_path
from shutil import copyfile

from ostf_sdk import SDK_VERSION

HERE = Path(__file__).resolve().parent
EXPORTS = run_path(str(HERE / "check-vst3-sidechain-host-exports.py"))
PROBE = EXPORTS["PROBE"]
FORMAT = "OSTF-Vst3SidechainHostPairEvidence-1"
ROLES = ("first", "peer")
RATES = (44100, 48000)
PHASES = ("first", "reopened")
INPUTS = ("program.wav", "detector.wav", "expected-left.wav")
ROUTE = {"format": "vst3", "programChannels": 1, "detectorChannels": 1, "detectorTap": "post-fader",
         "detectorMainSend": False, "masterPosition": "left"}


def replay(directory, destination=None):
    files = set()

    def member(name, expected=None):
        path = PROBE["retained"](directory, name)
        if expected is not None and PROBE["identity"](path) != expected:
            raise ValueError(f"Evidence bytes differ: {name}")
        files.add(name)
        return path

    manifest = json.loads(member("capture.json").read_bytes())
    if manifest["format"] != FORMAT or manifest["sdkVersion"] != SDK_VERSION:
        raise ValueError("Unexpected capture format or SDK version.")
    evidence = directory / "probe"
    if evidence.is_symlink():
        raise ValueError("Expected the reference receipt and inputs inside the capture.")
    probe = PROBE["verify"](evidence, require_partitions=True)
    module = probe["formats"]["vst3"]["binaries"]["ostf_vst3_sidechain_fixture.vst3"]
    hosts = manifest["hosts"]
    for role in ROLES:
        host = hosts[role]
        binary = host["binary"]
        if (host["module"] != module or not host["build"] or type(binary["byteLength"]) is not int
                or binary["byteLength"] <= 0 or not re.fullmatch(r"[0-9a-f]{64}", binary["sha256"])):
            raise ValueError(f"Invalid host or module identity: {role}")
    if hosts["first"]["binary"] == hosts["peer"]["binary"] or hosts["first"]["build"] == hosts["peer"]["build"]:
        raise ValueError("Expected two independent host identities.")
    class_id = manifest["classId"]
    if class_id != "3F5A9D4C9FDE4D8A933F64F63ECCD642":
        raise ValueError("Unexpected reference VST3 class ID.")
    active_route = {**ROUTE, "classId": class_id, "connected": True}
    results = {}
    for rate in RATES:
        row = manifest["rates"][str(rate)]
        checks = {}
        for role in ROLES:
            folder = f"{role}/{rate}"
            for name in INPUTS:
                member(f"{folder}/{name}")
            wavs = []
            for phase in PHASES:
                observation = row[role][phase]
                if observation["route"] != active_route:
                    raise ValueError(f"Invalid detector route observation: {role}/{rate}/{phase}")
                member(f"{folder}/{phase}.project", observation["project"])
                wavs.append(member(f"{folder}/{phase}.wav", observation["wav"]))
            if role == "peer":
                pids = [row[role][phase]["processId"] for phase in PHASES]
                if any(type(pid) is not int or pid <= 0 for pid in pids) or pids[0] == pids[1]:
                    raise ValueError("Peer replay requires two observed process IDs.")
            checks[role] = EXPORTS["verify"](directory / folder, evidence, rate, *wavs)
        results[str(rate)] = EXPORTS["compare"](checks["first"], checks["peer"])

    undo = manifest["undo"]
    rate = undo["sampleRateHz"]
    if undo["host"] != "peer" or rate != 48000:
        raise ValueError("Expected the peer Undo at 48000 Hz.")
    detached, restored = undo["detached"], undo["restored"]
    if detached["route"] != {**active_route, "connected": False} or restored["route"] != active_route:
        raise ValueError("Invalid detached or restored detector route observation.")
    if detached["project"] == restored["project"]:
        raise ValueError("Undo did not change the saved native project.")
    member("undo/detached.project", detached["project"])
    member("undo/restored.project", restored["project"])
    wav = member("undo/restored.wav", restored["wav"])
    result = EXPORTS["verify"](directory / f"peer/{rate}", evidence, rate, wav,
                               directory / f"peer/{rate}/reopened.wav")
    if result["decodedPcmSha256"] != results[str(rate)]["peer"]["decodedPcmSha256"]:
        raise ValueError("Undo PCM differs from the reopened active route.")
    if destination is not None:
        destination.mkdir()
        PROBE["retain_verified"](evidence, destination / "probe", probe, None)
        for name in sorted(files):
            target = destination / name
            target.parent.mkdir(parents=True, exist_ok=True)
            copyfile(directory / name, target)
    return {"format": FORMAT, "sdkVersion": SDK_VERSION, "scope": "offline-host-exports",
            "hosts": hosts, "rates": results, "undo": result,
            "routeEvidence": "host observations bound to retained native project bytes"}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--retain", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(replay(args.directory, args.retain), indent=2))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not replay VST3 host pair: {error}\n")


if __name__ == "__main__":
    main()
