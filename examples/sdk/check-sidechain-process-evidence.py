# SPDX-License-Identifier: MIT
"""Record and verify the Windows Debug CLAP and VST3 callback fixture evidence."""

from argparse import ArgumentParser
from hashlib import file_digest
import json
from pathlib import Path
import platform
import re
from shutil import copyfile
from struct import pack, unpack
from subprocess import run, STDOUT, SubprocessError


FORMAT = "OSTF-SidechainProcessEvidence-1"
PARTITION_FORMAT = "OSTF-SidechainProcessEvidence-2"
FILES = {
    "clap": ("portable_dsp_clap_test.exe", "portable_dsp_sidechain_clap.clap"),
    "vst3": ("ostf_vst3_fixture_probe.exe", "ostf_vst3_sidechain_fixture.vst3"),
}
CASES = ((44100, 64), (48000, 256))
PROCESS_FIELDS = ("crtAllocations", "crtFrees", "readOperations", "writeOperations", "otherOperations")
CONTROL_FIELDS = ("controlAllocations", "controlFrees", "controlReadOperations")
PARTITION_PROGRAM = (0.75, -0.5, -0.25, 0.125)
PARTITION_DETECTOR = (0.0, 0.5, -0.25, 1.25)


def retained(directory, name):
    path = directory / name
    if path.is_symlink() or not path.is_file() or not path.resolve().is_relative_to(directory.resolve()):
        raise ValueError(f"Expected a retained file at {name}.")
    return path


def identity(path):
    with path.open("rb") as stream:
        return {"byteLength": path.stat().st_size, "sha256": file_digest(stream, "sha256").hexdigest()}


def observation_row(path, prefix):
    if path.stat().st_size > 16384:
        raise ValueError(f"Observation log exceeds the fixture limit: {path.name}.")
    rows = [line[len(prefix):] for line in path.read_text(encoding="utf-8").splitlines()
            if line.startswith(prefix + "{")]
    if len(rows) != 1:
        raise ValueError(f"Expected one observation in {path.name}.")
    return json.loads(rows[0])


def check_observation(path, result, expected):
    keys = {*expected, *PROCESS_FIELDS, *CONTROL_FIELDS}
    if (type(result) is not dict or result.keys() != keys or any(type(value) is not int for value in result.values())
            or any(result[key] != value for key, value in expected.items())
            or any(result[key] != 0 for key in PROCESS_FIELDS)
            or any(result[key] <= 0 for key in CONTROL_FIELDS)):
        raise ValueError(f"Unexpected clock, callback count or resource counters in {path.name}.")
    return result


def observation(path, plugin_format, rate, block):
    prefix = "VST3 sidechain process observation: " if plugin_format == "vst3" else ""
    expected = {"sampleRateHz": rate, "callbackCount": 512, "blockFrames": block,
                "frames": 512 * block - (3 if plugin_format == "vst3" else 0)}
    return check_observation(path, observation_row(path, prefix), expected)


def expected_partition_pcm(frames):
    gain = unpack("<f", pack("<f", 0.35))[0]
    expected = []
    for channel in (1, -0.5):
        pattern = b"".join(
            pack("<f", unpack("<f", pack("<f", sample * channel * gain))[0] * (1 - min(abs(key), 1)))
            for sample, key in zip(PARTITION_PROGRAM, PARTITION_DETECTOR)
        )
        expected.append((pattern * ((frames + 3) // 4))[:frames * 4])
    return b"".join(expected)


def partition_inventory(directory):
    cases = []
    for rate, block in CASES:
        name = f"vst3-partition-{rate}.log"
        path = retained(directory, name)
        frames = 512 * block - 3
        result = check_observation(path, observation_row(path, "VST3 sidechain partition observation: "), {
            "sampleRateHz": rate, "frames": frames, "baselineBlockFrames": block, "alternateBlockFrames": 127,
            "baselineCallbacks": 512, "alternateCallbacks": (frames + 126) // 127,
        })
        expected = expected_partition_pcm(frames)
        captures = {}
        for label in ("baseline", "alternate"):
            member = f"vst3-partition-{rate}/{label}.f32le"
            pcm = retained(directory, member)
            if pcm.stat().st_size != len(expected) or pcm.read_bytes() != expected:
                raise ValueError(f"VST3 partition PCM differs from the expected bytes: {member}.")
            captures[label] = {"name": member, **identity(pcm)}
        cases.append({"observation": result, "log": {"name": name, **identity(path)}, "pcm": captures})
    return cases


def inventory(directory):
    formats = {}
    for plugin_format, names in FILES.items():
        cases = []
        for rate, block in CASES:
            name = f"{plugin_format}-{rate}.log"
            path = retained(directory, name)
            cases.append({"observation": observation(path, plugin_format, rate, block),
                          "log": {"name": name, **identity(path)}})
        formats[plugin_format] = {"binaries": {name: identity(retained(directory, name)) for name in names},
                                  "cases": cases}
    return formats


def record(directory, build_dirs, source_commit, local_changes, *, partitions=False):
    if platform.system() != "Windows":
        raise ValueError("Recording these fixtures requires Windows with the shared MSVC Debug CRT.")
    if not re.fullmatch(r"[a-f0-9]{40}", source_commit):
        raise ValueError("Expected a full source commit ID.")
    directory = directory.resolve()
    directory.mkdir()
    for plugin_format, names in FILES.items():
        probe, module = (directory / name for name in names)
        for name in names:
            copyfile(build_dirs[plugin_format] / name, directory / name)
        staged = {name: identity(directory / name) for name in names}
        for rate, block in CASES:
            options = (["--fixture", "--sidechain-process-check", "--sidechain-rate", str(rate)]
                       if plugin_format == "vst3" else ["--sidechain-process-check", str(rate), str(block)])
            log = directory / f"{plugin_format}-{rate}.log"
            with log.open("wb") as output:
                run([probe, module, *options], cwd=directory, stdout=output, stderr=STDOUT, timeout=30, check=True)
            observation(log, plugin_format, rate, block)
            if partitions and plugin_format == "vst3":
                options = ["--fixture", "--sidechain-partition-check", "--sidechain-rate", str(rate),
                           "--sidechain-partition-capture", str(directory / f"vst3-partition-{rate}")]
                with (directory / f"vst3-partition-{rate}.log").open("wb") as output:
                    run([probe, module, *options], cwd=directory, stdout=output, stderr=STDOUT, timeout=30, check=True)
        if staged != {name: identity(directory / name) for name in names}:
            raise ValueError(f"The retained {plugin_format} binaries changed during the observation.")
    report = {"format": PARTITION_FORMAT if partitions else FORMAT, "sourceCommit": source_commit, "system": platform.system(),
              "sourceState": "local-changes" if local_changes else "checkout",
              "architecture": platform.machine(), "build": "MSVC Debug", "formats": inventory(directory)}
    if partitions:
        report["vst3Partitions"] = partition_inventory(directory)
    (directory / "receipt.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


def verify(directory, expected_checkout=None, *, require_partitions=False):
    receipt = retained(directory, "receipt.json")
    if receipt.stat().st_size > 16384:
        raise ValueError("The receipt exceeds the fixture limit.")
    report = json.loads(receipt.read_text(encoding="utf-8"))
    if (type(report) is not dict or report.get("format") not in (FORMAT, PARTITION_FORMAT) or report.get("system") != "Windows"
            or report.get("build") != "MSVC Debug" or not re.fullmatch(r"[a-f0-9]{40}", report.get("sourceCommit", ""))
            or report.get("sourceState") not in ("local-changes", "checkout")
            or not isinstance(report.get("architecture"), str) or not report["architecture"]):
        raise ValueError("Invalid Windows Debug resource receipt.")
    if report.get("formats") != inventory(directory):
        raise ValueError("Retained logs or binaries differ from the receipt.")
    if report["format"] == PARTITION_FORMAT:
        if report.get("vst3Partitions") != partition_inventory(directory):
            raise ValueError("Retained VST3 partitions differ from the receipt.")
    elif require_partitions or "vst3Partitions" in report:
        raise ValueError("Expected VST3 partition evidence revision 2.")
    if expected_checkout is not None and (
            report["sourceState"] != "checkout" or report["sourceCommit"] != expected_checkout):
        raise ValueError("The callback receipt does not identify the expected source checkout.")
    return report


def retain_verified(directory, destination, report, expected_checkout):
    names = ["receipt.json"]
    for details in report["formats"].values():
        names.extend(details["binaries"])
        names.extend(case["log"]["name"] for case in details["cases"])
    for case in report.get("vst3Partitions", ()):
        names.append(case["log"]["name"])
        names.extend(pcm["name"] for pcm in case["pcm"].values())
    destination.mkdir()
    for name in names:
        target = destination / name
        target.parent.mkdir(parents=True, exist_ok=True)
        copyfile(retained(directory, name), target)
    if verify(destination, expected_checkout) != report:
        raise ValueError("Retained evidence changed during copying.")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--clap-bin", type=Path)
    parser.add_argument("--vst3-bin", type=Path)
    parser.add_argument("--source-commit")
    parser.add_argument("--local-changes", action="store_true", help="Identify the source commit as a local build's base")
    parser.add_argument("--verify", action="store_true", help="Verify an existing evidence directory without loading binaries")
    parser.add_argument("--json", action="store_true", help="Print the verified receipt as JSON")
    parser.add_argument("--retain", type=Path, help="Copy only verified evidence into a new directory")
    parser.add_argument("--expect-checkout", help="Require evidence recorded for this exact source checkout")
    parser.add_argument("--vst3-partitions", action="store_true", help="Record or require the paired VST3 partition captures.")
    args = parser.parse_args()
    sources = (args.clap_bin, args.vst3_bin, args.source_commit)
    if (args.verify and (args.local_changes or any(sources))) or (not args.verify and not all(sources)):
        parser.error("Supply both binary directories and the source commit when recording.")
    if (args.retain or args.expect_checkout) and not args.verify:
        parser.error("--retain and --expect-checkout require --verify.")
    try:
        if not args.verify:
            record(args.directory, {"clap": args.clap_bin, "vst3": args.vst3_bin}, args.source_commit,
                   args.local_changes, partitions=args.vst3_partitions)
        report = verify(args.directory, args.expect_checkout, require_partitions=args.vst3_partitions)
        if args.retain is not None:
            retain_verified(args.directory, args.retain, report, args.expect_checkout)
    except (OSError, SubprocessError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not verify sidechain callback evidence: {error}\n")
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        scope = ", including the VST3 partition PCM" if report["format"] == PARTITION_FORMAT else ""
        print(f"Verified both native formats at 44100 and 48000 Hz with their retained binary identities{scope}.")


if __name__ == "__main__":
    main()
