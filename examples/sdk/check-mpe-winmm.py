# SPDX-License-Identifier: MIT
"""Capture a scoped MPE plan over a dedicated WinMM loopback."""

import argparse
from hashlib import sha256
from importlib import import_module
import json
from pathlib import Path
import platform
import subprocess

from ostf_sdk import read_core_source_frame_positions

planner = import_module("check-mpe-adoption")
RATE = 48000
STRETCH = 1024
LEAD_US = 100_000


class Refusal(ValueError):
    def __init__(self, code, cause, **location):
        super().__init__(cause)
        self.diagnostic = {"code": code, "cause": cause, **location}


def schedule(plan):
    archive, score, result = planner.read_replay_plan(plan)
    messages = result["messages"]
    ticks = sorted({row[0] for row in messages})
    positions = read_core_source_frame_positions(score, ticks, RATE, len(score), 2000)
    times = {item.source_tick: item.sample_frame * STRETCH * 1_000_000 // RATE for item in positions}
    rows = [(tick, note, kind, times[tick], int.from_bytes(bytes(raw), "little"))
            for tick, note, kind, raw in messages]
    return rows, {"archiveSha256": sha256(archive).hexdigest(), "scoreSha256": result["scoreSha256"]}


def verify(trace, schedule_rows, limit_us):
    def parse(line, tag, width):
        fields = line.split()
        if len(fields) != width + 1 or fields[0] != tag or any(not value.isdecimal() for value in fields[1:]):
            raise Refusal("MPE_WINMM_TRACE_INVALID", f"Expected {tag} with {width} unsigned fields.")
        return tuple(map(int, fields[1:]))

    lines = trace.splitlines()
    count = len(schedule_rows)
    if len(lines) != 1 + 2 * count:
        raise Refusal("MPE_WINMM_PACKET_COUNT", "The trace must contain one send and one receive for every expected packet.",
                      expectedPackets=count, traceLines=len(lines))
    start_return, = parse(lines[0], "start", 1)
    observations = []
    previous_send_return = previous_driver_time = 0
    for index, (tick, target, kind, offset, expected_word) in enumerate(schedule_rows):
        sent_word, planned, sent, send_return = parse(lines[1 + index], "send", 4)
        received_word, driver_ms = parse(lines[1 + count + index], "recv", 2)
        location = {"targetId": target, "sourceTick": tick, "packet": index}
        if sent_word != expected_word or received_word != expected_word:
            raise Refusal("MPE_WINMM_PACKET_MISMATCH", "The received MIDI bytes or sequence differ from the planned packet.",
                          expectedWord=expected_word, sentWord=sent_word, receivedWord=received_word, **location)
        if (planned != offset + LEAD_US or sent < max(planned - 1, start_return, previous_send_return)
                or send_return < sent or driver_ms < previous_driver_time):
            raise Refusal("MPE_WINMM_CLOCK_ORDER", "The sequence does not match the same-run clock or send order.", **location)
        # The driver timer starts somewhere within the measured midiInStart
        # call. A whole millisecond also allows for timestamp quantization.
        earliest = driver_ms * 1000 - 1000
        latest = driver_ms * 1000 + start_return + 1000
        if latest < sent:
            raise Refusal("MPE_WINMM_RECEIVE_BEFORE_SEND", "Even the latest estimated receipt precedes the send.", **location)
        if max(sent - planned, latest - planned) > limit_us:
            raise Refusal("MPE_WINMM_TIMING_BUDGET", "The send or receive bound exceeds the selected timing budget.",
                          plannedUs=planned, receiveUpperBoundUs=latest, budgetUs=limit_us, **location)
        observations.append({**location, "kind": kind, "word": expected_word, "plannedUs": planned,
                             "sendUs": sent, "sendReturnedUs": send_return, "driverTimestampMs": driver_ms,
                             "receiveBoundsUs": [max(earliest, sent), latest]})
        previous_send_return, previous_driver_time = send_return, driver_ms
    return {"startCallUpperBoundUs": start_return, "packets": observations}


def cli():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("probe", type=Path)
    parser.add_argument("output", type=Path, help="New JSON report path")
    parser.add_argument("--dedicated-loopback", type=int, nargs=2, metavar=("INPUT_ID", "OUTPUT_ID"), required=True)
    parser.add_argument("--budget-ms", type=int, default=25)
    args = parser.parse_args()
    if not 1 <= args.budget_ms <= 1000 or any(port < 0 for port in args.dedicated_loopback):
        parser.error("Use a timing budget from 1 to 1000 ms and nonnegative port IDs.")
    if args.output.exists() or not args.output.parent.is_dir():
        parser.error("Provide a new report path in an existing directory.")
    try:
        rows, identity = schedule(args.plan)
    except (KeyError, StopIteration, ValueError, OSError) as error:
        raise Refusal("MPE_WINMM_PLAN_INVALID", str(error)) from error
    probe = args.probe.resolve(strict=True)
    command = [str(probe), "--dedicated-loopback", *map(str, args.dedicated_loopback)]
    payload = "".join(f"{offset} {word}\n" for _, _, _, offset, word in rows)
    try:
        trace = subprocess.run(command, input=payload, text=True, encoding="utf-8", capture_output=True, timeout=15)
    except subprocess.TimeoutExpired as error:
        raise Refusal("MPE_WINMM_DRIVER_TIMEOUT", "The probe did not finish within 15 seconds.") from error
    if trace.returncode:
        code = "MPE_WINMM_PROBE_PREFLIGHT" if trace.returncode == 2 else "MPE_WINMM_DRIVER_ERROR"
        raise Refusal(code, trace.stderr.strip() or f"Probe exited with status {trace.returncode}.",
                      portIds=args.dedicated_loopback)
    result = verify(trace.stdout, rows, args.budget_ms * 1000)
    report = {"status": "matched", **identity, "sdkVersion": planner.SDK_VERSION,
              "platform": platform.platform(), "architecture": platform.machine(),
              "probeSha256": sha256(probe.read_bytes()).hexdigest(),
              "sourceRate": RATE, "stretch": STRETCH, "portIds": args.dedicated_loopback,
              "timingBudgetMs": args.budget_ms, **result}
    with args.output.open("x", encoding="utf-8") as output:
        json.dump(report, output, indent=2)
        output.write("\n")


if __name__ == "__main__":
    try:
        cli()
    except Refusal as error:
        print(json.dumps({"status": "refused", "diagnostic": error.diagnostic}))
        raise SystemExit(1) from None
