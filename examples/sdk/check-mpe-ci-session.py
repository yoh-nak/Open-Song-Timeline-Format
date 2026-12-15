# SPDX-License-Identifier: MIT
"""Check Discovery and withdrawal while sending a saved MPE fixture to a local peer."""

import argparse
from hashlib import sha256
from importlib import import_module
import json
from pathlib import Path
import platform
import re
import secrets
from time import monotonic


ci = import_module("check-mpe-profile-negotiation")
MUID_LIMIT = 0xfffff00
DISCOVERY_SECONDS = 3
DISCOVERY_IDENTITY = bytes.fromhex("7d 00 00 01 00 01 00 01 00 00 00")
SESSION_CASES = {
    "complete": (10, None), "unrelated": (10, None),
    "disabled": (5, "MPE_CI_PROFILE_WITHDRAWN"),
    "removed": (5, "MPE_CI_PROFILE_WITHDRAWN"),
    "reconfigured": (5, "MPE_CI_ASSIGNMENT_CHANGED"),
    "invalidate-peer": (5, "MPE_CI_MUID_INVALIDATED"),
    "invalidate-local": (5, "MPE_CI_MUID_INVALIDATED"),
    "lost": (5, "MPE_CI_LINK_LOST"),
    "wrong-path": (0, "MPE_CI_DISCOVERY_MISMATCH"),
    "two-peers": (0, "MPE_CI_DISCOVERY_AMBIGUOUS"),
    "no-reply": (0, "MPE_CI_NO_REPLY"),
}
RECOVERY_CASES = {"local": None, "peer": None, "no-reset": "MPE_CI_RESET_UNCONFIRMED",
                  "stale-peer": "MPE_CI_DISCOVERY_MISMATCH"}


def discover(send, receive, initiator):
    request = ci.packet(0x7f, 0x70, initiator, ci.BROADCAST,
                        DISCOVERY_IDENTITY + b"\x04" + ci.uint7(ci.MAX_PACKET, 4) + b"\x00")
    send(request)
    deadline = monotonic() + DISCOVERY_SECONDS
    replies = []
    while (remaining := deadline - monotonic()) > 0:
        message = receive(remaining)
        if message is None:
            break
        if len(replies) == 16:
            raise ci.NegotiationRefusal("MPE_CI_DISCOVERY_AMBIGUOUS", "discovery", "Too many replies on the private link.")
        replies.append(message)
    if len(replies) != 1:
        code = "MPE_CI_DISCOVERY_AMBIGUOUS" if replies else "MPE_CI_NO_REPLY"
        raise ci.NegotiationRefusal(code, "discovery", "Expected one Discovery reply on the private link.")
    reply, = replies
    if (not ci.valid_sysex(reply) or len(reply) != 33 or reply[:6] != bytes.fromhex("f07e7f0d7102")
            or ci.read_uint7(reply[10:14]) != initiator or reply[30:32] != b"\x00\x7f"):
        raise ci.NegotiationRefusal("MPE_CI_DISCOVERY_MISMATCH", "discovery", "Discovery reply has the wrong format or path.")
    responder = ci.read_uint7(reply[6:10])
    if responder == initiator or responder >= MUID_LIMIT:
        raise ci.NegotiationRefusal("MPE_CI_DISCOVERY_MISMATCH", "discovery", "Invalid or conflicting responder MUID.")
    if not reply[25] & 4 or ci.read_uint7(reply[26:30]) < 128:
        raise ci.NegotiationRefusal("MPE_CI_PROFILE_UNAVAILABLE", "discovery", "The responder did not offer Profile Configuration.")
    return responder, {"request": request.hex(), "reply": reply.hex()}


def withdrawal(message, initiator, responder, route):
    if not ci.valid_sysex(message):
        raise ci.NegotiationRefusal("MPE_CI_MALFORMED_REPLY", "performance", "Invalid session notification.")
    source = ci.read_uint7(message[6:10])
    destination = ci.read_uint7(message[10:14])
    if message[1:6] == b"\x7e\x7f\x0d\x7e\x02" and destination == ci.BROADCAST and len(message) == 19:
        target = ci.read_uint7(message[14:-1])
        if target in (initiator, responder):
            return "MPE_CI_MUID_INVALIDATED"
    if (message[1:4] == bytes([0x7e, route["manager"] - 1, 0x0d]) and message[5] == 2
            and source == responder and destination == ci.BROADCAST and message[14:19] == ci.PROFILE):
        operation = message[4]
        if operation in (0x24, 0x25, 0x27) and len(message) != (20 if operation == 0x27 else 22):
            raise ci.NegotiationRefusal("MPE_CI_MALFORMED_REPLY", "performance", "Incomplete report for the active zone.")
        if operation in (0x25, 0x27):
            return "MPE_CI_PROFILE_WITHDRAWN"
        if operation == 0x24 and ci.read_uint7(message[19:-1]) != 1 + len(route["members"]):
            return "MPE_CI_ASSIGNMENT_CHANGED"
    return None


def send_performance(send, receive, messages, initiator, responder, route):
    sent = []
    held = {}
    for entry in messages:
        _, note, kind, message = entry
        send(bytes(message))
        sent.append(entry)
        if kind == "note-on":
            held[note] = None
        elif kind == "note-off":
            del held[note]
        # The local fixture acknowledges one input packet at a time. An empty
        # line is a transport marker, never a MIDI message.
        reply = receive()
        if reply is None:
            return sent, {"code": "MPE_CI_LINK_LOST", "heldNoteIds": list(held)}
        if reply:
            try:
                reason = withdrawal(reply, initiator, responder, route)
            except ci.NegotiationRefusal as error:
                return sent, {**error.diagnostic, "heldNoteIds": list(held)}
            if reason:
                return sent, {"code": reason, "notification": reply.hex(), "heldNoteIds": list(held)}
    return sent, None


def establish_route(send, receive, initiator, *, expected_peer=None, retired_peer=None):
    responder, discovery = discover(send, receive, initiator)
    if ((expected_peer is not None and responder != expected_peer)
            or (retired_peer is not None and responder == retired_peer)):
        raise ci.NegotiationRefusal("MPE_CI_DISCOVERY_MISMATCH", "rediscovery",
                                   "Rediscovery did not establish the expected fresh route.")
    transcript = []

    def exchange(request):
        send(request)
        reply = receive()
        transcript.append({"request": request.hex(), "reply": reply.hex() if reply else None})
        return reply

    route = ci.negotiate(exchange, initiator, responder, 0, 2)
    return responder, discovery, route, transcript


def planned_messages(score, route):
    result = import_module("check-mpe-adoption").prepare(score, route)
    if result["status"] != "prepared":
        raise AssertionError(result)
    return result["messages"]


def check_session(score, scenario):
    initiator = secrets.randbelow(MUID_LIMIT)
    with ci.reference_peer(f"session-{scenario}") as (send, receive):
        try:
            responder, discovery, route, transcript = establish_route(send, receive, initiator)
            sent, diagnostic = send_performance(send, receive, planned_messages(score, route), initiator, responder, route)
            return {"status": "stopped" if diagnostic else "sent", "discovery": discovery,
                    "route": route, "profileExchange": transcript, "sent": sent, "diagnostic": diagnostic}
        except ci.NegotiationRefusal as error:
            return {"status": "refused", "sent": [], "diagnostic": error.diagnostic}


def check_recovery(score, scenario):
    initiator = secrets.randbelow(MUID_LIMIT)
    with ci.reference_peer(f"recover-{scenario}") as (send, receive):
        responder, discovery, route, transcript = establish_route(send, receive, initiator)
        sent, stop = send_performance(send, receive, planned_messages(score, route), initiator, responder, route)
        if not stop or stop["code"] != "MPE_CI_MUID_INVALIDATED":
            raise AssertionError("Expected withdrawal of the first route.")
        target = ci.read_uint7(bytes.fromhex(stop["notification"])[14:-1])
        new_initiator = initiator
        if target == initiator:
            while new_initiator in (initiator, responder):
                new_initiator = secrets.randbelow(MUID_LIMIT)
        first = {"initiator": initiator, "responder": responder, "discovery": discovery, "profileExchange": transcript,
                 "sent": sent, "diagnostic": stop}

        # This empty record is the isolated fixture's reset control, not SysEx.
        # A MIDI driver must never forward it onto a physical MIDI link.
        send(b"")
        cleared = receive()
        if cleared != bytes([len(stop["heldNoteIds"]), 0]):
            return {"status": "refused", "first": first, "restartSent": [],
                    "diagnostic": {"code": "MPE_CI_RESET_UNCONFIRMED"}}
        try:
            new_responder, new_discovery, new_route, new_transcript = establish_route(
                send, receive, new_initiator, expected_peer=responder if target == initiator else None,
                retired_peer=responder if target == responder else None)
        except ci.NegotiationRefusal as error:
            return {"status": "refused", "first": first, "restartSent": [], "diagnostic": error.diagnostic}
        restarted, ended = send_performance(send, receive, planned_messages(score, new_route),
                                              new_initiator, new_responder, new_route)
        if ended:
            raise AssertionError(ended)
        return {"status": "restarted", "first": first, "fixtureClearedNotes": cleared[0],
                "restartInitiator": new_initiator, "restartResponder": new_responder,
                "restartDiscovery": new_discovery, "restartProfileExchange": new_transcript,
                "restartSent": restarted}


def replay_route(discovery, transcript):
    request = bytes.fromhex(discovery["request"])
    initiator = ci.read_uint7(request[6:10])
    replies = iter((bytes.fromhex(discovery["reply"]), None,
                    *(bytes.fromhex(row["reply"]) for row in transcript)))
    requests = []
    responder, _, route, _ = establish_route(requests.append, lambda *_: next(replies, None), initiator)
    if requests != [request, *(bytes.fromhex(row["request"]) for row in transcript)]:
        raise ValueError("Recorded requests differ from the replayed negotiation.")
    return initiator, responder, route


def check_stopped_diagnostic(name, diagnostic, initiator, responder, route, messages):
    held = {}
    for _, note, kind, _ in messages:
        if kind == "note-on":
            held[note] = None
        elif kind == "note-off":
            del held[note]
    if diagnostic["heldNoteIds"] != list(held):
        raise ValueError(f"{name}: held notes do not match the sent events.")
    if diagnostic["code"] != "MPE_CI_LINK_LOST":
        notification = bytes.fromhex(diagnostic["notification"])
        if withdrawal(notification, initiator, responder, route) != diagnostic["code"]:
            raise ValueError(f"{name}: notification does not explain the stop.")
        operation = {"disabled": 0x25, "removed": 0x27}.get(name)
        if operation is not None and notification[4] != operation:
            raise ValueError(f"{name}: the withdrawal operation differs from the fixture.")
        if name.startswith("invalidate-") or name in RECOVERY_CASES:
            target = initiator if name in {"invalidate-local", "local"} else responder
            if ci.read_uint7(notification[14:-1]) != target:
                raise ValueError(f"{name}: unexpected invalidated MUID.")


def verify_reports(plan, session, recovery):
    if any(report["scoreSha256"] != plan["scoreSha256"] for report in (session, recovery)):
        raise ValueError("The reports do not identify the reopened Score.")
    if session["cases"].keys() != SESSION_CASES.keys() or recovery["recoveryCases"].keys() != RECOVERY_CASES.keys():
        raise ValueError("The reports do not contain the complete case sets.")
    messages = plan["messages"]
    for name, (count, code) in SESSION_CASES.items():
        row = session["cases"][name]
        diagnostic = row["diagnostic"]
        status = "sent" if code is None else "stopped" if count else "refused"
        if row["status"] != status or row["sent"] != messages[:count] or (diagnostic or {}).get("code") != code:
            raise ValueError(f"{name}: session outcome differs from the fixture.")
        if count:
            initiator, responder, route = replay_route(row["discovery"], row["profileExchange"])
            if route != row["route"]:
                raise ValueError(f"{name}: reported route differs from negotiation.")
            if diagnostic:
                check_stopped_diagnostic(name, diagnostic, initiator, responder, route, row["sent"])
    for name, code in RECOVERY_CASES.items():
        row = recovery["recoveryCases"][name]
        first = row["first"]
        initiator, responder, route = replay_route(first["discovery"], first["profileExchange"])
        if (first["sent"] != messages[:5] or first["diagnostic"]["code"] != "MPE_CI_MUID_INVALIDATED"
                or (first["initiator"], first["responder"]) != (initiator, responder)):
            raise ValueError(f"{name}: first session does not match the interrupted fixture.")
        check_stopped_diagnostic(name, first["diagnostic"], initiator, responder, route, first["sent"])
        if code:
            if row["status"] != "refused" or row["restartSent"] or row["diagnostic"]["code"] != code:
                raise ValueError(f"{name}: invalid recovery was not refused.")
            continue
        new_initiator, new_responder, new_route = replay_route(row["restartDiscovery"], row["restartProfileExchange"])
        if (row["status"] != "restarted" or row["restartSent"] != messages or row["fixtureClearedNotes"] != 2
                or new_route != route or (row["restartInitiator"], row["restartResponder"]) != (new_initiator, new_responder)
                or (name == "local" and (new_initiator == initiator or new_responder != responder))
                or (name == "peer" and (new_initiator != initiator or new_responder == responder))):
            raise ValueError(f"{name}: restart does not use the required fresh route.")


def verification_receipt(plan, session, recovery):
    verify_reports(plan, json.loads(session), json.loads(recovery))
    return {"scoreSha256": plan["scoreSha256"], "sessionSha256": sha256(session).hexdigest(),
            "recoverySha256": sha256(recovery).hexdigest(), "sessionCases": len(SESSION_CASES),
            "recoveryCases": len(RECOVERY_CASES)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--recovery", action="store_true", help="Exercise a separate fresh-route restart on the private link")
    mode.add_argument("--verify", nargs=2, type=Path, metavar=("SESSION", "RECOVERY"),
                      help="Check retained reports against the reopened plan without starting a peer")
    parser.add_argument("--source-commit", help="Record the verified capture's source commit and execution environment")
    args = parser.parse_args()
    if args.source_commit and (not args.verify or not re.fullmatch(r"[0-9a-f]{40}", args.source_commit)):
        parser.error("--source-commit requires --verify and a 40-digit lowercase Git SHA.")
    planner = import_module("check-mpe-adoption")
    archive, score, plan = planner.read_replay_plan(args.plan)
    if args.verify:
        session, recovery = (path.read_bytes() for path in args.verify)
        try:
            receipt = verification_receipt(plan, session, recovery)
        except (ValueError, KeyError, TypeError, ci.NegotiationRefusal) as error:
            parser.exit(1, f"MIDI-CI report verification failed: {error}\n")
        if args.source_commit:
            receipt.update(sourceCommit=args.source_commit, sdkVersion=planner.SDK_VERSION,
                           os=platform.system(), architecture=platform.machine(),
                           fixtureSha256=sha256(archive).hexdigest())
        print(json.dumps(receipt))
        return
    if args.recovery:
        cases = {}
        for case, error in RECOVERY_CASES.items():
            result = check_recovery(score, case)
            if result["first"]["sent"] != plan["messages"][:5]:
                raise AssertionError(result)
            if error is None:
                if result["restartSent"] != plan["messages"] or result["fixtureClearedNotes"] != 2:
                    raise AssertionError(result)
            elif result["restartSent"] or result["diagnostic"]["code"] != error:
                raise AssertionError(result)
            cases[case] = result
        print(json.dumps({"scoreSha256": plan["scoreSha256"], "recoveryCases": cases}, indent=2))
        return
    cases = {}
    for scenario, (count, code) in SESSION_CASES.items():
        result = check_session(score, scenario)
        if (result["sent"] != plan["messages"][:count]
                or (result["diagnostic"] or {}).get("code") != code):
            raise AssertionError(result)
        cases[scenario] = result
    print(json.dumps({"scoreSha256": plan["scoreSha256"], "cases": cases}, indent=2))


if __name__ == "__main__":
    main()
