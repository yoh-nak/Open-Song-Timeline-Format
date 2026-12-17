# SPDX-License-Identifier: MIT
"""Pair decoded Windows scheduler and read events for callback trace replay."""

import argparse
import json
from pathlib import Path

from check_sidechain_callback_clock import bounded_file
from check_sidechain_wait_trace import KINDS, TRACE_FORMAT, bounds, thread_key


KERNEL_FORMAT = "OSTF-Windows-Kernel-QPC-Events-1"
MAX_ROWS = 20_000
MAX_THREADS = 1024


def key(value, limit, subject):
    if type(value) is not int or not 0 < value < limit:
        raise ValueError(f"Invalid {subject}.")
    return value


def records(document, name, limit):
    rows = document[name]
    if not isinstance(rows, list) or len(rows) > limit or any(not isinstance(row, dict) for row in rows):
        raise ValueError(f"Invalid or unbounded {name}.")
    return rows


def finished(kind, pending, identifier, tick):
    if identifier not in pending:
        raise ValueError(f"Unpaired {kind} end event.")
    pid, thread, start, stop = pending.pop(identifier)
    if not start < tick <= stop:
        raise ValueError(f"A {kind} end event is outside its initiating thread lifetime or out of order.")
    return {"kind": kind, "processId": pid, "threadId": thread, "startQpc": start, "endQpc": tick}


def begin(kind, pending, identifier, thread, tick, lifetimes):
    if thread not in lifetimes:
        raise ValueError(f"A {kind} begin event has no unique lifetime for its initiating thread.")
    pid, start, stop = lifetimes[thread]
    if identifier in pending or not start <= tick < stop:
        raise ValueError(f"A {kind} begin event is duplicated or outside its initiating thread lifetime.")
    pending[identifier] = (pid, thread, tick, stop)


def normalize(document):
    """Return the shared QPC spans from a bounded export of decoded Windows events."""
    if document.get("format") != KERNEL_FORMAT or document.get("clock") != "windows-qpc":
        raise ValueError("Expected decoded Windows kernel events on the QPC clock.")
    frequency = key(document["frequencyHz"], 2**63, "QPC frequency")
    capture_id = document["captureId"]
    if not isinstance(capture_id, str) or not capture_id.strip() or len(capture_id) > 128:
        raise ValueError("Expected a bounded capture identifier.")
    if any(type(document.get(field)) is not int or document[field] != 0
           for field in ("lostEvents", "lostBuffers")):
        raise ValueError("Kernel events and buffers must have zero recorded loss.")
    if document.get("streams") != ["scheduler", "file-read"]:
        raise ValueError("The recorder must cover scheduler transitions and file reads.")
    capture_start, capture_end = bounds(document)
    lifetimes = {}
    for row in records(document, "threads", MAX_THREADS):
        pid, thread = thread_key(row)
        start, stop = bounds(row)
        if thread in lifetimes or not capture_start <= start < stop <= capture_end:
            raise ValueError("A thread ID is reused or has an invalid capture lifetime.")
        lifetimes[thread] = (pid, start, stop)
    if not lifetimes:
        raise ValueError("The bounded kernel export has no thread ownership evidence.")

    waits, reads, spans = {}, {}, []
    previous = capture_start
    for row in records(document, "events", MAX_ROWS):
        tick = row["qpc"]
        if type(tick) is not int or not previous <= tick < capture_end:
            raise ValueError("A kernel event is outside the capture or is out of order.")
        previous = tick
        match row["kind"]:
            case "thread-waiting":
                thread = key(row["threadId"], 2**32, "waiting thread ID")
                begin("wait", waits, thread, thread, tick, lifetimes)
            case "thread-ready":
                thread = key(row["threadId"], 2**32, "ready thread ID")
                spans.append(finished("wait", waits, thread, tick))
            case "read-start":
                request = key(row["requestId"], 2**64, "I/O request ID")
                thread = key(row["threadId"], 2**32, "read initiating thread ID")
                begin("file-io", reads, request, thread, tick, lifetimes)
            case "read-complete":
                request = key(row["requestId"], 2**64, "I/O request ID")
                spans.append(finished("file-io", reads, request, tick))
            case _:
                raise ValueError("Unsupported decoded kernel event.")
    if waits or reads:
        raise ValueError("The kernel export contains unfinished wait or read intervals.")

    spans.sort(key=lambda row: (row["startQpc"], row["endQpc"], row["kind"], row["processId"], row["threadId"]))
    return {"format": TRACE_FORMAT, "clock": "windows-qpc", "frequencyHz": frequency,
            "captureId": capture_id, "startQpc": capture_start, "endQpc": capture_end, "lostEvents": 0,
            "collectedKinds": list(KINDS), "collectedProcesses": sorted({row[0] for row in lifetimes.values()}),
            "eventScope": "kernel-scheduler-wait-and-file-read", "threadCoverage": [
                {"processId": pid, "threadId": thread, "startQpc": start, "endQpc": stop}
                for thread, (pid, start, stop) in sorted(lifetimes.items())
            ], "events": spans}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kernel_export", type=Path, help="Bounded JSON export of decoded events and thread lifetimes.")
    args = parser.parse_args()
    try:
        document = json.loads(bounded_file(args.kernel_export, 4 * 1024 * 1024))
        if not isinstance(document, dict):
            raise ValueError("Expected a kernel export object.")
        print(json.dumps(normalize(document), indent=2, allow_nan=False))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not normalize the Windows kernel events: {error}\n")


if __name__ == "__main__":
    main()
