# SPDX-License-Identifier: MIT
"""Check a staged Windows x64 Package C ABI acceptance capture."""

from argparse import ArgumentParser
import json
import os
from pathlib import Path
import platform
import subprocess
import sysconfig

from adoption_bundle_inventory import file_identity


def machine_architecture():
    architecture = platform.machine()
    if not architecture and os.name == "nt":
        interpreter = sysconfig.get_platform()
        return {"win-amd64": "AMD64", "win-arm64": "ARM64", "win32": "x86"}.get(interpreter, "")
    return architecture


def replay(scope, *, execute=False, require_overlap=False):
    inventory = json.loads((scope / "inventory.json").read_bytes())
    if inventory["format"] != "OSTF-PackageCReplayInventory-1" or (
        inventory["platform"], inventory["abiVersion"]
    ) != ("Windows-x64", 1):
        raise ValueError("Unsupported package C acceptance inventory.")
    files = inventory["files"]
    if {path.relative_to(scope).as_posix() for path in scope.rglob("*") if path.is_file()} != (
        files.keys() | {"inventory.json"}
    ):
        raise ValueError("Unexpected files in package C acceptance evidence.")
    for name, identity in files.items():
        file = scope / name
        if (Path(name).as_posix() != name or not file.resolve(strict=True).is_relative_to(scope)
                or file.is_symlink() or file_identity(file) != identity):
            raise ValueError(f"Package C acceptance input differs: {name}")
    result = {"abiVersion": 1, "platform": inventory["platform"], "status": "not-run"}
    if not execute:
        return result
    if os.name != "nt" or machine_architecture().lower() not in {"amd64", "x86_64"}:
        raise ValueError("Package C acceptance execution requires Windows x64.")

    return {**result, **check_consumer(scope / "bin/check_ostfp_package_c.exe", scope / "fixtures",
                                       require_overlap=require_overlap)}


def check_consumer(program, fixtures, *, require_overlap=False):
    program = program.resolve(strict=True)
    fixtures = fixtures.resolve(strict=True)
    preset = fixtures / "external-preset.bin"
    audio = fixtures / "external-audio.wav"
    archive = fixtures / "required-assets.ostfp"
    original = file_identity(archive)
    expected = json.loads((fixtures / "report.json").read_bytes())["requiredAssetsPreflight"]
    cases = {
        "authorized": ("required-preset", preset, "required-audio", audio),
        "missingAudio": ("required-preset", preset),
        "wrongAudio": ("required-preset", preset, "required-audio", preset),
        "missingBoth": (),
        "wrongBatch": ("required-audio", preset, "undeclared", audio, "required-preset", audio),
    }
    if expected.keys() != cases.keys():
        raise ValueError("Package C acceptance report must contain all five shared cases.")

    def run(project, *assets, overlap=False):
        return subprocess.run(
            [program, project, *(("--check-overlap",) if overlap else ()), "--external-assets", *assets],
            cwd=program.parent, capture_output=True, timeout=30,
        )

    overlap_controls = 0
    for name, assets in cases.items():
        case = expected[name]
        match = run(archive, *assets)
        if match.returncode != 0:
            raise ValueError(f"Package C case failed: {name}: {match.stderr.decode(errors='replace')[:400]}")
        findings = [
            {key: item[key] for key in ("code", "targetId", "pointer", "cause")}
            for item in case["findings"] if item["code"].startswith("SDK.")
        ]
        if json.loads(match.stdout) != {
            "originalIdentity": original, "findings": findings, "unresolvedOptionalAssetIds": [],
        } or case["originalIdentity"] != original:
            raise ValueError(f"Package C diagnostics differ: {name}")
        if require_overlap and name in {"missingBoth", "authorized"}:
            overlap = run(archive, *assets, overlap=True)
            if overlap.returncode or overlap.stdout != match.stdout:
                raise ValueError(f"Package C overlap control failed: {name}: "
                                 f"{overlap.stderr.decode(errors='replace')[:400]}")
            overlap_controls += 1
    handoff = fixtures / "handoff.ostfp"
    optional = run(handoff)
    if optional.returncode or json.loads(optional.stdout) != {
        "originalIdentity": file_identity(handoff), "findings": [], "unresolvedOptionalAssetIds": ["optional-preset"],
    }:
        raise ValueError("Package C optional asset control differs.")
    duplicate = run(archive, "required-preset", preset, "required-preset", preset)
    if duplicate.returncode != 1 or duplicate.stdout or duplicate.stderr.strip() != b"SDK.INVALID_ARGUMENT":
        raise ValueError("Package C duplicate asset control differs.")
    result = {"status": "matched", "cases": len(cases), "controls": 2}
    if require_overlap:
        result["overlapControls"] = overlap_controls
    return result


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("scope", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--execute", action="store_true", help="Run the bundled Windows x64 executable.")
    mode.add_argument("--consumer", type=Path, help="Compare a locally built consumer against a fixture directory.")
    parser.add_argument("--require-overlap-controls", action="store_true",
                        help="Require overlap rejection with zero and two supplied assets.")
    args = parser.parse_args()
    if args.require_overlap_controls and not (args.consumer or args.execute):
        parser.error("--require-overlap-controls requires a consumer execution")
    try:
        if args.consumer:
            result = check_consumer(args.consumer, args.scope, require_overlap=args.require_overlap_controls)
            fixture_names = ("required-assets.ostfp", "handoff.ostfp", "external-preset.bin", "external-audio.wav")
            print(json.dumps({**result, "abiVersion": 1, "platform": platform.system(),
                              "architecture": machine_architecture(), "consumer": file_identity(args.consumer),
                              "fixtures": {name: file_identity(args.scope / name) for name in fixture_names}}))
        else:
            print(json.dumps(replay(args.scope.resolve(strict=True), execute=args.execute,
                                    require_overlap=args.require_overlap_controls)))
    except (KeyError, OSError, TypeError, ValueError, subprocess.SubprocessError) as error:
        parser.exit(1, f"Package C replay failed: {error}\n")
