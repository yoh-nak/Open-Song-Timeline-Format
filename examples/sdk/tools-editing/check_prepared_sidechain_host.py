# SPDX-License-Identifier: MIT
"""Export the prepared mono sidechain graph's inputs and verify host WAV captures."""

from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path
import struct
import sys

from check_sidechain_daw_wave import compare_samples, float_wave, host_artifact_identity

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check_prepared_dsp_pcm import LIMITS, check, encode


PROCESSOR = "mono-sidechain-compressor"


def identify(data):
    return {"byteLength": len(data), "sha256": sha256(data).hexdigest()}


def float32(pcm):
    return encode(tuple(value for (value,) in struct.iter_unpack("<d", pcm)), "f")


def fixture(project, library, rate):
    with project.open("rb") as stream:
        source = stream.read(LIMITS.max_archive_bytes + 1)
    evidence, pcm = check(source, library, PROCESSOR, rate)
    program = float32(pcm["input.f64le"])
    detector = float32(pcm["detector.f64le"])
    wet = float32(pcm["reference.f64le"])
    if program == wet:
        raise ValueError("The reference detector must change the program.")
    files = {
        "program.wav": float_wave(program, 2, rate),
        "detector.wav": float_wave(detector, 1, rate),
        "reference-wet.wav": float_wave(wet, 2, rate),
        "reference-silent-detector.wav": float_wave(program, 2, rate),
    }
    manifest = {
        "format": "OSTF-PreparedSidechainHostWave-1",
        "sourceArchive": identify(source), "graphBinding": evidence["graphBinding"],
        "sampleRateHz": rate, "frames": evidence["frames"], "startFrame": 0,
        "programChannels": 2, "detectorChannels": 1, "detectorMatrix": [[1], [1]],
        "files": {name: identify(data) for name, data in files.items()},
    }
    return manifest, files, wet, program


def validate_bundle(folder, manifest, files):
    with (folder / "fixture.json").open("rb") as stream:
        declarations = stream.read(65537)
    if len(declarations) > 65536 or json.loads(declarations) != manifest:
        raise ValueError("The fixture declaration differs from the selected OSTFP graph.")
    for name, expected in files.items():
        with (folder / name).open("rb") as stream:
            if stream.read(len(expected) + 1) != expected:
                raise ValueError(f"The prepared fixture changed: {name}.")
    return identify(declarations)


def compare_exports(manifest, exports):
    captures = {}
    findings = []
    for role, path, expected_pcm in exports:
        pointer = f"/captures/{role}"
        try:
            capture = compare_samples(manifest, path, expected_pcm)
        except (OSError, ValueError) as error:
            cause = (error.strerror or "The capture could not be read.") if isinstance(error, OSError) else str(error)
            findings.append({"code": "invalid-capture", "targetId": role, "pointer": pointer,
                             "cause": cause})
            continue
        captures[role] = capture
        if not capture["matches"]:
            findings.append({"code": "pcm-mismatch", "targetId": role,
                             "pointer": f"{pointer}/firstDifference",
                             "cause": "The sample error exceeds the fixture tolerance."})
    return {"matches": not findings, "captures": captures, "findings": findings}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("library", type=Path, help="Trusted local Portable DSP shared library")
    parser.add_argument("folder", type=Path, help="New fixture directory for prepare, existing for compare")
    parser.add_argument("--rate", type=int, default=44100)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("prepare")
    compare = commands.add_parser("compare")
    compare.add_argument("active", type=Path)
    compare.add_argument("reopened", type=Path)
    compare.add_argument("silent_detector", type=Path)
    compare.add_argument("host_project", type=Path)
    compare.add_argument("host_build", help="Declared host, version, OS and architecture")
    args = parser.parse_args()
    manifest, files, wet, program = fixture(args.project, args.library, args.rate)
    if args.command == "prepare":
        args.folder.mkdir()
        for name, data in files.items():
            (args.folder / name).write_bytes(data)
        (args.folder / "fixture.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        return 0

    fixture_identity = validate_bundle(args.folder, manifest, files)
    result = compare_exports(manifest, (("active", args.active, wet), ("reopened", args.reopened, wet),
                                        ("silentDetector", args.silent_detector, program)))
    print(json.dumps({
        "format": manifest["format"], "fixture": fixture_identity, "graphBinding": manifest["graphBinding"],
        "hostBuildDeclared": args.host_build, "hostProject": host_artifact_identity(args.host_project),
        **result,
    }, indent=2))
    return 0 if result["matches"] else 1


if __name__ == "__main__":
    sys.exit(main())
