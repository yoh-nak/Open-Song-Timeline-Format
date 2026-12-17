# SPDX-License-Identifier: MIT
"""Reopen one pinned OSTFP in a fresh CLAP reference host after preset recovery."""

from argparse import ArgumentParser
import json
from math import isfinite
from pathlib import Path
from struct import iter_unpack

from ostf_sdk import SDK_VERSION, SdkError, inspect_edition_ostfp
from prepare_restored_sidechain_callback import FRAMES, PORT, RATE
from receive_ostfp_sidechain import LIMITS, audition_clap, bounded_file, check_archive_pin, identity, prepare, read_reviewed_preset

ASSET = "reviewed-preset"
ROUTE = "detector"
TOLERANCE = 2 ** -22


def check_refusal(archive, pin, supplied, code, pointer):
    try:
        prepare(archive, ROUTE, PORT, 2, RATE, FRAMES, expected_sha256=pin,
                external_assets=supplied, preset_asset_id=ASSET)
    except SdkError as error:
        if (error.diagnostic.code, error.pointer) != (code, pointer):
            raise ValueError(f"Expected {code} at {pointer}, got {error.diagnostic.code} at {error.pointer}.") from error
        target = getattr(error, "asset_id", None)
        if pointer.startswith("/externalAssets/") and target != ASSET:
            raise ValueError("The refusal must identify the required preset.") from error
        return {"code": code, "pointer": pointer, **({"assetId": target} if target is not None else {})}
    raise ValueError(f"Expected the receiver to refuse with {code}.")


def compare_reference(actual, expected):
    if len(actual) != FRAMES * 8 or len(expected) != len(actual):
        raise ValueError("Expected a full second of stereo Float32 PCM.")
    pairs = zip(iter_unpack("<f", actual), iter_unpack("<f", expected), strict=True)
    maximum = 0.0
    for (sample,), (reference,) in pairs:
        if not isfinite(sample) or not isfinite(reference):
            raise ValueError("Reference or reproduced PCM contains a nonfinite sample.")
        maximum = max(maximum, abs(sample - reference))
    if maximum > TOLERANCE:
        raise ValueError("Reopened output differs from the supplied reference PCM.")
    return {"byteEqual": actual == expected, "maxAbsoluteError": maximum, "tolerance": TOLERANCE}


def verify_saved_members(reviewed_source, saved, preset):
    assets = {ASSET: preset}
    reference = inspect_edition_ostfp(reviewed_source, LIMITS, external_assets=assets)
    reopened = inspect_edition_ostfp(saved, LIMITS, external_assets=assets)
    if (set(reference.member_paths) != set(reopened.member_paths)
            or any(reference.read_member(path).identify() != reopened.read_member(path).identify()
                   for path in reference.member_paths)):
        raise ValueError("The saved OSTFP changed members from the reviewed source.")


def replay(host, module, directory, authorized_preset, saved_archive=None, expected_saved_sha256=None,
           *, verify_reset=False):
    if (saved_archive is None) != (expected_saved_sha256 is None):
        raise ValueError("A saved OSTFP and its reviewed SHA-256 must be supplied together.")
    archive_path = directory / "source.ostfp"
    reviewed_source = bounded_file(archive_path, LIMITS.max_archive_bytes)
    archive = reviewed_source
    receipt = json.loads(bounded_file(directory / "receipt.json", 65536))
    expected = bounded_file(directory / "reference.f32le", FRAMES * 8)
    archive_id = identity(archive)
    if receipt["archive"] != archive_id or receipt["referencePcm"] != identity(expected):
        raise ValueError("The archive or PCM disagrees with its preparation receipt.")
    if saved_archive is not None:
        archive_path = saved_archive
        archive = bounded_file(archive_path, LIMITS.max_archive_bytes)
        check_archive_pin(archive, expected_saved_sha256)
        archive_id = identity(archive)
    pin = archive_id["sha256"]
    _, preset = read_reviewed_preset(archive, pin, (ASSET, authorized_preset))
    if not preset or receipt["verifiedPreset"]["identity"] != identity(preset):
        raise ValueError("The selected preset differs from the preparation receipt.")
    if saved_archive is not None:
        verify_saved_members(reviewed_source, archive, preset)
    corrupt_preset = bytes([preset[0] ^ 1]) + preset[1:]
    stale_pin = ("1" if pin[0] == "0" else "0") + pin[1:]
    refusals = {
        "missing": check_refusal(archive, pin, None, "SDK.UNRESOLVED_RESOURCE", "/externalAssets/0"),
        "wrongBytes": check_refusal(archive, pin, {ASSET: corrupt_preset}, "SDK.STALE_ARTIFACT", "/externalAssets/0/sha256"),
        "staleArchive": check_refusal(archive, stale_pin, {ASSET: preset}, "RECEIVER.STALE_ARCHIVE", "/archive"),
    }
    replays = {}
    first = None
    for block_frames in (256, 509):
        report, state, program, detector = prepare(
            archive, ROUTE, PORT, 2, RATE, FRAMES, expected_sha256=pin,
            external_assets={ASSET: preset}, preset_asset_id=ASSET,
        )
        for field in ("archive", "clock", "verifiedPreset", "connection", "port", "program", "detector"):
            expected_field = archive_id if field == "archive" else receipt[field]
            if json.dumps(report[field], sort_keys=True) != json.dumps(expected_field, sort_keys=True):
                raise ValueError(f"Reopened source disagrees with the preparation receipt at {field}.")
        pcm, _, restoration = audition_clap(report, state, program, detector, PORT, (host, module), block_frames,
                                           verify_reset=verify_reset)
        if first is not None and first != pcm:
            raise ValueError("Changing block partition changed the reopened PCM.")
        replays[str(block_frames)] = {**compare_reference(pcm, expected), "pcm": identity(pcm), "state": restoration}
        first = pcm
    if (bounded_file(archive_path, LIMITS.max_archive_bytes) != archive
            or bounded_file(directory / "source.ostfp", LIMITS.max_archive_bytes) != reviewed_source):
        raise ValueError("The original OSTFP changed while testing recovery.")
    return {"scope": "reference-clap-offline-reauthorization", "sdkVersion": SDK_VERSION,
            "archive": archive_id, "sourceReferencePcm": identity(expected), "refusals": refusals,
            "verifiedPreset": report["verifiedPreset"], "replays": replays,
            **({"reviewedSource": receipt["archive"], "memberIdentity": "matched"}
               if saved_archive is not None else {})}


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("host", "module", "directory", "authorized_preset"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--saved-archive", type=Path)
    parser.add_argument("--expected-saved-sha256")
    parser.add_argument("--verify-reset", action="store_true",
                        help="Compare warmed output with and without an explicit processor reset.")
    try:
        print(json.dumps(replay(**vars(parser.parse_args())), indent=2, allow_nan=False))
    except SdkError as error:
        parser.exit(1, json.dumps({"code": error.diagnostic.code, "pointer": error.pointer,
                                   "cause": error.diagnostic.message}) + "\n")
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not replay the recovered CLAP sidechain: {error}\n")


if __name__ == "__main__":
    main()
