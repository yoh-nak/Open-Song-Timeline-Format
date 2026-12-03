"""Check the read-only impact report for a MusicXML tempo in an audio arrangement."""

import unittest

from check_native_region_tempo import make_recording_project, recorded_wav
from read_initial_tempo import TempoError
from review_native_region_tempo import review_native_region_tempo
from test_ostfp_tempo_stage import XML, digest


class NativeRegionTempoReviewTest(unittest.TestCase):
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


if __name__ == "__main__":
    unittest.main()
