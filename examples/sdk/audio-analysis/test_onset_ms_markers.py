# SPDX-License-Identifier: MIT
from copy import deepcopy
from fractions import Fraction
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
import wave

from analysis import identity
from fixture import generate
from onset_ms_markers import propose_markers, recheck_markers
from onset_ms_pcm import review_record
from test_onset_ms_pcm import fixture


class ReviewMarkers(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        generate(root/"guide", 44100)
        self.score = root/"guide"/"guide.ostf"
        self.wav = root/"take.wav"
        core = json.loads(self.score.read_bytes())
        core["timeline"]["tempoChanges"].append(dict(at=480, bpm=60))
        self.score.write_text(json.dumps(core), encoding="utf8")

    def test_context_and_clock(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                fixture(self.wav, rate, width)
                original = self.wav.read_bytes(), self.score.read_bytes()
                doc = review_record(self.wav, 500, 2, start=31, windows=1,
                                    pre_frames=127, post_frames=511)
                before = deepcopy(doc)
                p = propose_markers(self.wav, doc, self.score, origin=360)
                self.assertEqual(p["stage"], "proposal")
                self.assertEqual(p["source"]["pendingFrames"], [10271, 10408])
                c, = p["candidates"]
                self.assertEqual(c["marker"]["frames"], [2079,6175])
                self.assertEqual(c["audition"]["frames"], [1952,6686])
                self.assertIsNone(c["confidence"])
                self.assertEqual([e["order"] for e in c["evidence"]], [1,3,5,7])
                for key in ("marker", "audition"):
                    for f, pair in zip(c[key]["frames"], c[key]["sourceTicks"], strict=True):
                        t = Fraction(f, rate)
                        expected = 360 + 960*min(t, Fraction(1,8)) + 480*max(0, t-Fraction(1,8))
                        self.assertEqual(Fraction(*map(int, pair)), expected)
                for e in c["evidence"]:
                    self.assertEqual(e["activatedAtTick"], p["sourceTicks"]["6175"])
                    self.assertEqual(e["endDecisionTick"], p["sourceTicks"]["8223"])
                saved = json.loads(json.dumps(p, allow_nan=False))
                self.assertEqual(recheck_markers(self.wav, doc, self.score, saved, origin=360,
                                                 expected_proposal_id=p["proposalId"]), p)
                self.assertEqual(before, doc)
                self.assertEqual(original, (self.wav.read_bytes(), self.score.read_bytes()))

    def test_overlapping_context_and_stop(self):
        x = [0]*2048
        x[1024] = 12345
        with wave.open(str(self.wav), "wb") as w:
            w.setparams((2,2,48000,0,"NONE",""))
            w.writeframes(b"".join(v.to_bytes(2,"little",signed=True)
                                   for g in (-1,-1,1,-1,-1) for a in x for v in (a,a*g)))
        doc = review_record(self.wav, 500, 2, windows=1, pre_frames=2048, post_frames=2048)
        p = propose_markers(self.wav, doc, self.score, origin=0)
        a, b = p["candidates"]
        self.assertNotEqual(a["id"], b["id"])
        self.assertEqual(a["marker"]["frames"], [0,4096])
        self.assertEqual(b["marker"]["frames"], [6144,10240])
        self.assertGreater(a["audition"]["frames"][1], b["audition"]["frames"][0])
        self.assertIsNone(b["evidence"][0]["endDecisionTick"])
        self.assertEqual(b["evidence"][0]["endReason"], "stop")

    def test_reject_changes(self):
        fixture(self.wav, 48000, 2)
        doc = review_record(self.wav, 500, 2, start=31, windows=1)
        p = propose_markers(self.wav, doc, self.score, origin=360)
        bad = deepcopy(p)
        bad["candidates"][0]["marker"]["frames"][0] += 1
        del bad["proposalId"]
        bad["proposalId"] = identity(bad)
        with self.assertRaises(ValueError):
            recheck_markers(self.wav, doc, self.score, bad, origin=360)
        with self.assertRaises(ValueError):
            recheck_markers(self.wav, doc, self.score, p, origin=361)
        with self.assertRaises(ValueError):
            recheck_markers(self.wav, doc, self.score, p, origin=360, expected_proposal_id="old")
        self.score.write_bytes(self.score.read_bytes()+b" ")
        with self.assertRaises(ValueError):
            recheck_markers(self.wav, doc, self.score, p, origin=360)
        fixture(self.wav, 44100, 2)
        with self.assertRaises(ValueError):
            propose_markers(self.wav, doc, self.score, origin=360)

    def test_pending_only(self):
        fixture(self.wav, 44100, 2)
        doc = review_record(self.wav, 500, 2, start=31, end=123, windows=1)
        p = propose_markers(self.wav, doc, self.score, origin=0)
        self.assertEqual(p["candidates"], [])
        self.assertEqual(p["source"]["pendingFrames"], [31,123])
