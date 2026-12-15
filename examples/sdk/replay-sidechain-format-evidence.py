# SPDX-License-Identifier: MIT
"""Verify retained reference captures without starting a plug-in or a host."""

from argparse import ArgumentParser
from dataclasses import replace
from importlib import import_module
import json
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory

from ostf_sdk import SDK_VERSION, OstfpNativeSidechainPort, SdkError, inspect_edition_ostfp
from preset_map_inputs import read_bounded, unique_object

TOOLS = Path(__file__).with_name("tools-editing")
sys.path.insert(0, str(TOOLS))
from check_au_sidechain_evidence import verify_capture
from native_plugin_state_package import LIMITS

evidence = import_module("replay-basic-graph-callback")
CASES = ("original", "edited", "restored")
SHARED_FORMATS = ("clap", "vst3")
OUTCOMES = ["matched", "port-mismatch", "width-mismatch", "device-mismatch"]
LIMITS_BY_FILE = {
    "shared/report.json": 65536,
    **{f"shared/{case}.ostfp": 1_000_000 for case in CASES},
    **{f"shared/{case}-{kind}.f32le": 4096 for case in CASES for kind in SHARED_FORMATS},
    "au/observation.json": 65536, "au/project.ostfp": 1_000_000, "au/capture.f32le": 4096,
}
COMBINED_CASES = ("original", "vst3-edited", "au-edited", "restored")
COMBINED_FORMATS = (*SHARED_FORMATS, "au")
PEER_PCM_TOLERANCES = {"clap": 2e-7, "vst3": 6e-8, "au": 0}


def read_files(directory, limits=LIMITS_BY_FILE):
    files = {}
    for relative, limit in limits.items():
        path = directory / relative
        if path.resolve().parent != directory.resolve() / path.parent.relative_to(directory):
            raise ValueError("The evidence file resolves outside its capture directory.")
        files[relative] = read_bounded(evidence.evidence_file(path.parent, path.name), limit)
    return files


def json_file(data):
    return json.loads(data, object_pairs_hook=unique_object)


def combined_files(directory):
    limits = {"report.json": 65536, "au-prior-capture.f32le": 16,
              "au-prior-project.ostfp": 1_000_000, "au-prior-observation.json": 65536}
    header = read_files(directory, {"report.json": limits["report.json"]})["report.json"]
    native = json_file(header)["native"]
    if not isinstance(native, dict):
        raise ValueError("Expected a map of measured native formats.")
    for kind, binaries in native.items():
        if (kind not in COMBINED_FORMATS or not isinstance(binaries, dict)
                or set(binaries) != ({"host"} if kind == "au" else {"host", "module"})):
            raise ValueError("Unexpected combined sidechain host or module declaration.")
        for binary in binaries.values():
            evidence.receipt_identity(binary)
    for case in COMBINED_CASES:
        limits.update({f"{case}/project.ostfp": 1_000_000, f"{case}/au-reference.f32le": 16})
        for kind in native:
            limits[f"{case}/{kind}-native.f32le"] = 32 if kind == "clap" else 16
        if "au" in native:
            limits[f"{case}/au-native.json"] = 65536
    files = read_files(directory, limits)
    if files["report.json"] != header:
        raise ValueError("The combined sidechain report changed while reading it.")
    return files


def combined_summary(directory, files):
    report = json_file(files["report.json"])
    if report["sdkVersion"] != SDK_VERSION:
        raise ValueError("The combined capture SDK version differs from the replay SDK.")
    environment = report["environment"]
    if set(environment) != {"os", "osRelease", "architecture"} or any(
        not isinstance(value, str) or not value for value in environment.values()
    ):
        raise ValueError("Expected the capture environment.")
    prior = verify_capture(files["au-prior-project.ostfp"], files["au-prior-capture.f32le"],
                           json_file(files["au-prior-observation.json"]))
    if set(report["cases"]) != set(COMBINED_CASES):
        raise ValueError("Expected the four combined sidechain cases.")
    for case, row in report["cases"].items():
        if set(row["devices"]) != set(COMBINED_FORMATS):
            raise ValueError("Expected all three format bindings in each case.")
        for kind, device in row["devices"].items():
            outputs = {"reference"} if kind == "au" else set()
            if kind in report["native"]:
                outputs.add("native")
            if set(device["outputs"]) != outputs:
                raise ValueError("Combined sidechain outputs disagree with the declared native captures.")
        if "au" in report["native"]:
            observation = verify_capture(files[f"{case}/project.ostfp"], files[f"{case}/au-native.f32le"],
                                         json_file(files[f"{case}/au-native.json"]))
            if (observation["routeId"], observation["device"]["deviceId"]) != ("au-key", "au-effect"):
                raise ValueError("The native AU observation names a different route or device.")
    result = subprocess.run(["node", str(TOOLS / "check-three-format-sidechain.mjs"), str(directory)],
                            capture_output=True, check=False, timeout=30)
    if result.returncode:
        raise ValueError("Combined sidechain evidence differs from its routes or PCM. "
                         + result.stderr.decode(errors="replace")[-1500:].strip())
    return {"scope": "combined-sidechain-reference-evidence", "sdkVersion": SDK_VERSION,
            "sharedProjectFormats": list(COMBINED_FORMATS), "environment": environment, "native": report["native"],
            "referenceOutputFormats": ["au"], "priorAuObservation": prior, "cases": report["cases"]}


def write_files(directory, files):
    directory.mkdir()
    for name, data in files.items():
        target = directory / name
        target.parent.mkdir(exist_ok=True)
        target.write_bytes(data)


def combined_replay(directory):
    files = combined_files(directory)
    with TemporaryDirectory() as temporary:
        snapshot = Path(temporary) / "capture"
        write_files(snapshot, files)
        return combined_summary(snapshot, files), files


def compare_combined(left, right, *, windows_macos=False):
    first, first_files = left
    second, second_files = right
    if windows_macos:
        by_os = {row["environment"]["os"]: set(row["native"]) for row in (first, second)}
        if ("Windows" not in by_os or "Darwin" not in by_os
                or not {"clap", "vst3"} <= by_os["Windows"] or not {"clap", "au"} <= by_os["Darwin"]):
            raise ValueError("Expected native Windows CLAP/VST3 and macOS CLAP/AU captures.")
    shared_formats = sorted(first["native"].keys() & second["native"].keys())
    for name in ("project.ostfp", "observation.json", "capture.f32le"):
        key = f"au-prior-{name}"
        if first_files[key] != second_files[key]:
            raise ValueError("The peers used different AU reference evidence.")
    rows = {}
    for case in COMBINED_CASES:
        path = f"{case}/project.ostfp"
        if first_files[path] != second_files[path]:
            raise ValueError(f"The peers processed different OSTFP bytes for {case}.")
        a = first["cases"][case]["devices"]
        b = second["cases"][case]["devices"]
        for kind in COMBINED_FORMATS:
            if any(a[kind][key] != b[kind][key] for key in a[kind] if key != "outputs"):
                raise ValueError(f"The {kind} route, state or source PCM differs for {case}.")
        comparisons = {}
        for kind in shared_formats:
            path = f"{case}/{kind}-native.f32le"
            a_pcm, b_pcm = first_files[path], second_files[path]
            layout = "<8f" if kind == "clap" else "<4f"
            delta = max(abs(x - y) for x, y in zip(struct.unpack(layout, a_pcm), struct.unpack(layout, b_pcm), strict=True))
            limit = PEER_PCM_TOLERANCES[kind]
            if delta > limit:
                raise ValueError(f"Peer native {kind} PCM differs for {case}.")
            comparisons[kind] = {"exactBytes": a_pcm == b_pcm, "maxAbsoluteError": delta, "tolerance": limit}
        rows[case] = {"archive": first["cases"][case]["archive"], "nativePcmComparison": comparisons}
    return {"scope": "combined-sidechain-peer-comparison", "sdkVersion": SDK_VERSION,
            "receivers": [{"environment": row["environment"], "native": row["native"]} for row in (first, second)],
            "sharedNativeFormats": shared_formats, "cases": rows}

def au_summary(files):
    archive = files["au/project.ostfp"]
    capture = files["au/capture.f32le"]
    observed = json.loads(files["au/observation.json"], object_pairs_hook=unique_object)
    checked = verify_capture(archive, capture, observed)
    device = checked["device"]
    port = OstfpNativeSidechainPort(device["deviceId"], "au", device["pluginId"],
                                   checked["detectorPort"]["id"], checked["detectorPort"]["channels"])
    package = inspect_edition_ostfp(archive, LIMITS)
    variants = (port, replace(port, port_id="au-input.0"), replace(port, channels=2), replace(port, format="clap"))
    outcomes = [package.inspect_native_sidechain_binding(checked["routeId"], other) for other in variants]
    if outcomes != OUTCOMES:
        raise ValueError("The retained AU binding gave unexpected admission outcomes.")
    output = checked["capture"]
    return {"scope": "retained-reference-capture", "routeId": checked["routeId"],
            "detectorPort": {"deviceId": port.device_id, "format": port.format, "pluginId": port.plugin_id,
                             "portId": port.port_id, "channels": port.channels},
            "bindResults": outcomes, "nativeState": device["state"],
            "sampleRateHz": output["sampleRate"], "frames": output["frames"], "outputChannels": output["channels"],
            "cases": {"original": {"archive": checked["archive"],
                                   "detectorGainDb": package.inspect_production_sidechain(checked["routeId"]).gain_db,
                                   "detectorCrop": checked["detector"],
                                   "output": {key: output[key] for key in ("byteLength", "sha256")}}}}


def shared_summary(directory, files):
    report = json.loads(files["shared/report.json"], object_pairs_hook=unique_object)
    if report["environment"]["pythonSdkVersion"] != SDK_VERSION:
        raise ValueError("The shared capture SDK version differs from the replay SDK.")
    binary_ids = {key: evidence.receipt_identity(report["binaries"][key])
                  for key in ("clapHost", "clapModule", "vst3Host", "vst3Module")}
    result = subprocess.run(
        ["node", str(TOOLS / "check-shared-sidechain-hosts.mjs"), str(directory / "shared"), SDK_VERSION],
        capture_output=True, check=False, timeout=30,
    )
    if result.returncode:
        raise ValueError(f"The shared CLAP/VST3 capture differs from its routes or PCM. "
                         f"{result.stderr.decode(errors='replace')[-1500:].strip()}")
    rows = {}
    for kind, output_channels in (("clap", 2), ("vst3", 1)):
        original = report["cases"]["original"]["devices"][kind]
        port = original["port"]
        state = original["state"]
        rows[kind] = {
            "scope": "native-reference-host-capture", "environment": report["environment"],
            "hostBinary": binary_ids[kind + "Host"], "moduleBinary": binary_ids[kind + "Module"],
            "routeId": original["connectionId"],
            "detectorPort": {"deviceId": port["device_id"], "format": port["format"], "pluginId": port["plugin_id"],
                             "portId": port["port_id"], "channels": port["channels"]},
            "bindResults": original["bindResults"],
            "nativeState": {"byteLength": state["size"], "sha256": state["sha256"]},
            "sampleRateHz": report["sampleRateHz"],
            "frames": report["frames"], "outputChannels": output_channels,
            "cases": {case: {
                "archive": report["cases"][case]["archive"],
                "detectorGainDb": report["cases"][case]["devices"][kind]["detectorGainDb"],
                "detectorFloat32": report["cases"][case]["devices"][kind]["detectorFloat32"],
                "output": report["cases"][case]["devices"][kind]["pcm"],
            } for case in CASES},
        }
    return rows


def replay(directory):
    files = read_files(directory)
    formats = shared_summary(directory, files)
    formats["au"] = au_summary(files)
    return {"scope": "sidechain-format-reference-evidence", "sdkVersion": SDK_VERSION,
            "sharedProjectFormats": list(SHARED_FORMATS), "formats": formats}, files


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--retain", type=Path, help="Copy the validated files to a new directory")
    parser.add_argument("--combined", action="store_true", help="Replay the fixture with all formats in one archive")
    parser.add_argument("--peer", type=Path, help="Compare with another retained combined capture")
    parser.add_argument("--windows-macos", action="store_true", help="Require the Windows and macOS native format coverage")
    args = parser.parse_args()
    if (args.peer and (not args.combined or args.retain)) or (args.windows_macos and not args.peer):
        parser.error("--peer requires --combined and replaces --retain; --windows-macos requires --peer.")
    try:
        if args.combined:
            report, files = combined_replay(args.directory)
            if args.peer is not None:
                report = compare_combined((report, files), combined_replay(args.peer), windows_macos=args.windows_macos)
            if args.retain is not None:
                write_files(args.retain, files)
        else:
            report, files = replay(args.directory)
            if args.retain is not None:
                write_files(args.retain, files)
                report, _ = replay(args.retain)
    except (KeyError, OSError, TypeError, ValueError, SdkError, subprocess.TimeoutExpired) as error:
        parser.exit(1, f"Could not replay sidechain format evidence: {error}\n")
    print(json.dumps(report, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
