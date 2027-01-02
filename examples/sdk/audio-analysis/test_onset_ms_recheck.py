# SPDX-License-Identifier: MIT
from copy import deepcopy
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import onset_ms_pcm as pcm
from test_onset_ms_pcm import fixture


class Recheck(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "take.wav"

    def record(self):
        return pcm.review_record(self.path, 500, 2, start=31, windows=1,
                                 pre_frames=127, post_frames=511, release=.1)

    def test_roundtrip(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                raw = fixture(self.path, rate, width)
                doc = self.record()
                loaded = json.loads(json.dumps(doc, allow_nan=False, sort_keys=True))
                result = pcm.recheck_wav(self.path, loaded, expected_id=doc["reviewId"], group_index=0)
                self.assertEqual(result["report"], doc["report"])
                self.assertEqual(result["clip"]["pcm"], raw[1952*2*width:6686*2*width])
                self.assertEqual(loaded, doc)

    def test_no_alerts_and_index(self):
        fixture(self.path, 48000, 2)
        doc = pcm.review_record(self.path, 500, 2, start=31, end=2079, duration_ms=300)
        self.assertEqual(doc["report"]["groups"], [])
        self.assertEqual(doc["conditions"]["duration_ms"], 300)
        self.assertIsNone(pcm.recheck_wav(self.path, doc)["clip"])
        for index in (0, -1, True, 1.5):
            with self.assertRaises(ValueError):
                pcm.recheck_wav(self.path, doc, group_index=index)
        with self.assertRaises(ValueError):
            pcm.recheck_wav(self.path, doc, expected_id="other")

    def test_recomputed_evidence(self):
        fixture(self.path, 48000, 2)
        original = self.record()
        for key, value in (("endReason", "seek"), ("activatedAtFrame", 1),
                           ("endCorrelation", .123), ("reviewFrames", [1, 5])):
            doc = deepcopy(original)
            doc["report"]["groups"][0]["evidence"][0][key] = value
            with self.assertRaisesRegex(ValueError, "record changed"):
                pcm.recheck_wav(self.path, doc, group_index=0)
            # Replacing a checksum alone cannot validate fabricated evidence.
            del doc["reviewId"]
            doc["reviewId"] = pcm.identity(doc)
            with patch.object(pcm, "_clip") as clip:
                with self.assertRaisesRegex(ValueError, "Recomputed"):
                    pcm.recheck_wav(self.path, doc, group_index=0)
                clip.assert_not_called()
        for bad in ({}, original["report"], dict(original, contract="other")):
            with self.assertRaises(ValueError):
                pcm.recheck_wav(self.path, bad)
        original["conditions"]["count"] = 1
        with self.assertRaises(ValueError):
            pcm.recheck_wav(self.path, original)

    def test_source_replacement(self):
        raw = fixture(self.path, 44100, 2)
        doc = self.record()
        review = pcm._review

        def replace_after_review(*args, **kwargs):
            result = review(*args, **kwargs)
            fixture(self.path, 48000, 3)
            return result

        with patch.object(pcm, "_review", replace_after_review):
            checked = pcm.recheck_wav(self.path, doc, group_index=0)
        self.assertEqual(checked["clip"]["pcm"], raw[1952*4:6686*4])
        with self.assertRaisesRegex(ValueError, "identity"):
            pcm.recheck_wav(self.path, doc, group_index=0)
