# SPDX-License-Identifier: MIT
"""Generate Harmony and arrange it across four prepared bars in one Core."""

from argparse import ArgumentParser
from pathlib import Path
import sys

from ostf_sdk import (BassGenerationRequest, HarmonyGenerationRequest, MelodyGenerationRequest,
                      PhraseGenerationRequest, RhythmGenerationRequest, generate_harmony, generate_phrase,
                      materialize_harmony_candidate, materialize_phrase_candidate)


MIDI_ROOTS = {"C": 60, "D": 62, "E": 64, "F": 65, "G": 67, "A": 69, "B": 71}
LIMIT = 65536


def compose(source, *, key=None, mode=None, seed=None, ending=None, start_tick=0):
    tonic = ("A" if mode in ("minor", "harmonic-minor") else "C") if key is None else key
    harmony = HarmonyGenerationRequest(
        id="composition", key=tonic, start_tick=start_tick, mode=mode, seed=seed, ending=ending,
    )
    progression = generate_harmony(source, harmony, LIMIT)
    core = materialize_harmony_candidate(source, harmony, progression, LIMIT).output.copy_bytes()
    for number, chord in enumerate(progression.chords, 1):
        start = chord.start
        step, alter = chord.root
        root_pitch = MIDI_ROOTS[step] + alter
        lead, bass, drums = f"lead-{number}", f"bass-{number}", f"drums-{number}"
        phrase = PhraseGenerationRequest(
            f"phrase-{number}",
            MelodyGenerationRequest(lead, "lead", lead, start, root_pitch),
            BassGenerationRequest(bass, "bass", bass, start, root_pitch - 24),
            RhythmGenerationRequest(drums, "drums", drums, start, "band-kit", "bd", "sd", "hh"),
        )
        candidate = generate_phrase(core, phrase, LIMIT)
        core = materialize_phrase_candidate(core, phrase, candidate, LIMIT).output.copy_bytes()
    return core


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("score", type=Path, nargs="?", default=Path(__file__).with_name("composition-four-bars.ostf"))
    parser.add_argument("--seed", type=int)
    parser.add_argument("--key", help="Spelled tonic such as Db or E.")
    parser.add_argument("--mode", choices=("major", "minor", "harmonic-minor"))
    parser.add_argument("--ending", choices=("tonic", "dominant", "plagal"))
    parser.add_argument("--start-tick", type=int, default=0, help="Source Tick at the start of the four prepared bars.")
    options = parser.parse_args()
    sys.stdout.buffer.write(compose(options.score.read_bytes(), key=options.key, mode=options.mode,
                                    seed=options.seed, ending=options.ending, start_tick=options.start_tick))


if __name__ == "__main__":
    main()
