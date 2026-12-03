"""Verify an OSTFP tempo edit against a competing Manifest Save, Undo and Redo."""

import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from ostf_sdk import open_project, replace_candidate_package_title_and_reissue_evidence

from check_tempo_save import (
    WINNING_TITLE, capture, checked_score, compare_javascript, exercise_save, tempo_projection, tempo_view,
)
from stage_ostfp_initial_tempo import LIMITS, preview_ostfp_initial_tempo, stage_ostfp_initial_tempo
from test_ostfp_tempo_stage import ASSET_PATH, MARK_ID, MEASURE, PRODUCTION_PATH, SCORE_PATH, XML, digest, fixture


def check_ostfp_save(database, *, compare_directory=None):
    package, score, wav = fixture()
    seed = capture(package)
    original = open_project(package, LIMITS)
    original_manifest = json.loads(original.read_member("manifest.json").copy_bytes())
    original_production = original.read_member(PRODUCTION_PATH).copy_bytes()
    winner = replace_candidate_package_title_and_reissue_evidence(
        package, LIMITS, WINNING_TITLE, {}, LIMITS.max_expanded_bytes,
    )["output"]
    assert winner.identify() != seed.identify()
    # Both ZIPs still contain the same Score bytes. The stale edit must be refused by ZIP identity.
    assert open_project(winner.copy_bytes(), LIMITS).score.original.copy_bytes() == score

    def stage(base):
        raw = base.copy_bytes()
        preview = preview_ostfp_initial_tempo(XML, raw, measure_id=MEASURE, mark_id=MARK_ID)
        return capture(stage_ostfp_initial_tempo(
            XML, raw, expected_package_sha256=preview["packageSha256"],
            expected_source_sha256=preview["sourceSha256"], expected_base_sha256=preview["baseSha256"],
            measure_id=MEASURE, mark_id=MARK_ID,
        ))

    def project(artifact):
        reopened = open_project(artifact.copy_bytes(), LIMITS)
        manifest = json.loads(reopened.read_member("manifest.json").copy_bytes())
        core = reopened.score.original.copy_bytes()
        production = reopened.read_member(PRODUCTION_PATH).copy_bytes()
        audio = reopened.resolve_resource(SCORE_PATH, "coreResource", "raw-audio").copy_bytes()
        assert reopened.score_path == SCORE_PATH
        assert audio == wav and reopened.read_member(ASSET_PATH).copy_bytes() == wav
        assert manifest["assets"] == original_manifest["assets"]
        assert manifest["bindings"] == original_manifest["bindings"]
        assert manifest["score"]["sha256"] == json.loads(production)["score"]["sha256"] == digest(core)
        assert manifest["documents"][0]["sha256"] == digest(production)
        assert production == original_production.replace(digest(score).encode(), digest(core).encode(), 1)
        routing = reopened.production_routing
        assert routing.cycle_status == "not-detected" and not routing.issues
        routes = [[edge.kind, edge.source_channel_id, edge.target_channel_id, edge.enabled] for edge in routing.edges]
        assert routes == [["output", "flute-channel", "master", True]]
        view = tempo_view(checked_score(core), manifest["title"])
        return tempo_projection({
            **view, "scoreSha256": digest(core), "productionSha256": digest(production),
            "wavSha256": digest(audio), "routes": routes,
        })

    trace = exercise_save(database, seed, winner, {"at": 480, "bpm": 120}, stage, project)
    _, imported, undone, redone = trace
    assert imported["scoreSha256"] != digest(score)
    assert undone["scoreSha256"] == digest(score)
    assert undone["sha256"] == winner.identify().sha256
    assert redone["sha256"] == imported["sha256"]
    assert [row["markIds"] for row in (imported, undone, redone)] == [[MARK_ID], [], [MARK_ID]]
    if compare_directory is not None:
        compare_javascript(compare_directory, trace, seed, winner, stage, packaged=True)
    return trace


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compare-javascript", action="store_true")
    args = parser.parse_args()
    with TemporaryDirectory(prefix="ostf-package-tempo-save-") as directory:
        directory = Path(directory)
        trace = check_ostfp_save(directory / "ostfp.sqlite", compare_directory=directory if args.compare_javascript else None)
        print(json.dumps(trace, indent=2))
        if args.compare_javascript:
            print("JavaScript OSTFP host trace and SQLite receipts match the Python reference.")
