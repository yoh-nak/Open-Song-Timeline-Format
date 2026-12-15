# SPDX-License-Identifier: MIT
"""Verify a two-instance pressure audition after authorized OSTFP state recall."""

import argparse
from importlib import import_module
import json
from pathlib import Path
import sys

from ostf_sdk import read_core_source_frame_positions


sys.path.insert(0, str(Path(__file__).with_name("tools-editing")))
assessment = import_module("check_stacked_note_daw")
score_reader = import_module("check-clap-note-adoption")
transfer = import_module("check-instrument-preset-transfer")
RATE = 48000
AUDITION_STRETCH = 1200
CLAP_PRESSURE = 6
INSTANCES = ("first", "second")


def audition_plan(score):
    notes, pressure = score_reader.stacked_note_inputs(score)
    ticks = sorted({pressure.start_tick} | {tick for note in notes for tick in (note.start_tick, note.end_tick)})
    positions = read_core_source_frame_positions(score, ticks, RATE, len(score), 4096)
    if any(row.denominator != "1" for row in positions):
        raise ValueError("The pressure audition requires integer source frame boundaries.")
    frames = {row.source_tick: row.sample_frame * AUDITION_STRETCH for row in positions}
    planned = [{"instanceId": instance, "pitch": note.pitch, "channel": 0,
                "startFrame": frames[note.start_tick], "endFrame": frames[note.end_tick]}
               for instance, note in zip(INSTANCES, notes, strict=True)]
    return planned, pressure, frames[pressure.start_tick]


def check(archive, preset, instrument_id, directory):
    authorization, score, state = transfer.authorize_required_preset(archive, preset, instrument_id)
    if state is None:
        raise ValueError(f"OSTFP preset authorization failed: {authorization['diagnostic']['code']}.")
    planned, pressure, frame = audition_plan(score)
    ratio = pressure.value / 127
    captures = {}
    for stage in ("saved", "reopened"):
        snapshot = assessment.read_bounded(directory / f"{stage}-project.bin", 8_000_000)
        if not snapshot:
            raise ValueError(f"The {stage} host project is missing content.")
        traces = {}
        for instance in INSTANCES:
            name = f"{stage}-{instance}"
            if assessment.read_bounded(directory / f"{name}-state.bin", 4096) != state:
                raise ValueError(f"{name}: captured instrument state differs from the authorized preset.")
            raw = assessment.read_bounded(directory / f"{name}-trace.json", 1_000_000)
            count = sum(event["type"] == 4 and event["expression"] == CLAP_PRESSURE
                        for event in json.loads(raw)["events"])
            if count != (1 if instance == "first" else 0):
                raise ValueError(f"{name}: pressure is missing, duplicated or routed to the wrong instance.")
            traces[instance] = ("transport", raw)
        project = {"projectIdentity": {"sha256": transfer.digest(snapshot), "byteLength": len(snapshot)}, "notes": planned}
        event_check = assessment.assess_clap_traces(project, RATE, traces, (frame, CLAP_PRESSURE, ratio))
        if event_check["status"] != "matched":
            raise ValueError(f"{stage}: CLAP delivery differs from the Score audition: {event_check['diagnostics']}.")
        captures[stage] = event_check
    waves = [assessment.read_wave(directory / f"{name}.wav") for name in ("first", "second", "expressed", "reopened")]
    if waves[0][0] != RATE:
        raise ValueError("The pressure audition requires a 48 kHz audio capture.")
    expression = assessment.assess_expression(*waves, frame, ratio, planned[0]["endFrame"])
    if expression["diagnostics"] or not expression["reopenSamplesExactlyEqual"]:
        raise ValueError(f"Pressure PCM differs from the addressed audition: {expression['diagnostics']}.")
    return {"format": "OSTF-InstrumentPressureHostCapture-1", "archiveIdentity": authorization["archiveIdentity"],
            "suppliedPreset": authorization["suppliedPreset"], "scoreSha256": transfer.digest(score),
            "instrumentId": instrument_id, "auditionStretch": AUDITION_STRETCH,
            "targetNoteId": pressure.target_note_id, "captures": captures, "expression": expression}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("preset", type=Path)
    parser.add_argument("capture", type=Path)
    parser.add_argument("--instrument-id", required=True)
    args = parser.parse_args()
    try:
        archive = assessment.read_bounded(args.archive, transfer.LIMITS.max_archive_bytes)
        preset = assessment.read_bounded(args.preset, 4096)
        print(json.dumps(check(archive, preset, args.instrument_id, args.capture), indent=2))
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f"Instrument pressure capture failed: {error}\n")


if __name__ == "__main__":
    main()
