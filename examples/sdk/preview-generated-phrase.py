# SPDX-License-Identifier: MIT
"""Build an independent DSP audition program for the two-bar Phrase example."""

from argparse import ArgumentParser
from decimal import Decimal
import json
from pathlib import Path

from ostf_sdk import SdkError, read_core_note_window
from portable_dsp_preview_clock import source_frame_clock


SAMPLE_RATE = 48000
ATTACK_FRAMES = 240
RELEASE_FRAMES = 2400
INPUT_LIMIT = 65536


def make_program(core):
    score = json.loads(core, parse_float=Decimal)
    timeline = score["timeline"]
    meters = timeline["meterChanges"]
    if (len(meters) != 1 or meters[0].get("at") != 0 or meters[0].get("denominator") != 4
            or meters[0].get("numerator") not in (3, 4)):
        raise ValueError("The Phrase audition expects fixed 3/4 or 4/4 from Source Tick zero.")
    ppq = score["ppq"]
    end_tick = 2 * int(meters[0]["numerator"]) * ppq
    frame_at = source_frame_clock(timeline["tempoChanges"], ppq, SAMPLE_RATE)
    events = []
    counts = {}
    note_id = 0
    for track_id, gain in (("lead", .25), ("bass", .2)):
        notes = sorted(
            read_core_note_window(core, 0, end_tick, INPUT_LIMIT, 2000, track_id=track_id),
            key=lambda note: note.start_tick,
        )
        if not notes:
            raise ValueError(f"Expected notes on the {track_id} track.")
        counts[track_id] = len(notes)
        previous_end = 0
        for note in notes:
            if note.pitch is None or note.probability != 1 or note.start_tick < previous_end or note.end_tick > end_tick:
                raise ValueError(f"The audition requires fixed, nonoverlapping pitched notes on {track_id}.")
            start = round(frame_at(note.start_tick))
            off = round(frame_at(note.end_tick)) - RELEASE_FRAMES
            if off <= start:
                raise ValueError("A note is too short for the example release.")
            note_id += 1
            events.extend((
                {"frame": start, "kind": "note-on", "noteId": note_id,
                 "frequencyHz": 440 * 2 ** ((note.pitch - 69) / 12), "linearGain": gain},
                {"frame": off, "kind": "note-off", "noteId": note_id},
            ))
            previous_end = note.end_tick
    events.sort(key=lambda event: (event["frame"], event["kind"] == "note-on"))
    return {"programVersion": 1, "sampleRateHz": SAMPLE_RATE, "channels": 2, "frames": round(frame_at(end_tick)),
            "attackFrames": ATTACK_FRAMES, "releaseFrames": RELEASE_FRAMES, "events": events}, counts


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("score", type=Path, help="Reviewed Core from offline-phrase-sequence")
    parser.add_argument("program", type=Path, help="Unused path for the independent DSP program")
    options = parser.parse_args()
    try:
        with options.score.open("rb") as file:
            core = file.read(INPUT_LIMIT + 1)
        if len(core) > INPUT_LIMIT:
            raise ValueError("The Core exceeds the audition input limit.")
        program, counts = make_program(core)
        with options.program.open("x", encoding="utf-8") as file:
            json.dump(program, file, indent=2)
            file.write("\n")
    except (OSError, ValueError, SdkError) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps({"tracks": counts, "frames": program["frames"], "eventCount": len(program["events"])}))


if __name__ == "__main__":
    main()
