from pathlib import Path

from ostf_sdk import BassGenerationRequest, generate_bass, materialize_bass_candidate, read_core_note_window

source = Path(__file__).with_name("bass-clip.ostf").read_bytes()
request = BassGenerationRequest("pulse", "bass", "bass-clip", 1920, 36)
max_bytes = 65536
candidate = generate_bass(source, request, max_bytes)
output = materialize_bass_candidate(source, request, candidate, max_bytes)
notes = read_core_note_window(output.output.copy_bytes(), 1920, 3840, max_bytes, 100, track_id=request.track_id,
                              clip_id=request.clip_id)
for note in notes:
    print(note.start_tick, note.end_tick, note.pitch)
