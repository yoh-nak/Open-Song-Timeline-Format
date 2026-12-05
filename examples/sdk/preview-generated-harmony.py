# SPDX-License-Identifier: MIT
"""Make an independent Portable DSP note program from a reviewed Harmony candidate."""

from argparse import ArgumentParser
from decimal import Decimal
from fractions import Fraction
import json
from pathlib import Path

from ostf_sdk import HarmonyGenerationRequest, generate_harmony, materialize_harmony_candidate


SAMPLE_RATE = 48000
ATTACK_FRAMES = 240
RELEASE_FRAMES = 2400
NATURAL_PITCHES = {"C": 60, "D": 62, "E": 64, "F": 65, "G": 67, "A": 69, "B": 71}


def make_program(core):
    score = json.loads(core, parse_float=Decimal)
    tempos = score["timeline"]["tempoChanges"]
    if len(tempos) != 1 or tempos[0]["at"] != 0:
        raise ValueError("The audition example uses one constant tempo starting at Source Tick zero.")
    frames_per_tick = Fraction(60 * SAMPLE_RATE, score["ppq"]) / Fraction(tempos[0]["bpm"])

    def frame_at(tick):
        frame = tick * frames_per_tick
        if frame.denominator != 1:
            raise ValueError("The audition example requires chord boundaries on whole sample frames.")
        return frame.numerator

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
    options = parser.parse_args()
    source = Path(__file__).with_name("empty-score.ostf").read_bytes()
    request = HarmonyGenerationRequest("audition-cadence", 0, "C", ending="tonic")
    limit = 65536
    candidate = generate_harmony(source, request, limit)
    reviewed = materialize_harmony_candidate(source, request, candidate, limit)
    program = make_program(reviewed.output.copy_bytes())
    with options.program.open("x", encoding="utf-8") as file:
        json.dump(program, file, indent=2)
        file.write("\n")
    print(json.dumps({"chords": [chord.label for chord in candidate.chords],
                      "frames": program["frames"], "eventCount": len(program["events"])}))


if __name__ == "__main__":
    main()
