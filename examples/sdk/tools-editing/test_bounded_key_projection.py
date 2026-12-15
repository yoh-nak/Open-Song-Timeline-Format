# SPDX-License-Identifier: MIT
import json
import unittest
from unittest.mock import Mock

from apply_bounded_key_projection import apply_bounded_key_projection
from bounded_key_projection import project_bounded_scale
from check_bounded_key_projection import canonical, fixture_score, stage
from preflight_editing_profile import NATIVE_REVISION_GUARD


class BoundedKeyProjectionTest(unittest.TestCase):
    def setUp(self):
        self.source = fixture_score()
        self.row = {"id": "profile.scale", "start": 480, "duration": 480,
                    "tonic": {"step": "A", "alter": 0}, "intervals": [0, 2, 3, 5, 7, 8, 10]}
        self.native = {"sample_rate": 48000, "tempo": {"tempos": [{"tick": 0, "bpm": 120}]},
                       "key_signatures": [[0, "C major"], [24000, "G major"]]}

    def preview(self, native=None, row=None, actual=None):
        reviewed = canonical(self.native if native is None else native)
        return stage(self.source, canonical([self.row if row is None else row]), reviewed,
                     reviewed if actual is None else canonical(actual))

    def test_insert_only_with_existing_closing_key(self):
        report, candidate = self.preview()
        self.assertEqual(report["keySignatures"], [[0, "C major"], [12000, "A minor"], [24000, "G major"]])
        before = json.loads(self.source)
        before["harmony"]["scales"] = [self.row]
        self.assertEqual(json.loads(candidate), before)

    def test_refuse_unbounded_and_overlapping_native_keys(self):
        for keys in ([[0, "C major"]], [[0, "C major"], [15000, "F major"], [24000, "G major"]],
                     [[0, "A minor"], [24000, "G major"]]):
            with self.subTest(keys=keys):
                self.assertEqual(self.preview({**self.native, "key_signatures": keys})["diagnostic"]["pointer"],
                                 "/nativeProject/keySignatures")

    def test_refuse_ambiguous_native_marker_order(self):
        keys = [[0, "C major"], [24000, "G major"], [24000, "A major"]]
        result = self.preview({**self.native, "key_signatures": keys})
        self.assertEqual(result["diagnostic"]["code"], "SDK.INVALID_STRUCTURE")

    def test_refuse_mode_and_current_snapshot_changes(self):
        dorian = {**self.row, "intervals": [0, 2, 3, 5, 7, 9, 10]}
        self.assertEqual(self.preview(row=dorian)["diagnostic"]["pointer"], "/proposal/0")
        self.assertEqual(self.preview(actual={**self.native, "name": "new save"})["diagnostic"]["pointer"],
                         "/nativeProject/sha256")


    def test_project_another_exact_host_mapping(self):
        intervals = [0, 2, 4, 5, 7, 9, 11]
        row = {**self.row, "tonic": {"step": "D", "alter": 0}, "intervals": intervals}
        supported = {("D", 0, tuple(intervals)): "native:Dmaj"}
        result = project_bounded_scale([row], 480, 960, ppq=960, bpm=120, sample_rate=48000,
                                       markers=self.native["key_signatures"], supported=supported)
        self.assertEqual(result["keySignatures"], [[0, "C major"], [12000, "native:Dmaj"], [24000, "G major"]])
        result = project_bounded_scale([{**row, "tonic": {"step": "C", "alter": 2}}], 480, 960,
                                       ppq=960, bpm=120, sample_rate=48000,
                                       markers=self.native["key_signatures"], supported=supported)
        self.assertEqual(result["diagnostic"]["pointer"], "/proposal/0")

    def test_refuse_fractional_frame_boundary(self):
        row = {**self.row, "start": 481, "duration": 479}
        result = project_bounded_scale([row], 481, 960, ppq=960, bpm=128, sample_rate=48000,
                                       markers=self.native["key_signatures"], supported={})
        self.assertEqual(result["diagnostic"]["pointer"], "/proposal/range")

    def submit(self, callback, *, features=(NATIVE_REVISION_GUARD,), revision="preview"):
        snapshot = canonical(self.native)
        return apply_bounded_key_projection(
            self.source, canonical([self.row]), snapshot, snapshot, project_id="native-score",
            reviewed_revision="preview", current_revision=revision, host_features=features, commit=callback)

    def test_never_dispatch_without_a_guarded_operation(self):
        commit = Mock()
        self.assertEqual(self.submit(commit, features=())["diagnostic"]["missingHostFeatures"],
                         [NATIVE_REVISION_GUARD])
        self.assertEqual(self.submit(None)["status"], "refused")
        commit.assert_not_called()

    def test_refuse_changed_revision_even_with_unchanged_key_bytes(self):
        commit = Mock()
        self.assertEqual(self.submit(commit, revision="new")["diagnostic"]["pointer"],
                         "/nativeProject/revision")
        commit.assert_not_called()

    def test_use_host_compare_and_commit_for_changes_after_local_check(self):
        commit = Mock(side_effect=[None, "committed"])
        self.assertEqual(self.submit(commit)["diagnostic"]["code"], "SDK.STALE_ARTIFACT")
        result, candidate = self.submit(commit)
        preview, expected = self.preview()
        self.assertEqual(result["nativeRevision"], "committed")
        self.assertEqual(candidate, expected)
        commit.assert_called_with("native-score", "preview", preview["reviewedProjectSha256"], 12000, "A minor")
        self.assertEqual(commit.call_count, 2)


if __name__ == "__main__":
    unittest.main()
