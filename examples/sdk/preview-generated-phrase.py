# SPDX-License-Identifier: MIT
"""Build an independent DSP audition program for reviewed Phrase or composition examples."""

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
DRUM_CUES = {"bd": (55, .12), "sd": (180, .08), "hh": (1600, .04)}


def make_program(core, *, start_bar=1, bar_count=2, drum_cues=False):
    if type(start_bar) is not int or start_bar <= 0:
        raise ValueError("The audition start bar must be positive.")
    if type(bar_count) is not int or bar_count <= 0:
        raise ValueError("The audition bar count must be positive.")
    score = json.loads(core, parse_float=Decimal)
    timeline = score["timeline"]
    meters = timeline["meterChanges"]
    if (len(meters) != 1 or meters[0].get("at") != 0
            or (meters[0].get("numerator"), meters[0].get("denominator")) not in ((3, 4), (4, 4), (6, 8))):
        raise ValueError("The Phrase audition expects fixed 3/4, 4/4 or 6/8 from Source Tick zero.")
    ppq = score["ppq"]
    ticks_per_bar, remainder = divmod(ppq * 4 * meters[0]["numerator"], meters[0]["denominator"])
    if remainder:
        raise ValueError("Each measure must end on an integer Source Tick.")
    start_tick = (start_bar - 1) * ticks_per_bar
    end_tick = start_tick + bar_count * ticks_per_bar
    frame_at = source_frame_clock(timeline["tempoChanges"], ppq, SAMPLE_RATE)
    origin_frame = frame_at(start_tick)

    def local_frame(tick):
        return round(frame_at(tick) - origin_frame)

    events = []
    counts = {}
    note_id = 0

    def add_note(note, frequency, gain):
        nonlocal note_id
        if note.start_tick < start_tick or note.end_tick > end_tick:
            raise ValueError(f"Note {note.id} crosses an audition boundary.")
        start = local_frame(note.start_tick)
        off = local_frame(note.end_tick) - RELEASE_FRAMES
        if off <= start:
            raise ValueError("A note is too short for the example release.")
        note_id += 1
        events.extend((
            {"frame": start, "kind": "note-on", "noteId": note_id, "frequencyHz": frequency, "linearGain": gain},
            {"frame": off, "kind": "note-off", "noteId": note_id},
        ))

    for track_id, gain in (("lead", .25), ("bass", .2)):
        notes = sorted(
            read_core_note_window(core, start_tick, end_tick, INPUT_LIMIT, 2000, track_id=track_id),
            key=lambda note: note.start_tick,
        )
        if not notes:
            raise ValueError(f"Expected notes on the {track_id} track.")
        counts[track_id] = len(notes)
        previous_end = 0
        for note in notes:
            if note.pitch is None or note.probability != 1 or note.start_tick < previous_end:
                raise ValueError(f"The audition requires fixed, nonoverlapping pitched notes on {track_id}.")
            add_note(note, 440 * 2 ** ((note.pitch - 69) / 12), gain)
            previous_end = note.end_tick

    if drum_cues:
        notes = read_core_note_window(core, start_tick, end_tick, INPUT_LIMIT, 2000, track_id="drums")
        if not notes:
            raise ValueError("Expected notes on the drums track for this audition.")
        counts["drums"] = len(notes)
        for note in notes:
            cue = DRUM_CUES.get(note.sound_slot_id)
            if cue is None or note.probability != 1:
                raise ValueError("Expected deterministic in-range drum notes using bd, sd or hh.")
            add_note(note, *cue)
    events.sort(key=lambda event: (event["frame"], event["kind"] == "note-on"))
    return {"programVersion": 1, "sampleRateHz": SAMPLE_RATE, "channels": 2, "frames": local_frame(end_tick),
            "attackFrames": ATTACK_FRAMES, "releaseFrames": RELEASE_FRAMES, "events": events}, counts


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("score", type=Path, help="Reviewed Core from offline-phrase-sequence or compose-offline")
    parser.add_argument("program", type=Path, help="Unused path for the independent DSP program")
    parser.add_argument("--start-bar", type=int, default=1, help="One-based bar counted from Source Tick zero.")
    parser.add_argument("--bars", type=int, default=2, help="Number of bars to render from --start-bar.")
    parser.add_argument("--drum-cues", action="store_true", help="Add pitched cue sounds for bd, sd and hh.")
    options = parser.parse_args()
    try:
        with options.score.open("rb") as file:
            core = file.read(INPUT_LIMIT + 1)
        if len(core) > INPUT_LIMIT:
            raise ValueError("The Core exceeds the audition input limit.")
        program, counts = make_program(core, start_bar=options.start_bar, bar_count=options.bars, drum_cues=options.drum_cues)
        with options.program.open("x", encoding="utf-8") as file:
            json.dump(program, file, indent=2)
            file.write("\n")
    except (OSError, ValueError, SdkError) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps({"tracks": counts, "frames": program["frames"], "eventCount": len(program["events"])}))


if __name__ == "__main__":
    main()
