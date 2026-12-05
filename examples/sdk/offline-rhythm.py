from pathlib import Path

from ostf_sdk import RhythmGenerationRequest, generate_rhythm, materialize_rhythm_candidate, read_core_note_window

source = Path(__file__).with_name("rhythm-clip.ostf").read_bytes()
request = RhythmGenerationRequest("backbeat", "drums", "beat-clip", 1920, "studio-kit", "bd", "sd", "hh")
max_bytes = 65536
candidate = generate_rhythm(source, request, max_bytes)
output = materialize_rhythm_candidate(source, request, candidate, max_bytes)
notes = read_core_note_window(output.output.copy_bytes(), 1920, 3840, max_bytes, 100, track_id=request.track_id,
                              clip_id=request.clip_id)
for note in notes:
    print(note.start_tick, note.end_tick, note.sound_slot_id)
