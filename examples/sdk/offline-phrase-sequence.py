# SPDX-License-Identifier: MIT
"""Write two reviewed bars to standard output after both are valid."""

from argparse import ArgumentParser
import json
from pathlib import Path
import sys

from ostf_sdk import (BassGenerationRequest, MelodyGenerationRequest, PhraseGenerationRequest,
                      RhythmGenerationRequest, generate_phrase, materialize_phrase_candidate)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("score", type=Path, nargs="?", default=Path(__file__).with_name("phrase-two-bars.ostf"))
    max_bytes = 65536
    core = parser.parse_args().score.read_bytes()
    score = json.loads(core)
    meters = score["timeline"]["meterChanges"]
    if (len(meters) != 1 or meters[0].get("at") != 0
            or (meters[0].get("numerator"), meters[0].get("denominator")) not in ((3, 4), (4, 4), (6, 8))):
        parser.error("The two-bar example expects fixed 3/4, 4/4 or 6/8 from Source Tick zero.")
    ticks_per_bar = score["ppq"] * 4 * meters[0]["numerator"] // meters[0]["denominator"]
    for bar, start_tick, lead_root in ((1, 0, 60), (2, ticks_per_bar, 65)):
        lead, bass, drums = f"lead-{bar}", f"bass-{bar}", f"drums-{bar}"
        request = PhraseGenerationRequest(
            f"bar-{bar}",
            MelodyGenerationRequest(lead, "lead", lead, start_tick, lead_root),
            BassGenerationRequest(bass, "bass", bass, start_tick, lead_root - 24),
            RhythmGenerationRequest(drums, "drums", drums, start_tick, "band-kit", "bd", "sd", "hh"),
        )
        candidate = generate_phrase(core, request, max_bytes)
        reviewed = materialize_phrase_candidate(core, request, candidate, max_bytes)
        core = reviewed.output.copy_bytes()
    sys.stdout.buffer.write(core)


if __name__ == "__main__":
    main()
