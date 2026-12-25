#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Bundle a Portable DSP installation with the offline C ABI acceptance examples."""

from argparse import ArgumentParser
import json
from pathlib import Path
import platform
import subprocess
import sys

from package_adoption_acceptance import json_bytes, read_relative
from package_source import ROOT, sha, write_verified_source_zip


STEM = "Portable-DSP-C-ABI-Acceptance"
EXAMPLE = "sdk/portable-dsp/examples/c-api"
CONSUMER = (
    "pitch_worker.c", "test_pitch_c.c",
    "CMakeLists.txt", "main.c", "compressor_preflight.c", "prepared_chain_check.h",
    "runtime_inventory_control.c", "check_runtime_inventory_controls.py",
    "portable_dsp_runtime_inventory.py", "check_wasapi_observation.py", "check_adoption_native.py",
    "test_portable_dsp_exports.py", "portable_dsp_native.py", "portable_dsp_gain.py", "portable_dsp_delay.py",
    "portable_dsp_biquad.py", "portable_dsp_compressor.py", "test_portable_dsp_compressor.py",
)
LIBRARY_NAMES = {"portable_dsp_c.dll", "libportable_dsp_c.so", "libportable_dsp_c.dylib",
                 "libportable_dsp_c.dll"}

README = """# Portable DSP C ABI acceptance

This bundle contains one installed library build, its C header, CMake and pkg-config
metadata, and offline acceptance fixtures. portable-dsp-install.json identifies the
OS, architecture and shared library. Use the matching platform runtime.

From the extracted directory, run with Python 3.11 or newer:

    python -B examples/sdk/replay-portable-dsp-acceptance.py

The gain/delay and filter examples use the same input and expected samples as the
SDK adoption fixtures. The two OSTFP files show their graph definitions. The third
case processes stereo program material with a separate mono sidechain. The replay
checks Float32 samples at 44.1 and 48 kHz, block partitioning, reset, and refusal of
oversized or aliased buffers. These checks use the installed C ABI.

Run the compressor timing test with LIBRARY set to the installed shared library:

    python -B consumer/test_portable_dsp_compressor.py LIBRARY

The test checks an analytic sidechain envelope at 44.1, 48 and 96 kHz and
requires byte-identical output across block partitions within each sample rate.

With CMake 3.20 or newer and a C compiler, build the detached C consumer and loader
refusal controls. Replace INSTALL and BUILD with absolute paths. Use the install
directory inside this bundle and a new build directory outside it.

    cmake -S consumer -B BUILD -DCMAKE_PREFIX_PATH=INSTALL -DCMAKE_BUILD_TYPE=Release -DPORTABLE_DSP_CHECK_RUNTIME_INVENTORY=ON
    cmake --build BUILD --config Release
    ctest --test-dir BUILD -C Release --output-on-failure

The separate package-probe CMake project checks that the relocated targets point
inside the installed prefix.
"""


def package(prefix, library, output):
    prefix = prefix.resolve(strict=True)
    library = library.resolve(strict=True)
    library_path = library.relative_to(prefix).as_posix()
    if library.name not in LIBRARY_NAMES:
        raise ValueError("Expected the installed shared Portable DSP C ABI library.")
    members = {}
    for path in sorted(prefix.rglob("*")):
        relative = path.relative_to(prefix).as_posix()
        if path.is_symlink():
            raise ValueError(f"Use an installation containing regular files: {relative}")
        if path.is_file():
            if (path.suffix not in {".h", ".hpp", ".dll", ".so", ".dylib", ".lib", ".a", ".cmake", ".pc"}
                    and relative not in {"share/portable-dsp/LICENSE", "share/portable-dsp/FEATURES.tsv",
                                         "share/portable-dsp/loudness-v1.json"}):
                raise ValueError(f"Unexpected file in the installed Portable DSP prefix: {relative}")
            members["install/" + relative] = read_relative(prefix, relative)
    header = prefix / "include/portable_dsp/c_api.h"
    if not header.is_file() or not any(name.endswith("/PortableDSPConfig.cmake") for name in members):
        raise ValueError("The installed prefix must include the public C header and CMake package.")
    fixture = "examples/sdk/adoption-vectors.json"
    args = [sys.executable, "-B", str(ROOT / EXAMPLE / "check_adoption_native.py"),
            str(library), str(ROOT / fixture), "--sidechain"]
    result = json.loads(subprocess.check_output(args, timeout=30))
    result["inventory"] = json.loads(subprocess.check_output(
        [sys.executable, "-B", str(ROOT / EXAMPLE / "test_portable_dsp_exports.py"),
         str(library), str(header), "--inventory-json"], timeout=30,
    ))
    binary = "install/" + library_path
    if result["librarySha256"] != sha(members[binary]):
        raise ValueError("The installed library changed while the fixtures were running.")
    for name in CONSUMER:
        members["consumer/" + name] = read_relative(ROOT, EXAMPLE + "/" + name)
    shared_fixture = "common/prepared_chain_fixture.h"
    members[shared_fixture] = read_relative(ROOT, "sdk/portable-dsp/examples/" + shared_fixture)
    for relative in ("LICENSE", "LICENSE-CODE", "examples/sdk/adoption_bundle_inventory.py",
                     "examples/sdk/replay-portable-dsp-acceptance.py"):
        members[relative] = read_relative(ROOT, relative)
    for name in ("adoption-vectors.json", "serial-delay.ostfp", "serial-biquad.ostfp"):
        members["fixtures/" + name] = read_relative(ROOT, "examples/sdk/" + name)
    members["package-probe/CMakeLists.txt"] = read_relative(ROOT, "sdk/portable-dsp/tests/cmake-package/CMakeLists.txt")
    members["expected-native.json"] = json_bytes(result)
    members["portable-dsp-install.json"] = json_bytes({
        "os": platform.system(), "architecture": platform.machine(), "library": binary,
        "abiVersion": result["abiVersion"], "librarySha256": result["librarySha256"],
    })
    members["README.md"] = README.encode("utf-8")
    members["SHA256SUMS.txt"] = "".join(f"{sha(data)}  {name}\n" for name, data in sorted(members.items())).encode("utf-8")
    write_verified_source_zip(output, STEM, members, dict.fromkeys(members, 0o100644), sorted(members))
    return {"filename": output.name, "files": len(members), "sha256": sha(output.read_bytes()),
            "abiVersion": result["abiVersion"], "librarySha256": result["librarySha256"]}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("prefix", type=Path, help="CMake installation of the Portable DSP C ABI")
    parser.add_argument("library", type=Path, help="Trusted installed Portable DSP shared library inside the prefix")
    parser.add_argument("output", type=Path, help="New ZIP to write")
    args = parser.parse_args()
    try:
        print(json.dumps(package(args.prefix, args.library, args.output), indent=2))
    except (KeyError, OSError, ValueError, subprocess.SubprocessError) as error:
        parser.exit(1, f"Could not package Portable DSP acceptance: {error}\n")


if __name__ == "__main__":
    main()
