from pathlib import Path

from ostf_sdk import MelodyGenerationRequest, generate_melody, materialize_melody_candidate, read_core_note_window

source = Path(__file__).with_name("melody-clip.ostf").read_bytes()
request = MelodyGenerationRequest("motif", "lead", "lead-clip", 3840, 60)
max_bytes = 65536
candidate = generate_melody(source, request, max_bytes)
output = materialize_melody_candidate(source, request, candidate, max_bytes)
notes = read_core_note_window(output.output.copy_bytes(), 3840, 7680, max_bytes, 100, track_id=request.track_id,
                              clip_id=request.clip_id)
for note in notes:
    print(note.start_tick, note.end_tick, note.pitch)
