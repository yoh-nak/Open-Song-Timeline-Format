# SPDX-License-Identifier: MIT
"""Verify the installed C ABI and offline PCM from an extracted acceptance bundle."""

from argparse import ArgumentParser
import json
from pathlib import Path
import platform
import subprocess
import sys

from adoption_bundle_inventory import check_inventory

ROOT = Path(__file__).resolve().parents[2]
CONSUMER = Path("consumer")


def replay(root):
    files = check_inventory(root)
    receipt = json.loads((root / "portable-dsp-install.json").read_bytes())
    if receipt["os"] != platform.system() or receipt["architecture"] != platform.machine():
        raise ValueError("The installed library targets a different OS or architecture.")
    library = receipt["library"]
    if library not in files or not library.startswith("install/"):
        raise ValueError("The receipt must identify a library in the verified installation.")
    expected = json.loads((root / "expected-native.json").read_bytes())
    if any(expected[key] != receipt[key] for key in ("abiVersion", "librarySha256")):
        raise ValueError("The installation receipt and reviewed ABI or library identity differ.")
    inventory = json.loads(subprocess.check_output(
        [sys.executable, "-B", str(CONSUMER / "test_portable_dsp_exports.py"),
         library, "install/include/portable_dsp/c_api.h", "--inventory-json"], cwd=root, timeout=30,
    ))
    if "inventory" in expected and inventory != expected["inventory"]:
        raise ValueError("The installed symbols or capability IDs differ from the reviewed runtime inventory.")
    report = json.loads(subprocess.check_output(
        [sys.executable, "-B", str(CONSUMER / "check_adoption_native.py"),
         library, "fixtures/adoption-vectors.json", "--sidechain"], cwd=root, timeout=30,
    ))
    keys = ("abiVersion", "librarySha256", "scope", "capabilities", "cases", "sidechainCases")
    if any(report[key] != expected[key] for key in keys):
        raise ValueError("The installed C ABI did not reproduce the reviewed PCM and refusal results.")
    exports = [f"Loaded all {len(inventory['symbols'])} public Portable DSP C symbols from the installed library.",
               f"Enumerated {len(inventory['capabilityIds'])} unique Portable DSP C capability IDs."]
    return {"filesVerified": len(files), "exports": exports, "inventory": inventory, "native": report}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.parse_args()
    try:
        print(json.dumps(replay(ROOT), indent=2))
    except (KeyError, OSError, ValueError, subprocess.SubprocessError) as error:
        parser.exit(1, f"Portable DSP replay failed: {error}\n")


if __name__ == "__main__":
    main()
