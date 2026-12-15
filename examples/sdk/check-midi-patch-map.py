# SPDX-License-Identifier: MIT
"""Resolve a Visit's MIDI sound selection against a receiver's local patch map."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess

from ostf_sdk import OstfpLimits, SdkError, inspect_edition_ostfp


HERE = Path(__file__).resolve().parent
LIMITS = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=8)
CAUSES = {
    "REFERENCE.PATCH_MAP_MISSING": "No local association matches the bus, channel, bank and program.",
    "REFERENCE.PATCH_MAP_AMBIGUOUS": "Multiple local associations match the same selection.",
    "REFERENCE.PATCH_INSTRUMENT_UNAVAILABLE": "The destination instrument is unavailable in the local host.",
    "REFERENCE.PATCH_STATE_MISSING": "The locally assigned instrument state is missing.",
    "REFERENCE.PATCH_STATE_STALE": "The local instrument state differs from the mapped digest.",
    "REFERENCE.MIDI_ENTRY_MISSING_BANK": "Both Bank Select values must precede the Program Change.",
    "REFERENCE.MIDI_ENTRY_AMBIGUOUS_ORDER": "The saved event order does not disambiguate the bank and program.",
    "REFERENCE.MIDI_ENTRY_UNRESOLVED_ROUTE": "The saved program has no resolved bus and channel.",
}


def digest(source):
    return sha256(source).hexdigest()


def inspect_patch_source(project, plan_id, visit_id, *, locator=None):
    entry = project.inspect_visit_playback(plan_id, visit_id, 0, 1000).fixed_events
    programs = [row for row in entry.midi_entry_order if row.event.event_type == "programChange"]
    if locator is not None:
        programs = [row for row in programs if (row.event.track_id, row.event.clip_id, row.event.event_id) == locator]
        if len(programs) != 1:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Expected one matching Program Change at the Visit entry.",
                           pointer="/source/eventId")
    program, = programs
    event = program.event
    bank = next((row for row in entry.midi_entry_programs if row.program == program), None)
    location = {"memberPath": project.score_path, "eventId": event.event_id, "trackId": event.track_id,
                "clipId": event.clip_id, "visitId": visit_id, "sourceTick": event.source_entry_tick}
    selection = {"busId": event.bus_id, "channel": event.effective_channel, "program": program.value,
                 "bankMsb": bank.bank_msb if bank else None, "bankLsb": bank.bank_lsb if bank else None}
    refusal = {None: "REFERENCE.MIDI_ENTRY_UNRESOLVED_ROUTE", "missing-bank": "REFERENCE.MIDI_ENTRY_MISSING_BANK",
               "ambiguous-order": "REFERENCE.MIDI_ENTRY_AMBIGUOUS_ORDER"}.get(bank.status if bank else None)
    return selection, location, refusal


def prepare_patch(project, plan_id, visit_id, associations, available, states):
    selection, location, source_refusal = inspect_patch_source(project, plan_id, visit_id)
    def refused(code):
        return {"selection": selection, "target": None, "diagnostic": {"code": code, **location, "cause": CAUSES[code]}}

    if source_refusal is not None:
        return refused(source_refusal)
    matches = [target for key, target in associations if key == selection]
    if len(matches) != 1:
        return refused("REFERENCE.PATCH_MAP_AMBIGUOUS" if matches else "REFERENCE.PATCH_MAP_MISSING")
    target, = matches
    if (target["format"], target["pluginId"]) not in available:
        return refused("REFERENCE.PATCH_INSTRUMENT_UNAVAILABLE")
    state = states.get(target["stateId"])
    if state is None:
        return refused("REFERENCE.PATCH_STATE_MISSING")
    if digest(state) != target["sha256"]:
        return refused("REFERENCE.PATCH_STATE_STALE")
    return {"selection": selection, "target": dict(target), "diagnostic": None}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("midi_entry", type=Path, help="Archives from check-midi-entry.py")
    parser.add_argument("instrument", type=Path, help="Matching OSTFP from check-instrument-preset-transfer.py")
    parser.add_argument("host", type=Path, help="Trusted local CLAP reference host")
    parser.add_argument("module", type=Path, help="Trusted local polyphonic sine module")
    parser.add_argument("report", type=Path, help="New report file")
    args = parser.parse_args()
    vector = json.loads((HERE / "midi-patch-vectors.json").read_bytes())
    key, target = vector["selection"], vector["target"]
    bundle = args.instrument.read_bytes()
    receiver = inspect_edition_ostfp(bundle, LIMITS)
    slot, = receiver.inspect_production_device_chain("lead-channel")
    if slot.state.status != "bound" or (slot.plugin["format"], slot.plugin["pluginId"]) != (target["format"], target["pluginId"]):
        raise ValueError("The receiver's instrument state is not bound to the expected instrument.")
    state = slot.state_bytes.copy_bytes()
    if digest(state) != target["sha256"]:
        raise ValueError("The receiver's fixture state changed.")
    command = [str(path.resolve(strict=True)) for path in (args.host, args.module)]
    cases = []
    for case in vector["cases"]:
        path = args.midi_entry / (case["archive"] + ".ostfp")
        source = path.read_bytes()
        project = inspect_edition_ostfp(source, LIMITS)
        mode = case["mode"]
        associations = {
            "other-bank": [({**key, "bankLsb": 7}, target)],
            "other-bus": [({**key, "busId": "another-bus"}, target)],
            "duplicate": [(key, target), (key, {**target, "stateId": "other-choice"})],
        }.get(mode, [(key, target)])
        installed_id = "example.other" if mode == "other-instrument" else target["pluginId"]
        states = {} if mode == "missing-state" else {target["stateId"]: state + b"?" if mode == "stale-state" else state}
        result = prepare_patch(project, vector["planId"], vector["visitId"], associations,
                               {("clap", installed_id)}, states)
        observation = None
        found = result["diagnostic"]
        if (found["code"] if found else None) != case["code"]:
            raise AssertionError(result)
        if result["target"]:
            supplied = states[result["target"]["stateId"]]
            response = subprocess.run([*command, "--sine-state-recall"], input=(supplied.hex() + "\n").encode("ascii"),
                                      capture_output=True, check=True, timeout=30)
            observation = json.loads(response.stdout)
            if observation != {"status": "render-matched", "gain": 0.5, "stateHex": state.hex()}:
                raise AssertionError(observation)
        if project.original.copy_bytes() != source or path.read_bytes() != source:
            raise AssertionError("Patch preparation changed the source OSTFP.")
        cases.append({"id": case["id"], "archiveSha256": digest(source), **result, "host": observation})
    if receiver.original.copy_bytes() != bundle or args.instrument.read_bytes() != bundle:
        raise AssertionError("Patch preparation changed the receiver's state archive.")
    with args.report.open("x", encoding="utf-8", newline="\n") as output:
        json.dump({"receiverArchiveSha256": digest(bundle), "cases": cases}, output, indent=2)
        output.write("\n")
    print("Verified one instrument recall and nine refusals with the original archives retained.")


if __name__ == "__main__":
    main()
