from pathlib import Path
import sys

from ostf_sdk import (MelodyGenerationRequest, OstfpLimits, generate_melody, materialize_melody_candidate,
                      materialize_ostfp_melody_candidate, open_project, read_core_note_window)

request = MelodyGenerationRequest("motif", "lead", "lead-clip", 3840, 60)
max_bytes = 65536
limits = OstfpLimits(max_archive_bytes=max_bytes, max_expanded_bytes=max_bytes, max_members=8)


def prepare_score():
    directory = Path(__file__).parent
    if "--existing-project" in sys.argv:
        archive = (directory / "melody-routing.ostfp").read_bytes()
        project = open_project(archive, limits)
        candidate = generate_melody(project.score.original.copy_bytes(), request, max_bytes)
        output = materialize_ostfp_melody_candidate(archive, project.original.identify(), limits, request, candidate)
        reopened = open_project(output.copy_bytes(), limits)
        print("OSTFP", output.identify())
        return reopened.score.original.copy_bytes()
    source = (directory / "melody-clip.ostf").read_bytes()
    candidate = generate_melody(source, request, max_bytes)
    return materialize_melody_candidate(source, request, candidate, max_bytes).output.copy_bytes()


notes = read_core_note_window(prepare_score(), 3840, 7680, max_bytes, 100, track_id=request.track_id,
                              clip_id=request.clip_id)
for note in notes:
    print(note.start_tick, note.end_tick, note.pitch)
