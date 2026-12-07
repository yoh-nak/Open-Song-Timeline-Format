"""Compare independently verified CLAP sidechain exports from platform jobs."""

from argparse import ArgumentParser
from io import BytesIO
import json
from math import isclose
from pathlib import Path
import struct
from zipfile import ZipFile

from check_clap_sidechain_evidence import (
    PRODUCTION, identity, read_verified_native_detector, verify_host_capture_receipt, verify_saved_reopen,
)


def comparable_members(data):
    with ZipFile(BytesIO(data)) as archive:
        members = {path: archive.read(path) for path in archive.namelist()}
    production = json.loads(members[PRODUCTION])
    manifest = json.loads(members["manifest.json"])
    document, = [row for row in manifest["documents"] if row["path"] == PRODUCTION]
    del document["sha256"]  # The validated member digest may reflect different JSON serialization.
    members[PRODUCTION] = production
    members["manifest.json"] = manifest
    return members


def read_platform(directory):
    replay = directory / "sidechain-replay"
    host = directory / "sidechain-host-run"
    frames = verify_saved_reopen(replay)
    capture = verify_host_capture_receipt(replay, host / "reopened.f32le", host / "host-input.ostfp", host / "capture.json",
                                         host / "routing.json", saved_archive=host / "host-save.ostfp")
    before = json.loads((replay / "receipt.json").read_bytes())
    after = json.loads((replay / "after-save" / "receipt.json").read_bytes())
    archives = {"before": (replay / "release.ostfp").read_bytes(),
                "after": (replay / "after-save" / "release.ostfp").read_bytes(),
                "adapter": (host / "host-save.ostfp").read_bytes()}
    pcm = {"before": (replay / "reference.f32le").read_bytes(),
           "after": (replay / "after-save" / "reference.f32le").read_bytes(),
           "adapter": (host / "reopened.f32le").read_bytes()}
    native_path = replay / "native-detector-regions"
    native_inputs = None
    if native_path.exists():
        observed, archives["nativeDetector"], pcm["nativeDetector"] = read_verified_native_detector(native_path)
        native_inputs = {key: observed[key] for key in ("device", "program", "detector")}
    return {"frames": frames, "inputs": [before["inputs"], after["inputs"]], "referenceBinaries": before["reference"],
            "host": capture["host"], "archives": archives, "pcm": pcm, "nativeDetectorInputs": native_inputs}


def compare_pcm(reference, candidate, label):
    assert len(reference) == len(candidate), f"{label} PCM length differs"
    maximum = 0.0
    for sample, ((left,), (right,)) in enumerate(zip(struct.iter_unpack("<f", reference),
                                                     struct.iter_unpack("<f", candidate), strict=True)):
        assert isclose(left, right, rel_tol=2e-7, abs_tol=2e-8), (label, sample // 2, sample % 2, left, right)
        maximum = max(maximum, abs(left - right))
    return {"byteIdentical": reference == candidate, "maximumAbsoluteDifference": maximum}


def compare_platforms(platforms, *, require_native_regions=False):
    reference_label, reference_dir = platforms[0]
    reference = read_platform(reference_dir)
    native = reference["nativeDetectorInputs"]
    if require_native_regions and native is None:
        raise ValueError(f"{reference_label}: missing multi-Region detector evidence")
    platforms_evidence = {}
    for label, directory in platforms:
        candidate = reference if label == reference_label else read_platform(directory)
        assert candidate["frames"] == reference["frames"] and candidate["inputs"] == reference["inputs"], label
        candidate_native = candidate["nativeDetectorInputs"]
        if (candidate_native is None) != (native is None):
            raise ValueError(f"{label}: inconsistent multi-Region detector evidence across exports")
        assert candidate_native == native, (label, "multi-Region detector input identity differs")
        audio = {}
        for stage, archive in candidate["archives"].items():
            assert comparable_members(archive) == comparable_members(reference["archives"][stage]), (label, stage)
            audio[stage] = compare_pcm(reference["pcm"][stage], candidate["pcm"][stage], f"{label}/{stage}")
        platforms_evidence[label] = {"host": candidate["host"], "referenceBinaries": candidate["referenceBinaries"],
                                     "archiveIdentities": {stage: identity(data) for stage, data in candidate["archives"].items()},
                                     "audioAgainstReferencePlatform": audio}
    result = {"format": "OSTF-CLAP-Sidechain-Platform-Comparison-1", "referencePlatform": reference_label,
              "frames": reference["frames"], "platforms": platforms_evidence}
    if native is not None:
        result["nativeDetectorInputs"] = native
    return result


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new JSON report file")
    parser.add_argument("--platform", nargs=2, action="append", required=True, metavar=("LABEL", "DIRECTORY"))
    parser.add_argument("--require-native-regions", action="store_true", help="require the multi-Region export from every platform")
    args = parser.parse_args()
    platforms = [(label, Path(path)) for label, path in args.platform]
    if len(platforms) < 2 or len({label for label, _ in platforms}) != len(platforms) or args.output.exists():
        parser.error("provide distinct labels for at least two exports and a new output file")
    result = compare_platforms(platforms, require_native_regions=args.require_native_regions)
    with args.output.open("x", encoding="utf-8") as report:
        json.dump(result, report, indent=2)
        report.write("\n")
    print(f"Compared {result['frames']} stereo frames per capture across {len(platforms)} platform exports.")
    if "nativeDetectorInputs" in result:
        native_frames = result["nativeDetectorInputs"]["detector"]["frames"]
        print(f"Compared multi-Region inputs and {native_frames} stereo frames across {len(platforms)} platform exports.")


if __name__ == "__main__":
    main()
