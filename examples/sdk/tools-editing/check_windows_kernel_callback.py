# SPDX-License-Identifier: MIT
"""Capture and independently attribute known scheduler waits and file reads on Windows."""

from argparse import ArgumentParser
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from uuid import uuid4

from check_sidechain_wait_trace import match_windows
from check_windows_wait_etw_control import verify
from normalize_windows_kernel_qpc import normalize, select_raw_kernel


def run(command, timeout=30):
    result = subprocess.run(command, capture_output=True, encoding="utf-8", errors="replace",
                            timeout=timeout, creationflags=subprocess.CREATE_NO_WINDOW)
    if result.returncode:
        raise ValueError(f"{Path(command[0]).name} failed ({result.returncode}): "
                         f"{(result.stderr or result.stdout).strip()[-1500:]}")
    return result.stdout


def capture(observer, decoder, directory):
    session = "OSTFCallback-" + uuid4().hex[:12]
    profile = Path(__file__).with_name("windows_callback_kernel.wprp").resolve()
    wpr = Path(os.environ["SystemRoot"]) / "System32" / "wpr.exe"
    instance = ["-instancename", session]
    kernels = directory / "kernel.etl"
    source = directory / "input.bin"
    source.write_bytes(bytes(range(256)) * 16)
    run([wpr, "-start", f"{profile}!OSTFKernel", "-recordtempto", directory, *instance])
    try:
        markers = json.loads(run([observer, directory / "markers.etl", source], timeout=20))
        run([wpr, "-stop", kernels, "OSTF controlled callback", "-skipPdbGen", *instance], timeout=60)
    except BaseException:
        subprocess.run([wpr, "-cancel", *instance], capture_output=True,
                       timeout=20, creationflags=subprocess.CREATE_NO_WINDOW)
        raise
    return markers, json.loads(run([decoder, kernels]))


def check(markers, native, capture_id):
    # The marker evaluation establishes independent expected timing and thread IDs.
    control = verify(markers, capture_id)
    expected = control["observation"]
    windows = control["callbackWindows"]
    tids = sorted({row[1] for row in markers["markers"]})
    scope = {"format": "OSTF-Windows-Kernel-Selection-1", "captureId": capture_id,
             "startQpc": markers["startQpc"], "endQpc": markers["endQpc"],
             "threads": [{"processId": markers["processId"], "threadId": tid} for tid in tids]}
    normalized = normalize(select_raw_kernel(native, scope))
    actual = match_windows(expected["callbackClock"], windows, normalized, control["controls"],
                           "OSTF-Controlled-Kernel-Callback-Observation-1")
    if (actual["matchedEvents"]["wait"] < 1 or actual["matchedEvents"]["file-io"] < 1
            or actual["otherThreadsInHost"]["events"]["file-io"] < 1):
        raise ValueError("Kernel events did not independently confirm the expected callback and worker activity.")
    return {"scope": "controlled-windows-kernel-callback", "rawFactCount": len(native["events"]),
            "recordedLoss": {"events": native["lostEvents"], "buffers": native["lostBuffers"]},
            "callbackWindows": windows, "controls": control["controls"],
            "normalized": normalized, "observation": actual}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("observer", type=Path)
    parser.add_argument("decoder", type=Path)
    parser.add_argument("--scratch", type=Path, default=Path.cwd())
    args = parser.parse_args()
    if os.name != "nt":
        parser.error("This acceptance test requires Windows.")
    try:
        with TemporaryDirectory(prefix="ostf-kernel-control-", dir=args.scratch) as temp:
            inputs = capture(args.observer.resolve(strict=True), args.decoder.resolve(strict=True), Path(temp))
            report = check(*inputs, f"ostf-kernel-control-{uuid4()}")
        print(json.dumps(report, indent=2))
    except (KeyError, OSError, TypeError, ValueError, subprocess.SubprocessError) as error:
        parser.exit(1, f"Could not verify the Windows kernel callback: {error}\n")


if __name__ == "__main__":
    main()
