# SPDX-License-Identifier: MIT
"""Replay the retained-audio opening fixtures in a release acceptance ZIP."""

from argparse import ArgumentParser
from base64 import b64encode
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
from zipfile import BadZipFile, ZipFile

from ostf_sdk import OstfpLimits, SDK_VERSION, SdkError, preflight_edition_ostfp

from preset_map_inputs import read_bounded, unique_object
from test_package_c_reviewed_opening import check_playback_recovery


HERE = Path(__file__).resolve().parent
MEMBER_LIMIT = 2_000_000
BUNDLE_LIMIT = 4_000_000
LIMITS = OstfpLimits(max_archive_bytes=MEMBER_LIMIT, max_expanded_bytes=MEMBER_LIMIT, max_members=32)
PROJECT = "portable-linear-required-preset.ostfp"
PRESET = "external-preset.bin"
EXPECTED = "expected-retained-render-opening.json"
OPERATIONS = ("read", "readScore", "preserve", "edit", "preview", "offlineRender", "realTime")


def identity(data):
    return {"byteLength": len(data), "sha256": sha256(data).hexdigest()}


def load_bundle(source, pin):
    data = read_bounded(source, BUNDLE_LIMIT)
    source_identity = identity(data)
    if source_identity["sha256"] != pin:
        raise ValueError("The acceptance ZIP differs from the supplied SHA-256.")
    with ZipFile(BytesIO(data)) as archive:
        members = archive.infolist()
        names = {member.filename for member in members}
        if (len(members) > 64 or len(members) != len(names)
                or any(member.file_size > MEMBER_LIMIT or not re.fullmatch(r"[A-Za-z0-9_.-]+", member.filename)
                       or member.filename in (".", "..") for member in members)
                or sum(member.file_size for member in members) > BUNDLE_LIMIT):
            raise ValueError("Expected a bounded acceptance ZIP with distinct flat members.")
        files = {name: archive.read(name) for name in names}
    expected = json.loads(files[EXPECTED], object_pairs_hook=unique_object)
    if not isinstance(expected, dict) or not expected or set(expected) != {
        name for name in files if name.startswith("retained-render-") and name.endswith(".ostfp")
    }:
        raise ValueError("The expected opening reports must cover every retained-render project.")
    for name, report in expected.items():
        if identity(files[name]) != report["originalIdentity"]:
            raise ValueError(f"The retained-render project differs from its expected report: {name}")
    return source_identity, files, expected


def compare_opening(name, report, expected):
    if any(report[field] != expected[field] for field in ("findings", "originalIdentity")):
        raise ValueError(f"Opening diagnostics differ for {name}.")
    if any(report["operations"][op] != expected["operations"][op] for op in OPERATIONS):
        raise ValueError(f"Operation status differs for {name}.")
    if report["scoreOverview"] is None:
        raise ValueError(f"The verified Score overview is missing for {name}.")


def replay(source, pin, javascript_sdk, native_consumer=None):
    source_identity, files, expected = load_bundle(source, pin)
    preset = files[PRESET]
    original = files[PROJECT]
    if not preset:
        raise ValueError("The required preset is empty.")
    assets = {"required-preset": preset}
    entries = {name: (b64encode(files[name]).decode("ascii"), report["originalIdentity"]["sha256"])
               for name, report in expected.items()}
    with TemporaryDirectory(prefix="ostf-opening-replay-") as directory:
        root = Path(directory)
        project_path, preset_path = root / PROJECT, root / PRESET
        project_path.write_bytes(original)
        preset_path.write_bytes(preset)
        peer = json.loads(subprocess.check_output(
            ["node", HERE / "reviewed-opening-js.mjs", javascript_sdk, project_path, preset_path,
             identity(original)["sha256"], "626164"],
            input=json.dumps(entries).encode("utf-8"), timeout=60,
        ))
        for name, expectation in expected.items():
            package = files[name]
            report = preflight_edition_ostfp(package, LIMITS, external_assets=assets, include_score_overview=True,
                                             expected_archive_sha256=expectation["originalIdentity"]["sha256"])
            peer_report = peer["embedded"][name]
            compare_opening(name, report, expectation)
            compare_opening(name, peer_report, expectation)
            if report["scoreOverview"] != peer_report["scoreOverview"]:
                raise ValueError(f"The readers disagree about Score identity for {name}.")
            if native_consumer is not None:
                candidate_path = root / name
                candidate_path.write_bytes(package)
                native = json.loads(subprocess.check_output(
                    [native_consumer, candidate_path, "--opening", "--expected-archive-sha256",
                     expectation["originalIdentity"]["sha256"], "--external-assets", "required-preset", preset_path],
                    cwd=native_consumer.parent, timeout=30,
                ))
                compare_opening(name, native, expectation)
                if native["scoreOverview"] != report["scoreOverview"] or candidate_path.read_bytes() != package:
                    raise ValueError(f"Native opening changed the project or Score identity for {name}.")

    if (peer["missing"]["operations"]["preview"]["status"], peer["recovered"]["operations"]["preview"]["status"]) != (
        "blocked", "requires-check"
    ):
        raise ValueError("Supplying the preset did not advance the preview assessment.")
    wrong = bytes([preset[0] ^ 1]) + preset[1:]
    playback = check_playback_recovery(original, files["portable-linear-required-preset-report.json"], preset, wrong, peer)
    return {"pythonSdkVersion": SDK_VERSION, "bundle": source_identity,
            "readers": ["Python", "JavaScript", *(["Package C"] if native_consumer is not None else [])],
            "retainedRenderCases": list(expected), "playbackRecovery": playback}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("bundle", type=Path)
    parser.add_argument("--sha256", required=True, help="Published SHA-256 of the acceptance ZIP")
    parser.add_argument("--javascript-sdk", type=Path, default=HERE / "../../sdk/typescript/dist/index.js")
    parser.add_argument("--native-consumer", type=Path, help="Optional check_ostfp_package_c executable")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run the playback acceptance check without Python optimization.")
    try:
        report = replay(args.bundle, args.sha256, args.javascript_sdk.resolve(strict=True),
                        args.native_consumer.resolve(strict=True) if args.native_consumer else None)
    except (AssertionError, BadZipFile, KeyError, OSError, TypeError, ValueError, SdkError,
            subprocess.SubprocessError) as error:
        parser.exit(1, f"Retained opening replay failed: {error}\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
