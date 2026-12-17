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


def select_raw_kernel(raw, selection):
    """Derive a bounded replay from native ETL facts and explicit thread selection."""
    if raw.get("format") != "OSTF-Windows-Raw-Kernel-QPC-1" or raw.get("clock") != "windows-qpc":
        raise ValueError("Expected the native raw QPC kernel export.")
    if selection.get("format") != "OSTF-Windows-Kernel-Selection-1":
        raise ValueError("Expected a kernel selection with explicit process and thread IDs.")
    if any(type(raw.get(field)) is not int or raw[field] != 0 for field in ("lostEvents", "lostBuffers")):
        raise ValueError("The raw ETL export must have zero recorded loss.")
    start, end = bounds(selection)
    first, last = raw["firstQpc"], raw["lastQpc"]
    if any(type(tick) is not int for tick in (first, last)) or not 0 < first <= start < end <= last < 2**63:
        raise ValueError("The selected interval extends outside the observed raw timestamps.")

    selected = {}
    for row in records(selection, "threads", MAX_THREADS):
        pid, tid = thread_key(row)
        if tid in selected:
            raise ValueError("Select each thread once.")
        selected[tid] = pid
    if not selected:
        raise ValueError("Select at least one thread.")

    ownership = {tid: [] for tid in selected}
    pending = {}
    events = []
    observed = set()
    previous = first
    lifetime_kinds = {"thread-start", "thread-end", "thread-rundown-start", "thread-rundown-end"}
    for row in records(raw, "events", 100_000):
        tick, kind = row["qpc"], row["kind"]
        if type(tick) is not int or not previous <= tick <= last:
            raise ValueError("Raw kernel events are outside the observed interval or out of order.")
        previous = tick
        if kind in lifetime_kinds:
            tid = key(row["threadId"], 2**32, "lifecycle thread ID")
            if tid in selected:
                pid, _ = thread_key(row)
                ownership[tid].append((pid, kind, tick))
            continue
        if kind in ("thread-waiting", "thread-ready"):
            tid = key(row["threadId"], 2**32, "scheduler thread ID")
            marker = "scheduler", tid
            observed.add(kind)
            if tid not in selected:
                continue
        elif kind in ("read-start", "read-complete"):
            marker = "file-read", key(row["requestId"], 2**64, "I/O request ID")
            observed.add(kind)
            if kind == "read-start" and key(row["threadId"], 2**32, "read thread ID") not in selected:
                if marker in pending:
                    raise ValueError("A pending request ID was reused by a different thread.")
                continue
        else:
            raise ValueError("Unknown raw kernel event.")
        if kind in ("thread-waiting", "read-start"):
            if marker in pending and pending[marker]["qpc"] < end and tick >= start:
                raise ValueError("A selected interval start is duplicated.")
            pending[marker] = row
        else:
            begin_row = pending.pop(marker, None)
            if begin_row is None:
                # A new or already runnable thread can emit ReadyThread without a wait.
                # Only a recorded switch to Waiting starts a measured blocking interval.
                continue
            if begin_row["qpc"] < end and start < tick:
                if not start <= begin_row["qpc"] < tick < end:
                    raise ValueError("A selected wait or read crosses the selection boundary.")
                events.extend((begin_row, row))
    if any(row["qpc"] < end for row in pending.values()):
        raise ValueError("A selected wait or read lacks an end event.")
    if observed != {"thread-waiting", "thread-ready", "read-start", "read-complete"}:
        raise ValueError("The raw trace does not contain both scheduler transitions and file read records.")

    threads = []
    for tid, pid in selected.items():
        rows = ownership[tid]
        starts = [tick for _, kind, tick in rows if kind == "thread-start"]
        ends = [tick for _, kind, tick in rows if kind == "thread-end"]
        opening = [tick for _, kind, tick in rows if kind in ("thread-start", "thread-rundown-start")]
        closing = [tick for _, kind, tick in rows if kind in ("thread-end", "thread-rundown-end")]
        if any(owner != pid for owner, _, _ in rows) or len(starts) > 1 or len(ends) > 1 or not opening or not closing:
            raise ValueError("Selected thread ownership is missing or ambiguous.")
        left = max(start, starts[0] if starts else min(opening))
        right = min(end, ends[0] if ends else max(closing))
        if left >= right:
            raise ValueError("Selected thread ownership does not overlap the interval.")
        threads.append({"processId": pid, "threadId": tid, "startQpc": left, "endQpc": right})
    return {"format": KERNEL_FORMAT, "clock": raw["clock"], "frequencyHz": raw["frequencyHz"],
            "captureId": selection["captureId"], "startQpc": start, "endQpc": end,
            "lostEvents": raw["lostEvents"], "lostBuffers": raw["lostBuffers"],
            "streams": ["scheduler", "file-read"], "threads": threads,
            "events": sorted(events, key=lambda row: row["qpc"])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kernel_export", type=Path, help="Bounded JSON export of decoded events and thread lifetimes.")
    parser.add_argument("--selection", type=Path, help="Select bounded threads from the native raw kernel export.")
    args = parser.parse_args()
    try:
        limit = (16 if args.selection else 4) * 1024 * 1024
        document = json.loads(bounded_file(args.kernel_export, limit))
        if not isinstance(document, dict):
            raise ValueError("Expected a kernel export object.")
        if args.selection:
            selection = json.loads(bounded_file(args.selection, 128 * 1024))
            if not isinstance(selection, dict):
                raise ValueError("Expected a kernel selection object.")
            document = select_raw_kernel(document, selection)
        print(json.dumps(normalize(document), indent=2, allow_nan=False))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not normalize the Windows kernel events: {error}\n")


if __name__ == "__main__":
    main()
