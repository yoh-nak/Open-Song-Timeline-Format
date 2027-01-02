# SPDX-License-Identifier: MIT
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import wave

from fixture import generate
import onset_ms_markers as markers
from onset_ms_pcm import review_record
from test_onset_ms_pcm import fixture


class MarkerPcm(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        generate(root/"guide", 44100)
        self.score = root/"guide"/"guide.ostf"
        self.wav = root/"take.wav"

    def prepare(self, pre=127, origin=360):
        record = review_record(self.wav, 500, 2, start=31, windows=1,
                               pre_frames=pre, post_frames=511)
        proposal = markers.propose_markers(self.wav, record, self.score, origin=origin)
        return record, json.loads(json.dumps(proposal))

    def get(self, record, proposal, cid, origin=360, **kwargs):
        return markers.audition_marker(self.wav, record, self.score, proposal,
                                       cid, origin=origin, **kwargs)

    def test_exact_context_and_marker(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                with self.subTest(rate=rate, width=width):
                    raw = fixture(self.wav, rate, width)
                    record, proposal = self.prepare()
                    candidate, = proposal["candidates"]
                    result = self.get(record, proposal, candidate["id"],
                                      expected_proposal_id=proposal["proposalId"])
                    for key in ("reviewId", "mappingId", "proposalId"):
                        self.assertEqual(result[key], proposal[key])
                    self.assertEqual(result["candidateId"], candidate["id"])
                    self.assertEqual(result["marker"], candidate["marker"])
                    self.assertEqual(result["marker"]["frames"], [2079, 6175])
                    self.assertEqual(result["audition"], candidate["audition"])
                    self.assertEqual(result["clip"]["frames"], [1952, 6686])
                    self.assertEqual(result["clip"]["pcm"], raw[1952*2*width:6686*2*width])

    def test_reverse_selection_overlapping_context(self):
        x = [0]*2048
        x[1024] = 12345
        raw = b"".join(v.to_bytes(2, "little", signed=True)
                       for g in (-1, -1, 1, -1, -1) for a in x for v in (a, a*g))
        with wave.open(str(self.wav), "wb") as w:
            w.setparams((2, 2, 48000, 0, "NONE", ""))
            w.writeframes(raw)
        record = review_record(self.wav, 500, 2, windows=1, pre_frames=2048, post_frames=2048)
        proposal = markers.propose_markers(self.wav, record, self.score, origin=360)
        first, second = proposal["candidates"]
        for candidate, a, b in [(second, 4096, 10240), (first, 0, 6144)]:
            clip = self.get(record, proposal, candidate["id"])["clip"]
            self.assertEqual(clip["frames"], [a, b])
            self.assertEqual(clip["pcm"], raw[a*4:b*4])

    def test_reject_before_extraction(self):
        fixture(self.wav, 48000, 2)
        record, proposal = self.prepare()
        cid = proposal["candidates"][0]["id"]
        with patch.object(markers, "_clip") as extract:
            for invalid in (None, 0, "", "missing"):
                with self.assertRaises(ValueError):
                    self.get(record, proposal, invalid)
            with self.assertRaises(ValueError):
                self.get(record, proposal, cid, expected_proposal_id="stale")
            with self.assertRaises(ValueError):
                self.get(*self.prepare(origin=361), cid, origin=361)
            with self.assertRaises(ValueError):
                self.get(*self.prepare(pre=128), cid)
            proposal["candidates"][0]["audition"]["frames"][0] = 0
            with self.assertRaises(ValueError):
                self.get(record, proposal, cid)
            extract.assert_not_called()

    def test_wav_replaced_during_selection(self):
        raw = fixture(self.wav, 48000, 2)
        record, proposal = self.prepare()
        cid = proposal["candidates"][0]["id"]
        original = markers._proposal

        def replace(*args):
            fixture(self.wav, 44100, 3)
            return original(*args)

        with patch.object(markers, "_proposal", replace):
            self.assertEqual(self.get(record, proposal, cid)["clip"]["pcm"], raw[1952*4:6686*4])
        with self.assertRaises(ValueError):
            self.get(record, proposal, cid)
