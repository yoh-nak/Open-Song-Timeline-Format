# SPDX-License-Identifier: MIT
"""Record the ABI 1 replacement and installed runtime inventory for a released SDK."""

import argparse
import ctypes
import json
from pathlib import Path
import platform
import re
import sys

EXAMPLES = Path(__file__).resolve().parents[1] / "sdk" / "portable-dsp" / "examples" / "c-api"
sys.path.insert(0, str(EXAMPLES))
from check_abi_replacement import check, sha256
from portable_dsp_native import ABI_VERSION, load_library
from test_portable_dsp_exports import read_declarations


def inspect_installation(header, shared_library):
    declared = sorted(read_declarations(header))
    library = load_library(shared_library)
    missing = [name for name in declared if not hasattr(library, name)]
    if missing:
        raise ValueError("Missing Portable DSP C exports: " + ", ".join(missing))
    capability_id = library.portable_dsp_c_capability_id
    capability_id.argtypes = [ctypes.c_size_t]
    capability_id.restype = ctypes.c_char_p
    capabilities = set()
    for index in range(4096):
        value = capability_id(index)
        if value is None:
            break
        name = value.decode("ascii")
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or name in capabilities:
            raise ValueError("Invalid or duplicate Portable DSP C capability: " + name)
        capabilities.add(name)
    else:
        raise ValueError("Portable DSP C capability enumeration did not terminate")
    if not capabilities or capability_id(ctypes.c_size_t(-1).value) is not None:
        raise ValueError("Invalid Portable DSP C capability enumeration bounds")
    return {"abiVersion": ABI_VERSION, "headerSha256": sha256(header),
            "exports": declared, "capabilities": sorted(capabilities)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("consumer", type=Path)
    parser.add_argument("previous_library", type=Path)
    parser.add_argument("candidate_library", type=Path)
    parser.add_argument("previous_header", type=Path)
    parser.add_argument("candidate_header", type=Path)
    parser.add_argument("release_receipt", type=Path)
    parser.add_argument("candidate_commit")
    args = parser.parse_args()
    release = json.loads(args.release_receipt.read_bytes())
    for commit in (release["sourceCommit"], args.candidate_commit):
        if not re.fullmatch(r"(?:[a-f0-9]{40}|[a-f0-9]{64})", commit):
            parser.error("Both source commits must be resolved Git object IDs")
    previous = inspect_installation(args.previous_header, args.previous_library)
    candidate = inspect_installation(args.candidate_header, args.candidate_library)
    for kind in ("exports", "capabilities"):
        missing = set(previous[kind]) - set(candidate[kind])
        if missing:
            raise ValueError("Candidate removed released C ABI " + kind + ": " + ", ".join(sorted(missing)))
    replacement = check(args.consumer.resolve(strict=True), args.previous_library.resolve(strict=True),
                        args.candidate_library.resolve(strict=True), allow_identical_library=True)
    print(json.dumps({
        "reportVersion": 1, "releasedSdkVersion": release["sdkVersion"], "releasedSourceCommit": release["sourceCommit"],
        "candidateSourceCommit": args.candidate_commit, "platform": sys.platform, "machine": platform.machine(),
        "released": previous, "candidate": candidate, "replacement": replacement,
    }, indent=2))


if __name__ == "__main__":
    main()
