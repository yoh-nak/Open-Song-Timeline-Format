from pathlib import Path

from ostf_sdk import (BassGenerationRequest, MelodyGenerationRequest, PhraseGenerationRequest,
                      RhythmGenerationRequest, generate_phrase, materialize_phrase_candidate, read_core_note_window)

source = Path(__file__).with_name("phrase-clips.ostf").read_bytes()
request = PhraseGenerationRequest(
    "one-bar-band",
    MelodyGenerationRequest("phrase-lead", "lead", "lead-clip", 1920, 60),
    BassGenerationRequest("phrase-bass", "bass", "bass-clip", 1920, 36),
    RhythmGenerationRequest("phrase-beat", "drums", "drum-clip", 1920, "band-kit", "bd", "sd", "hh"),
)
max_bytes = 65536
candidate = generate_phrase(source, request, max_bytes)
output = materialize_phrase_candidate(source, request, candidate, max_bytes)
core = output.output.copy_bytes()
for part in (request.melody, request.bass, request.rhythm):
    notes = read_core_note_window(core, 1920, 3840, max_bytes, 100, track_id=part.track_id, clip_id=part.clip_id)
    print(part.track_id, notes[0].start_tick, len(notes))
