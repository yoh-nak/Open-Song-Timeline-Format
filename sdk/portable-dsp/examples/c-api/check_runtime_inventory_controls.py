# SPDX-License-Identifier: MIT
"""Check real loader outcomes for a compatible binary and bounded refusal fixtures."""

import argparse
import json
from pathlib import Path
import platform

from portable_dsp_runtime_inventory import check_runtime


PROCESSOR = "mono-sidechain-compressor"
EXPECTED = {
    "olderAbi": (0, "native-abi-version-mismatch", PROCESSOR, "/nativeRuntime/abiVersion"),
    "newerAbi": (2, "native-abi-version-mismatch", PROCESSOR, "/nativeRuntime/abiVersion"),
    "missingCapability": (1, "native-capability-missing", "compressor-sidechain", "/nativeRuntime/capabilityIds"),
    "missingExport": (1, "native-export-missing", "portable_dsp_c_compressor_process_sidechain", "/nativeRuntime"),
    "duplicateCapability": (1, "native-runtime-inquiry-failed", PROCESSOR, "/nativeRuntime/capabilityIds"),
}


def replay(library, controls):
    positive = {processor: check_runtime(library, processor) for processor in ("gain-filter-delay", PROCESSOR)}
    if any(row["status"] != "available" or row["abiVersion"] != 1 or row["findings"] for row in positive.values()):
        raise ValueError(f"The intended reference library did not satisfy both inquiries: {positive}")
    results = {}
    identities = {positive[PROCESSOR]["libraryIdentity"]["sha256"]}
    for name, path in zip(EXPECTED, controls, strict=True):
        result = check_runtime(path, PROCESSOR)
        findings = result["findings"]
        if result["status"] != "blocked" or len(findings) != 1:
            raise ValueError(f"{name} should be blocked with exactly one finding: {findings}")
        finding, = findings
        observed = (result["abiVersion"], finding["code"], finding["targetId"], finding["pointer"])
        if observed != EXPECTED[name]:
            raise ValueError(f"{name} returned unexpected diagnostic coordinates: {observed}")
        digest = result["libraryIdentity"]["sha256"]
        if digest in identities:
            raise ValueError(f"{name} must come from its own independently loadable binary.")
        identities.add(digest)
        results[name] = result
    return {"format": "OSTF-Native-Runtime-Inventory-Controls-1", "status": "verified",
            "environment": {"os": platform.system(), "architecture": platform.machine()},
            "referenceInquiries": positive, "refusalControls": results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("older", type=Path)
    parser.add_argument("newer", type=Path)
    parser.add_argument("missing_capability", type=Path)
    parser.add_argument("missing_export", type=Path)
    parser.add_argument("duplicate_capability", type=Path)
    args = parser.parse_args()
    try:
        result = replay(args.library, (args.older, args.newer, args.missing_capability,
                                       args.missing_export, args.duplicate_capability))
    except (KeyError, OSError, TypeError, ValueError) as error:
        result = {"status": "refused", "cause": str(error)}
    print(json.dumps(result, indent=2))
    return int(result["status"] != "verified")


if __name__ == "__main__":
    raise SystemExit(main())
