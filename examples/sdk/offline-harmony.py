from argparse import ArgumentParser
import json
from pathlib import Path

from ostf_sdk import (HarmonyGenerationRequest, OstfpLimits, generate_harmony,
                      materialize_harmony_candidate, materialize_ostfp_harmony_candidate, open_project, package_score)

parser = ArgumentParser(description="Generate and reopen four bars of Harmony.")
scale = parser.add_mutually_exclusive_group()
scale.add_argument("--minor", dest="mode", action="store_const", const="minor")
scale.add_argument("--harmonic-minor", dest="mode", action="store_const", const="harmonic-minor")
parser.add_argument("--existing-project", action="store_true")
parser.add_argument("--waltz", action="store_true", help="Use 3/4 in the standalone example")
parser.add_argument("--seed", type=int, help="Unsigned 32-bit seed for selecting a recipe")
ending = parser.add_mutually_exclusive_group()
ending.add_argument("--dominant-ending", dest="ending", action="store_const", const="dominant")
ending.add_argument("--plagal-ending", dest="ending", action="store_const", const="plagal")
options = parser.parse_args()
if options.waltz and options.existing_project:
    parser.error("--waltz uses the standalone example.")
request = HarmonyGenerationRequest(id="cadence", key="A" if options.mode else "C", start_tick=0,
                                   mode=options.mode, ending=options.ending, seed=options.seed)
max_bytes = 65536
limits = OstfpLimits(max_archive_bytes=max_bytes, max_expanded_bytes=max_bytes, max_members=8)


def prepare_project():
    if options.existing_project:
        archive = Path(__file__).with_name("harmony-routing.ostfp").read_bytes()
        project = open_project(archive, limits)
        proposal = generate_harmony(project.score.original.copy_bytes(), request, max_bytes)
        return materialize_ostfp_harmony_candidate(archive, project.original.identify(), limits, request, proposal)
    source = Path(__file__).with_name("empty-score.ostf").read_bytes()
    if options.waltz:
        score = json.loads(source)
        score["timeline"]["meterChanges"][0]["numerator"] = 3
        source = json.dumps(score).encode()
    proposal = generate_harmony(source, request, max_bytes)
    reviewed = materialize_harmony_candidate(source, request, proposal, max_bytes)
    return package_score(reviewed.output.copy_bytes(), limits, "harmony-review", "Harmony review").original


reopened = open_project(prepare_project().copy_bytes(), limits)
for chord in json.loads(reopened.score.original.copy_bytes())["harmony"]["chords"]:
    print(chord["label"], chord["start"], chord["duration"])
