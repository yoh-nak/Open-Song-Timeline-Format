"""Measure two independent localhost receivers on one host clock."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack
import json
import socket
from statistics import median
from time import perf_counter_ns, sleep

from check_receiver_loopback import poll
from device_receiver import NS_PER_MS, Receiver, frame


def observe(sock, peer, receiver, expected):
    rows = []
    for outcome, midi in expected:
        row = poll(sock, peer, receiver)
        if row["outcome"] != outcome or [p["midi"] for p in row["packets"]] != midi:
            raise ValueError(row)
        rows.append(receiver.now)
    if receiver.active or (receiver.deadline is not None) != (expected[-1][0] == "note"):
        raise ValueError("unexpected final receiver state")
    return rows


def trial(mode, reverse=False):
    if mode not in ("normal", "gap", "silence"):
        raise ValueError(mode)
    with ExitStack() as stack:
        def endpoint():
            sock = stack.enter_context(socket.socket(socket.AF_INET, socket.SOCK_DGRAM))
            sock.bind(("127.0.0.1", 0))
            return sock

        pairs = [(endpoint(), endpoint()), (endpoint(), endpoint())]
        pool = stack.enter_context(ThreadPoolExecutor(max_workers=2))
        receivers = [Receiver(), Receiver()]
        start = perf_counter_ns()
        futures = []
        for i, (sender, sock) in enumerate(pairs):
            receivers[i].arm(i + 1, start)
            # Both play middle C. Only the unaffected peer continues to D.
            stop = ("note", ["803c00"])
            if i == 1 and mode != "normal":
                stop = ("gap" if mode == "gap" else "timeout", ["803c00"])
            expected = [("note", ["903c5a"]), stop]
            if i == 0:
                expected.extend([("note", ["903e50"]), ("note", ["803e00"])])
            futures.append(pool.submit(observe, sock, sender.getsockname(), receivers[i], expected))

        def send(at_ms, targets, seq, *note):
            delay = start + at_ms * NS_PER_MS - perf_counter_ns()
            if delay > 0:
                sleep(delay / 1e9)
            for i in targets:
                sender, sock = pairs[i]
                sender.sendto(frame(i + 1, seq, *note), sock.getsockname())

        order = [1, 0] if reverse else [0, 1]
        send(10, order, 1, 60, 90)
        send(30, order if mode == "normal" else [0], 2, 60, 0)
        if mode == "gap":
            send(50, [1], 3)
        send(70, [0], 3, 62, 80)
        send(90, [0], 4, 62, 0)
        a, b = [future.result(timeout=2) for future in futures]
        return {"onMs": abs(a[0] - b[0]) / NS_PER_MS,
                "offMs": abs(a[1] - b[1]) / NS_PER_MS,
                "peerBMinusAMs": (b[1] - a[1]) / NS_PER_MS}


def check(count=10):
    results = {}
    for mode in ("normal", "gap", "silence"):
        rows = [trial(mode, i % 2) for i in range(count)]
        results[mode] = {"trials": count}
        for key in rows[0]:
            values = [row[key] for row in rows]
            results[mode][key] = {"median": median(values), "min": min(values), "max": max(values)}
    return results


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
