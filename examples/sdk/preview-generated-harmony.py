# SPDX-License-Identifier: MIT
"""Make an independent Portable DSP note program from a reviewed Harmony candidate."""

from argparse import ArgumentParser
from bisect import bisect_right
from decimal import Decimal
from fractions import Fraction
import json
from pathlib import Path

from ostf_sdk import HarmonyGenerationRequest, generate_harmony, materialize_harmony_candidate


SAMPLE_RATE = 48000
ATTACK_FRAMES = 240
RELEASE_FRAMES = 2400
NATURAL_PITCHES = {"C": 60, "D": 62, "E": 64, "F": 65, "G": 67, "A": 69, "B": 71}


def frame_clock(tempos, ppq):
    starts = [change["at"] for change in tempos]
    if not starts or starts[0] != 0 or any(left >= right for left, right in zip(starts, starts[1:])):
        raise ValueError("Expected increasing tempo changes starting at Source Tick zero.")
    bpms = [Fraction(change["bpm"]) for change in tempos]
    if ppq <= 0 or any(bpm <= 0 for bpm in bpms):
        raise ValueError("PPQ and every tempo must be positive.")
    rates = [Fraction(60 * SAMPLE_RATE, ppq) / bpm for bpm in bpms]
    offsets = [Fraction(0)]
    for index, (left, right) in enumerate(zip(starts, starts[1:])):
        offsets.append(offsets[-1] + (right - left) * rates[index])

    def frame_at(tick):
        index = bisect_right(starts, tick) - 1
        frame = offsets[index] + (tick - starts[index]) * rates[index]
        if frame.denominator != 1:
            raise ValueError("The audition example requires chord boundaries on whole sample frames.")
        return frame.numerator

    return frame_at


def make_program(core):
    score = json.loads(core, parse_float=Decimal)
    frame_at = frame_clock(score["timeline"]["tempoChanges"], score["ppq"])
    events = []
    note_id = 0
    end = 0
    for chord in score["harmony"]["chords"]:
        start = frame_at(chord["start"])
        end = frame_at(chord["start"] + chord["duration"])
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
    parser.add_argument("--tempo-change", nargs=2, metavar=("SOURCE_TICK", "BPM"), type=int,
                        help="Add a step tempo change to the four-bar audition fixture.")
    options = parser.parse_args()
    source = Path(__file__).with_name("empty-score.ostf").read_bytes()
    if options.tempo_change is not None:
        tick, bpm = options.tempo_change
        score = json.loads(source)
        if not 0 < tick < score["ppq"] * 16 or bpm <= 0:
            parser.error("Expected a positive tempo change inside the four-bar fixture.")
        score["timeline"]["tempoChanges"].append({"at": tick, "bpm": bpm})
        source = json.dumps(score).encode("utf-8")
    tonic = "C" if options.mode == "major" else "A"
    request = HarmonyGenerationRequest("audition-cadence", 0, tonic, ending=options.ending, mode=options.mode)
    limit = 65536
    candidate = generate_harmony(source, request, limit)
    reviewed = materialize_harmony_candidate(source, request, candidate, limit)
    try:
        program = make_program(reviewed.output.copy_bytes())
    except ValueError as error:
        parser.exit(1, f"{error}\n")
    with options.program.open("x", encoding="utf-8") as file:
        json.dump(program, file, indent=2)
        file.write("\n")
    print(json.dumps({"chords": [chord.label for chord in candidate.chords],
                      "frames": program["frames"], "eventCount": len(program["events"])}))


if __name__ == "__main__":
    main()
