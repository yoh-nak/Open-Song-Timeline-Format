"""Verify a reviewed native tempo candidate across a competing Save and Undo."""

import argparse
from fractions import Fraction
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from ostf_sdk import open_project, replace_candidate_package_title_and_reissue_evidence

from check_native_region_tempo import XML, make_recording_project, recorded_wav
from check_tempo_save import WINNING_TITLE, capture, checked_score, compare_javascript, exercise_save, tempo_projection, tempo_view
from read_initial_tempo import TempoError
from review_native_region_tempo import accept_native_region_tempo, review_native_region_tempo
from stage_ostfp_initial_tempo import LIMITS
from stage_reviewed_native_region_tempo import stage_reviewed_native_region_tempo
from test_ostfp_tempo_stage import ASSET_PATH, PRODUCTION_PATH, digest


def check_reviewed_save(database, *, compare_directory=None, inside_region=False):
    wav = recorded_wav()
    later = {"at": 960 if inside_region else 1680, "bpm": 144}
    package, core = make_recording_project(120, wav, later_tempos=[later], keep_mark=True)
    seed = capture(package)
    original = open_project(package, LIMITS)
    original_production = original.read_member(PRODUCTION_PATH).copy_bytes()
    winner = replace_candidate_package_title_and_reissue_evidence(
        package, LIMITS, WINNING_TITLE, {}, LIMITS.max_expanded_bytes,
    )["output"]
    assert open_project(winner.copy_bytes(), LIMITS).score.original.copy_bytes() == core
    seed_review = review_native_region_tempo(XML, package)
    seed_receipt = accept_native_region_tempo(XML, package, seed_review["reviewSha256"])
    decisions = {"before-conflict": {"review": seed_review, "acceptance": seed_receipt}}

    def stage(base):
        archive = base.copy_bytes()
        if base.identify() == seed.identify():
            return capture(stage_reviewed_native_region_tempo(XML, archive, seed_receipt))
        try:
            stage_reviewed_native_region_tempo(XML, archive, seed_receipt)
        except TempoError as error:
            assert error.code == "review-changed"
        else:
            raise AssertionError("The previous timing acceptance survived a competing Save.")
        fresh = review_native_region_tempo(XML, archive)
        assert fresh["after"] == seed_review["after"]
        assert fresh["region"] == seed_review["region"]
        # Model a new, explicit acceptance after inspecting the peer's saved ZIP.
        accepted = accept_native_region_tempo(XML, archive, fresh["reviewSha256"])
        decisions["after-conflict"] = {"review": fresh, "acceptance": accepted}
        return capture(stage_reviewed_native_region_tempo(XML, archive, accepted))

    def project(artifact):
        raw = artifact.copy_bytes()
        result = review_native_region_tempo(XML, raw)
        reopened = open_project(raw, LIMITS)
        observed_score = reopened.score.original.copy_bytes()
        assert reopened.read_member(ASSET_PATH).copy_bytes() == wav
        assert result["region"] == seed_review["region"]
        production = reopened.read_member(PRODUCTION_PATH).copy_bytes()
        assert production == original_production.replace(digest(core).encode(), digest(observed_score).encode(), 1)
        manifest = json.loads(reopened.read_member("manifest.json").copy_bytes())
        view = tempo_view(checked_score(observed_score), manifest["title"])
        return tempo_projection({**view, "recording": result["before"], "wavSha256": digest(wav)})

    trace = exercise_save(database, seed, winner, stage, project)
    _, imported, undone, redone = trace
    assert imported["tempoChanges"] == [{"at": 0, "bpm": 108.125}, later]
    assert undone["tempoChanges"] == [{"at": 0, "bpm": 120}, later]
    assert imported["recording"] == redone["recording"] == seed_review["after"]
    assert undone["recording"] == seed_review["before"]
    assert imported["markIds"] == undone["markIds"] == redone["markIds"] == ["opening-tempo"]
    if inside_region:
        end = Fraction(192, 173) + Fraction(5, 12)
        duration = Fraction(96, 173) + Fraction(5, 12)
        assert imported["recording"] == {
            "startSeconds": "96/173", "endSeconds": str(end), "sourceEndFrame": str(2000 + 8000 * duration),
            "sourceDurationSeconds": str(duration), "silentTailSeconds": "0",
        }
        assert undone["recording"]["endSeconds"] == "17/12"
    if compare_directory is not None:
        (compare_directory / "tempo-source.musicxml").write_bytes(XML)
        (compare_directory / "reviewed-decisions.json").write_text(json.dumps(decisions), encoding="utf-8")
        compare_javascript(compare_directory, trace, seed, winner, stage, mode="reviewed-ostfp")
    return trace


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compare-javascript", action="store_true")
    parser.add_argument("--inside-region", action="store_true", help="Place the later tempo point inside the recording.")
    args = parser.parse_args()
    with TemporaryDirectory(prefix="ostf-reviewed-tempo-save-") as directory:
        directory = Path(directory)
        trace = check_reviewed_save(
            directory / "reviewed.sqlite", compare_directory=directory if args.compare_javascript else None,
            inside_region=args.inside_region,
        )
        print(json.dumps(trace, indent=2))
        if args.compare_javascript:
            print("Reviewed OSTFP timing, host traces and SQLite receipts match in Python and JavaScript.")
