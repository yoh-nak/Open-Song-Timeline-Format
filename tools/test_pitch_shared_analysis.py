# SPDX-License-Identifier: MIT
"""Check measurement reuse and curve freshness on the pinned vocal sweep."""
import argparse
import hashlib
import json
from pathlib import Path
import struct
import sys
import unittest

from pitch_edge_smooth import INDEX
from pitch_session import _render, _sha
from portable_dsp_analysis import analyze_pcm_window

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples/sdk/audio-analysis"))
import analysis


class SharedPitch(unittest.TestCase):
    def test_reuse(self):
        index = (args.offsets / "index.json").read_bytes()
        self.assertEqual(_sha(index), INDEX)
        rows = [r for r in json.loads(index)["ranges"] if r["offset"] == [0, 0]]
        self.assertEqual(len(rows), 4)
        measurements = observations = renders = 0
        for row in rows:
            take = args.takes / (row["name"] + "_long_straight_a.wav")
            raw = take.read_bytes()
            a, b = row["start"], row["end"]
            x = list(struct.unpack_from(f"<{b-a}h", raw, 44+2*a))
            records = []
            for edit in row["edits"]:
                data = (args.offsets / edit["record"]).read_bytes()
                self.assertEqual(_sha(data), edit["sha256"])
                records.append(json.loads(data))
            self.assertEqual(len({r["analysis"] for r in records}), 1)
            saved = records[0]["analysis"].encode()
            info = json.loads(saved)
            self.assertEqual(info["source"], dict(sha256=_sha(raw), sampleRateHz=44100,
                                                  frames=(len(raw)-44)//2))
            self.assertEqual(info["regions"], [[a, b, "mono"]])
            for window in info["windows"]:
                i, j = window["startFrame"], window["endFrameExclusive"]
                measured = analyze_pcm_window([v/32768 for v in x[i-a:j-a]],
                                              sample_rate_hz=44100, start_frame=i)
                self.assertEqual(window, measured)
                measurements += 1

            # The general analysis grid uses different windows and frequency limits.
            with analysis._open_pcm_wav(take, (2,)) as (wav, width, channels, rate):
                wav.setpos(a)
                blocks = analysis._read_pcm_blocks(wav, b-a, width, channels, 317)
                events, _ = analysis._features(blocks, a, rate, 0, channels, hashlib.sha256())
            self.assertEqual(len(events), (b-a)//2048)
            for n, event in enumerate(events):
                i = n*2048
                self.assertEqual(event["frames"], [a+i, a+i+2048])
                measured = analyze_pcm_window([v/32768 for v in x[i:i+2048]], sample_rate_hz=rate,
                                              start_frame=a+i, min_hz=100, max_hz=900)
                self.assertEqual(event["value"], measured["pitchHz"])
                self.assertEqual(event["evidence"], dict(rms=measured["rms"], periodicity=measured["periodicity"]))
                self.assertEqual(event["unavailable"], measured["reason"])
                observations += 1
            for record in records:
                curve = json.loads(record["curve"])
                pcm, spans = _render(x, info, _sha(saved), curve)
                self.assertEqual(spans, row["spans"])
                self.assertEqual(len(pcm), 2*(b-a))
                self.assertEqual(_sha(raw[:44+2*a]+pcm+raw[44+2*b:]), record["baselineSha256"])
                with self.assertRaisesRegex(ValueError, "stale-curve"):
                    _render(x, info, _sha(saved+b" "), curve)
                renders += 1
        self.assertEqual(renders, 12)
        print(measurements, "pitch windows,", observations, "analysis observations,", renders, "replays")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("takes", type=Path)
    parser.add_argument("offsets", type=Path)
    args = parser.parse_args()
    unittest.main(argv=[__file__])
