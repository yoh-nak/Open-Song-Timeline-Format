# SPDX-License-Identifier: MIT
"""Negotiate a scoped MPE route after MIDI-CI Discovery, then plan the saved OSTFP."""

import argparse
from contextlib import contextmanager
from hashlib import sha256
from importlib import import_module
import json
from pathlib import Path
from queue import Empty, Queue
import subprocess
import sys
from threading import Thread

from ostf_sdk import SDK_VERSION, read_core_source_frame_positions


PROFILE = bytes.fromhex("7e31000101")
BROADCAST = 0xfffffff
MAX_PACKET = 512
SCENARIOS = {
    "enabled": None,
    "unlisted": "MPE_CI_PROFILE_UNAVAILABLE",
    "pressure": "MPE_CI_PRESSURE_UNSUPPORTED",
    "capacity": "MPE_CI_CHANNEL_CAPACITY",
    "already-active": "MPE_CI_PROFILE_IN_USE",
    "wrong-peer": "MPE_CI_REPLY_MISMATCH",
    "partial": "MPE_CI_ASSIGNMENT_MISMATCH",
    "unicast-report": "MPE_CI_REPLY_MISMATCH",
    "bad-length": "MPE_CI_MALFORMED_REPLY",
    "pending": "MPE_CI_NO_REPLY",
    "stale-report": "MPE_CI_ASSIGNMENT_MISMATCH",
}


class NegotiationRefusal(ValueError):
    def __init__(self, code, step, reason):
        super().__init__(reason)
        self.diagnostic = {"code": code, "step": step, "reason": reason}


def uint7(value, length):
    return bytes((value >> (7 * index)) & 0x7f for index in range(length))


def read_uint7(data):
    return sum(byte << (7 * index) for index, byte in enumerate(data))


def packet(channel, operation, source, destination, body=b""):
    return bytes([0xf0, 0x7e, channel, 0x0d, operation, 2]) + uint7(source, 4) + uint7(destination, 4) + body + b"\xf7"


def valid_sysex(reply):
    return (isinstance(reply, bytes) and 15 <= len(reply) <= MAX_PACKET
            and reply[0] == 0xf0 and reply[-1] == 0xf7 and all(byte < 0x80 for byte in reply[1:-1]))


def exchange_body(exchange, step, request, expected_header):
    reply = exchange(request)
    if reply is None:
        raise NegotiationRefusal("MPE_CI_NO_REPLY", step, "The responder did not confirm the request.")
    if not valid_sysex(reply):
        raise NegotiationRefusal("MPE_CI_MALFORMED_REPLY", step, "Expected a complete seven-bit SysEx message.")
    if reply[:14] != expected_header[:14]:
        raise NegotiationRefusal("MPE_CI_REPLY_MISMATCH", step, "The reply address, type or version did not match.")
    return reply[14:-1]


def profile_lists(body):
    profiles = []
    for _ in range(2):
        if len(body) < 2:
            break
        width = read_uint7(body[:2]) * 5
        if len(body) < 2 + width:
            break
        rows = [body[index:index + 5] for index in range(2, 2 + width, 5)]
        profiles.append(rows)
        body = body[2 + width:]
    if len(profiles) != 2 or body:
        raise NegotiationRefusal("MPE_CI_MALFORMED_REPLY", "profile-list", "Profile count does not match the payload.")
    return profiles


def negotiate(exchange, initiator, responder, manager, member_count):
    if (not 0 <= manager <= 14 or not 1 <= member_count <= 15 - manager
            or not 0 <= initiator < 0xfffff00 or not 0 <= responder < 0xfffff00 or initiator == responder):
        raise ValueError("Expected distinct unicast MUIDs and a nonempty contiguous MPE zone.")

    def ask(step, operation, reply_operation, body=b"", *, broadcast=False):
        return exchange_body(exchange, step, packet(manager, operation, initiator, responder, body),
                             packet(manager, reply_operation, responder, BROADCAST if broadcast else initiator))

    enabled, disabled = profile_lists(ask("profile-list", 0x20, 0x21))
    if PROFILE in enabled:
        raise NegotiationRefusal("MPE_CI_PROFILE_IN_USE", "profile-list", "The scoped example does not change an active zone.")
    if PROFILE not in disabled:
        raise NegotiationRefusal("MPE_CI_PROFILE_UNAVAILABLE", "profile-list", "The receiver did not list this profile.")

    def details(step, target):
        reply = ask(step, 0x28, 0x29, PROFILE + bytes([target]))
        if len(reply) != 12 or reply[:8] != PROFILE + bytes([target, 4, 0]):
            raise NegotiationRefusal("MPE_CI_MALFORMED_REPLY", step, "Expected the requested four-byte profile detail.")
        return reply[8:]

    counts = details("channel-count", 0)
    active, maximum = read_uint7(counts[:2]), read_uint7(counts[2:])
    if active:
        raise NegotiationRefusal("MPE_CI_PROFILE_IN_USE", "channel-count", "The zone already has assigned channels.")
    total = member_count + 1
    if not total <= maximum <= 16 - manager:
        raise NegotiationRefusal("MPE_CI_CHANNEL_CAPACITY", "channel-count", "The requested zone does not fit.")
    if details("pressure-support", 1)[2] not in (1, 2):
        raise NegotiationRefusal("MPE_CI_PRESSURE_UNSUPPORTED", "pressure-support", "The receiver did not report pressure support.")
    enabled_body = ask("profile-enabled", 0x22, 0x24, PROFILE + uint7(total, 2), broadcast=True)
    if len(enabled_body) != 7 or enabled_body[:5] != PROFILE or read_uint7(enabled_body[5:]) != total:
        raise NegotiationRefusal("MPE_CI_ASSIGNMENT_MISMATCH", "profile-enabled",
                                 "The broadcast report did not confirm the exact requested zone.")
    confirmed = details("verify-assignment", 0)
    if read_uint7(confirmed[:2]) != total or not total <= read_uint7(confirmed[2:]) <= 16 - manager:
        raise NegotiationRefusal("MPE_CI_ASSIGNMENT_MISMATCH", "verify-assignment",
                                 "The directed detail reply did not confirm the announced active allocation.")
    return {"profile": "midi-ci-mpe", "manager": manager + 1, "members": list(range(manager + 2, manager + total + 1))}


@contextmanager
def reference_peer(scenario):
    fixture = Path(__file__).with_name("mpe-ci-reference-responder.py")
    with subprocess.Popen([sys.executable, str(fixture), scenario], stdin=subprocess.PIPE,
                          stdout=subprocess.PIPE) as child:
        responses = Queue()

        def read_responses():
            for line in iter(lambda: child.stdout.readline(2 * MAX_PACKET + 2), b""):
                responses.put(line)
            responses.put(None)

        reader = Thread(target=read_responses, daemon=True)
        reader.start()

        def send(request):
            child.stdin.write(request.hex().encode("ascii") + b"\n")
            child.stdin.flush()

        def receive(timeout=2):
            try:
                line = responses.get(timeout=timeout)
            except Empty:
                return None
            return bytes.fromhex(line.decode("ascii")) if line is not None else None

        try:
            yield send, receive
        finally:
            child.stdin.close()
            try:
                child.wait(timeout=3)
            except subprocess.TimeoutExpired:
                child.kill()
                child.wait()
            reader.join(timeout=2)
        if child.returncode:
            raise ValueError(f"Reference responder failed with exit status {child.returncode}.")


def check_responder(score, scenario):
    planner = import_module("check-mpe-adoption")
    transcript = []
    with reference_peer(scenario) as (send, receive):
        def exchange(request):
            send(request)
            reply = receive()
            transcript.append({"request": request.hex(), "reply": reply.hex() if reply else None})
            return reply

        try:
            route = negotiate(exchange, 0x1234, 0x5678, 0, 2)
            result = planner.prepare(score, route)
            if result["status"] != "prepared":
                raise AssertionError(result)
            result["route"] = route
        except NegotiationRefusal as error:
            result = {"status": "refused", "diagnostic": error.diagnostic, "messages": []}
    return {**result, "transcript": transcript}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path, help="Output directory from check-mpe-adoption.py")
    parser.add_argument("--midi-output", type=Path, help="Save the confirmed fixture as an audition MIDI file")
    args = parser.parse_args()
    planner = import_module("check-mpe-adoption")
    archive, score, replay = planner.read_replay_plan(args.plan)
    cases = {}
    for scenario, code in SCENARIOS.items():
        result = check_responder(score, scenario)
        if code is None:
            if result["messages"] != replay["messages"]:
                raise AssertionError("Negotiation changed the expected MPE events.")
        elif result["diagnostic"]["code"] != code or result["messages"]:
            raise AssertionError(result)
        cases[scenario] = result
    report = {"sdkVersion": SDK_VERSION, "archiveSha256": sha256(archive).hexdigest(),
              "scoreSha256": replay["scoreSha256"], "cases": cases}
    if args.midi_output:
        player = import_module("check-mpe-player")
        messages = cases["enabled"]["messages"]
        ticks = sorted({tick for tick, *_ in messages})
        positions = read_core_source_frame_positions(score, ticks, player.RATE, len(score), 2000)
        if any(position.denominator != "1" for position in positions):
            raise ValueError("The fixture requires an exact audio frame for each event.")
        frames = {position.source_tick: position.sample_frame * 1024 for position in positions}
        midi = player.standard_midi([(frames[tick], note, data) for tick, note, _, data in messages], stereo_pan=False)
        with args.midi_output.open("xb") as output:
            output.write(midi)
        report["midiSha256"] = sha256(midi).hexdigest()
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
