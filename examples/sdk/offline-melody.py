import json
from pathlib import Path
import sys

from ostf_sdk import (MelodyGenerationRequest, OstfpLimits, generate_melody, materialize_melody_candidate,
                      materialize_ostfp_melody_candidate, open_project, read_core_note_window)

waltz = "--waltz" in sys.argv
six_eight = "--six-eight" in sys.argv
existing = "--existing-project" in sys.argv
if (waltz and six_eight) or (existing and (waltz or six_eight)):
    raise SystemExit("Choose one of --waltz, --six-eight or --existing-project.")
bar = 2880 if waltz or six_eight else 3840
request = MelodyGenerationRequest("motif", "lead", "lead-clip", bar, 60)
max_bytes = 65536
limits = OstfpLimits(max_archive_bytes=max_bytes, max_expanded_bytes=max_bytes, max_members=8)


def prepare_score():
    directory = Path(__file__).parent
    if existing:
        archive = (directory / "melody-routing.ostfp").read_bytes()
        project = open_project(archive, limits)
        candidate = generate_melody(project.score.original.copy_bytes(), request, max_bytes)
        output = materialize_ostfp_melody_candidate(archive, project.original.identify(), limits, request, candidate)
        reopened = open_project(output.copy_bytes(), limits)
        print("OSTFP", output.identify())
        return reopened.score.original.copy_bytes()
    source = (directory / "melody-clip.ostf").read_bytes()
    if waltz or six_eight:
        score = json.loads(source)
        score["timeline"]["meterChanges"][0].update(numerator=6 if six_eight else 3, denominator=8 if six_eight else 4)
        score["harmony"]["chords"][0].update(start=bar, duration=bar)
        score["tracks"][0]["clips"][0]["start"] = bar - 480
        source = json.dumps(score, separators=(",", ":")).encode("utf-8")
    candidate = generate_melody(source, request, max_bytes)
    return materialize_melody_candidate(source, request, candidate, max_bytes).output.copy_bytes()


notes = read_core_note_window(prepare_score(), bar, 2 * bar, max_bytes, 100, track_id=request.track_id,
                              clip_id=request.clip_id)
for note in notes:
    print(note.start_tick, note.end_tick, note.pitch)
