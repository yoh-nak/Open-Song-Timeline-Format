# SPDX-License-Identifier: MIT
from copy import deepcopy
import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
import wave

from onset_ms_pcm import audition_pcm, review_wav


def fixture(path, rate, width, channels=2):
    # Distinct integer ramps, including packed low bits. An initial 31-frame offset
    # places the analysis windows away from the WAV origin.
    raw = bytearray()
    for i in range(31 + 5*2048 + 137):
        value = (i*137 + 17) % 32001 - 16000
        if width == 3:
            value = value*256 + i%251
        right = -value if 2048 <= i-31 < 3*2048 else value
        for sample in (value, right)[:channels]:
            raw.extend(sample.to_bytes(width, "little", signed=True))
    with wave.open(str(path), "wb") as w:
        w.setparams((channels, width, rate, 0, "NONE", ""))
        w.writeframes(raw)
    return bytes(raw)


class StereoPcm(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name)/"stereo.wav"

    def review(self, **kwargs):
        return review_wav(self.path, 500, 2, windows=1, start=31, **kwargs)

    def test_exact_bytes(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                raw = fixture(self.path, rate, width)
                original = self.path.read_bytes()
                for pre, post in ((0,0), (127,511), (50000,50000)):
                    result = self.review(pre_frames=pre, post_frames=post)
                    self.assertEqual(result["sourceId"], hashlib.sha256(original).hexdigest())
                    self.assertEqual(result["processedFrames"], [31,10271])
                    self.assertEqual(result["pendingFrames"], [10271,10408])
                    group, = result["groups"]
                    self.assertEqual(len(group["evidence"]), 4)
                    clip = audition_pcm(self.path, group)
                    start, end = max(31,2079-pre), min(10271,6175+post)
                    self.assertEqual(clip["frames"], [start,end])
                    self.assertEqual(clip["sampleRate"], rate)
                    self.assertEqual(clip["sampleBits"], 8*width)
                    self.assertEqual(clip["layout"], ["L","R"])
                    self.assertEqual(clip["pcm"], raw[start*2*width:end*2*width])
                self.assertEqual(self.path.read_bytes(), original)

    def test_stale_and_bounds(self):
        fixture(self.path, 48000, 3)
        group, = self.review(pre_frames=17, post_frames=21)["groups"]
        for key, value in (("sourceId","take-A"), ("sampleRate",44100),
                           ("measuredFrames",[31,10408]), ("contextFrames",[0,10408]),
                           ("auditionFrames",[True,6175]), ("evidence",[])):
            with self.assertRaises(ValueError):
                audition_pcm(self.path, dict(group, **{key:value}))
        partial = dict(group)
        del partial["contextFrames"]
        with self.assertRaises(ValueError):
            audition_pcm(self.path, partial)
        bad = deepcopy(group)
        bad["evidence"][0]["sourceId"] = "other"
        with self.assertRaises(ValueError):
            audition_pcm(self.path, bad)
        old = self.path.read_bytes()
        relocated = self.path.with_name("copy.wav")
        relocated.write_bytes(old)
        self.assertEqual(audition_pcm(relocated, group), audition_pcm(self.path, group))
        self.path.write_bytes(old[:-1] + bytes([old[-1]^1]))
        with self.assertRaisesRegex(ValueError, "identity"):
            audition_pcm(self.path, group)
        self.path.write_bytes(old[:-1])
        with self.assertRaises(ValueError):
            self.review()

    def test_short_and_unsupported(self):
        fixture(self.path, 44100, 2)
        result = self.review(end=100)
        self.assertEqual(result["groups"], [])
        self.assertEqual(result["pendingFrames"], [31,100])
        for rate, channels in ((44100,1), (96000,2)):
            fixture(self.path, rate, 2, channels)
            with self.assertRaises(ValueError):
                self.review()
