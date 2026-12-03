"""Verify a reviewed native tempo candidate across a competing Save and Undo."""

import argparse
from fractions import Fraction
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from ostf_sdk import open_project, replace_candidate_package_title_and_reissue_evidence

from check_native_region_tempo import OVERDUB_PATH, OVERDUB_RATE, XML, make_recording_project, recorded_wav
from check_tempo_save import WINNING_TITLE, capture, checked_score, compare_javascript, exercise_save, tempo_projection, tempo_view
from read_initial_tempo import TempoError
from review_native_region_tempo import accept_native_region_tempo, review_native_region_tempo
from stage_ostfp_initial_tempo import LIMITS
from stage_reviewed_native_region_tempo import stage_reviewed_native_region_tempo
from test_ostfp_tempo_stage import ASSET_PATH, PRODUCTION_PATH, digest


def reviewed_recordings(report):
    return report.get("recordings", [report])


def check_reviewed_save(database, *, compare_directory=None, inside_region=False, multiple=False, peer_edit=None):
    wav = recorded_wav()
    multiple = multiple or peer_edit is not None
    overdub = recorded_wav(OVERDUB_RATE) if multiple else None
    peer_overdub = overdub
    if peer_edit == "replace":
        # The fixture writes mono 16-bit PCM with a 44-byte header.
        sample_offset = 44 + 1200 * 2
        peer_overdub = overdub[:sample_offset] + b"\x02\x00" + overdub[sample_offset + 2:]
    inside_region = inside_region or multiple
    later = {"at": 960 if inside_region else 1680, "bpm": 144}
    package, core = make_recording_project(120, wav, later_tempos=[later], keep_mark=True, overdub_wave=overdub)
    seed = capture(package)
    original = open_project(package, LIMITS)
    original_production = original.read_member(PRODUCTION_PATH).copy_bytes()
    if peer_edit is not None:
        peer_package, _ = make_recording_project(
            120, wav, later_tempos=[later], keep_mark=True, overdub_wave=peer_overdub,
            overdub_start=720 if peer_edit == "move" else 1440,
        )
        winner = capture(peer_package)
    else:
        winner = replace_candidate_package_title_and_reissue_evidence(
            package, LIMITS, WINNING_TITLE, {}, LIMITS.max_expanded_bytes,
        )["output"]
    assert open_project(winner.copy_bytes(), LIMITS).score.original.copy_bytes() == core
    seed_review = review_native_region_tempo(XML, package, multiple=multiple)
    seed_recordings = reviewed_recordings(seed_review)
    peer_review = review_native_region_tempo(XML, winner.copy_bytes(), multiple=multiple)
    peer_recordings = reviewed_recordings(peer_review)
    assert peer_recordings[0]["region"] == seed_recordings[0]["region"]
    if multiple:
        expected_overdub = {**seed_recordings[1]["region"], "wavSha256": digest(peer_overdub)}
        if peer_edit == "move":
            expected_overdub["sourceTicks"] = [720, 1200]
        assert peer_recordings[1]["region"] == expected_overdub
    if peer_edit != "move":
        for actual, expected in zip(peer_recordings, seed_recordings, strict=True):
            assert all(actual[key] == expected[key] for key in ("before", "after"))
    seed_receipt = accept_native_region_tempo(XML, package, seed_review["reviewSha256"], multiple=multiple)
    decisions = {"before-conflict": {"review": seed_review, "acceptance": seed_receipt}}

    def stage(base):
        archive = base.copy_bytes()
        if base.identify() == seed.identify():
            return capture(stage_reviewed_native_region_tempo(XML, archive, seed_receipt, multiple=multiple))
        try:
            stage_reviewed_native_region_tempo(XML, archive, seed_receipt, multiple=multiple)
        except TempoError as error:
            assert error.code == "review-changed"
        else:
            raise AssertionError("The previous timing acceptance survived a competing Save.")
        fresh = review_native_region_tempo(XML, archive, multiple=multiple)
        assert fresh == peer_review
        # Model a new, explicit acceptance after inspecting the peer's saved ZIP.
        accepted = accept_native_region_tempo(XML, archive, fresh["reviewSha256"], multiple=multiple)
        decisions["after-conflict"] = {"review": fresh, "acceptance": accepted}
        return capture(stage_reviewed_native_region_tempo(XML, archive, accepted, multiple=multiple))

    def project(artifact):
        raw = artifact.copy_bytes()
        result = review_native_region_tempo(XML, raw, multiple=multiple)
        reopened = open_project(raw, LIMITS)
        observed_score = reopened.score.original.copy_bytes()
        assert reopened.read_member(ASSET_PATH).copy_bytes() == wav
        expected_production = original_production.replace(digest(core).encode(), digest(observed_score).encode(), 1)
        if multiple:
            observed_overdub = reopened.read_member(OVERDUB_PATH).copy_bytes()
            assert observed_overdub in (overdub, peer_overdub)
            expected_production = expected_production.replace(digest(overdub).encode(), digest(observed_overdub).encode(), 1)
        recordings = [{"region": entry["region"], "timing": entry["before"]} for entry in reviewed_recordings(result)]
        production = reopened.read_member(PRODUCTION_PATH).copy_bytes()
        if peer_edit == "move" and recordings[1]["region"]["sourceTicks"] == [720, 1200]:
            expected_production = expected_production.replace(b'"startTick": 1440', b'"startTick": 720', 1)
        assert production == expected_production
        manifest = json.loads(reopened.read_member("manifest.json").copy_bytes())
        view = tempo_view(checked_score(observed_score), manifest["title"])
        if multiple:
            return tempo_projection({**view, "recordings": recordings})
        return tempo_projection({**view, "recording": recordings[0]["timing"], "wavSha256": digest(wav)})

    saved_title = json.loads(original.read_member("manifest.json").copy_bytes())["title"] if peer_edit is not None else WINNING_TITLE
    trace = exercise_save(database, seed, winner, stage, project, saved_title=saved_title)
    _, imported, undone, redone = trace
    assert imported["tempoChanges"] == [{"at": 0, "bpm": 108.125}, later]
    assert undone["tempoChanges"] == [{"at": 0, "bpm": 120}, later]
    def timing(step):
        return [entry["timing"] for entry in step["recordings"]] if multiple else [step["recording"]]

    assert timing(imported) == timing(redone) == [entry["after"] for entry in peer_recordings]
    assert timing(undone) == [entry["before"] for entry in peer_recordings]
    assert imported["markIds"] == undone["markIds"] == redone["markIds"] == ["opening-tempo"]
    if inside_region:
        end = Fraction(192, 173) + Fraction(5, 12)
        duration = Fraction(96, 173) + Fraction(5, 12)
        assert timing(imported)[0] == {
            "startSeconds": "96/173", "endSeconds": str(end), "sourceEndFrame": str(2000 + 8000 * duration),
            "sourceDurationSeconds": str(duration), "silentTailSeconds": "0",
        }
        assert timing(undone)[0]["endSeconds"] == "17/12"
    if multiple:
        moved = peer_edit == "move"
        assert timing(imported)[1]["startSeconds"] == ("144/173" if moved else "3169/2076")
        assert timing(undone)[1]["startSeconds"] == ("3/4" if moved else "17/12")
        source_time = Fraction(4000, OVERDUB_RATE)
        duration = Fraction(5, 12)
        saved_duration = Fraction(48, 173) + Fraction(5, 24) if moved else duration
        undone_duration = Fraction(11, 24) if moved else duration
        for snapshot, expected_duration in ((imported, saved_duration), (undone, undone_duration), (redone, saved_duration)):
            assert [entry["region"] for entry in snapshot["recordings"]] == [entry["region"] for entry in peer_recordings]
            assert timing(snapshot)[1]["sourceEndFrame"] == "5000"
            assert timing(snapshot)[1]["silentTailSeconds"] == str(expected_duration - source_time)
    if compare_directory is not None:
        (compare_directory / "tempo-source.musicxml").write_bytes(XML)
        (compare_directory / "reviewed-decisions.json").write_text(json.dumps(decisions), encoding="utf-8")
        mode = "reviewed-ostfp"
        if multiple:
            mode = {"move": "reviewed-region-move-ostfp", "replace": "reviewed-wav-replacement-ostfp",
                    None: "reviewed-recordings-ostfp"}[peer_edit]
        compare_javascript(compare_directory, trace, seed, winner, stage, mode=mode)
    return trace


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compare-javascript", action="store_true")
    parser.add_argument("--inside-region", action="store_true", help="Place the later tempo point inside the recording.")
    parser.add_argument("--all-recordings", action="store_true", help="Exercise Save on two tracks with distinct WAVs.")
    competing = parser.add_mutually_exclusive_group()
    competing.add_argument("--replace-overdub", dest="peer_edit", action="store_const", const="replace",
                           help="Make the competing Save replace the second WAV.")
    competing.add_argument("--move-overdub", dest="peer_edit", action="store_const", const="move",
                           help="Make the competing Save move the second region.")
    args = parser.parse_args()
    with TemporaryDirectory(prefix="ostf-reviewed-tempo-save-") as directory:
        directory = Path(directory)
        trace = check_reviewed_save(
            directory / "reviewed.sqlite", compare_directory=directory if args.compare_javascript else None,
            inside_region=args.inside_region, multiple=args.all_recordings, peer_edit=args.peer_edit,
        )
        print(json.dumps(trace, indent=2))
        if args.compare_javascript:
            print("Reviewed OSTFP timing, host traces and SQLite receipts match in Python and JavaScript.")
