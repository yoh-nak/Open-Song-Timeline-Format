# SPDX-License-Identifier: MIT
"""Compare three scoped MIDI routes against the same unmodified OSTF Score."""

from hashlib import sha256
from importlib import import_module
import json
from pathlib import Path

from ostf_sdk import SDK_VERSION


def build_report(source):
    midi1 = import_module("check-instrument-preset-transfer")
    mpe = import_module("check-mpe-adoption")
    ump = import_module("check-midi2-note-rotation")
    ambiguity = midi1.same_channel_midi1_refusal(source)
    mpe_host = {"profile": "midi-ci-mpe", "manager": 1, "members": [2, 3]}
    mpe_plan = mpe.prepare(source, mpe_host)
    ump_plan = ump.prepare(source, ump.HOST)

    if ambiguity["targetNoteId"] != "first-a" or set(ambiguity["activeNoteIds"]) != {"first-a", "second-a"}:
        raise ValueError("The same-channel refusal must identify both overlapping notes.")
    mpe_pressure = [message for message in mpe_plan["messages"] if message[2] == "pressure"]
    if mpe_pressure != [[3, "first-a", "pressure", [0xD1, 32]]]:
        raise ValueError("MPE pressure must address the first note on member channel 2.")
    ump_pressure = [packet for packet in ump_plan["packets"] if (packet["words"][0] >> 20) & 15 == 10]
    if ump_pressure != [{"sourceTick": 3, "noteId": "first-a", "words": [0x44A20000, 0x40000000]}]:
        raise ValueError("UMP pressure must address the first note at Note Index 0.")
    if [loss["code"] for loss in ump_plan["losses"]] != ["UMP_SCORE_IDS_OMITTED"]:
        raise ValueError("The UMP plan must report the omitted OSTF note IDs.")

    capacity = {
        "mpe": mpe.prepare(source, {**mpe_host, "members": [2]}),
        "midi2Ump": ump.prepare(source, {**ump.HOST, "indexCount": 1}),
    }
    unconfirmed = {
        "mpe": mpe.prepare(source, None),
        "midi2Ump": ump.prepare(source, {**ump.HOST, "dedicatedChannel": False}),
    }
    for result, output, code, target, tick in (
        (capacity["mpe"], "messages", "MPE_MEMBER_CAPACITY", "second-a", 2),
        (capacity["midi2Ump"], "packets", "UMP_INDEX_CAPACITY", "second-a", 2),
        (unconfirmed["mpe"], "messages", "MPE_PROFILE_UNCONFIRMED", "lead", None),
        (unconfirmed["midi2Ump"], "packets", "UMP_ROUTE_UNCONFIRMED", "lead", None),
    ):
        diagnostic = result["diagnostic"]
        if (result["status"] != "refused" or result[output]
                or diagnostic["code"] != code or not diagnostic["cause"]
                or (diagnostic["targetId"], diagnostic.get("sourceTick")) != (target, tick)):
            raise ValueError(f"The {code} refusal did not report its expected target or suppress output.")

    return {
        "sdkVersion": SDK_VERSION,
        "scoreSha256": sha256(source).hexdigest(),
        "routes": {
            "midi1SameChannel": {
                "status": ambiguity["status"],
                "messages": [],
                "diagnostic": {
                    "code": ambiguity["code"],
                    "targetId": ambiguity["eventId"],
                    "sourceTick": ambiguity["sourceTick"],
                    "cause": "Channel and pitch identify both active notes.",
                },
                "activeNoteIds": ambiguity["activeNoteIds"],
            },
            "mpe": {"host": mpe_host, **mpe_plan},
            "midi2Ump": {"host": ump.HOST, **ump_plan},
        },
        "capacityRefusals": capacity,
        "unconfirmedRoutes": unconfirmed,
    }


def main():
    source = Path(__file__).with_name("stacked-notes.ostf").read_bytes()
    print(json.dumps(build_report(source), indent=2))


if __name__ == "__main__":
    main()
