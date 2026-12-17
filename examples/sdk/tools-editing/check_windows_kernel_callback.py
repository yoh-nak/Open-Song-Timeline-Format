# SPDX-License-Identifier: MIT
"""Capture and independently attribute known scheduler waits and file reads on Windows."""

from argparse import ArgumentParser
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from check_sidechain_wait_trace import match_windows
from check_windows_wait_etw_control import verify
from normalize_windows_kernel_qpc import normalize, select_raw_kernel
from record_windows_kernel_playback import record


def capture(observer, decoder, directory):
    source = directory / "input.bin"
    source.write_bytes(bytes(range(256)) * 16)
    output, native = record(observer, [directory / "markers.etl", source], decoder, directory, timeout=20)
    return json.loads(output), native


def check(markers, native, capture_id):
    # The marker evaluation establishes independent expected timing and thread IDs.
    control = verify(markers, capture_id)
    expected = control["observation"]
    recording = native["recording"]
    if (recording["processId"] != markers["processId"]
            or not recording["fromQpc"] <= markers["startQpc"] < markers["endQpc"] <= recording["toQpc"]):
        raise ValueError("The observer and kernel facts must come from the same process and recording.")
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
            report = check(*inputs, inputs[1]["recording"]["captureId"])
        print(json.dumps(report, indent=2))
    except (KeyError, OSError, TypeError, ValueError, subprocess.SubprocessError) as error:
        parser.exit(1, f"Could not verify the Windows kernel callback: {error}\n")


if __name__ == "__main__":
    main()
