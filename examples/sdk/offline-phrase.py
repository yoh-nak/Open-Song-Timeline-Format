from argparse import ArgumentParser
import json
from pathlib import Path

from ostf_sdk import (BassGenerationRequest, MelodyGenerationRequest, OstfpLimits, PhraseGenerationRequest,
                      RhythmGenerationRequest, generate_phrase, materialize_ostfp_phrase_candidate,
                      materialize_phrase_candidate, open_project, read_core_note_window)

parser = ArgumentParser(description="Generate and inspect one bar of lead, bass and drums.")
parser.add_argument("--waltz", action="store_true")
parser.add_argument("--six-eight", action="store_true")
parser.add_argument("--existing-project", action="store_true", help="Use the example OSTFP with production routing.")
parser.add_argument("--output-project", type=Path, help="Save the resulting OSTFP to a new path.")
options = parser.parse_args()
waltz, six_eight, existing = options.waltz, options.six_eight, options.existing_project
if six_eight and (waltz or existing):
    parser.error("--six-eight selects the standalone Core example.")
if options.output_project is not None and not existing:
    parser.error("--output-project requires --existing-project.")
bar = 1440 if waltz or six_eight else 1920
request = PhraseGenerationRequest(
    "one-bar-band",
    MelodyGenerationRequest("phrase-lead", "lead", "lead-clip", bar, 60),
    BassGenerationRequest("phrase-bass", "bass", "bass-clip", bar, 36),
    RhythmGenerationRequest("phrase-beat", "drums", "drum-clip", bar, "band-kit", "bd", "sd", "hh"),
)
max_bytes = 65536


def prepare_score():
    directory = Path(__file__).parent
    if existing:
        limits = OstfpLimits(max_archive_bytes=max_bytes, max_expanded_bytes=max_bytes, max_members=8)
        archive = (directory / ("phrase-routing-waltz.ostfp" if waltz else "phrase-routing.ostfp")).read_bytes()
        project = open_project(archive, limits)
        candidate = generate_phrase(project.score.original.copy_bytes(), request, max_bytes)
        output = materialize_ostfp_phrase_candidate(archive, project.original.identify(), limits, request, candidate)
        reopened = open_project(output.copy_bytes(), limits)
        if options.output_project is not None:
            with options.output_project.open("xb") as file:
                file.write(output.copy_bytes())
        print("OSTFP", output.identify())
        return reopened.score.original.copy_bytes()
    source = (directory / "phrase-clips.ostf").read_bytes()
    if waltz or six_eight:
        score = json.loads(source)
        score["timeline"]["meterChanges"][0].update(numerator=6 if six_eight else 3, denominator=8 if six_eight else 4)
        score["harmony"]["chords"][0].update(start=bar, duration=bar)
        score["tracks"][0]["clips"][0]["start"] = bar - 240
        source = json.dumps(score, separators=(",", ":")).encode("utf-8")
    candidate = generate_phrase(source, request, max_bytes)
    return materialize_phrase_candidate(source, request, candidate, max_bytes).output.copy_bytes()


core = prepare_score()
for part in (request.melody, request.bass, request.rhythm):
    notes = read_core_note_window(core, bar, 2 * bar, max_bytes, 100, track_id=part.track_id, clip_id=part.clip_id)
    print(part.track_id, notes[0].start_tick, len(notes))
