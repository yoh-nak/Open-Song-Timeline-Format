from argparse import ArgumentParser
import json
from pathlib import Path

from ostf_sdk.core import OstfpLimits, open_project, read_core_note_window
from ostf_sdk.generation import (
    BassGenerationRequest, MelodyGenerationRequest, PhraseGenerationRequest, RhythmGenerationRequest,
    generate_phrase, materialize_ostfp_phrase_candidate, materialize_phrase_candidate,
)

parser = ArgumentParser(description="Generate and inspect one bar of lead, bass and drums.")
parser.add_argument("--waltz", action="store_true")
parser.add_argument("--six-eight", action="store_true")
parser.add_argument("--mixed-meter", action="store_true")
parser.add_argument("--existing-project", action="store_true", help="Use the example OSTFP with production routing.")
parser.add_argument("--output-project", type=Path, help="Save the resulting OSTFP to a new path.")
options = parser.parse_args()
waltz, mixed_meter, existing = options.waltz, options.mixed_meter, options.existing_project
six_eight = options.six_eight or mixed_meter
if six_eight and (waltz or existing or (mixed_meter and options.six_eight)):
    parser.error("Choose one of --six-eight or --mixed-meter for the standalone Core example.")
if options.output_project is not None and not existing:
    parser.error("--output-project requires --existing-project.")
ticks_per_bar = 1440 if waltz or six_eight else 1920
bar = 1920 if mixed_meter else ticks_per_bar
end = bar + ticks_per_bar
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
        meter = {"at": bar if mixed_meter else 0, "numerator": 6 if six_eight else 3,
                 "denominator": 8 if six_eight else 4}
        meters = score["timeline"]["meterChanges"]
        score["timeline"]["meterChanges"] = (
            [meters[0], meter, {"at": end, "numerator": 3, "denominator": 4}] if mixed_meter else [meter]
        )
        score["harmony"]["chords"][0].update(start=bar, duration=ticks_per_bar)
        score["tracks"][0]["clips"][0]["start"] = bar - 240
        source = json.dumps(score, separators=(",", ":")).encode("utf-8")
    candidate = generate_phrase(source, request, max_bytes)
    return materialize_phrase_candidate(source, request, candidate, max_bytes).output.copy_bytes()


core = prepare_score()
for part in (request.melody, request.bass, request.rhythm):
    notes = read_core_note_window(core, bar, end, max_bytes, 100, track_id=part.track_id, clip_id=part.clip_id)
    print(part.track_id, notes[0].start_tick, len(notes))
