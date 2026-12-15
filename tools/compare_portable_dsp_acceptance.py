#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Compare same-checkout Portable DSP acceptance receipts and their archives."""

from argparse import ArgumentParser
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from zipfile import BadZipFile, ZipFile

from verify_portable_dsp_acceptance import REQUIRED_TESTS, STEM


PLATFORMS = {"linux": "Linux", "macos-15": "Darwin", "windows-2022": "Windows"}
CONTRACT = ("abiVersion", "scope", "capabilities", "cases", "sidechainCases")


def reviewed_contract(report):
    # Keep signed zero and the recorded types distinct in Float32 sample arrays.
    return json.dumps({key: report[key] for key in CONTRACT}, sort_keys=True, allow_nan=False)


def read_runner(path, os_name, commit):
    receipt = json.loads((path / "verification.json").read_text(encoding="utf-8-sig"))
    platform = receipt["platform"]
    if (receipt["sourceCommit"] != commit or platform["os"] != os_name or not platform["architecture"]
            or receipt["relocatedPackage"] != "verified" or not REQUIRED_TESTS <= set(receipt["consumerTests"])):
        raise ValueError(f"{os_name}: checkout, platform or detached test evidence does not match")
    archive = (path / f"{STEM}.zip").read_bytes()
    digest = sha256(archive).hexdigest()
    if receipt["archive"] != {"sha256": digest, "byteLength": len(archive)}:
        raise ValueError(f"{os_name}: archive identity does not match the replay receipt")
    with ZipFile(BytesIO(archive)) as bundle:
        fixture_digest = sha256(bundle.read(f"{STEM}/fixtures/adoption-vectors.json")).hexdigest()
        install = json.loads(bundle.read(f"{STEM}/portable-dsp-install.json"))
        reviewed = json.loads(bundle.read(f"{STEM}/expected-native.json"))
        library_digest = sha256(bundle.read(f"{STEM}/{install['library']}")).hexdigest()
    replay = receipt["nativeReplay"]
    native = replay["native"]
    if (fixture_digest != receipt["fixtureSha256"] or any(platform[key] != install[key] for key in ("os", "architecture"))
            or library_digest != install["librarySha256"] or library_digest != native["librarySha256"]
            or native["abiVersion"] != install["abiVersion"]
            or reviewed_contract(native) != reviewed_contract(reviewed)):
        raise ValueError(f"{os_name}: fixture, runtime or replay results differ from the archive")
    inventory = replay["inventory"]
    if not (inventory == reviewed["inventory"] and inventory["symbols"] and inventory["capabilityIds"] and native["capabilities"]
            and native["cases"] and native["sidechainCases"]):
        raise ValueError(f"{os_name}: incomplete offline ABI evidence")
    contract = {key: native[key] for key in CONTRACT}
    return fixture_digest, inventory, contract, {"platform": platform, "archiveSha256": digest,
                                             "librarySha256": library_digest, "tests": receipt["consumerTests"]}


def compare(root, commit):
    platforms = []
    shared = None
    for suffix, name in PLATFORMS.items():
        fixture, inventory, contract, result = read_runner(root / f"portable-dsp-c-abi-acceptance-{suffix}", name, commit)
        evidence = (fixture, inventory, reviewed_contract(contract))
        if shared is not None and evidence != shared:
            raise ValueError(f"{name}: fixture identity, C exports or offline results disagree across runners")
        shared = evidence
        platforms.append(result)
    fixture, inventory, contract = shared
    return {"sourceCommit": commit, "fixtureSha256": fixture, "inventory": inventory,
            "offlineContract": contract, "runners": platforms}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--source-commit", required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(compare(args.root, args.source_commit), indent=2))
    except (BadZipFile, KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Portable DSP matrix comparison failed: {error}\n")


if __name__ == "__main__":
    main()
