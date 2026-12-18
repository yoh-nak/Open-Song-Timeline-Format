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
import sys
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


def compare_native_restore(original, preset, javascript_sdk, project_path, preset_path):
    from ostf_sdk import inspect_edition_ostfp
    from ostf_sdk.plugin import assess_ostfp_native_restore

    project = inspect_edition_ostfp(original, LIMITS, external_assets={"required-preset": preset})
    slot, = project.inspect_production_device_chain("source")
    renderer = {key: slot.plugin[key] for key in ("format", "pluginId", "namespace", "version") if key in slot.plugin}
    most_recent = {"channelId": "source", "deviceId": slot.device_id,
                   "expectedArchiveSha256": identity(original)["sha256"]}
    requests = {
        "unavailable": {**most_recent, "renderer": None},
        "matched": {**most_recent, "renderer": renderer},
        "stale": {**most_recent, "renderer": renderer, "expectedArchiveSha256": "0" * 64},
    }
    reports = {case: assess_ostfp_native_restore(project, request) for case, request in requests.items()}
    script = r'''
import { readFile } from "node:fs/promises";
import { pathToFileURL } from "node:url";
const [entry, path, presetPath, json] = process.argv.slice(1);
const sdk = await import(pathToFileURL(entry));
const limits = { maxArchiveBytes: 2000000, maxExpandedBytes: 2000000, maxMembers: 32 };
const project = await sdk.inspectEditionOstfp(await readFile(path), limits,
  new Map([["required-preset", await readFile(presetPath)]]));
const reports = await Promise.all(Object.entries(JSON.parse(json)).map(async ([key, request]) =>
  [key, await sdk.assessOstfpNativeRestore(project, request)]));
console.log(JSON.stringify(Object.fromEntries(reports)));
'''
    peer = json.loads(subprocess.check_output(
        ["node", "--input-type=module", "-e", script, javascript_sdk, project_path, preset_path, json.dumps(requests)],
        timeout=60,
    ))
    expected = {"unavailable": ("blocked", "renderer-unavailable"),
                "matched": ("requires-check", "apply-and-verify-native-state"),
                "stale": ("blocked", "archive-review-required")}
    if (reports != peer or {case: (row["status"], row["reason"]) for case, row in reports.items()} != expected
            or reports["matched"]["savedState"] != reports["unavailable"]["savedState"]
            or project.original.copy_bytes() != original):
        raise ValueError("The installed SDKs disagreed about restoration or original preservation.")
    return reports


def check_existing_output(root, project, preset, receipt):
    reviewed = root / "reviewed-preview.json"
    reviewed.write_bytes(receipt)
    destination = root / "already-saved.wav"
    saved = b"Previous output must remain intact."
    destination.write_bytes(saved)
    window = json.loads(receipt)["subjects"]["coverage"]
    args = [sys.executable, "-B", HERE / "ostfp_handoff_preview.py", project, reviewed, destination,
            "--expected-archive-sha256", identity(project.read_bytes())["sha256"], "--receipt-sha256",
            identity(receipt)["sha256"], "--channel", window["sourceChannelId"], "--start-tick", str(window["startTick"]),
            "--duration-ticks", str(window["durationTicks"]), "--external-preset", preset, "--check-portable-render"]
    attempt = subprocess.run(args, capture_output=True, timeout=60)
    outcome = json.loads(attempt.stdout)
    if attempt.returncode != 2 or outcome.get("code") != "HANDOFF_OUTPUT_EXISTS" or destination.read_bytes() != saved:
        raise ValueError(f"Unexpected existing-output result ({attempt.returncode}): {outcome.get('code')}.")
    return outcome["code"]


def replay(source, pin, javascript_sdk, native_consumer=None, *, check_native_restore=False):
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

        restore = (compare_native_restore(original, preset, javascript_sdk, project_path, preset_path)
                   if check_native_restore else None)
        output_protection = (check_existing_output(root, project_path, preset_path,
                             files["portable-linear-required-preset-report.json"]) if check_native_restore else None)
        if project_path.read_bytes() != original or preset_path.read_bytes() != preset:
            raise ValueError("The acceptance replay modified an input.")

    if (peer["missing"]["operations"]["preview"]["status"], peer["recovered"]["operations"]["preview"]["status"]) != (
        "blocked", "requires-check"
    ):
        raise ValueError("Supplying the preset did not advance the preview assessment.")
    wrong = bytes([preset[0] ^ 1]) + preset[1:]
    playback = check_playback_recovery(original, files["portable-linear-required-preset-report.json"], preset, wrong, peer)
    return {"pythonSdkVersion": SDK_VERSION, "bundle": source_identity,
            "readers": ["Python", "JavaScript", *(["Package C"] if native_consumer is not None else [])],
            "retainedRenderCases": list(expected), "playbackRecovery": playback,
            **({"nativeRestorePreflight": restore, "existingOutput": output_protection} if restore is not None else {})}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("bundle", type=Path)
    parser.add_argument("--sha256", required=True, help="Published SHA-256 of the acceptance ZIP")
    parser.add_argument("--javascript-sdk", type=Path, default=HERE / "../../sdk/typescript/dist/index.js")
    parser.add_argument("--native-consumer", type=Path, help="Optional check_ostfp_package_c executable")
    parser.add_argument("--check-native-restore", action="store_true",
                        help="Also check the develop Plugin API against the same verified archive.")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run the playback acceptance check without Python optimization.")
    try:
        report = replay(args.bundle, args.sha256, args.javascript_sdk.resolve(strict=True),
                        args.native_consumer.resolve(strict=True) if args.native_consumer else None,
                        check_native_restore=args.check_native_restore)
    except (AssertionError, BadZipFile, KeyError, OSError, TypeError, ValueError, SdkError,
            subprocess.SubprocessError) as error:
        parser.exit(1, f"Retained opening replay failed: {error}\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
