"""Stage a playback tempo change from an accepted single-recording timing review."""

import argparse
import json
from pathlib import Path
import sys

from ostf_sdk import SdkError
from ostf_sdk._json import _array_item_token, _object_field_token

from plan_initial_tempo import exact_bpm
from read_initial_tempo import MAX_BYTES, TempoError
from review_native_region_tempo import read_acceptance, review_native_region_tempo, verify_native_region_acceptance
from stage_ostfp_initial_tempo import LIMITS, open_tempo_project, rebuild_tempo_package


def stage_reviewed_native_region_tempo(xml: bytes, package: bytes, acceptance, *, limits=LIMITS) -> bytes:
    """Return a new candidate while retaining the original bytes."""
    if len(xml) > MAX_BYTES or len(package) > limits.max_archive_bytes:
        raise TempoError("input-limit", "The MusicXML or OSTFP input exceeds the review limits.")
    xml, package = bytes(xml), bytes(package)
    reviewed = verify_native_region_acceptance(xml, package, acceptance, limits=limits)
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

    reopened = review_native_region_tempo(xml, candidate, limits=limits)
    if (reopened["region"] != reviewed["region"] or reopened["before"] != reviewed["after"]
            or reopened["tempo"]["beforeQuarterBpm"] != tempo["afterQuarterBpm"]):
        raise TempoError("candidate-mismatch", "The reopened OSTFP differs from the accepted recording timing.")
    return candidate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("musicxml", type=Path)
    parser.add_argument("package", type=Path)
    parser.add_argument("acceptance", type=Path)
    args = parser.parse_args()
    try:
        receipt = read_acceptance(args.acceptance)
        with args.musicxml.open("rb") as xml, args.package.open("rb") as package:
            candidate = stage_reviewed_native_region_tempo(
                xml.read(MAX_BYTES + 1), package.read(LIMITS.max_archive_bytes + 1), receipt,
            )
    except (OSError, SdkError, TempoError) as error:
        parser.exit(2, json.dumps({"code": getattr(error, "code", "input-read"), "message": str(error)}) + "\n")
    sys.stdout.buffer.write(candidate)


if __name__ == "__main__":
    main()
