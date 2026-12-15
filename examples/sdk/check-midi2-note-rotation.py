# SPDX-License-Identifier: MIT
"""Plan the stacked-note fixture for a dedicated MIDI 2.0 destination."""

import argparse
from hashlib import sha256
import json
from pathlib import Path

from ostf_sdk import SDK_VERSION, OstfpLimits, inspect_edition_ostfp, package_score
from ostf_sdk import read_core_midi_event_window, read_core_visit_note_window


HERE = Path(__file__).resolve().parent
LIMITS = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=8)
HOST = {"group": 4, "channel": 3, "indexCount": 2, "pitchAttribute": True,
        "perNoteManagement": True, "polyPressure": True, "dedicatedChannel": True}
CAUSES = {
    "UMP_ROUTE_UNCONFIRMED": "A dedicated route with Pitch 7.9, Per-Note Management and Poly Pressure is required.",
    "UMP_INDEX_CAPACITY": "No distinct Note Index remains for the overlapping note.",
    "UMP_PRESSURE_TARGET_INACTIVE": "The pressure target is outside its open gate.",
}


def refuse(code, target, tick=None):
    diagnostic = {"code": code, "targetId": target, "cause": CAUSES[code]}
    if tick is not None:
        diagnostic["sourceTick"] = tick
    return {"status": "refused", "diagnostic": diagnostic, "packets": []}


def scale_7_bit(value, width):
    low_bits = width - 7
    high = value << low_bits
    if value <= 64:
        return high
    pattern = f"{value & 63:06b}" * ((low_bits + 5) // 6)
    return high | int(pattern[:low_bits], 2)


def prepare(score, host):
    if not all(host.get(capability) is True for capability in
               ("pitchAttribute", "perNoteManagement", "polyPressure", "dedicatedChannel")):
        return refuse("UMP_ROUTE_UNCONFIRMED", "lead")
    group, channel, capacity = (host[key] for key in ("group", "channel", "indexCount"))
    if not 0 <= group <= 15 or not 1 <= channel <= 16 or not 1 <= capacity <= 128:
        raise ValueError("The fixture requires a valid UMP Group, Channel and Note Index budget.")
    gates = read_core_visit_note_window(score, "stacked-plan", 0, 8, len(score), 2000)
    pressure, = read_core_midi_event_window(score, "lead", "stacked", 0, 8, len(score), 2000)
    notes = {gate.note.id: gate.note for gate in gates}
    target = notes[pressure.target_note_id]
    if pressure.type != "polyPressure" or pressure.pitch != target.pitch or not 0 <= pressure.value <= 127:
        raise ValueError("The fixture requires targeted 7-bit Poly Pressure.")
    if not target.start_tick < pressure.start_tick < target.end_tick:
        return refuse("UMP_PRESSURE_TARGET_INACTIVE", pressure.id, pressure.start_tick)

    timeline = [(pressure.start_tick, 2, target.id)]
    for gate in gates:
        note = gate.note
        if (gate.visit_id != "stacked-visit" or note.start_tick != gate.performance_start_tick
                or note.end_tick != gate.performance_end_tick or note.probability != 1
                or not 0 <= note.pitch <= 127 or not 1 <= note.velocity <= 127):
            raise ValueError("The fixture requires deterministic, unclipped MIDI notes in one Visit.")
        timeline.extend(((note.start_tick, 1, note.id), (note.end_tick, 0, note.id)))
    available = set(range(capacity))
    active = {}
    packets = []
    prefix = 0x40000000 | (group << 24) | ((channel - 1) << 16)

    def emit(tick, note_id, opcode, index, field, value):
        header = prefix | (opcode << 20) | (index << 8) | field
        packets.append({"sourceTick": tick, "noteId": note_id, "words": [header, value]})

    for tick, kind, note_id in sorted(timeline):
        if kind == 0:
            index = active.pop(note_id)
            emit(tick, note_id, 8, index, 0, 0x80000000)
            available.add(index)
        elif kind == 1:
            if not available:
                return refuse("UMP_INDEX_CAPACITY", note_id, tick)
            index = min(available)
            available.remove(index)
            active[note_id] = index
            note = notes[note_id]
            emit(tick, note_id, 15, index, 3, 0)
            emit(tick, note_id, 9, index, 3, (scale_7_bit(note.velocity, 16) << 16) | (note.pitch << 9))
        else:
            emit(tick, note_id, 10, active[note_id], 0, scale_7_bit(pressure.value, 32))
    return {"status": "prepared", "packets": packets, "losses": [
        {"code": "UMP_SCORE_IDS_OMITTED", "targetId": "lead",
         "cause": "OSTF note IDs are side metadata; only scoped Note Indexes are carried in UMP."},
    ]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New directory for two OSTFP scores and the UMP report")
    args = parser.parse_args()
    score = json.loads((HERE / "stacked-notes.ostf").read_bytes())
    clip = score["tracks"][0]["clips"][0]
    clip["notes"][0]["duration"] = 6
    clip["notes"][1]["duration"] = 2
    clip["notes"].append({"id": "third-a", "start": 4, "duration": 4, "pitch": 69, "velocity": 70})
    clip["midiEvents"][0]["value"] = 96
    archives = {}
    cases = []
    for name, changes, late in (("prepared", {}, False), ("one-index", {"indexCount": 1}, False),
                                ("missing-reset", {"perNoteManagement": False}, False),
                                ("shared-channel", {"dedicatedChannel": False}, False), ("late-pressure", {}, True)):
        if late:
            clip["midiEvents"][0]["start"] = 6
        source = json.dumps(score).encode("utf-8")
        asset = "late" if late else "stacked"
        if asset not in archives:
            archives[asset] = package_score(source, LIMITS, "ump-rotation", "MIDI 2.0 Note Indexes").original.copy_bytes()
        reopened = inspect_edition_ostfp(archives[asset], LIMITS).score.original.copy_bytes()
        if reopened != source:
            raise AssertionError("The input Score changed.")
        host = {**HOST, **changes}
        cases.append({"id": name, "score": asset, "scoreSha256": sha256(reopened).hexdigest(),
                      "host": host, **prepare(reopened, host)})
    args.output.mkdir()
    for asset, data in archives.items():
        (args.output / f"{asset}.ostfp").write_bytes(data)
    (args.output / "report.json").write_text(json.dumps({"sdkVersion": SDK_VERSION, "cases": cases}, indent=2) + "\n",
                                          encoding="utf-8")


if __name__ == "__main__":
    main()
