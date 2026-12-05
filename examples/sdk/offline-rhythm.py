import json
from pathlib import Path
import sys

from ostf_sdk import RhythmGenerationRequest, generate_rhythm, materialize_rhythm_candidate, read_core_note_window

source = Path(__file__).with_name("rhythm-clip.ostf").read_bytes()
waltz = "--waltz" in sys.argv
compound = "--six-eight" in sys.argv
if waltz and compound:
    raise SystemExit("Choose one meter for the example.")
bar = 1440 if waltz or compound else 1920
if waltz or compound:
    score = json.loads(source)
    numerator, denominator = (6, 8) if compound else (3, 4)
    score["timeline"]["meterChanges"][0].update(numerator=numerator, denominator=denominator)
    score["tracks"][0]["clips"][0]["start"] = bar - 240
    source = json.dumps(score, separators=(",", ":")).encode("utf-8")
request = RhythmGenerationRequest("backbeat", "drums", "beat-clip", bar, "studio-kit", "bd", "sd", "hh")
max_bytes = 65536
candidate = generate_rhythm(source, request, max_bytes)
output = materialize_rhythm_candidate(source, request, candidate, max_bytes)
notes = read_core_note_window(output.output.copy_bytes(), bar, 2 * bar, max_bytes, 100, track_id=request.track_id,
                              clip_id=request.clip_id)
for note in notes:
    print(note.start_tick, note.end_tick, note.sound_slot_id)
