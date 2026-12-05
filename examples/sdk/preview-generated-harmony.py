# SPDX-License-Identifier: MIT
"""Make an independent Portable DSP note program from a reviewed Harmony candidate."""

from argparse import ArgumentParser
from decimal import Decimal
from fractions import Fraction
import json
from pathlib import Path

from ostf_sdk import HarmonyGenerationRequest, generate_harmony, materialize_harmony_candidate
from portable_dsp_preview_clock import source_frame_clock


SAMPLE_RATE = 48000
ATTACK_FRAMES = 240
RELEASE_FRAMES = 2400
CLICK_GATE_FRAMES = 960
NATURAL_PITCHES = {"C": 60, "D": 62, "E": 64, "F": 65, "G": 67, "A": 69, "B": 71}


def make_program(core, *, meter_clicks=False):
    score = json.loads(core, parse_float=Decimal)
    ppq = score["ppq"]
    frame_at = source_frame_clock(score["timeline"]["tempoChanges"], ppq, SAMPLE_RATE)

    def whole_frame(tick):
        frame = frame_at(tick)
        if frame.denominator != 1:
            raise ValueError("The audition example requires chord boundaries on whole sample frames.")
        return frame.numerator

    events = []
    clicks = []
    if meter_clicks:
        meter, = score["timeline"]["meterChanges"]
        numerator, denominator = meter["numerator"], meter["denominator"]
        if (numerator, denominator) == (6, 8):
            offsets = (0, Fraction(3 * ppq, 2))
        else:
            offsets = range(0, numerator * ppq, ppq)
        for chord in score["harmony"]["chords"]:
            for index, offset in enumerate(offsets):
                clicks.append((round(frame_at(chord["start"] + offset)), index == 0))
    note_id = 0
    end = 0
    for chord in score["harmony"]["chords"]:
        start = whole_frame(chord["start"])
        end = whole_frame(chord["start"] + chord["duration"])
        # Leave room inside each chord for its release before reusing the voices.
        off = end - RELEASE_FRAMES
        if off <= start:
            raise ValueError("The chord is too short for the example release.")
        root = chord["root"]
        for interval in chord["intervals"]:
            pitch = NATURAL_PITCHES[root["step"]] + root["alter"] + interval
            note_id += 1
            events.extend((
                {"frame": start, "kind": "note-on", "noteId": note_id,
                 "frequencyHz": 440 * 2 ** ((pitch - 69) / 12), "linearGain": 0.2},
                {"frame": off, "kind": "note-off", "noteId": note_id},
            ))
    for index, (start, accented) in enumerate(clicks):
        boundary = clicks[index + 1][0] if index + 1 < len(clicks) else end
        off = min(start + CLICK_GATE_FRAMES, boundary - RELEASE_FRAMES)
        if off <= start:
            raise ValueError("The click needs room for its release before the next beat.")
        note_id += 1
        events.extend((
            {"frame": start, "kind": "note-on", "noteId": note_id,
             "frequencyHz": 1600 if accented else 1200, "linearGain": .15 if accented else .08},
            {"frame": off, "kind": "note-off", "noteId": note_id},
        ))
    events.sort(key=lambda event: (event["frame"], event["kind"] == "note-on"))
    return {"programVersion": 1, "sampleRateHz": SAMPLE_RATE, "channels": 2, "frames": end,
            "attackFrames": ATTACK_FRAMES, "releaseFrames": RELEASE_FRAMES, "events": events}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("program", type=Path, help="Unused path for the generated note program")
    parser.add_argument("--ending", choices=("tonic", "dominant", "plagal"), default="tonic",
                        help="Select the ending for the four-bar progression.")
    parser.add_argument("--mode", choices=("major", "minor"), default="major",
                        help="Use C major or A natural minor for the audition.")
    parser.add_argument("--seed", type=int, help="Select a repeatable alternative for the requested ending.")
    meter = parser.add_mutually_exclusive_group()
    meter.add_argument("--waltz", action="store_true", help="Audition four bars of fixed 3/4.")
    meter.add_argument("--six-eight", action="store_true", help="Audition four bars of fixed 6/8.")
    parser.add_argument("--meter-clicks", action="store_true", help="Add one short click per metrical beat.")
    parser.add_argument("--tempo-change", nargs=2, metavar=("SOURCE_TICK", "BPM"), type=int,
                        help="Add a step tempo change to the four-bar audition fixture.")
    options = parser.parse_args()
    source = Path(__file__).with_name("empty-score.ostf").read_bytes()
    if options.waltz or options.six_eight or options.tempo_change is not None:
        score = json.loads(source)
        quarter_notes_per_bar = 3 if options.waltz or options.six_eight else 4
        numerator, denominator = (6, 8) if options.six_eight else (quarter_notes_per_bar, 4)
        score["timeline"]["meterChanges"][0].update(numerator=numerator, denominator=denominator)
        if options.tempo_change is not None:
            tick, bpm = options.tempo_change
            if not 0 < tick < score["ppq"] * quarter_notes_per_bar * 4 or bpm <= 0:
                parser.error("Expected a positive tempo change inside the four-bar fixture.")
            score["timeline"]["tempoChanges"].append({"at": tick, "bpm": bpm})
        source = json.dumps(score).encode("utf-8")
    tonic = "C" if options.mode == "major" else "A"
    request = HarmonyGenerationRequest("audition-cadence", 0, tonic, ending=options.ending, mode=options.mode,
                                       seed=options.seed)
    limit = 65536
    candidate = generate_harmony(source, request, limit)
    reviewed = materialize_harmony_candidate(source, request, candidate, limit)
    try:
        program = make_program(reviewed.output.copy_bytes(), meter_clicks=options.meter_clicks)
    except ValueError as error:
        parser.exit(1, f"{error}\n")
    with options.program.open("x", encoding="utf-8") as file:
        json.dump(program, file, indent=2)
        file.write("\n")
    print(json.dumps({"chords": [chord.label for chord in candidate.chords],
                      "frames": program["frames"], "eventCount": len(program["events"])}))


if __name__ == "__main__":
    main()
