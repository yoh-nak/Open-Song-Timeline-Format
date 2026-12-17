# SPDX-License-Identifier: MIT
"""Replay measured user-provider ETW controls through the Windows QPC verifier."""

import argparse
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from uuid import uuid4

from check_sidechain_callback_clock import callback_clock
from check_sidechain_wait_trace import CONTROL_FORMAT, KINDS, TRACE_FORMAT, bounds, match_windows, thread_key


def verify(raw, capture_id):
    """Convert the exact controlled marker sequence to the shared event shapes."""
    if any(type(raw.get(key)) is not int or raw[key] != 0 for key in ("lostEvents", "lostBuffers")):
        raise ValueError("The ETW control capture must report zero lost events and buffers.")
    expected_order = [1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 6]
    markers = raw["markers"]
    if (not isinstance(markers, list) or len(markers) != len(expected_order)
            or any(not isinstance(row, list) or len(row) != 3 or any(type(value) is not int for value in row)
                   for row in markers)
            or [row[0] for row in markers] != expected_order):
        raise ValueError("Expected the complete ordered ETW control sequence.")

    first, last = bounds(raw)
    previous = first
    for _, thread, tick in markers:
        thread_key({"processId": raw["processId"], "threadId": thread})
        if not previous <= tick < last:
            raise ValueError("A marker lies outside the capture or is out of time order.")
        previous = tick
    by_id = {marker: (thread, tick) for marker, thread, tick in markers}
    callback_thread, callback_start = by_id[5]
    expected_threads = {marker: callback_thread for marker in expected_order if marker not in (11, 12)}
    worker_thread, _ = by_id[11]
    if worker_thread == callback_thread or by_id[12][0] != worker_thread:
        raise ValueError("The concurrent read must belong to a separate thread.")
    if any(by_id[marker][0] != thread for marker, thread in expected_threads.items()):
        raise ValueError("The callback and the selected controls must share their thread.")

    def event(kind, start, stop):
        thread, left = by_id[start]
        _, right = by_id[stop]
        row = {"kind": kind, "processId": raw["processId"], "threadId": thread,
               "startQpc": left, "endQpc": right}
        bounds(row)
        return row

    clock = {field: raw[field] for field in ("clock", "frequencyHz", "processId")}
    # A test callback is one interval. No playback PCM is produced by this fixture.
    windows = [[0, 1, callback_thread, callback_start, by_id[6][1]]]
    identity = callback_clock({"callbackClock": {**clock, "windows": windows}, "callbackWindows": [[0, 1]]})
    common = {**clock, "captureId": capture_id}
    wait = event("wait", 1, 2)
    read = event("file-io", 3, 4)
    authored = raw["controls"]
    controls = {**common, "format": CONTROL_FORMAT, "markers": {}}
    for span in (wait, read):
        kind = span["kind"]
        left, right = authored[kind]
        marker = {**span, "threadId": authored["threadId"], "startQpc": left, "endQpc": right}
        bounds(marker)
        if marker["threadId"] != span["threadId"] or not left <= span["startQpc"] < span["endQpc"] <= right:
            raise ValueError("The application control bounds do not enclose the corresponding ETW events.")
        controls["markers"][kind] = marker
    trace = {**common, "format": TRACE_FORMAT, "startQpc": first, "endQpc": last, "lostEvents": raw["lostEvents"],
             "collectedProcesses": [raw["processId"]], "collectedKinds": list(KINDS),
             "events": [wait, read, event("wait", 7, 8), event("file-io", 9, 10), event("file-io", 11, 12)]}
    result = match_windows(identity, windows, trace, controls, "OSTF-Controlled-ETW-Observation-1")
    if result["matchedEvents"] != {"wait": 1, "file-io": 1} or result["otherThreadsInHost"] != {
            "events": {"wait": 0, "file-io": 1}, "concurrentProjectFrames": {"wait": [], "file-io": [0]}}:
        raise ValueError("The measured positive controls did not produce the required attributions.")
    return {"providerScope": "controlled-application-markers", "rawMarkers": raw,
            "trace": trace, "controls": controls, "callbackWindows": windows, "observation": result}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("observer", type=Path, help="Build windows_wait_etw_control.cpp with MSVC.")
    parser.add_argument("--scratch", type=Path, default=Path.cwd(), help="Existing directory for a temporary ETL file.")
    args = parser.parse_args()
    if os.name != "nt":
        parser.error("This native acceptance test requires Windows.")
    observer = args.observer.resolve(strict=True)
    with TemporaryDirectory(prefix="ostf-etw-control-", dir=args.scratch) as directory:
        work = Path(directory)
        source = work / "control-input.bin"
        source.write_bytes(b"*")
        completed = subprocess.run([observer, work / "control.etl", source], capture_output=True,
                                   encoding="utf-8", errors="replace", timeout=20, check=False,
                                   creationflags=subprocess.CREATE_NO_WINDOW)
        if completed.returncode:
            parser.exit(1, completed.stderr or "The ETW control process failed.\n")
        result = verify(json.loads(completed.stdout), f"ostf-etw-control-{uuid4()}")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
