from pathlib import Path
import sys

from ostf_sdk import (BassGenerationRequest, MelodyGenerationRequest, OstfpLimits, PhraseGenerationRequest,
                      RhythmGenerationRequest, generate_phrase, materialize_ostfp_phrase_candidate,
                      materialize_phrase_candidate, open_project, read_core_note_window)

request = PhraseGenerationRequest(
    "one-bar-band",
    MelodyGenerationRequest("phrase-lead", "lead", "lead-clip", 1920, 60),
    BassGenerationRequest("phrase-bass", "bass", "bass-clip", 1920, 36),
    RhythmGenerationRequest("phrase-beat", "drums", "drum-clip", 1920, "band-kit", "bd", "sd", "hh"),
)
max_bytes = 65536


def prepare_score():
    directory = Path(__file__).parent
    if "--existing-project" in sys.argv:
        limits = OstfpLimits(max_archive_bytes=max_bytes, max_expanded_bytes=max_bytes, max_members=8)
        archive = (directory / "phrase-routing.ostfp").read_bytes()
        project = open_project(archive, limits)
        candidate = generate_phrase(project.score.original.copy_bytes(), request, max_bytes)
        output = materialize_ostfp_phrase_candidate(archive, project.original.identify(), limits, request, candidate)
        reopened = open_project(output.copy_bytes(), limits)
        print("OSTFP", output.identify())
        return reopened.score.original.copy_bytes()
    source = (directory / "phrase-clips.ostf").read_bytes()
    candidate = generate_phrase(source, request, max_bytes)
    return materialize_phrase_candidate(source, request, candidate, max_bytes).output.copy_bytes()


core = prepare_score()
for part in (request.melody, request.bass, request.rhythm):
    notes = read_core_note_window(core, 1920, 3840, max_bytes, 100, track_id=part.track_id, clip_id=part.clip_id)
    print(part.track_id, notes[0].start_tick, len(notes))
