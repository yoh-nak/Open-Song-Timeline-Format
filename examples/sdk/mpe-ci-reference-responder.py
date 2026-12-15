# SPDX-License-Identifier: MIT
"""Literal MIDI-CI wire fixture for the MPE initiator acceptance example."""

import secrets
import sys
import time


REQUESTS = (
    "f0 7e 00 0d 20 02 34 24 00 00 78 2c 01 00 f7",
    "f0 7e 00 0d 28 02 34 24 00 00 78 2c 01 00 7e 31 00 01 01 00 f7",
    "f0 7e 00 0d 28 02 34 24 00 00 78 2c 01 00 7e 31 00 01 01 01 f7",
    "f0 7e 00 0d 22 02 34 24 00 00 78 2c 01 00 7e 31 00 01 01 03 00 f7",
    "f0 7e 00 0d 28 02 34 24 00 00 78 2c 01 00 7e 31 00 01 01 00 f7",
)
REPLIES = (
    "f0 7e 00 0d 21 02 78 2c 01 00 34 24 00 00 00 00 01 00 7e 31 00 01 01 f7",
    "f0 7e 00 0d 29 02 78 2c 01 00 34 24 00 00 7e 31 00 01 01 00 04 00 00 00 03 00 f7",
    "f0 7e 00 0d 29 02 78 2c 01 00 34 24 00 00 7e 31 00 01 01 01 04 00 00 01 01 00 f7",
    "f0 7e 00 0d 24 02 78 2c 01 00 7f 7f 7f 7f 7e 31 00 01 01 03 00 f7",
    "f0 7e 00 0d 29 02 78 2c 01 00 34 24 00 00 7e 31 00 01 01 00 04 00 03 00 03 00 f7",
)
CONTROLS = {
    "unlisted": (0, "f0 7e 00 0d 21 02 78 2c 01 00 34 24 00 00 00 00 00 00 f7"),
    "already-active": (0, "f0 7e 00 0d 21 02 78 2c 01 00 34 24 00 00 01 00 7e 31 00 01 01 00 00 f7"),
    "wrong-peer": (0, REPLIES[0].replace("78 2c 01 00", "79 2c 01 00")),
    "capacity": (1, REPLIES[1].replace("03 00 f7", "02 00 f7")),
    "bad-length": (1, REPLIES[1].replace("00 04 00", "00 05 00")),
    "pressure": (2, REPLIES[2].replace("00 01 01 00 f7", "00 01 00 00 f7")),
    "partial": (3, REPLIES[3].replace("03 00 f7", "02 00 f7")),
    "unicast-report": (3, REPLIES[3].replace("7f 7f 7f 7f", "34 24 00 00")),
    "stale-report": (4, REPLIES[1]),
}
PERFORMANCE = ("d1 00", "91 45 40", "d2 00", "92 45 60", "d1 20",
               "81 45 00", "d1 00", "91 45 46", "82 45 00", "81 45 00")


def main(scenario):
    stop, replacement = CONTROLS.get(scenario, (3 if scenario == "pending" else 4, None))
    for index in range(stop + 1):
        line = sys.stdin.readline(1026)
        if not line or bytes.fromhex(line) != bytes.fromhex(REQUESTS[index]):
            raise SystemExit(f"Unexpected request at step {index + 1}.")
        if scenario == "pending" and index == stop:
            time.sleep(2.2)
            continue
        print(replacement if index == stop and replacement else REPLIES[index], flush=True)
    if sys.stdin.readline(1026):
        raise SystemExit("The initiator continued beyond the expected exchange.")


def discovery_request():
    request = bytes.fromhex(sys.stdin.readline(1026))
    prefix = bytes.fromhex("f0 7e 7f 0d 70 02")
    suffix = bytes.fromhex("7f 7f 7f 7f 7d 00 00 01 00 01 00 01 00 00 00 04 00 04 00 00 00 f7")
    if len(request) != 32 or not request.startswith(prefix) or request[10:] != suffix:
        raise SystemExit("Invalid Discovery request.")
    return request[6:10]


def fresh_peer(*retired):
    while True:
        value = secrets.randbelow(0xfffff00)
        responder = bytes((value >> shift) & 127 for shift in (0, 7, 14, 21))
        if responder not in retired:
            return responder


def discovery_reply(initiator, responder):
    return (bytes.fromhex("f0 7e 7f 0d 71 02") + responder + initiator
            + bytes.fromhex("7d 00 00 02 00 01 00 01 00 00 00 04 00 04 00 00 00 7f f7"))


def profile_exchange(initiator, responder):
    for expected, response in zip(REQUESTS, REPLIES, strict=True):
        query = bytes.fromhex(expected)
        if bytes.fromhex(sys.stdin.readline(1026)) != query[:6] + initiator + responder + query[14:]:
            raise SystemExit("Incorrect profile request on discovered link.")
        answer = bytes.fromhex(response)
        dest = b"\x7f" * 4 if answer[4] == 0x24 else initiator
        print((answer[:6] + responder + dest + answer[14:]).hex(), flush=True)


def session(scenario):
    initiator = discovery_request()
    responder = fresh_peer(initiator)
    reply = discovery_reply(initiator, responder)
    if scenario == "no-reply":
        time.sleep(3.2)
    elif scenario == "wrong-path":
        print((reply[:-3] + b"\x01\x7f\xf7").hex(), flush=True)
    else:
        print(reply.hex(), flush=True)
        if scenario == "two-peers":
            print((reply[:6] + bytes([(responder[0] + 1) & 127]) + reply[7:]).hex(), flush=True)
    if scenario in ("no-reply", "wrong-path", "two-peers"):
        if sys.stdin.readline(1026):
            raise SystemExit("The initiator continued after failed Discovery.")
        return
    profile_exchange(initiator, responder)
    performance(scenario, initiator, responder, set())
    if sys.stdin.readline(1026):
        raise SystemExit("The initiator sent more packets after the expected end.")


def performance(scenario, initiator, responder, held):
    for index, expected in enumerate(PERFORMANCE):
        received = bytes.fromhex(sys.stdin.readline(1026))
        if received != bytes.fromhex(expected):
            raise SystemExit("Unexpected MPE performance packet.")
        if received[0] >> 4 == 9 and received[2]:
            key = (received[0] & 15, received[1])
            if key in held:
                raise SystemExit("A held note leaked from the previous route.")
            held.add(key)
        elif received[0] >> 4 == 8:
            held.remove((received[0] & 15, received[1]))
        if index != 4 or scenario == "complete":
            print(flush=True)
            continue
        if scenario in ("disabled", "removed", "reconfigured", "unrelated"):
            channel = 5 if scenario == "unrelated" else 0
            operation, tail = {"removed": (0x27, b"\xf7"), "reconfigured": (0x24, b"\x02\x00\xf7")}.get(
                scenario, (0x25, b"\x03\x00\xf7"))
            report = (bytes([0xf0, 0x7e, channel, 0x0d, operation, 2]) + responder + b"\x7f" * 4
                      + bytes.fromhex("7e 31 00 01 01") + tail)
            print(report.hex(), flush=True)
            if scenario == "unrelated":
                continue
        elif scenario == "lost":
            time.sleep(2.2)
        else:
            target = responder if scenario == "invalidate-peer" else initiator
            # A third-party notice can invalidate a discovered MUID.
            print((bytes.fromhex("f0 7e 7f 0d 7e 02 00 00 00 00 7f 7f 7f 7f") + target + b"\xf7").hex(),
                  flush=True)
        break


def recovery(scenario):
    initiator = discovery_request()
    responder = fresh_peer(initiator)
    print(discovery_reply(initiator, responder).hex(), flush=True)
    profile_exchange(initiator, responder)
    held = set()
    performance("invalidate-local" if scenario == "local" else "invalidate-peer", initiator, responder, held)
    if sys.stdin.readline(1026) != "\n" or held != {(1, 69), (2, 69)}:
        raise SystemExit("Expected the fixture reset control with two held notes.")
    if scenario == "no-reset":
        print(bytes([0, len(held)]).hex(), flush=True)
    else:
        cleared = len(held)
        held.clear()
        print(bytes([cleared, len(held)]).hex(), flush=True)
        new_initiator = discovery_request()
        if (new_initiator != initiator) != (scenario == "local"):
            raise SystemExit("Unexpected reuse or change of the initiator MUID.")
        new_responder = fresh_peer(initiator, new_initiator, responder) if scenario == "peer" else responder
        print(discovery_reply(new_initiator, new_responder).hex(), flush=True)
        if scenario != "stale-peer":
            profile_exchange(new_initiator, new_responder)
            performance("complete", new_initiator, new_responder, held)
            if held:
                raise SystemExit("Voice tracking did not drain after the restarted performance.")
    if sys.stdin.readline(1026):
        raise SystemExit("Unexpected performance after the reference recovery stopped.")


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode.startswith("session-"):
        session(mode.removeprefix("session-"))
    elif mode.startswith("recover-"):
        recovery(mode.removeprefix("recover-"))
    else:
        main(mode)
