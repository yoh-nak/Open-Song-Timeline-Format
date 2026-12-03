"""Stage a playback tempo change from an accepted native recording timing review."""

import argparse
import json
from pathlib import Path
import sys

from ostf_sdk import SdkError
from ostf_sdk._json import _array_item_token, _object_field_token

from plan_initial_tempo import exact_bpm
from read_initial_tempo import MAX_BYTES, TempoError
from review_native_region_tempo import (
    ACCEPTANCE_MAX_BYTES, read_acceptance, review_native_region_tempo, verify_native_region_acceptance,
)
from stage_ostfp_initial_tempo import LIMITS, open_tempo_project, rebuild_tempo_package


def stage_reviewed_native_region_tempo(xml: bytes, package: bytes, acceptance, *, limits=LIMITS, multiple=False) -> bytes:
    """Return a new candidate while retaining the original bytes."""
    if len(xml) > MAX_BYTES or len(package) > limits.max_archive_bytes:
        raise TempoError("input-limit", "The MusicXML or OSTFP input exceeds the review limits.")
    xml, package = bytes(xml), bytes(package)
    reviewed = verify_native_region_acceptance(xml, package, acceptance, limits=limits, multiple=multiple)
    tempo = reviewed["tempo"]
    if tempo["beforeQuarterBpm"] == tempo["afterQuarterBpm"]:
        return package

    project = open_tempo_project(package, limits)
    original = project.score.original.copy_bytes().decode("utf-8")
    timeline = _object_field_token(original, 0, "timeline")
    changes = _object_field_token(original, timeline.start(), "tempoChanges")
    # The verified review requires an ordered tempo map with its first point at tick zero.
    origin = _array_item_token(original, changes, 0)
    bpm = _object_field_token(original, origin.start(), "bpm")
    decimal = format(exact_bpm(tempo["afterQuarterBpm"]), "f")
    revised = (original[:bpm.start()] + decimal + original[bpm.end():]).encode("utf-8")
    candidate = rebuild_tempo_package(project, revised, limits)

    reopened = review_native_region_tempo(xml, candidate, limits=limits, multiple=multiple)
    expected = [(entry["region"], entry["after"]) for entry in reviewed.get("recordings", [reviewed])]
    observed = [(entry["region"], entry["before"]) for entry in reopened.get("recordings", [reopened])]
    if observed != expected or reopened["tempo"]["beforeQuarterBpm"] != tempo["afterQuarterBpm"]:
        raise TempoError("candidate-mismatch", "The reopened OSTFP differs from the accepted recording timing.")
    return candidate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("musicxml", type=Path)
    parser.add_argument("package", type=Path)
    parser.add_argument("acceptance", type=Path)
    parser.add_argument("--all-recordings", action="store_true", help="Stage from an all-recordings acceptance record.")
    args = parser.parse_args()
    try:
        max_bytes = LIMITS.max_expanded_bytes if args.all_recordings else ACCEPTANCE_MAX_BYTES
        receipt = read_acceptance(args.acceptance, max_bytes=max_bytes)
        with args.musicxml.open("rb") as xml, args.package.open("rb") as package:
            candidate = stage_reviewed_native_region_tempo(
                xml.read(MAX_BYTES + 1), package.read(LIMITS.max_archive_bytes + 1), receipt, multiple=args.all_recordings,
            )
    except (OSError, SdkError, TempoError) as error:
        parser.exit(2, json.dumps({"code": getattr(error, "code", "input-read"), "message": str(error)}) + "\n")
    sys.stdout.buffer.write(candidate)


if __name__ == "__main__":
    main()
