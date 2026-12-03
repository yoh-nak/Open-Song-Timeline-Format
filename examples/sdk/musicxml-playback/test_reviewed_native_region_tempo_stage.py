"""Verify explicitly accepted playback-tempo edits and exact OSTFP preservation."""

from fractions import Fraction
from io import BytesIO
import json
import unittest
from zipfile import ZipFile

from ostf_sdk import OstfpLimits, SdkError, open_project, replace_candidate_package_title_and_reissue_evidence

from check_native_region_tempo import OVERDUB_RATE, PLAN_ID, VISIT_ID, make_recording_project, recorded_wav
from read_initial_tempo import TempoError
from review_native_region_tempo import accept_native_region_tempo, review_native_region_tempo
from stage_ostfp_initial_tempo import LIMITS
from stage_reviewed_native_region_tempo import stage_reviewed_native_region_tempo
from test_ostfp_tempo_stage import ASSET_PATH, PRODUCTION_PATH, SCORE_PATH, XML, digest


def accept(xml, package, *, multiple=False):
    reviewed = review_native_region_tempo(xml, package, multiple=multiple)
    return reviewed, accept_native_region_tempo(xml, package, reviewed["reviewSha256"], multiple=multiple)


class ReviewedNativeRegionStageTest(unittest.TestCase):
    def assert_only_tempo_and_required_hash_tokens_change(self, package, core, candidate):
        revised = core.replace(b'"bpm": 120', b'"bpm": 108.125', 1)
        with ZipFile(BytesIO(package)) as before, ZipFile(BytesIO(candidate)) as after:
            changed = {SCORE_PATH, PRODUCTION_PATH, "manifest.json"}
            self.assertEqual(set(after.namelist()), set(before.namelist()))
            for name in set(before.namelist()) - changed:
                self.assertEqual(after.read(name), before.read(name), name)
            self.assertEqual(after.read(SCORE_PATH), revised)
            original_production = before.read(PRODUCTION_PATH)
            output_production = original_production.replace(digest(core).encode(), digest(revised).encode(), 1)
            self.assertEqual(after.read(PRODUCTION_PATH), output_production)
            output_manifest = before.read("manifest.json").replace(digest(core).encode(), digest(revised).encode(), 1)
            output_manifest = output_manifest.replace(digest(original_production).encode(), digest(output_production).encode(), 1)
            self.assertEqual(after.read("manifest.json"), output_manifest)

    def test_only_tempo_and_required_hash_tokens_change(self):
        wav = recorded_wav()
        package, core = make_recording_project(120, wav, later_tempos=[{"at": 960, "bpm": 150}], keep_mark=True)
        reviewed, receipt = accept(XML, package)
        candidate = stage_reviewed_native_region_tempo(XML, package, receipt)
        self.assert_only_tempo_and_required_hash_tokens_change(package, core, candidate)
        opened = open_project(candidate, LIMITS)
        self.assertEqual(opened.resolve_resource(PRODUCTION_PATH, "productionAsset", "recorded-audio").copy_bytes(), wav)
        self.assertEqual(opened.read_member(ASSET_PATH).copy_bytes(), wav)
        self.assertEqual(json.loads(opened.score.original.copy_bytes())["notation"], json.loads(core)["notation"])
        phase, = opened.inspect_audio_visit(PLAN_ID, VISIT_ID, 1000).slices
        self.assertEqual((phase.phase.source_start_frame, phase.phase.source_frame_count), (2000, 8400))
        actual = review_native_region_tempo(XML, candidate)
        self.assertEqual(actual["before"], reviewed["after"])
        self.assertEqual(actual["region"], reviewed["region"])

    def test_multi_region_candidate_preserves_both_wavs_and_accepted_timing(self):
        package, core = make_recording_project(120, recorded_wav(), later_tempos=[{"at": 960, "bpm": 144}],
                                               keep_mark=True, overdub_wave=recorded_wav(OVERDUB_RATE))
        reviewed, receipt = accept(XML, package, multiple=True)
        candidate = stage_reviewed_native_region_tempo(XML, package, receipt, multiple=True)
        self.assert_only_tempo_and_required_hash_tokens_change(package, core, candidate)
        reopened = review_native_region_tempo(XML, candidate, multiple=True)
        self.assertEqual(len(reopened["recordings"]), 2)
        for expected, actual in zip(reviewed["recordings"], reopened["recordings"]):
            self.assertEqual(actual["before"], expected["after"])
            self.assertEqual(actual["region"], expected["region"])
        _, fresh_receipt = accept(XML, candidate, multiple=True)
        self.assertEqual(stage_reviewed_native_region_tempo(XML, candidate, fresh_receipt, multiple=True), candidate)
        with self.assertRaises(TempoError) as error:
            stage_reviewed_native_region_tempo(XML, candidate, receipt, multiple=True)
        self.assertEqual(error.exception.code, "review-changed")

    def test_reopened_recording_matches_the_accepted_silent_tail(self):
        package, _ = make_recording_project(120, recorded_wav())
        reviewed, receipt = accept(XML, package)
        candidate = stage_reviewed_native_region_tempo(XML, package, receipt)
        result = open_project(candidate, LIMITS).inspect_audio_visit(PLAN_ID, VISIT_ID, 1000).slices[0]
        self.assertEqual(result.phase.exhaustion, "reaches-window-end")
        self.assertEqual(review_native_region_tempo(XML, candidate)["before"]["silentTailSeconds"], "207/3460")
        self.assertEqual(reviewed["after"]["sourceEndFrame"], "10400")

    def test_decimal_source_token_is_preserved_exactly(self):
        xml = XML.replace(b'tempo="108.125"', b'tempo="108.12500000000000001"')
        package, _ = make_recording_project(120, recorded_wav())
        _, receipt = accept(xml, package)
        candidate = stage_reviewed_native_region_tempo(xml, package, receipt)
        opened = open_project(candidate, LIMITS)
        tempo, = json.loads(opened.score.original.copy_bytes(), parse_float=Fraction)["timeline"]["tempoChanges"]
        self.assertEqual(tempo["bpm"], Fraction("108.12500000000000001"))

    def test_same_bpm_returns_the_original_zip(self):
        package, _ = make_recording_project(108.125, recorded_wav())
        _, receipt = accept(XML, package)
        self.assertEqual(stage_reviewed_native_region_tempo(XML, package, receipt), package)

    def test_manifest_change_and_missing_acceptance_refuse_candidate(self):
        package, _ = make_recording_project(120, recorded_wav())
        _, receipt = accept(XML, package)
        renamed = replace_candidate_package_title_and_reissue_evidence(
            package, LIMITS, "Manifest changed", {}, LIMITS.max_expanded_bytes,
        )["output"].copy_bytes()
        for archive, record, code in [(renamed, receipt, "review-changed"), (package, {}, "invalid-acceptance")]:
            with self.subTest(code=code), self.assertRaises(TempoError) as error:
                stage_reviewed_native_region_tempo(XML, archive, record)
            self.assertEqual(error.exception.code, code)

    def test_stored_candidate_exceeding_limit_is_refused(self):
        package, _ = make_recording_project(120, recorded_wav())
        _, receipt = accept(XML, package)
        limit = OstfpLimits(max_archive_bytes=len(package), max_expanded_bytes=65536, max_members=16)
        with self.assertRaises(SdkError) as error:
            stage_reviewed_native_region_tempo(XML, package, receipt, limits=limit)
        self.assertEqual(error.exception.diagnostic.code, "SDK.RESOURCE_LIMIT")


if __name__ == "__main__":
    unittest.main()
