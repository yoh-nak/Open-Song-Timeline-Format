# SPDX-License-Identifier: MIT
"""Record Windows scheduler and read events while a specific host process runs."""

from argparse import ArgumentParser, REMAINDER
import ctypes
from hashlib import file_digest
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from uuid import uuid4


def run(command, timeout=30):
    result = subprocess.run(command, capture_output=True, encoding="utf-8", errors="replace",
                            timeout=timeout, creationflags=subprocess.CREATE_NO_WINDOW)
    if result.returncode:
        raise ValueError(f"{Path(command[0]).name} failed ({result.returncode}): "
                         f"{(result.stderr or result.stdout).strip()[-1500:]}")
    return result.stdout


def qpc():
    value = ctypes.c_int64()
    if not ctypes.windll.kernel32.QueryPerformanceCounter(ctypes.byref(value)):
        raise OSError("QueryPerformanceCounter failed.")
    return value.value


def sha256(path):
    with path.open("rb") as source:
        return file_digest(source, "sha256").hexdigest()


def record(host, arguments, decoder, directory, timeout=30):
    """Run one foreground host to completion within a fresh, named WPR recording."""
    capture_id = f"ostf-kernel-{uuid4()}"
    executable_digest = sha256(host)
    profile = Path(__file__).with_name("windows_callback_kernel.wprp").resolve()
    wpr = Path(os.environ["SystemRoot"]) / "System32" / "wpr.exe"
    instance = ["-instancename", "OSTFCallback-" + capture_id[-12:]]
    kernels = directory / "kernel.etl"
    run([wpr, "-start", f"{profile}!OSTFKernel", "-recordtempto", directory, *instance])
    try:
        started = qpc()
        with subprocess.Popen([host, *arguments], stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              encoding="utf-8", errors="replace",
                              creationflags=subprocess.CREATE_NO_WINDOW) as process:
            try:
                stdout, stderr = process.communicate(timeout=timeout)
            except subprocess.TimeoutExpired:
                process.kill()
                process.communicate()
                raise
            finished = qpc()
            if process.returncode:
                raise ValueError(f"Host exited with code {process.returncode}: {(stderr or stdout).strip()[-1500:]}")
        run([wpr, "-stop", kernels, "OSTF host playback", "-skipPdbGen", *instance], timeout=60)
    except BaseException:
        try:
            run([wpr, "-cancel", *instance], timeout=20)
        except (OSError, ValueError, subprocess.SubprocessError):
            pass  # Preserve the original host or recorder failure.
        raise
    if sha256(host) != executable_digest:
        raise ValueError("The host executable changed during the recording.")
    native = json.loads(run([decoder, kernels]))
    if (native.get("format") != "OSTF-Windows-Raw-Kernel-QPC-1"
            or native.get("lostEvents") != 0 or native.get("lostBuffers") != 0):
        raise ValueError("The ETL must decode to raw Windows QPC facts without recorded loss.")
    native["recording"] = {"captureId": capture_id, "processId": process.pid,
                           "hostBinarySha256": executable_digest, "fromQpc": started,
                           "toQpc": finished, "etlSha256": sha256(kernels)}
    return stdout, native


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--scratch", type=Path, required=True,
                        help="Existing directory for temporary ETL and recorder files.")
    parser.add_argument("--timeout", type=int, default=30, choices=range(1, 121), metavar="SECONDS")
    parser.add_argument("decoder", type=Path)
    parser.add_argument("host", type=Path)
    parser.add_argument("arguments", nargs=REMAINDER)
    args = parser.parse_args()
    if os.name != "nt":
        parser.error("Recording requires Windows.")
    try:
        with TemporaryDirectory(prefix="ostf-kernel-playback-", dir=args.scratch.resolve(strict=True)) as temp:
            _, native = record(args.host.resolve(strict=True), args.arguments, args.decoder.resolve(strict=True),
                               Path(temp), args.timeout)
        print(json.dumps(native, indent=2, allow_nan=False))
    except (KeyError, OSError, TypeError, ValueError, subprocess.SubprocessError) as error:
        parser.exit(1, f"Could not record the Windows host: {error}\n")


if __name__ == "__main__":
    main()
