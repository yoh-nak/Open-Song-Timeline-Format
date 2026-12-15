# SPDX-License-Identifier: MIT
"""Replay two retained CLAP processor windows and the corresponding saved Portable DSP graph."""

from argparse import ArgumentParser
from importlib import import_module
import json
from pathlib import Path
import re
from shutil import copyfile
from subprocess import SubprocessError
from tempfile import TemporaryDirectory

from adoption_bundle_inventory import file_identity


STEREO = import_module("check-clap-stereo-sidechain")
PACKETS = import_module("check-wasapi-packet-clock")
ROLES = ("first", "peer")


def member(root, name):
    path = root / name
    if not path.resolve(strict=True).is_relative_to(root) or path.is_symlink():
        raise ValueError(f"Invalid retained processor file: {name}.")
    return path


def check_identity(row):
    if (type(row["byteLength"]) is not int or row["byteLength"] <= 0
            or not re.fullmatch(r"[a-f0-9]{64}", row["sha256"])):
        raise ValueError("Expected a recorded binary or project identity.")


def replay(directory, *, native=None):
    root = directory.resolve(strict=True)
    data = STEREO.fixture()
    files = {f"fixture/{name}": member(root, f"fixture/{name}") for name in data[0]}
    STEREO.verify_fixture_files(root / "fixture", data[0])
    files["hosts.json"] = member(root, "hosts.json")
    observation = json.loads(PACKETS.read_bounded(files["hosts.json"], 16384))
    hosts = observation["hosts"]
    if observation["sampleRateHz"] != STEREO.RATE or set(hosts) != set(ROLES):
        raise ValueError("Expected the two recorded host identities at the fixture sample rate.")
    check_identity(observation["sharedClapModule"])
    captures = {}
    native_comparisons = {}
    for role in ROLES:
        descriptor = hosts[role]
        if descriptor["outputMode"] not in ("audio-device", "software-output") or not descriptor["hostBuild"]:
            raise ValueError("Expected the observed output mode and host build.")
        check_identity(descriptor["host"])
        check_identity(descriptor["project"])
        trace_file = f"{role}/callback.json"
        trace = files[trace_file] = member(root, trace_file)
        if file_identity(trace) != descriptor["trace"]:
            raise ValueError(f"The {role} trace identity differs from the host record.")
        document = json.loads(PACKETS.read_bounded(trace, 2 * 1024 * 1024))
        pcm_name = document["callbackPcm"]["file"]
        if not re.fullmatch(r"sidechain-[0-9]+\.f32", pcm_name):
            raise ValueError("Expected a sibling CLAP processor PCM file.")
        files[f"{role}/{pcm_name}"] = member(root, f"{role}/{pcm_name}")
        captures[role], samples = STEREO.read_verified_callback(data, trace)
        if native is not None:
            native_comparisons[role] = STEREO.compare_native_callback(data, captures[role], samples, native)
    if hosts["first"]["host"] == hosts["peer"]["host"]:
        raise ValueError("Expected two distinct recorded host binaries.")
    comparison = STEREO.compare_callbacks(captures["first"], captures["peer"])
    version, offline = STEREO.verify_saved_graph_outputs(data)
    if not comparison["bothReferenceByteExact"] or any(not row["float32ByteEqual"] for row in offline.values()):
        raise ValueError("The stored processor windows and SDK graphs must reproduce the fixture PCM bytes.")
    normalized_offline = {name: {key: result[key] for key in ("float32ByteEqual", "byteLength", "sha256")}
                          for name, result in offline.items()}
    report = {"format": "OSTF-ClapStereoSidechainHostPairReplay-1", "sdkVersion": version,
            "sampleRateHz": STEREO.RATE, "fixtureFrames": STEREO.FRAMES, "hostObservation": observation,
            "callbacks": captures, "offline": normalized_offline, "processorComparison": comparison}
    if native is not None:
        report["nativeCallbackComparison"] = {"library": file_identity(native), "hosts": native_comparisons}
    return report, files


def retain(destination, report, files, *, native=None):
    if destination.exists():
        raise FileExistsError(destination)
    with TemporaryDirectory(prefix=".clap-stereo-pair-", dir=destination.parent) as temporary:
        staged = Path(temporary) / "evidence"
        for name, source in files.items():
            target = staged / name
            target.parent.mkdir(parents=True, exist_ok=True)
            copyfile(source, target)
        retained_report, _ = replay(staged, native=native)
        if retained_report != report:
            raise ValueError("Stereo sidechain evidence changed while retaining it.")
        staged.rename(destination)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--native", type=Path, help="Compare the C ABI directly with the two captured CLAP windows.")
    parser.add_argument("--retain", type=Path, help="Copy the verified evidence to a new directory.")
    args = parser.parse_args()
    try:
        native = args.native.resolve(strict=True) if args.native is not None else None
        report, files = replay(args.directory, native=native)
        if args.retain is not None:
            retain(args.retain, report, files, native=native)
        print(json.dumps(report, indent=2, allow_nan=False))
    except (AssertionError, KeyError, OSError, RuntimeError, SubprocessError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not replay the stereo sidechain host pair: {error}\n")


if __name__ == "__main__":
    main()
