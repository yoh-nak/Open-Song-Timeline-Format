import json
from pathlib import Path

from ostf_sdk import (HarmonyGenerationRequest, OstfpLimits, generate_harmony,
                      materialize_harmony_candidate, open_project, package_score)

source = Path(__file__).with_name("empty-score.ostf").read_bytes()
request = HarmonyGenerationRequest(id="cadence", key="C", start_tick=0)
max_bytes = 65536
limits = OstfpLimits(max_archive_bytes=max_bytes, max_expanded_bytes=max_bytes, max_members=8)

proposal = generate_harmony(source, request, max_bytes)
reviewed = materialize_harmony_candidate(source, request, proposal, max_bytes)
project = package_score(reviewed.output.copy_bytes(), limits, "harmony-review", "Harmony review")
reopened = open_project(project.original.copy_bytes(), limits)
for chord in json.loads(reopened.score.original.copy_bytes())["harmony"]["chords"]:
    print(chord["label"], chord["start"], chord["duration"])
