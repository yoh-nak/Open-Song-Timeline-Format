import json
from pathlib import Path
import sys

from ostf_sdk import (HarmonyGenerationRequest, OstfpLimits, generate_harmony,
                      materialize_harmony_candidate, materialize_ostfp_harmony_candidate, open_project, package_score)

minor = "--minor" in sys.argv
endings = [ending for option, ending in (("--dominant-ending", "dominant"), ("--plagal-ending", "plagal"))
           if option in sys.argv]
if len(endings) > 1:
    raise SystemExit("Choose one Harmony ending.")
request = HarmonyGenerationRequest(id="cadence", key="A" if minor else "C", start_tick=0,
                                   mode="minor" if minor else None,
                                   ending=endings[0] if endings else None)
max_bytes = 65536
limits = OstfpLimits(max_archive_bytes=max_bytes, max_expanded_bytes=max_bytes, max_members=8)


def prepare_project():
    if "--existing-project" in sys.argv:
        archive = Path(__file__).with_name("harmony-routing.ostfp").read_bytes()
        project = open_project(archive, limits)
        proposal = generate_harmony(project.score.original.copy_bytes(), request, max_bytes)
        return materialize_ostfp_harmony_candidate(archive, project.original.identify(), limits, request, proposal)
    source = Path(__file__).with_name("empty-score.ostf").read_bytes()
    proposal = generate_harmony(source, request, max_bytes)
    reviewed = materialize_harmony_candidate(source, request, proposal, max_bytes)
    return package_score(reviewed.output.copy_bytes(), limits, "harmony-review", "Harmony review").original


reopened = open_project(prepare_project().copy_bytes(), limits)
for chord in json.loads(reopened.score.original.copy_bytes())["harmony"]["chords"]:
    print(chord["label"], chord["start"], chord["duration"])
