# SPDX-License-Identifier: MIT
"""Run one previously linked C consumer against two ABI 1 shared libraries."""

import argparse
from contextlib import contextmanager
import ctypes
from hashlib import file_digest
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory


def sha256(path):
    with path.open("rb") as file:
        return file_digest(file, "sha256").hexdigest()


@contextmanager
def loader_environment():
    if sys.platform != "win32":
        env = {key: value for key, value in os.environ.items() if not key.startswith(("DYLD_", "LD_"))}
        yield {**env, "LC_ALL": "C"}
        return
    root = Path(os.environ["SystemRoot"])
    # The isolated consumer directory supplies the DLL. SDK directories do not enter PATH.
    env = {**os.environ, "PATH": os.pathsep.join((str(root / "System32"), str(root)))}
    set_error_mode = ctypes.windll.kernel32.SetErrorMode
    prior_mode = set_error_mode(0x0001 | 0x0002 | 0x8000)
    try:
        yield env
    finally:
        set_error_mode(prior_mode)


def missing_runtime(result, library_name):
    if sys.platform == "win32":
        return (result.returncode & 0xFFFFFFFF) == 0xC0000135
    marker = b"Library not loaded:" if sys.platform == "darwin" else b"error while loading shared libraries:"
    # Require the loader to name this library, rather than an unrelated missing dependency.
    return result.returncode != 0 and any(
        marker in line and os.fsencode(library_name) in line for line in result.stderr.splitlines()
    )


def check(executable, previous, replacement, *, stage_replacement_as_imported=False, allow_identical_library=False):
    if sys.platform not in ("win32", "darwin", "linux"):
        raise ValueError("This replay supports Windows, macOS and Linux loaders")
    identity = {"consumerSha256": sha256(executable), "previousSha256": sha256(previous),
                "replacementSha256": sha256(replacement)}
    normalize_name = str.casefold if sys.platform == "win32" else str
    if stage_replacement_as_imported and sys.platform != "win32":
        raise ValueError("Staging under the imported DLL name is only supported on Windows")
    renamed = normalize_name(previous.name) != normalize_name(replacement.name)
    if renamed and not stage_replacement_as_imported:
        raise ValueError("Use shared libraries with the same imported filename")
    if normalize_name(executable.name) == normalize_name(previous.name):
        raise ValueError("The executable and library filenames must differ")
    same_library = identity["previousSha256"] == identity["replacementSha256"]
    if same_library and not allow_identical_library:
        raise ValueError("The historical and replacement libraries must have different bytes")

    with loader_environment() as env, TemporaryDirectory(prefix="portable-dsp-abi-swap-") as directory:
        folder = Path(directory)
        consumer = folder / executable.name
        runtime = folder / previous.name
        shutil.copy(executable, consumer)

        def run():
            return subprocess.run([str(consumer)], cwd=folder, env=env, timeout=15, capture_output=True)

        missing = run()
        if not missing_runtime(missing, runtime.name):
            raise RuntimeError(
                f"Expected the loader to reject missing {runtime.name}, "
                f"got status {missing.returncode} and stderr {missing.stderr!r}"
            )
        shutil.copyfile(previous, runtime)
        old = run()
        old.check_returncode()
        if sha256(runtime) != identity["previousSha256"]:
            raise RuntimeError("The staged historical library changed during the run")
        with TemporaryDirectory(dir=folder) as swap_directory:
            staged_replacement = Path(swap_directory) / runtime.name
            shutil.copyfile(replacement, staged_replacement)
            staged_replacement.replace(runtime)
        current = run()
        current.check_returncode()
        if not old.stdout or old.stdout != current.stdout or old.stderr != current.stderr:
            raise ValueError("The replacement changed the historical consumer's output")
        if sha256(consumer) != identity["consumerSha256"] or sha256(runtime) != identity["replacementSha256"]:
            raise RuntimeError("The staged consumer or replacement library changed during the run")

    if renamed:
        identity["importedDllName"] = previous.name
        identity["replacementFileName"] = replacement.name
    if allow_identical_library:
        identity["sameLibraryBytes"] = same_library
    return {**identity, "stdout": current.stdout.decode("utf-8").strip()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("consumer", type=Path)
    parser.add_argument("previous", type=Path)
    parser.add_argument("replacement", type=Path)
    parser.add_argument("--stage-replacement-as-imported", action="store_true",
                        help="On Windows, copy a differently named replacement DLL under the client's imported name")
    parser.add_argument("--allow-identical-library", action="store_true",
                        help="Accept an unchanged candidate library and record whether its bytes match")
    args = parser.parse_args()
    paths = (path.resolve(strict=True) for path in (args.consumer, args.previous, args.replacement))
    print(json.dumps(check(*paths, stage_replacement_as_imported=args.stage_replacement_as_imported,
                           allow_identical_library=args.allow_identical_library), indent=2))


if __name__ == "__main__":
    main()
