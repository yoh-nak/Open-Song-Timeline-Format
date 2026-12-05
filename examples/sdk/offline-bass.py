import json
from pathlib import Path
import sys

from ostf_sdk import BassGenerationRequest, generate_bass, materialize_bass_candidate, read_core_note_window

source = Path(__file__).with_name("bass-clip.ostf").read_bytes()
waltz = "--waltz" in sys.argv
six_eight = "--six-eight" in sys.argv
if waltz and six_eight:
    raise SystemExit("Choose one of --waltz or --six-eight.")
bar = 1440 if waltz or six_eight else 1920
if waltz or six_eight:
    score = json.loads(source)
    score["timeline"]["meterChanges"][0].update(numerator=6 if six_eight else 3, denominator=8 if six_eight else 4)
    score["harmony"]["chords"][0].update(start=bar, duration=bar)
    score["tracks"][1]["clips"][0]["start"] = bar - 240
    source = json.dumps(score, separators=(",", ":")).encode("utf-8")
request = BassGenerationRequest("pulse", "bass", "bass-clip", bar, 36)
max_bytes = 65536
candidate = generate_bass(source, request, max_bytes)
output = materialize_bass_candidate(source, request, candidate, max_bytes)
notes = read_core_note_window(output.output.copy_bytes(), bar, 2 * bar, max_bytes, 100, track_id=request.track_id,
                              clip_id=request.clip_id)
for note in notes:
    print(note.start_tick, note.end_tick, note.pitch)
