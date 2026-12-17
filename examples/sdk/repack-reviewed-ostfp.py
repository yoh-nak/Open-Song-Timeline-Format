# SPDX-License-Identifier: MIT
"""Save a new OSTFP from verified members and keep external asset authorization local."""

from argparse import ArgumentParser
from io import BytesIO
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile, ZipInfo

from ostf_sdk import SdkError, inspect_edition_ostfp, preflight_edition_ostfp
from ostfp_handoff_preview import LIMITS
from preset_map_inputs import read_bounded
from retained_playback_host import PlaybackRefused, byte_identity, refuse


def repack(source, external_assets):
    before = preflight_edition_ostfp(source, LIMITS, external_assets=external_assets)
    if before["operations"]["read"]["status"] != "ready":
        raise PlaybackRefused({"code": "HANDOFF_READ_BLOCKED", "assessment": before})
    project = inspect_edition_ostfp(source, LIMITS, external_assets=external_assets)
    members = {path: project.read_member(path).copy_bytes() for path in project.member_paths}
    buffer = BytesIO()
    with ZipFile(buffer, "w", allowZip64=False) as package:
        for name, data in members.items():
            compression = ZIP_STORED if name == "mimetype" else ZIP_DEFLATED
            member = ZipInfo(name)
            member.create_system = 0
            package.writestr(member, data, compress_type=compression)
    output = buffer.getvalue()
    after = preflight_edition_ostfp(output, LIMITS, external_assets=external_assets)
    if after != {**before, "originalIdentity": byte_identity(output)}:
        refuse("HANDOFF_REPACK_MISMATCH", "output", "", "The rebuilt ZIP changed the opening assessment.")
    reopened = inspect_edition_ostfp(output, LIMITS, external_assets=external_assets)
    if (set(reopened.member_paths) != members.keys()
            or any(reopened.read_member(name).copy_bytes() != data for name, data in members.items())):
        refuse("HANDOFF_REPACK_MISMATCH", "output", "", "The rebuilt ZIP changed member bytes.")
    return output, {"sourceIdentity": before["originalIdentity"], "opening": after,
                    "members": {name: byte_identity(data) for name, data in members.items()}}


def check_native_opening(program, directory, archive_bytes, assets, opening):
    with TemporaryDirectory(prefix="ostfp-native-review-", dir=directory) as staging:
        root = Path(staging)
        archive = root / "reviewed.ostfp"
        archive.write_bytes(archive_bytes)
        pin = opening["originalIdentity"]["sha256"]
        command = [program.resolve(), archive, "--opening", "--expected-archive-sha256", pin, "--external-assets"]
        for index, (name, content) in enumerate(assets.items()):
            path = root / f"asset-{index}"
            path.write_bytes(content)
            command.extend((name, path))
        try:
            result = subprocess.run(command, cwd=command[0].parent, capture_output=True, timeout=30)
            native = json.loads(result.stdout)
        except (OSError, ValueError, subprocess.TimeoutExpired):
            refuse("HANDOFF_NATIVE_REVIEW_FAILED", "native-reader", "",
                   "The native consumer did not return a usable opening report.")
    if not isinstance(native, dict) or result.returncode or native.get("packageAbiVersion") != 1:
        raise PlaybackRefused({"code": "HANDOFF_NATIVE_REVIEW_FAILED", "nativeOpening": native})
    if (native.get("originalIdentity") != opening["originalIdentity"]
            or native.get("declaredVersions") != opening["declaredVersions"]
            or native.get("verifiedExternalAssets", []) != opening.get("verifiedExternalAssets", [])
            or native.get("unresolvedOptionalAssetIds", []) != opening.get("unresolvedOptionalAssetIds", [])):
        refuse("HANDOFF_REPACK_MISMATCH", "native-reader", "",
               "The native assessment differs in archive identity, format versions or assets.")
    operations = native.get("operations")
    read = operations.get("read") if isinstance(operations, dict) else None
    if not isinstance(read, dict) or not isinstance(native.get("findings"), list):
        refuse("HANDOFF_NATIVE_REVIEW_FAILED", "native-reader", "",
               "The native consumer omitted the read decision or findings.")
    if native.get("findings") or (read["status"] != "ready" and read != {
        "status": "requires-check", "reason": "edition-companion-validation-required",
    }):
        raise PlaybackRefused({"code": "HANDOFF_NATIVE_READ_BLOCKED", "nativeOpening": native})
    return native


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path, help="New output OSTFP")
    parser.add_argument("--expected-archive-sha256", required=True)
    parser.add_argument("--native-reader", type=Path, help="Optional local Package C reference consumer")
    parser.add_argument("--external-asset", nargs=2, action="append", default=[], metavar=("ID", "FILE"))
    args = parser.parse_args()
    if re.fullmatch(r"[a-f0-9]{64}", args.expected_archive_sha256) is None:
        parser.error("Expected a lowercase archive SHA-256.")
    if len({name for name, _ in args.external_asset}) != len(args.external_asset):
        parser.error("Supply each external asset ID once.")
    try:
        source = read_bounded(args.source, LIMITS.max_archive_bytes)
        if byte_identity(source)["sha256"] != args.expected_archive_sha256:
            refuse("SDK.STALE_ARTIFACT", "archive", "/originalIdentity/sha256",
                   "The selected source OSTFP differs from the approved bytes.")
        if len(args.external_asset) > LIMITS.max_members:
            refuse("SDK.RESOURCE_LIMIT", "archive", "/externalAssets", "Too many supplied external assets.")
        assets = {}
        remaining = LIMITS.max_expanded_bytes
        for name, path in args.external_asset:
            assets[name] = read_bounded(Path(path), remaining)
            remaining -= len(assets[name])
        output, report = repack(source, assets)
        if args.native_reader is not None:
            report["nativeOpening"] = check_native_opening(
                args.native_reader, args.output.parent, output, assets, report["opening"])
        # Exclusive creation keeps an earlier destination intact on either platform.
        destination = args.output.open("xb")
        try:
            with destination:
                destination.write(output)
        except OSError:
            args.output.unlink(missing_ok=True)
            raise
        print(json.dumps(report))
    except PlaybackRefused as error:
        parser.exit(1, json.dumps(error.report) + "\n")
    except SdkError as error:
        parser.exit(1, json.dumps({"code": error.diagnostic.code, "pointer": error.pointer,
                                   "cause": str(error)}) + "\n")
    except OSError as error:
        parser.exit(1, json.dumps({"code": "HANDOFF_SAVE_FAILED", "cause": str(error)}) + "\n")


if __name__ == "__main__":
    main()
