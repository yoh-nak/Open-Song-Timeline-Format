# SPDX-License-Identifier: MIT
"""Prepare or decline a scoped OSTF-to-MPE plan without a hardware MIDI port."""

import argparse
from hashlib import sha256
import json
from pathlib import Path

from ostf_sdk import (
    SDK_VERSION, OstfpLimits, inspect_edition_ostfp, package_score,
    read_core_midi_event_window, read_core_note_window, read_core_visit_note_window,
)


HERE = Path(__file__).resolve().parent
LIMITS = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=8)
CAUSES = {
    "MPE_MEMBER_CAPACITY": "An overlapping note has no dedicated member channel.",
    "MPE_PROFILE_UNCONFIRMED": "The host has no confirmed MIDI-CI MPE Profile route.",
    "MPE_HOST_ZONE_INVALID": "The supplied member channels are not contiguous after the Manager.",
    "MPE_SAVED_ZONE_REQUIRES_MAPPING": "A saved MPE zone needs an explicit remapping policy.",
    "MPE_EXPRESSION_MAPPING_REQUIRED": "The target supports only explicitly note-scoped polyphonic pressure here.",
    "MPE_PRESSURE_TARGET_INACTIVE": "The pressure target has no active member at that Source Tick.",
}


def refusal(code, target_id, source_tick=None):
    diagnostic = {"code": code, "targetId": target_id, "cause": CAUSES[code]}
    if source_tick is not None:
        diagnostic["sourceTick"] = source_tick
    return {"status": "refused", "diagnostic": diagnostic, "messages": []}


def fixture_score(source, case):
    score = json.loads(source)
    track, = score["tracks"]
    clip, = track["clips"]
    clip["notes"].append({"id": "third-a", "start": 4, "duration": 4, "pitch": 69, "velocity": 70})
    if case.get("savedZone") == "upper":
        track["midi"] = {"mode": "mpe", "mpe": {"zone": "upper", "memberChannelCount": 2}}
    if case.get("expressionType") == "pitchBend":
        event, = clip["midiEvents"]
        event.pop("pitch")
        event.pop("value")
        event.update({"type": "pitchBend", "value14": 9100})
    if "expressionTick" in case:
        clip["midiEvents"][0]["start"] = case["expressionTick"]
    return json.dumps(score).encode("utf-8")


def prepare(score, host, *, linear_end_tick=None):
    track, = json.loads(score)["tracks"]
    track_id = track["id"]
    if host is None or host["profile"] != "midi-ci-mpe":
        return refusal("MPE_PROFILE_UNCONFIRMED", track_id)
    manager, members = host["manager"], host["members"]
    if (not 1 <= manager <= 15 or not members or manager + len(members) > 16
            or members != list(range(manager + 1, manager + len(members) + 1))):
        return refusal("MPE_HOST_ZONE_INVALID", track_id)
    if track.get("midi", {}).get("mode") == "mpe":
        return refusal("MPE_SAVED_ZONE_REQUIRES_MAPPING", track_id)
    clip, = track["clips"]
    if linear_end_tick is None:
        end_tick = 8
        gates = read_core_visit_note_window(score, "stacked-plan", 0, end_tick, len(score), 2000)
        if any(gate.visit_id != "stacked-visit" or gate.note.start_tick != gate.performance_start_tick
               or gate.note.end_tick != gate.performance_end_tick for gate in gates):
            raise AssertionError("The fixture requires unclipped notes on one source interval.")
        saved_notes = [gate.note for gate in gates]
    else:
        end_tick = linear_end_tick
        saved_notes = read_core_note_window(score, 0, end_tick, len(score), 2000, track_id, clip["id"])
    notes = {note.id: note for note in saved_notes}
    pressure = read_core_midi_event_window(score, track_id, clip["id"], 0, end_tick, len(score), 2000)
    timeline = []
    for note in saved_notes:
        if note.pitch is None or not note.velocity or note.probability != 1 or note.end_tick > end_tick:
            raise AssertionError("The fixture requires deterministic, unclipped notes on one source interval.")
        timeline.extend(((note.start_tick, 1, note.id, None), (note.end_tick, 0, note.id, None)))
    for event in pressure:
        note = notes.get(event.target_note_id)
        if event.type != "polyPressure" or note is None or event.pitch != note.pitch:
            return refusal("MPE_EXPRESSION_MAPPING_REQUIRED", event.id, event.start_tick)
        if not note.start_tick < event.start_tick < note.end_tick:
            return refusal("MPE_PRESSURE_TARGET_INACTIVE", event.id, event.start_tick)
        timeline.append((event.start_tick, 2, note.id, event.value))

    active = {}
    available = set(members)
    messages = []
    timeline.sort(key=lambda moment: (moment[0], moment[1]))
    for tick, kind, note_id, value in timeline:
        note = notes[note_id]
        if kind == 0:
            member = active.pop(note_id)
            messages.append([tick, note_id, "note-off", [0x80 | (member - 1), note.pitch, 0]])
            available.add(member)
        elif kind == 1:
            if not available:
                return refusal("MPE_MEMBER_CAPACITY", note_id, tick)
            member = min(available)
            available.remove(member)
            active[note_id] = member
            messages.extend([
                [tick, note_id, "initial-pressure", [0xD0 | (member - 1), 0]],
                [tick, note_id, "note-on", [0x90 | (member - 1), note.pitch, note.velocity]],
            ])
        else:
            member = active[note_id]
            messages.append([tick, note_id, "pressure", [0xD0 | (member - 1), value]])
    return {"status": "prepared", "messages": messages}


def read_replay_plan(directory):
    plan = json.loads((directory / "report.json").read_bytes())
    archive = (directory / "isolated-members.ostfp").read_bytes()
    score = inspect_edition_ostfp(archive, LIMITS).score.original.copy_bytes()
    result = next(item for item in plan["cases"] if item["id"] == "isolated-members")
    vector = json.loads((HERE / "mpe-adoption-vectors.json").read_bytes())["cases"][0]
    expected = prepare(score, vector["host"])
    if (result["scoreSha256"] != sha256(score).hexdigest() or expected["status"] != "prepared"
            or result["status"] != expected["status"] or result["messages"] != expected["messages"]
            or expected["messages"] != vector["messages"]):
        raise ValueError("The plan does not match the reopened fixture and expected MIDI bytes.")
    return archive, score, result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New directory for the score archives and replay report")
    args = parser.parse_args()
    source = (HERE / "stacked-notes.ostf").read_bytes()
    fixture = json.loads((HERE / "mpe-adoption-vectors.json").read_bytes())
    archives, results = {}, []
    for case in fixture["cases"]:
        score = fixture_score(source, case)
        packed = package_score(score, LIMITS, "mpe-pressure", "MPE note pressure")
        payload = packed.original.copy_bytes()
        reopened = inspect_edition_ostfp(payload, LIMITS).score.original.copy_bytes()
        if reopened != score:
            raise AssertionError("The package changed the score bytes.")
        result = prepare(reopened, case["host"])
        if result["status"] != case["status"] or result["messages"] != case.get("messages", []):
            raise AssertionError((case["id"], result))
        if "diagnostic" in case:
            diagnostic = result["diagnostic"]
            if {key: value for key, value in diagnostic.items() if key != "cause"} != case["diagnostic"]:
                raise AssertionError((case["id"], diagnostic))
        archives[case["id"]] = payload
        results.append({"id": case["id"], "scoreSha256": sha256(reopened).hexdigest(), **result})
    args.output.mkdir()
    for name, archive in archives.items():
        (args.output / f"{name}.ostfp").write_bytes(archive)
    report = json.dumps({"sdkVersion": SDK_VERSION, "cases": results}, indent=2)
    (args.output / "report.json").write_text(report + "\n", encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
