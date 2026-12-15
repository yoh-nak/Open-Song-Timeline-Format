# SPDX-License-Identifier: MIT
"""Verify a saved Visit's Bank Select and Program Change for two in-memory MIDI transports."""

import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo

from ostf_sdk import SDK_VERSION, OstfpLimits, inspect_edition_ostfp


HERE = Path(__file__).resolve().parent
LIMITS = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=8)


def fixture_project(base, vectors, case, events):
    def read(path):
        return json.loads(base.read_member(path).copy_bytes())

    manifest = read("manifest.json")
    score = read("score.ostf")
    production = read("production.json")
    bus_id = vectors["busId"]
    track = next(track for track in score["tracks"] if track["id"] == "lead")
    track["midi"] = {"mode": case.get("trackMode", "singleChannel"), "busId": bus_id}
    if track["midi"]["mode"] == "singleChannel":
        track["midi"]["channel"] = vectors["channel"]
    track["clips"][0]["midiEvents"] = events
    score["midi"] = {"buses": [{"id": bus_id, "name": "Logical voice destination"}]}
    score["performancePlans"] = [{
        "id": "excerpt", "mode": "orderedFinite", "defaultRealization": "fixed",
        "visits": [{"id": "entry", "ordinal": 0, "parts": [],
                    "sourceRange": {"start": vectors["sourceTick"], "duration": 960}}],
    }]
    score_bytes = json.dumps(score).encode("utf-8")
    score_sha = sha256(score_bytes).hexdigest()
    manifest["score"]["sha256"] = score_sha
    production["score"]["sha256"] = score_sha
    production_bytes = json.dumps(production).encode("utf-8")
    manifest["documents"][0]["sha256"] = sha256(production_bytes).hexdigest()
    replacements = {"manifest.json": json.dumps(manifest).encode("utf-8"),
                    "score.ostf": score_bytes, "production.json": production_bytes}
    output = BytesIO()
    with ZipFile(output, "w") as archive:
        for path in base.member_paths:
            data = replacements[path] if path in replacements else base.read_member(path).copy_bytes()
            archive.writestr(ZipInfo(path), data)
    return output.getvalue()


def check_entry(project, vectors, case):
    inspection = project.inspect_visit_playback("excerpt", "entry", 0, 1000).fixed_events
    bank = None
    program = next(row for row in inspection.midi_entry_order if row.event.event_id == "select-program")
    messages = []
    ump_words = []
    if not inspection.midi_entry_programs:
        status = program.order_status
        delivery = ump_delivery = status
    else:
        selection, = inspection.midi_entry_programs
        if selection.program != program:
            raise AssertionError("The Bank Select report changed the Program event.")
        status = selection.status
        bank = [selection.bank_msb, selection.bank_lsb]
        delivery = ump_delivery = status
        if status == "explicit":
            if (program.event.bus_id, program.event.effective_channel) != (vectors["busId"], vectors["channel"]):
                raise AssertionError("The Program selection resolved to another route.")
            channel_index = program.event.effective_channel - 1
            delivery = "host-route-unavailable"
            ump_delivery = "ump-route-unavailable"
            host_route = case.get("hostRoute", True)
            if host_route:
                messages.extend([[0xB0 | channel_index, 0, bank[0]],
                                 [0xB0 | channel_index, 32, bank[1]], [0xC0 | channel_index, program.value]])
                delivery = "prepared"
            if host_route and case.get("midi2Route", True):
                # UMP MIDI 2.0 Channel Voice, Program Change with Bank Valid.
                header = 0x40C00001 | vectors["umpGroup"] << 24 | channel_index << 16
                data = program.value << 24 | bank[0] << 8 | bank[1]
                ump_words = [f"{header:08X}", f"{data:08X}"]
                ump_delivery = "prepared"
    earlier = [row.event_id for row in inspection.midi_entry_warnings]
    if (status, bank, earlier, delivery, messages) != (
        case["status"], case["bank"], case["earlierIds"], case["delivery"], case["messages"],
    ):
        raise AssertionError((case["id"], status, bank, earlier, delivery, messages))
    if (ump_delivery, ump_words) != (case["umpDelivery"], case["umpWords"]):
        raise AssertionError((case["id"], ump_delivery, ump_words))
    if program.event.source_entry_tick != vectors["sourceTick"]:
        raise AssertionError("The Program was evaluated on another clock position.")
    return {"id": case["id"], "eventId": program.event.event_id, "status": status, "bank": bank,
            "sourceTick": program.event.source_entry_tick, "busId": program.event.bus_id,
            "channel": program.event.effective_channel, "earlierIds": earlier, "delivery": delivery, "messages": messages,
            "umpDelivery": ump_delivery, "umpWords": ump_words}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New directory for the test archives and report")
    args = parser.parse_args()
    source = (HERE / "melody-routing.ostfp").read_bytes()
    base = inspect_edition_ostfp(source, LIMITS)
    vectors = json.loads((HERE / "midi-entry-vectors.json").read_bytes())
    event_sources = {case["id"]: case["events"] for case in vectors["cases"] if "events" in case}
    results = []
    archives = {}
    for case in vectors["cases"]:
        candidate = fixture_project(base, vectors, case, event_sources[case.get("reuseEvents", case["id"])])
        project = inspect_edition_ostfp(candidate, LIMITS)
        if project.original.copy_bytes() != candidate:
            raise AssertionError("Reopening the acceptance project changed its bytes.")
        results.append(check_entry(project, vectors, case))
        archives[case["id"]] = candidate
    if base.original.copy_bytes() != source:
        raise AssertionError("A test case modified the original OSTFP.")
    args.output.mkdir()
    for label, archive in archives.items():
        (args.output / f"{label}.ostfp").write_bytes(archive)
    report = json.dumps({"sdkVersion": SDK_VERSION, "cases": results}, indent=2)
    (args.output / "report.json").write_text(report + "\n", encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
