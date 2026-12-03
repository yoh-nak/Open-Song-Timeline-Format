"""Check the read-only impact report for a MusicXML tempo in an audio arrangement."""

import unittest

from ostf_sdk import replace_candidate_package_title_and_reissue_evidence

from check_native_region_tempo import OVERDUB_RATE, make_recording_project, recorded_wav
from read_initial_tempo import TempoError
from review_native_region_tempo import (
    accept_native_region_tempo, review_native_region_tempo, review_recordings, verify_native_region_acceptance,
)
from stage_ostfp_initial_tempo import LIMITS
from test_ostfp_tempo_stage import XML, digest


class NativeRegionTempoReviewTest(unittest.TestCase):
    def test_multi_region_acceptance_binds_both_wavs_in_region_order(self):
        wav, overdub = recorded_wav(), recorded_wav(OVERDUB_RATE)
        package, _ = make_recording_project(120, wav, overdub_wave=overdub)
        review = review_native_region_tempo(XML, package, multiple=True)
        receipt = accept_native_region_tempo(XML, package, review["reviewSha256"], multiple=True)
        self.assertEqual(receipt["recordingWavSha256"], [digest(wav), digest(overdub)])
        self.assertEqual(verify_native_region_acceptance(XML, package, receipt, multiple=True), review)
        reordered = receipt | {"recordingWavSha256": receipt["recordingWavSha256"][::-1]}
        with self.assertRaises(TempoError) as error:
            verify_native_region_acceptance(XML, package, reordered, multiple=True)
        self.assertEqual(error.exception.code, "review-changed")
        with self.assertRaises(TempoError) as error:
            verify_native_region_acceptance(XML, package, receipt)
        self.assertEqual(error.exception.code, "invalid-acceptance")

    def test_second_wav_replacement_or_manifest_only_save_retires_multi_region_acceptance(self):
        wav, overdub = recorded_wav(), recorded_wav(OVERDUB_RATE)
        package, core = make_recording_project(120, wav, overdub_wave=overdub)
        review = review_native_region_tempo(XML, package, multiple=True)
        receipt = accept_native_region_tempo(XML, package, review["reviewSha256"], multiple=True)
        swapped, swapped_core = make_recording_project(120, wav, overdub_wave=overdub[:-2] + b"\x02\x00")
        self.assertEqual(swapped_core, core)
        swapped_review = review_native_region_tempo(XML, swapped, multiple=True)
        self.assertEqual(swapped_review["recordings"][0], review["recordings"][0])
        self.assertEqual(swapped_review["recordings"][1]["after"], review["recordings"][1]["after"])
        self.assertNotEqual(swapped_review["recordings"][1]["region"]["wavSha256"],
                            review["recordings"][1]["region"]["wavSha256"])
        renamed = replace_candidate_package_title_and_reissue_evidence(
            package, LIMITS, "New Manifest title", {}, LIMITS.max_expanded_bytes,
        )["output"].copy_bytes()
        renamed_review = review_native_region_tempo(XML, renamed, multiple=True)
        self.assertEqual(renamed_review["baseSha256"], review["baseSha256"])
        self.assertEqual(renamed_review["recordings"], review["recordings"])
        for updated in (swapped, renamed):
            with self.subTest(updated=digest(updated)), self.assertRaises(TempoError) as error:
                verify_native_region_acceptance(XML, updated, receipt, multiple=True)
            self.assertEqual(error.exception.code, "review-changed")

    def test_read_only_review_reports_two_channels_and_keeps_single_region_acceptance_bounded(self):
        package, _ = make_recording_project(120, recorded_wav(), later_tempos=[{"at": 960, "bpm": 144}],
                                            second_recording=True)
        result = review_recordings(XML, package, limits=LIMITS, multiple=True)
        first, second = result["recordings"]
        self.assertEqual(result["packageSha256"], digest(package))
        self.assertNotIn("reviewSha256", result)
        self.assertEqual(first["region"]["channelId"], "recording")
        self.assertEqual(first["after"]["endSeconds"], "3169/2076")
        self.assertEqual(second["region"]["channelId"], "overdub")
        self.assertEqual(second["region"]["sourceWindow"], [1000, 5000])
        self.assertEqual(second["region"]["wavSha256"], first["region"]["wavSha256"])
        self.assertEqual(second["before"]["startSeconds"], "17/12")
        self.assertEqual(second["after"]["startSeconds"], "3169/2076")
        for timing in (second["before"], second["after"]):
            self.assertEqual(timing["sourceDurationSeconds"], "5/12")
            self.assertEqual(timing["sourceEndFrame"], "13000/3")
            self.assertEqual(timing["silentTailSeconds"], "0")
        with self.assertRaises(TempoError) as error:
            accept_native_region_tempo(XML, package, "0" * 64)
        self.assertEqual(error.exception.code, "companion-review")

    def test_source_window_stays_fixed_when_recording_moves_and_gains_a_silent_tail(self):
        wav = recorded_wav()
        package, core = make_recording_project(120, wav)
        report = review_native_region_tempo(XML, package)
        self.assertEqual(report["disposition"], "review-required")
        self.assertEqual(report["packageSha256"], digest(package))
        self.assertEqual(report["baseSha256"], digest(core))
        self.assertEqual(report["sourceSha256"], digest(XML))
        self.assertEqual(report["tempo"]["beforeQuarterBpm"], "120")
        self.assertEqual(report["tempo"]["afterQuarterBpm"], "865/8")
        self.assertEqual(report["region"], {
            "id": "native-recording", "sourceTicks": [480, 1440], "sourceWindow": [2000, 10400],
            "sampleRateHz": 8000, "wavSha256": digest(wav),
        })
        self.assertEqual(report["before"], {
            "startSeconds": "1/2", "endSeconds": "3/2", "sourceEndFrame": "10000",
            "sourceDurationSeconds": "1", "silentTailSeconds": "0",
        })
        self.assertEqual(report["after"], {
            "startSeconds": "96/173", "endSeconds": "288/173", "sourceEndFrame": "10400",
            "sourceDurationSeconds": "21/20", "silentTailSeconds": "207/3460",
        })

    def test_later_tempo_change_is_preserved_in_the_clock_comparison(self):
        package, _ = make_recording_project(120, recorded_wav(), later_tempos=[{"at": 960, "bpm": 150}])
        result = review_native_region_tempo(XML, package)
        self.assertEqual(result["before"]["endSeconds"], "7/5")
        self.assertEqual(result["after"]["endSeconds"], "1306/865")
        self.assertEqual(result["after"]["sourceEndFrame"], "1667600/173")
        self.assertEqual(result["after"]["silentTailSeconds"], "0")

    def test_decimal_inputs_and_equivalent_tempo(self):
        package, _ = make_recording_project(120.1, recorded_wav())
        result = review_native_region_tempo(XML.replace(b'tempo="108.125"', b'tempo="120.1"'), package)
        self.assertEqual(result["before"], result["after"])
        self.assertEqual(result["after"]["sourceEndFrame"], "12002000/1201")

    def test_missing_origin_tempo_requires_review(self):
        package, _ = make_recording_project(None, recorded_wav())
        with self.assertRaises(TempoError) as error:
            review_native_region_tempo(XML, package)
        self.assertEqual(error.exception.code, "unresolved-clock")

    def test_comp_arrangement_requires_separate_review(self):
        package, _ = make_recording_project(120.1, recorded_wav(9608), crop=True)
        with self.assertRaises(TempoError) as error:
            review_native_region_tempo(XML, package)
        self.assertEqual(error.exception.code, "companion-review")

    def test_mismatched_wav_clock_is_refused(self):
        package, _ = make_recording_project(120, recorded_wav(9608))
        with self.assertRaises(TempoError) as error:
            review_native_region_tempo(XML, package)
        self.assertEqual(error.exception.code, "recording-wave")

    def test_acceptance_pins_the_complete_timing_and_original_inputs(self):
        package, _ = make_recording_project(120, recorded_wav())
        preview = review_native_region_tempo(XML, package)
        record = accept_native_region_tempo(XML, package, preview["reviewSha256"])
        self.assertEqual(record["decision"], "accept-reviewed-timing")
        self.assertEqual(record["wavSha256"], preview["region"]["wavSha256"])
        self.assertEqual(verify_native_region_acceptance(XML, package, record), preview)

    def test_musicxml_byte_change_invalidates_acceptance_even_with_the_same_tempo(self):
        package, _ = make_recording_project(120, recorded_wav())
        digest_before = review_native_region_tempo(XML, package)["reviewSha256"]
        with self.assertRaises(TempoError) as error:
            accept_native_region_tempo(XML + b"\n", package, digest_before)
        self.assertEqual(error.exception.code, "review-changed")

    def test_manifest_only_edit_retires_prior_acceptance(self):
        package, _ = make_recording_project(120, recorded_wav())
        preview = review_native_region_tempo(XML, package)
        record = accept_native_region_tempo(XML, package, preview["reviewSha256"])
        renamed = replace_candidate_package_title_and_reissue_evidence(
            package, LIMITS, "Changed OSTFP title", {}, LIMITS.max_expanded_bytes,
        )["output"].copy_bytes()
        self.assertEqual(review_native_region_tempo(XML, renamed)["baseSha256"], record["baseSha256"])
        with self.assertRaises(TempoError) as error:
            verify_native_region_acceptance(XML, renamed, record)
        self.assertEqual(error.exception.code, "review-changed")

    def test_missing_decision_and_incorrect_wav_pin_are_rejected(self):
        package, _ = make_recording_project(120, recorded_wav())
        preview = review_native_region_tempo(XML, package)
        record = accept_native_region_tempo(XML, package, preview["reviewSha256"])
        for replacement, code in [({"decision": None}, "invalid-acceptance"), ({"wavSha256": "0" * 64}, "review-changed")]:
            with self.subTest(code=code), self.assertRaises(TempoError) as error:
                verify_native_region_acceptance(XML, package, record | replacement)
            self.assertEqual(error.exception.code, code)


if __name__ == "__main__":
    unittest.main()
