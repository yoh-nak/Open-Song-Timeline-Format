#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Replay a Portable DSP acceptance ZIP and build its C consumer after relocation."""

from argparse import ArgumentParser
from hashlib import file_digest
import json
from os import fstat
from pathlib import Path, PurePosixPath
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import BadZipFile, ZipFile

from package_portable_dsp_acceptance import STEM


REQUIRED_TESTS = {"portable_dsp_c_example", "portable_dsp_runtime_inventory_controls"}


def run(work, *args):
    result = subprocess.run(list(map(str, args)), cwd=work, capture_output=True, timeout=120)
    if result.returncode:
        details = (result.stderr + result.stdout).decode("utf-8", errors="replace").strip()
        raise ValueError(f"{Path(args[0]).name} failed: {details[-5000:]}")
    return result.stdout


def verify(archive, package_receipt=None):
    with archive.open("rb") as stream:
        identity = {"sha256": file_digest(stream, "sha256").hexdigest(), "byteLength": fstat(stream.fileno()).st_size}
        stream.seek(0)
        with ZipFile(stream) as bundle:
            names = bundle.namelist()
            for name in names:
                path = PurePosixPath(name)
                if (len(path.parts) < 2 or path.parts[0] != STEM or path.as_posix() != name
                        or ".." in path.parts or "\\" in name or ":" in name):
                    raise ValueError(f"Invalid Portable DSP bundle member: {name}")
            if not names or len(set(names)) != len(names):
                raise ValueError("Expected unique files in the Portable DSP bundle.")
            if package_receipt is not None:
                expected = {"filename": archive.name, "files": len(names), "sha256": identity["sha256"]}
                if any(package_receipt[key] != value for key, value in expected.items()):
                    raise ValueError("The ZIP does not match its packaging receipt.")
            replay = verify_extracted(bundle, identity)
            if package_receipt is not None and any(
                replay["nativeReplay"]["native"][key] != package_receipt[key]
                for key in ("abiVersion", "librarySha256")
            ):
                raise ValueError("The replayed runtime does not match its packaging receipt.")
            return replay


def verify_extracted(bundle, identity):
    with TemporaryDirectory(prefix="ostf-portable-dsp-") as directory:
        work = Path(directory)
        relocated = work / "relocated consumer"
        bundle.extractall(relocated)
        consumer = relocated / STEM
        prefix = consumer / "install"
        native = json.loads(run(consumer, sys.executable, "-B", "examples/sdk/replay-portable-dsp-acceptance.py"))
        options = (f"-DCMAKE_PREFIX_PATH={prefix}", "-DCMAKE_FIND_USE_PACKAGE_REGISTRY=OFF",
                   "-DCMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY=OFF", "-DCMAKE_BUILD_TYPE=Release")
        run(work, "cmake", "-S", consumer / "package-probe", "-B", work / "probe",
            *options, "-DEXPECT_C_API=ON", f"-DEXPECTED_INSTALL_PREFIX={prefix}")
        build = work / "build"
        run(work, "cmake", "-S", consumer / "consumer", "-B", build, *options,
            "-DPORTABLE_DSP_CHECK_RUNTIME_INVENTORY=ON", f"-DPython3_EXECUTABLE:FILEPATH={sys.executable}")
        run(work, "cmake", "--build", build, "--config", "Release")
        ctest = ("ctest", "--test-dir", build, "-C", "Release")
        registered = {case["name"] for case in json.loads(run(work, *ctest, "--show-only=json-v1"))["tests"]}
        if missing := REQUIRED_TESTS - registered:
            raise ValueError(f"Missing detached C ABI tests: {', '.join(sorted(missing))}")
        run(work, *ctest, "--no-tests=error", "--output-on-failure")
        install = json.loads((consumer / "portable-dsp-install.json").read_bytes())
        with (consumer / "fixtures/adoption-vectors.json").open("rb") as fixture:
            fixture_digest = file_digest(fixture, "sha256").hexdigest()
        return {"archive": identity, "relocatedPackage": "verified", "nativeReplay": native,
                "platform": {key: install[key] for key in ("os", "architecture")},
                "fixtureSha256": fixture_digest,
                "consumerTests": sorted(registered)}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--package-receipt", type=Path, help="Compare the ZIP and runtime with the producer receipt.")
    parser.add_argument("--source-commit", help="Checkout identity recorded by the runner.")
    args = parser.parse_args()
    try:
        receipt = json.loads(args.package_receipt.read_bytes()) if args.package_receipt else None
        if args.package_receipt and not isinstance(receipt, dict):
            raise ValueError("Expected a packaging receipt object.")
        result = verify(args.archive, receipt)
        if args.source_commit:
            result["sourceCommit"] = args.source_commit
        print(json.dumps(result, indent=2))
    except (BadZipFile, KeyError, OSError, ValueError, subprocess.SubprocessError) as error:
        parser.exit(1, f"Portable DSP ZIP verification failed: {error}\n")


if __name__ == "__main__":
    main()
