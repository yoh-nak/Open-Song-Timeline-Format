# SPDX-License-Identifier: MIT
from fractions import Fraction
import hashlib
import json
import math
import struct
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import wave

from analysis import bounded
from fixture import generate
from stereo_selection import (audition_band_ranges, refilter_band_history, stereo_selection_bands,
                              stereo_loss_bands, audition_stereo_interval, audition_stereo_intervals,
                              measure_stereo_selection, rank_stereo_intervals, refilter_stereo_selection)
from test_onset_ms_pcm import fixture


class StereoSelection(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.wav = self.root/"take.wav"

    def test_raw_pcm_and_window_invariance(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                raw = fixture(self.wav, rate, width)
                source = hashlib.sha256(self.wav.read_bytes()).hexdigest()
                with patch("onset_ms_pcm._review", side_effect=AssertionError):
                    result = measure_stereo_selection(self.wav, start=53, end=8591,
                                                      frames_per_window=4100, expected_source_id=source)
                self.assertEqual(result["sourceId"], source)
                self.assertEqual(result["requestedFrames"], [53, 8591])
                self.assertEqual(result["processedFrames"], [53, 8591])
                self.assertIsNone(result["pendingFrames"])
                self.assertIsNone(result["mapping"])
                self.assertIsNone(result["sourceTicks"])
                self.assertEqual(json.loads(json.dumps(result, allow_nan=False)), result)
                self.assertEqual([(w["startFrame"], w["frames"]) for w in result["windows"]],
                                 [(53, 4100), (4153, 4100), (8253, 338)])
                whole = measure_stereo_selection(self.wav, start=53, end=8591)
                self.assertEqual(whole["windows"], [])
                self.assertEqual(result["summary"], whole["summary"])
                self.assertNotEqual(result["resultId"], whole["resultId"])
                rows = result["windows"] + [dict(startFrame=53, frames=8538, **result["summary"])]
                for row in rows:
                    a = row["startFrame"]
                    b = a+row["frames"]
                    samples = [int.from_bytes(raw[i:i+width], "little", signed=True)/(1 << (8*width-1))
                               for i in range(2*width*a, 2*width*b, width)]
                    left, right = samples[::2], samples[1::2]
                    mid = [(l+r)/2 for l, r in zip(left, right)]
                    side = [(l-r)/2 for l, r in zip(left, right)]
                    def power(values):
                        return math.fsum(v*v for v in values)/len(values)
                    for name, values in zip(("leftRms", "rightRms", "midRms", "sideRms"),
                                            (left, right, mid, side)):
                        self.assertAlmostEqual(row[name], math.sqrt(power(values)), places=14)
                    cross = math.fsum(l*r for l, r in zip(left, right))/len(left)
                    self.assertAlmostEqual(row["correlation"], cross/math.sqrt(power(left)*power(right)))
                    retained = 2*power(mid)/(power(left)+power(right))
                    self.assertAlmostEqual(row["monoFoldDown"]["retained"], retained)

    def test_empty_one_frame_and_silence(self):
        with wave.open(str(self.wav), "wb") as f:
            f.setparams((2, 2, 48000, 0, "NONE", ""))
            f.writeframes(bytes(4)+bytes.fromhex("004000c0 00400000"))
        self.assertEqual(measure_stereo_selection(self.wav)["processedFrames"], [0, 3])
        empty = measure_stereo_selection(self.wav, start=3, frames_per_window=1)
        self.assertEqual(empty["processedFrames"], [3, 3])
        self.assertIsNone(empty["summary"])
        self.assertEqual(empty["windows"], [])
        rows = measure_stereo_selection(self.wav, frames_per_window=1)["windows"]
        self.assertEqual([r["correlation"] for r in rows], [None, -1, None])
        self.assertEqual([r["monoFoldDown"]["status"] for r in rows], ["silent", "cancelled", "measured"])
        single = measure_stereo_selection(self.wav, start=1, end=2)
        self.assertEqual(single["summary"]["monoFoldDown"]["retained"], 0)

    def test_optional_score_and_tempo_change(self):
        generate(self.root/"guide", 44100)
        score = self.root/"guide"/"guide.ostf"
        core = json.loads(score.read_bytes())
        core["timeline"]["tempoChanges"].append(dict(at=480, bpm=60))
        score.write_text(json.dumps(core), encoding="utf8")
        for rate in (44100, 48000):
            fixture(self.wav, rate, 3)
            result = measure_stereo_selection(self.wav, start=4701, end=7000, frames_per_window=1000,
                                              score=score, origin=360)
            report = stereo_selection_bands(self.wav, result, expected_result_id=result["resultId"])
            ticks = result["sourceTicks"]
            self.assertEqual(report["mapping"], result["mapping"])
            self.assertEqual(report["sourceTicks"], {k: ticks[k] for k in ("4701", "7000")})
            self.assertEqual(set(ticks), {"4701", "5701", "6701", "7000"})
            for frame, tick in ticks.items():
                seconds = Fraction(int(frame), rate)
                self.assertEqual(Fraction(*map(int, tick)), 360+480*(seconds+min(seconds, Fraction(1, 8))))
            empty = measure_stereo_selection(self.wav, start=4701, end=4701, score=score, origin=360)
            self.assertEqual(empty["sourceTicks"], {"4701": ticks["4701"]})

    def loss_fixture(self, rate, width):
        # Outside the selection both ends cancel. Inside, each group is four frames.
        pairs = [(1, -1)]*3
        for pair in [(4, -2), (4, -4), (0, 0), (4, -4), (4, 0), (1, -1)]:
            pairs.extend([pair]*4)
        pairs.extend([(4, -4)]*3)
        unit = 1 << (8*width-4)
        with wave.open(str(self.wav), "wb") as w:
            w.setparams((2, width, rate, 0, "NONE", ""))
            w.writeframes(b"".join((v*unit).to_bytes(width, "little", signed=True)
                                   for pair in pairs for v in pair))

    def test_interval_pcm_from_refiltered_json(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                self.loss_fixture(rate, width)
                original = measure_stereo_selection(self.wav, start=3, end=29, frames_per_window=4)
                result = refilter_stereo_selection(original, expected_result_id=original["resultId"],
                                                   current_source_id=original["sourceId"], below_retained=.5)
                saved = json.loads(json.dumps(result))
                with wave.open(str(self.wav), "rb") as stream:
                    raw = stream.readframes(stream.getnframes())
                for index, (a, b) in enumerate([(3, 11), (15, 19), (23, 29)]):
                    with patch("stereo_selection._stereo_sums", side_effect=AssertionError):
                        pair = audition_stereo_interval(self.wav, saved, expected_result_id=result["resultId"],
                                                        interval_index=index)
                    self.assertEqual(pair["interval"], result["intervals"][index])
                    for clip in (pair["stereo"], pair["mono"]):
                        self.assertEqual(clip["frames"], [a, b])
                        self.assertEqual(clip["sampleRate"], rate)
                        self.assertEqual(clip["sourceId"], original["sourceId"])
                    self.assertEqual(pair["stereo"]["pcm"], raw[2*width*a:2*width*b])
                    expected = [1/8]*4+[0]*4 if index == 0 else [0]*(b-a)
                    self.assertEqual(pair["mono"]["pcm"], struct.pack(f"<{b-a}f", *expected))
                    pair["interval"]["frames"].clear()
                    self.assertEqual(saved, result)

    def test_audition_context_clips_at_selection_not_file_edges(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                self.loss_fixture(rate, width)
                result = measure_stereo_selection(self.wav, start=3, end=29, frames_per_window=4,
                                                  below_retained=.5)
                saved = json.loads(json.dumps(result))
                with wave.open(str(self.wav), "rb") as stream:
                    raw = stream.readframes(stream.getnframes())

                def extract(index, **kwargs):
                    return audition_stereo_interval(self.wav, saved, expected_result_id=result["resultId"],
                                                    interval_index=index, **kwargs)
                exact = extract(1)
                self.assertEqual(exact, extract(1, pre_frames=0, post_frames=0))
                self.assertEqual(set(exact), {"resultId", "intervalIndex", "interval", "stereo", "mono"})
                for i, pre, post, a, b in [(0, 10, 3, 3, 14), (1, 1, 0, 14, 19),
                                           (1, 0, 3, 15, 22), (1, 99, 99, 3, 29),
                                           (2, 3, 5, 20, 29)]:
                    pair = extract(i, pre_frames=pre, post_frames=post)
                    run = result["intervals"][i]
                    self.assertEqual(pair["interval"], run)
                    self.assertEqual(pair["resultId"], result["resultId"])
                    self.assertEqual(pair["measuredFrames"], [3, 29])
                    self.assertEqual(pair["contextFrames"], [a, b])
                    self.assertEqual((pair["requestedPreFrames"], pair["requestedPostFrames"]), (pre, post))
                    self.assertEqual((pair["appliedPreFrames"], pair["appliedPostFrames"]),
                                     (run["frames"][0]-a, b-run["frames"][1]))
                    self.assertEqual(pair["stereo"]["frames"], [a, b])
                    self.assertEqual(pair["mono"]["frames"], [a, b])
                    self.assertEqual(pair["stereo"]["pcm"], raw[2*width*a:2*width*b])
                    samples = [0]*3+[.125]*4+[0]*12+[.25]*4+[0]*7
                    self.assertEqual(pair["mono"]["pcm"], struct.pack(f"<{b-a}f", *samples[a:b]))
                self.assertEqual(saved, result)

    def test_rank_matches_pcm_and_batch_after_json(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                self.loss_fixture(rate, width)
                result = measure_stereo_selection(self.wav, start=3, end=29, frames_per_window=4,
                                                  below_retained=.5)
                saved = json.loads(json.dumps(result))
                pin = result["resultId"]
                with patch("pathlib.Path.open", side_effect=AssertionError), patch(
                        "stereo_selection._snapshot", side_effect=AssertionError):
                    report = rank_stereo_intervals(saved, expected_result_id=pin,
                                                   current_source_id=result["sourceId"])
                self.assertEqual(report["unit"], "FS^2 s")
                self.assertEqual(report["sampleRate"], rate)
                self.assertEqual(report["sourceId"], result["sourceId"])
                rows = report["ranked"]
                self.assertEqual([r["intervalIndex"] for r in rows], [0, 1, 2])
                pairs = audition_stereo_intervals(self.wav, saved, expected_result_id=report["resultId"],
                                                  requests=[(r["intervalIndex"], 0, 0) for r in rows])
                for pair, row in zip(pairs, rows, strict=True):
                    self.assertEqual(pair["interval"], row["interval"])
                    pcm = pair["stereo"]["pcm"]
                    samples = [int.from_bytes(pcm[i:i+width], "little", signed=True)
                               for i in range(0, len(pcm), width)]
                    side = sum((l-r)**2 for l, r in zip(samples[::2], samples[1::2]))
                    expected = side / (rate * (1 << (16*width)))
                    self.assertTrue(math.isclose(row["lostEnergy"], expected, rel_tol=1e-14))
                rows[0]["interval"]["frames"].clear()
                self.assertEqual(saved, result)

    def test_band_points_match_subranges_and_totals(self):
        from onset_compare import windowed_fft
        for rate in (44100, 48000):
            for width in (2, 3):
                fixture(self.wav, rate, width)
                saved = measure_stereo_selection(self.wav, start=53, end=8591)
                args = dict(expected_result_id=saved["resultId"], splits_hz=[500, 3000])
                original = stereo_selection_bands(self.wav, saved, **args)
                with patch("stereo_selection.windowed_fft", wraps=windowed_fft) as fft:
                    report = stereo_selection_bands(self.wav, saved, blocks_per_point=2, **args)
                self.assertEqual(fft.call_count, 18)
                self.assertEqual(json.loads(json.dumps(report, allow_nan=False)), report)
                points = report.pop("points")
                self.assertEqual(report.pop("blocksPerPoint"), 2)
                self.assertEqual(report, original)
                self.assertEqual([p["frames"] for p in points],
                                 [[53, 2101], [2101, 4149], [4149, 6197], [6197, 8245], [8245, 8591]])
                for point in points:
                    a, b = point["frames"]
                    self.assertIsNone(point["sourceTicks"])
                    self.assertEqual(point["paddedFrames"], (a-b) % 1024)
                    local = measure_stereo_selection(self.wav, start=a, end=b)
                    direct = stereo_selection_bands(self.wav, local, expected_result_id=local["resultId"],
                                                     splits_hz=args["splits_hz"])
                    self.assertEqual(point["bands"], direct["bands"])
                    self.assertEqual(point["monoFoldDown"], direct["monoFoldDown"])
                for i, band in enumerate(report["bands"]):
                    rows = [p["bands"][i] for p in points]
                    self.assertTrue(math.isclose(math.fsum(r["lostEnergy"] for r in rows),
                                                 band["lostEnergy"], rel_tol=1e-13))
                    for key in ("channelMeanEnergy", "monoEnergy"):
                        self.assertTrue(math.isclose(math.fsum(r["monoFoldDown"][key] for r in rows),
                                                     band["monoFoldDown"][key], rel_tol=1e-13))

    def test_band_point_states_and_ticks(self):
        generate(self.root/"guide", 44100)
        score = self.root/"guide"/"guide.ostf"
        with wave.open(str(self.wav), "wb") as w:
            w.setparams((2, 2, 44100, 0, "NONE", ""))
            w.writeframes(struct.pack("<hh", 8, 8)*1024 + bytes(4096) + struct.pack("<hh", 1, -1))
        for width in (None, 1024):
            saved = measure_stereo_selection(self.wav, frames_per_window=width, score=score, origin=360)
            report = stereo_selection_bands(self.wav, saved, expected_result_id=saved["resultId"],
                                            blocks_per_point=1)
            rows = report["points"]
            self.assertEqual([r["monoFoldDown"]["status"] for r in rows],
                             ["measured", "silent", "cancelled"])
            self.assertEqual(rows[-1]["frames"], [2048, 2049])
            self.assertEqual(rows[-1]["paddedFrames"], 1023)
            for r in rows:
                self.assertEqual(r["sourceTicks"], {k: v for k, v in saved["sourceTicks"].items()
                                                    if int(k) in r["frames"]})
            self.assertTrue(math.isclose(report["monoFoldDown"]["retained"], 65536/65537))

    def test_history_score_boundaries_across_tempo(self):
        generate(self.root/"guide", 44100)
        score = self.root/"guide"/"guide.ostf"
        core = json.loads(score.read_bytes())
        core["timeline"]["tempoChanges"].append(dict(at=480, bpm=60))
        score.write_text(json.dumps(core), encoding="utf8")
        for rate in (44100, 48000):
            for width in (2, 3):
                fixture(self.wav, rate, width)
                for step, window in ((1, None), (2, 1000)):
                    saved = measure_stereo_selection(self.wav, start=4701, end=7000, frames_per_window=window,
                                                      score=score, origin=360)
                    args = dict(expected_result_id=saved["resultId"], blocks_per_point=step)
                    partial = stereo_selection_bands(self.wav, saved, **args)
                    with patch("onset_ms_ticks.bounded", wraps=bounded) as read:
                        full = stereo_selection_bands(self.wav, json.loads(json.dumps(saved)), score=score, **args)
                    read.assert_called_once_with(score, 1_000_000)
                    self.assertEqual(full.pop("pointTickSource"), "verified-score")
                    self.assertEqual(full["sourceTicks"], partial["sourceTicks"])
                    self.assertEqual(json.loads(json.dumps(full, allow_nan=False)), full)
                    for p, old in zip(full["points"], partial["points"], strict=True):
                        ticks = p.pop("sourceTicks")
                        old_ticks = old.pop("sourceTicks")
                        self.assertEqual(p, old)
                        self.assertLess(len(old_ticks), 2)
                        self.assertEqual(set(ticks), set(map(str, p["frames"])))
                        for frame, value in ticks.items():
                            sec = Fraction(int(frame), rate)
                            expected = 360 + 480*(sec + min(sec, Fraction(1, 8)))
                            self.assertEqual(Fraction(*map(int, value)), expected)
                    self.assertEqual(full, partial)

    def test_history_score_pins_and_empty(self):
        generate(self.root/"guide", 44100)
        score = self.root/"guide"/"guide.ostf"
        fixture(self.wav, 44100, 2)
        def history(saved, **kwargs):
            return stereo_selection_bands(self.wav, saved, expected_result_id=saved["resultId"],
                                           score=score, **kwargs)
        empty = measure_stereo_selection(self.wav, start=100, end=100, score=score, origin=12)
        result = history(empty, blocks_per_point=1)
        self.assertEqual(result["points"], [])
        self.assertEqual(result["sourceTicks"], empty["sourceTicks"])
        plain = measure_stereo_selection(self.wav, end=2048)
        pinned = measure_stereo_selection(self.wav, end=2048, score=score, origin=12)
        self.assertEqual(history(pinned, blocks_per_point=1)["points"][-1]["frames"], [1024, 2048])
        with patch("stereo_selection._measure_bands", side_effect=AssertionError):
            with self.assertRaises(ValueError):
                history(plain, blocks_per_point=1)
            with self.assertRaises(ValueError):
                history(pinned)
            score.write_bytes(score.read_bytes()+b" ")
            with self.assertRaisesRegex(ValueError, "mapping changed"):
                history(pinned, blocks_per_point=1)
            with self.assertRaisesRegex(ValueError, "mapping changed"):
                history(empty, blocks_per_point=1)

    def test_channel_bands_two_impulse_reference(self):
        # Two impulses separated by d samples have squared DFT magnitude
        # A²+B²+2AB cos(2πkd/N). No production transform or band cuts in this oracle.
        cuts = (0, 1, 37, 38, 256, 512, 513)
        blocks = ((1024, 13, .5, -.125), (73, 53, -.25, .375))
        for rate in (44100, 48000):
            for width in (2, 3):
                scale = 1 << (8*width-1)
                pairs = [(-1, -1)]  # excluded by the nonzero selection origin
                expected = []
                for length, delay, a, b in blocks:
                    frames = [(0, 0)]*length
                    frames[0], frames[delay] = (a, a), (b, -b)
                    pairs.extend(frames)
                    bands = []
                    for lo, hi in zip(cuts, cuts[1:]):
                        bands.append({
                            key: math.fsum((1 if k in (0, 512) else 2) *
                                           (a*a + b*b + sign*2*a*b*math.cos(math.tau*k*delay/1024))
                                           for k in range(lo, hi))/(1024*rate)
                            for key, sign in (("left", 1), ("right", -1))})
                    expected.append(bands)
                with wave.open(str(self.wav), "wb") as w:
                    w.setparams((2, width, rate, 0, "NONE", ""))
                    w.writeframes(b"".join(int(x*scale).to_bytes(width, "little", signed=True)
                                           for pair in pairs for x in pair))
                saved = measure_stereo_selection(self.wav, start=1)
                # Split exactly at bin 37 and just above it to isolate one interior bin.
                splits = [k*rate/1024 for k in (.5, 37, 37.25, 256, 511.5)]
                report = stereo_selection_bands(self.wav, saved, expected_result_id=saved["resultId"],
                                                 splits_hz=splits, blocks_per_point=1, include_correlation=True)
                full, tail = report["points"]
                for row, length, indices in ((full, 1024, [0]), (tail, 73, [1]), (report, 1097, [0, 1])):
                    self.assertEqual(len(row["bands"]), len(cuts)-1)
                    for i, band in enumerate(row["bands"]):
                        self.assertEqual(band["binRange"], list(cuts[i:i+2]))
                        left = sum(expected[j][i]["left"] for j in indices)
                        right = sum(expected[j][i]["right"] for j in indices)
                        # Re((A+Bz) conjugate(A-Bz)) = A²-B² for every bin.
                        weight = sum(1 if k in (0, 512) else 2 for k in range(cuts[i], cuts[i+1]))
                        cross = sum(blocks[j][2]**2-blocks[j][3]**2 for j in indices)*weight/(1024*rate)
                        self.assertTrue(math.isclose(band["crossEnergy"], cross, rel_tol=1e-11))
                        self.assertAlmostEqual(band["correlation"], cross/math.sqrt(left*right), places=11)
                        balance = band["channelBalance"]
                        self.assertAlmostEqual(balance["balance"], (right-left)/(right+left), places=11)
                        self.assertAlmostEqual(balance["rightMinusLeftDb"], 10*math.log10(right/left), places=9)
                        for key in ("left", "right"):
                            energy = sum(expected[j][i][key] for j in indices)
                            power = energy*rate/length
                            self.assertTrue(math.isclose(band["channelEnergy"][key], energy, rel_tol=1e-11))
                            self.assertTrue(math.isclose(band["levels"][key]["rms"], math.sqrt(power),
                                                         rel_tol=1e-11))
                            self.assertAlmostEqual(band["levels"][key]["dbfs"], 10*math.log10(power), places=9)

    def test_negative_intervals_are_independent_by_band(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                unit = 1 << (8*width-4)
                # DC reverses at 0, 1 and 3. Nyquist reverses at 0, 2 and 3.
                pairs = [(1, 1)]*7
                for dc, ny in [(-1, -1), (-1, 1), (1, -1), (-1, -1)]:
                    pairs += [(unit*(2+s), unit*(2*dc+s*ny)) for s in (1, -1)]*512
                pairs += [(1, -1)]*1024 + [(unit, -unit)]*1024 + [(0, 0)]*1024 + [(unit, -unit)]
                with wave.open(str(self.wav), "wb") as w:
                    w.setparams((2, width, rate, 0, "NONE", ""))
                    w.writeframes(b"".join(x.to_bytes(width, "little", signed=True)
                                           for pair in pairs for x in pair))
                saved = measure_stereo_selection(self.wav, start=7)
                args = dict(expected_result_id=saved["resultId"], blocks_per_point=1,
                            correlation_floor_dbfs=-60)
                prior = stereo_selection_bands(self.wav, saved, **args)
                self.assertNotIn("correlationIntervals", prior)
                report = stereo_selection_bands(self.wav, saved, below_correlation=-.5, **args)
                self.assertEqual(report["points"], prior["points"])
                self.assertEqual(json.loads(json.dumps(report, allow_nan=False)), report)
                self.assertEqual(report["points"][4]["bands"][0]["correlationLevel"]["status"], "below")
                self.assertEqual(report["points"][6]["bands"][0]["correlationLevel"]["status"], "silent")
                runs = report["correlationIntervals"]
                self.assertEqual([(r["bandIndex"], *r["pointRange"]) for r in runs],
                                 [(0, 0, 2), (2, 0, 1), (2, 2, 4), (0, 3, 4), (0, 5, 6),
                                  (0, 7, 8), (1, 7, 8), (2, 7, 8)])
                for run in runs:
                    a, b = run["pointRange"]
                    self.assertEqual(run["frames"], [7+1024*a, min(7+1024*b, len(pairs))])
                    self.assertIsNone(run["sourceTicks"])
                    self.assertAlmostEqual(run["minCorrelation"], -1)
                    self.assertEqual(run["minPoint"], a)
                filtered = stereo_selection_bands(self.wav, saved, below_correlation=0,
                                                  min_duration_ms=24, **args)
                self.assertEqual(filtered["minDurationFrames"], math.ceil(rate*.024))
                self.assertEqual(filtered["correlationIntervals"], [runs[0], runs[2]])
                equal = stereo_selection_bands(self.wav, saved, below_correlation=-1, **args)
                self.assertEqual(equal["correlationIntervals"], [])

    def test_group_chain_and_touching_intervals(self):
        generate(self.root/"guide", 48000)
        score = self.root/"guide"/"guide.ostf"
        for rate in (44100, 48000):
            for width in (2, 3):
                # DC, rate/4, Nyquist. Low and high never overlap in the first group.
                unit = 1 << (8*width-4)
                pairs = [(0, 0)]*13
                for active in ({0}, {0, 1}, {1}, {1, 2}, {2}, {0}, set(), {0, 1, 2}):
                    a, b, c = [-1 if i in active else 1 for i in range(3)]
                    pairs.extend((unit*(1+x+y), unit*(a+b*x+c*y))
                                 for x, y in [(1, 1), (0, -1), (-1, 1), (0, -1)]*256)
                with wave.open(str(self.wav), "wb") as w:
                    w.setparams((2, width, rate, 0, "NONE", ""))
                    w.writeframes(b"".join(x.to_bytes(width, "little", signed=True)
                                           for pair in pairs for x in pair))
                saved = measure_stereo_selection(self.wav, start=13, score=score, origin=0)
                args = dict(expected_result_id=saved["resultId"], blocks_per_point=1, score=score,
                            splits_hz=(4000, 16000), correlation_floor_dbfs=-60, below_correlation=-.5)
                prior = stereo_selection_bands(self.wav, saved, **args)
                report = stereo_selection_bands(self.wav, saved, group_intervals=True, **args)
                self.assertEqual(json.loads(json.dumps(report, allow_nan=False)), report)
                groups = report.pop("correlationGroups")
                self.assertEqual(report, prior)
                self.assertEqual([g["intervalIndices"] for g in groups], [[0, 1, 2], [3], [4, 5, 6]])
                self.assertEqual([g["pointRange"] for g in groups], [[0, 5], [5, 6], [7, 8]])
                self.assertEqual([g["maxSimultaneousBands"] for g in groups], [2, 1, 3])
                self.assertEqual(groups[0]["bandIndices"], [0, 1, 2])
                self.assertEqual(groups[1]["overlaps"], [])
                spans = [s for g in groups for s in g["overlaps"]]
                self.assertEqual([s["intervalIndices"] for s in spans], [[0, 1], [1, 2], [4, 5, 6]])
                self.assertEqual([s["pointRange"] for s in spans], [[1, 2], [3, 4], [7, 8]])
                for row in groups + spans:
                    self.assertEqual(row["frames"], [13+1024*i for i in row["pointRange"]])
                    self.assertEqual(set(row["sourceTicks"]), set(map(str, row["frames"])))
                    for f, tick in row["sourceTicks"].items():
                        self.assertEqual(Fraction(*map(int, tick)), Fraction(960*int(f), rate))
                filtered = stereo_selection_bands(self.wav, saved, group_intervals=True,
                                                  min_duration_ms=25, **args)
                self.assertEqual(filtered["correlationGroups"], groups[:1])

    def test_refilter_band_history_without_files_matches_replay(self):
        generate(self.root/"guide", 44100)
        score = self.root/"guide"/"guide.ostf"
        core = json.loads(score.read_bytes())
        core["timeline"]["tempoChanges"].append(dict(at=480, bpm=60))
        score.write_text(json.dumps(core), encoding="utf8")
        for rate in (44100, 48000):
            for width in (2, 3):
                unit = 1 << (width*8-3)
                pairs = [(0, 0)]*4701 + [(unit, -unit)]*2048 + [(unit, -1)]*1024 + [(unit, -unit)]
                with wave.open(str(self.wav), "wb") as w:
                    w.setparams((2, width, rate, 0, "NONE", ""))
                    w.writeframes(b"".join(x.to_bytes(width, "little", signed=True)
                                           for pair in pairs for x in pair))
                saved = measure_stereo_selection(self.wav, start=4701, score=score, origin=360)
                options = dict(expected_result_id=saved["resultId"], blocks_per_point=1, pin_history=True,
                               splits_hz=[500, 2500], score=score if width == 3 else None)
                original = stereo_selection_bands(self.wav, saved, **options)
                current = original
                for settings in (dict(correlation_floor_dbfs=-60, below_correlation=0, group_intervals=True,
                                      min_simultaneous_bands=2),
                                 dict(correlation_floor_dbfs=(-50, -150), below_correlation=-.5,
                                      min_duration_ms=30),
                                 dict(correlation_floor_dbfs=-80), {}):
                    direct = stereo_selection_bands(self.wav, saved, **options, **settings)
                    source = json.loads(json.dumps(current, allow_nan=False))
                    with patch("pathlib.Path.open", side_effect=AssertionError), patch(
                            "stereo_selection._snapshot", side_effect=AssertionError), patch(
                            "stereo_selection._map_frames", side_effect=AssertionError), patch(
                            "stereo_selection.windowed_fft", side_effect=AssertionError):
                        result = refilter_band_history(source, expected_history_id=current["historyId"],
                                                       current_source_id=saved["sourceId"], **settings)
                    self.assertEqual(result, direct)
                    self.assertEqual(source, current)
                    self.assertIsNot(result["points"][0]["bands"][0], source["points"][0]["bands"][0])
                    if "simultaneousDuration" in result:
                        self.assertEqual(result["simultaneousDuration"]["totalFrames"], 1)
                        self.assertEqual(result["correlationIntervals"][0]["frames"], [4701, 6749])
                    current = result
                self.assertEqual(current, original)

    def test_refilter_band_pins_and_invalid_settings(self):
        self.loss_fixture(48000, 2)
        saved = measure_stereo_selection(self.wav)
        args = dict(expected_result_id=saved["resultId"], blocks_per_point=1, pin_history=True)
        settings = dict(correlation_floor_dbfs=-100, below_correlation=0, group_intervals=True)
        history = stereo_selection_bands(self.wav, saved, **args, **settings)
        pins = dict(expected_history_id=history["historyId"], current_source_id=saved["sourceId"])
        for field in ("correlationIntervals", "correlationGroups", "points", "splitsHz", "levels"):
            with self.assertRaises(ValueError):
                refilter_band_history(dict(history, **{field: None}), **pins)
        for invalid in (dict(expected_history_id=saved["resultId"]), dict(current_source_id="stale"),
                        dict(group_intervals=True), dict(below_correlation=0), dict(correlation_floor_dbfs=1)):
            with self.assertRaises(ValueError):
                refilter_band_history(history, **dict(pins, **invalid))
        other = stereo_selection_bands(self.wav, saved, **args, splits_hz=[1000])
        with self.assertRaises(ValueError):
            refilter_band_history(other, **pins)
        for invalid in (dict(pin_history=1), dict(blocks_per_point=None), dict(include_correlation=1)):
            with self.assertRaises(ValueError):
                stereo_selection_bands(self.wav, saved, **dict(args, **invalid))

    def test_refilter_band_empty_preserves_split_count(self):
        self.loss_fixture(44100, 3)
        saved = measure_stereo_selection(self.wav, end=0)
        args = dict(expected_result_id=saved["resultId"], blocks_per_point=2, splits_hz=[1000],
                    pin_history=True)
        empty = stereo_selection_bands(self.wav, saved, **args)
        settings = dict(correlation_floor_dbfs=-60, below_correlation=0, group_intervals=True,
                        min_simultaneous_bands=2)
        result = refilter_band_history(empty, expected_history_id=empty["historyId"],
                                       current_source_id=saved["sourceId"], **settings)
        self.assertEqual(result, stereo_selection_bands(self.wav, saved, **args, **settings))
        self.assertEqual(result["simultaneousDuration"]["framesByBandCount"], [0, 0, 0])

    def test_band_range_pcm_after_refilter(self):
        generate(self.root/"guide", 48000)
        score = self.root/"guide"/"guide.ostf"
        for rate in (44100, 48000):
            for width in (2, 3):
                unit = 1 << (8*width-3)
                # Two isolated broadband inversions, with a one-frame range at the end.
                samples = [(1, 1)]*3 + [(unit, -unit+1)] + [(0, 0)]*2047 + [(unit, -unit//2)] + [(1, 1)]
                raw = b"".join(x.to_bytes(width, "little", signed=True) for pair in samples for x in pair)
                with wave.open(str(self.wav), "wb") as w:
                    w.setparams((2, width, rate, 0, "NONE", ""))
                    w.writeframes(raw)
                saved = measure_stereo_selection(self.wav, start=3, end=2052, score=score, origin=0)
                first = stereo_selection_bands(self.wav, saved, expected_result_id=saved["resultId"],
                                               pin_history=True, blocks_per_point=1, score=score)
                history = refilter_band_history(first, expected_history_id=first["historyId"],
                                                current_source_id=saved["sourceId"], below_correlation=-.5,
                                                correlation_floor_dbfs=-90, group_intervals=True,
                                                min_simultaneous_bands=3)
                pinned = history["historyId"]
                loaded = json.loads(json.dumps(history))
                with patch("onset_ms_pcm.bounded", wraps=bounded) as read, patch(
                        "stereo_selection.windowed_fft", side_effect=AssertionError), patch(
                        "stereo_selection._map_frames", side_effect=AssertionError):
                    clips = audition_band_ranges(self.wav, loaded, expected_history_id=pinned,
                                                  requests=[(1, 0, 0), (0, 10, 1), (1, 2, 10)])
                read.assert_called_once_with(self.wav, 64 << 20)
                self.assertEqual([p["rangeIndex"] for p in clips], [1, 0, 1])
                self.assertEqual(clips[1]["appliedPreFrames"], 0)
                self.assertEqual(clips[2]["appliedPostFrames"], 0)
                for clip, (a, b) in zip(clips, [(2051, 2052), (3, 1028), (2049, 2052)], strict=True):
                    self.assertEqual(clip["historyId"], pinned)
                    self.assertEqual(clip["resultId"], saved["resultId"])
                    self.assertEqual(clip["minBands"], 3)
                    self.assertEqual(clip["range"], history["simultaneousDuration"]["ranges"][clip["rangeIndex"]])
                    self.assertEqual(set(clip["range"]["sourceTicks"]), set(map(str, clip["range"]["frames"])))
                    for key in ("stereo", "mono"):
                        self.assertEqual(clip[key]["frames"], [a, b])
                        self.assertEqual(clip[key]["sampleRate"], rate)
                        self.assertEqual(clip[key]["sourceId"], saved["sourceId"])
                    self.assertEqual(clip["stereo"]["pcm"], raw[a*2*width:b*2*width])
                    expected = [(l+r)/(1 << (8*width)) for l, r in samples[a:b]]
                    self.assertEqual(clip["mono"]["pcm"], struct.pack(f"<{b-a}f", *expected))
                clips[0]["range"]["frames"].clear()
                self.assertEqual(clips[2]["range"]["frames"], [2051, 2052])
                self.assertEqual(loaded, history)

    def test_band_range_rejections_before_pcm(self):
        with wave.open(str(self.wav), "wb") as w:
            w.setparams((2, 2, 48000, 0, "NONE", ""))
            w.writeframes(struct.pack("<hh", 8192, -8192))
        saved = measure_stereo_selection(self.wav)
        first = stereo_selection_bands(self.wav, saved, expected_result_id=saved["resultId"],
                                       pin_history=True, blocks_per_point=1)
        report = refilter_band_history(first, expected_history_id=first["historyId"],
                                      current_source_id=saved["sourceId"], below_correlation=0,
                                      correlation_floor_dbfs=-80, group_intervals=True, min_simultaneous_bands=2)
        def extract(history, requests, pin=None):
            return audition_band_ranges(self.wav, history, expected_history_id=pin or history["historyId"],
                                        requests=requests)
        row = (0, 0, 0)
        altered = json.loads(json.dumps(report))
        altered["simultaneousDuration"]["ranges"][0]["frames"][0] = 1
        with patch("stereo_selection._pcm_range", side_effect=AssertionError):
            for history in (first, altered):
                with self.assertRaises(ValueError):
                    extract(history, [row])
            with self.assertRaises(ValueError):
                extract(report, [row], first["historyId"])
            for invalid in ([], [row, (1, 0, 0)], [(True, 0, 0)], [(0, -1, 0)]):
                with self.assertRaises(ValueError):
                    extract(report, invalid)
            with patch("stereo_selection._MAX_PAIR_BYTES", 15), self.assertRaises(ValueError):
                extract(report, [row, row])
            self.wav.write_bytes(self.wav.read_bytes()[:-1]+bytes([0]))
            with self.assertRaises(ValueError):
                extract(report, [row])

    def test_band_marker_proposals_across_tempo_and_membership(self):
        from onset_ms_markers import propose_band_markers
        generate(self.root/"guide", 48000)
        score = self.root/"guide"/"guide.ostf"
        core = json.loads(score.read_bytes())
        core["timeline"]["tempoChanges"].append(dict(at=480, bpm=60))
        score.write_text(json.dumps(core), encoding="utf8")
        for rate in (44100, 48000):
            for width in (2, 3):
                unit = 1 << (8*width-4)
                pairs = [(0, 0)]*3701
                for active in ({0}, {0, 1}, {1, 2}, set()):
                    a, b, c = [-1 if i in active else 1 for i in range(3)]
                    pairs.extend((unit*(1+x+y), unit*(a+b*x+c*y))
                                 for x, y in [(1, 1), (0, -1), (-1, 1), (0, -1)]*256)
                pairs.append((unit, -unit))
                with wave.open(str(self.wav), "wb") as w:
                    w.setparams((2, width, rate, 0, "NONE", ""))
                    w.writeframes(b"".join(x.to_bytes(width, "little", signed=True)
                                           for pair in pairs for x in pair))
                before = self.wav.read_bytes(), score.read_bytes()
                saved = measure_stereo_selection(self.wav, start=3701, score=score, origin=360)
                raw = stereo_selection_bands(self.wav, saved, expected_result_id=saved["resultId"],
                                             splits_hz=(4000, 16000), blocks_per_point=1, pin_history=True)
                history = refilter_band_history(raw, expected_history_id=raw["historyId"],
                                                current_source_id=saved["sourceId"], below_correlation=-.5,
                                                correlation_floor_dbfs=-80, group_intervals=True,
                                                min_simultaneous_bands=2)
                pin = history["historyId"]
                loaded = json.loads(json.dumps(history))
                with patch("stereo_selection.windowed_fft", side_effect=AssertionError):
                    proposal = propose_band_markers(self.wav, loaded, score, origin=360, expected_history_id=pin)
                self.assertEqual(loaded, history)
                self.assertEqual(before, (self.wav.read_bytes(), score.read_bytes()))
                self.assertEqual(proposal["stage"], "proposal")
                self.assertEqual(proposal["historyId"], pin)
                self.assertEqual(proposal["conditions"]["minBands"], 2)
                self.assertEqual(json.loads(json.dumps(proposal, allow_nan=False)),
                                 propose_band_markers(self.wav, history, score, origin=360, expected_history_id=pin))
                first, tail = proposal["candidates"]
                self.assertNotEqual(first["id"], tail["id"])
                self.assertEqual(first["marker"]["frames"], [4725, 6773])
                self.assertEqual(tail["marker"]["frames"], [7797, 7798])
                self.assertEqual([[b["bandIndex"] for b in e["bands"]] for e in first["evidence"]],
                                 [[0, 1], [1, 2]])
                self.assertEqual(first["evidence"][0]["bands"][0]["minPoint"], 1)
                self.assertEqual(first["evidence"][1]["bands"][0]["minPoint"], 2)
                clips = audition_band_ranges(self.wav, history, expected_history_id=pin,
                                              requests=[(c["rangeIndex"], 0, 0) for c in (first, tail)])
                from onset_ms_markers import audition_band_markers
                stored = json.loads(json.dumps(proposal))
                def replay(requests, draft=stored, pin_id=proposal["proposalId"], origin=360):
                    return audition_band_markers(self.wav, loaded, score, draft, origin=origin,
                                                 expected_history_id=pin, expected_proposal_id=pin_id,
                                                 requests=requests)
                order = [(tail["id"], 0, 0), (first["id"], 0, 0), (tail["id"], 3, 20)]
                with patch("onset_ms_pcm.bounded", wraps=bounded) as read, patch(
                        "stereo_selection.windowed_fft", side_effect=AssertionError):
                    results = replay(order)
                read.assert_called_once_with(self.wav, 64 << 20)
                self.assertEqual([r["candidateId"] for r in results], [cid for cid, _, _ in order])
                for pair, original in zip(results[:2], reversed(clips), strict=True):
                    self.assertEqual({k: pair[k] for k in original}, original)
                    self.assertEqual(pair["proposalId"], proposal["proposalId"])
                    self.assertEqual(pair["mappingId"], proposal["mappingId"])
                self.assertEqual(results[2]["stereo"]["frames"], [7794, 7798])
                self.assertEqual(results[2]["marker"], tail["marker"])
                changed = json.loads(json.dumps(stored))
                changed["candidates"][0]["evidence"][0]["bands"][0]["minPoint"] = True
                with patch("stereo_selection._pcm_range", side_effect=AssertionError):
                    for bad in ([], [(0, 0, 0)], order+[("unknown", 0, 0)], order*1366):
                        with self.assertRaises(ValueError):
                            replay(bad)
                    for kwargs in (dict(draft=changed), dict(pin_id=None), dict(pin_id="stale"), dict(origin=0)):
                        with self.assertRaises(ValueError):
                            replay(order, **kwargs)
                    with patch("stereo_selection._MAX_PAIR_BYTES", 1), self.assertRaises(ValueError):
                        replay(order)
                self.assertEqual(before, (self.wav.read_bytes(), score.read_bytes()))
                for candidate, clip in zip((first, tail), clips, strict=True):
                    self.assertIsNone(candidate["confidence"])
                    self.assertEqual(candidate["marker"]["frames"], clip["stereo"]["frames"])
                    for span in [candidate["marker"], *candidate["evidence"]]:
                        for f, tick in zip(span["frames"], span["sourceTicks"], strict=True):
                            sec = Fraction(f, rate)
                            self.assertEqual(Fraction(*map(int, tick)), 360+480*(sec+min(sec, Fraction(1, 8))))

    def test_band_marker_empty_and_stale(self):
        from onset_ms_markers import propose_band_markers
        generate(self.root/"guide", 44100)
        score = self.root/"guide"/"guide.ostf"
        self.loss_fixture(44100, 2)
        def make(mapped):
            saved = measure_stereo_selection(self.wav, **(dict(score=score, origin=0) if mapped else {}))
            return stereo_selection_bands(self.wav, saved, expected_result_id=saved["resultId"],
                                          pin_history=True, blocks_per_point=1, below_correlation=-1,
                                          correlation_floor_dbfs=-60, group_intervals=True,
                                          min_simultaneous_bands=2)
        def propose(history, origin=0, pin=None):
            return propose_band_markers(self.wav, history, score, origin=origin,
                                        expected_history_id=pin or history["historyId"])
        history = make(True)
        self.assertEqual(propose(history)["candidates"], [])
        with self.assertRaises(ValueError):
            propose(make(False))
        with self.assertRaises(ValueError):
            propose(history, origin=1)
        with self.assertRaises(ValueError):
            propose(history, pin="stale")
        with self.assertRaises(ValueError):
            propose(dict(history, correlationGroups=[{}]))
        data = score.read_bytes()
        score.write_bytes(data+b" ")
        with self.assertRaises(ValueError):
            propose(history)
        score.write_bytes(data)
        self.loss_fixture(44100, 3)
        with self.assertRaises(ValueError):
            propose(history)

    def test_simultaneous_duration_changes_and_short_tail(self):
        generate(self.root/"guide", 48000)
        score = self.root/"guide"/"guide.ostf"
        for rate in (44100, 48000):
            for width in (2, 3):
                # Independent DC, rate/4 and Nyquist signs. The final one-frame
                # impulse contributes to all three bands without 1023 padded frames.
                unit = 1 << (8*width-4)
                pairs = [(1, -1)]*13
                for active in (set(), {0, 1}, {0, 1, 2}, {1, 2}, {0}, {0, 1, 2}):
                    a, b, c = [-1 if i in active else 1 for i in range(3)]
                    pairs.extend((unit*(1+x+y), unit*(a+b*x+c*y))
                                 for x, y in [(1, 1), (0, -1), (-1, 1), (0, -1)]*256)
                pairs.append((unit, -unit))
                with wave.open(str(self.wav), "wb") as w:
                    w.setparams((2, width, rate, 0, "NONE", ""))
                    w.writeframes(b"".join(x.to_bytes(width, "little", signed=True)
                                           for pair in pairs for x in pair))
                saved = measure_stereo_selection(self.wav, start=13, score=score, origin=0)
                args = dict(expected_result_id=saved["resultId"], blocks_per_point=1, score=score,
                            splits_hz=(4000, 16000), correlation_floor_dbfs=-80, below_correlation=-.5,
                            group_intervals=True)
                baseline = stereo_selection_bands(self.wav, saved, **args)
                self.assertNotIn("simultaneousDuration", baseline)
                for minimum, total, first, longest in ((2, 4097, [1, 4], 0), (3, 2049, [2, 3], 1)):
                    report = stereo_selection_bands(self.wav, saved, min_simultaneous_bands=minimum, **args)
                    summary = report.pop("simultaneousDuration")
                    self.assertEqual(report, baseline)
                    self.assertEqual(json.loads(json.dumps(summary, allow_nan=False)), summary)
                    self.assertEqual(summary["framesByBandCount"], [1024, 1024, 2048, 2049])
                    self.assertEqual(summary["framesByGroup"], [total-1025, 1025])
                    self.assertEqual(summary["totalFrames"], total)
                    self.assertAlmostEqual(summary["totalMs"], 1000*total/rate)
                    self.assertEqual(summary["longestIndex"], longest)
                    self.assertEqual([r["pointRange"] for r in summary["ranges"]], [first, [5, 7]])
                    self.assertEqual(summary["ranges"][-1]["frames"], [5133, 6158])
                    for row in summary["ranges"]:
                        self.assertEqual(row["frameCount"], row["frames"][1]-row["frames"][0])
                        self.assertEqual(set(row["sourceTicks"]), set(map(str, row["frames"])))
                        for f, tick in row["sourceTicks"].items():
                            self.assertEqual(Fraction(*map(int, tick)), Fraction(960*int(f), rate))
                filtered = stereo_selection_bands(self.wav, saved, min_simultaneous_bands=3,
                                                  min_duration_ms=50, **args)
                self.assertEqual(filtered["simultaneousDuration"]["totalFrames"], 0)
                self.assertEqual(filtered["simultaneousDuration"]["framesByGroup"], [0])

    def test_simultaneous_duration_empty_and_invalid(self):
        self.loss_fixture(48000, 2)
        saved = measure_stereo_selection(self.wav, end=0)
        args = dict(expected_result_id=saved["resultId"], blocks_per_point=1, correlation_floor_dbfs=-80,
                    below_correlation=0, group_intervals=True, min_simultaneous_bands=2)
        summary = stereo_selection_bands(self.wav, saved, **args)["simultaneousDuration"]
        self.assertEqual(summary, dict(minBands=2, framesByBandCount=[0]*4, framesByGroup=[],
                                       totalFrames=0, totalMs=0, ranges=[], longestIndex=None))
        with patch("stereo_selection._snapshot", side_effect=AssertionError):
            for invalid in (True, 1, 4, 2.0, "2"):
                with self.assertRaises(ValueError):
                    stereo_selection_bands(self.wav, saved, **dict(args, min_simultaneous_bands=invalid))
            with self.assertRaises(ValueError):
                stereo_selection_bands(self.wav, saved, **dict(args, group_intervals=False))

    def test_group_tail_empty_and_invalid(self):
        with wave.open(str(self.wav), "wb") as w:
            w.setparams((2, 2, 48000, 0, "NONE", ""))
            w.writeframes(bytes(4096)+struct.pack("<hh", 16384, -16384))
        args = dict(blocks_per_point=1, correlation_floor_dbfs=-80, below_correlation=0,
                    group_intervals=True)
        for end in (0, 1024, 1025):
            saved = measure_stereo_selection(self.wav, end=end)
            report = stereo_selection_bands(self.wav, saved, expected_result_id=saved["resultId"], **args)
            if end < 1025:
                self.assertEqual(report["correlationGroups"], [])
            else:
                group, = report["correlationGroups"]
                self.assertEqual(group["frames"], [1024, 1025])
                self.assertEqual(group["overlaps"][0]["frames"], group["frames"])
                self.assertIsNone(group["sourceTicks"])
        with patch("stereo_selection._snapshot", side_effect=AssertionError):
            for invalid in (dict(group_intervals=1), dict(group_intervals=None), dict(below_correlation=None)):
                with self.assertRaises(ValueError):
                    stereo_selection_bands(self.wav, {}, expected_result_id="", **dict(args, **invalid))

    def test_negative_run_score_and_short_tail(self):
        generate(self.root/"guide", 48000)
        score = self.root/"guide"/"guide.ostf"
        with wave.open(str(self.wav), "wb") as w:
            w.setparams((2, 2, 48000, 0, "NONE", ""))
            w.writeframes(bytes(4096)+struct.pack("<hh", 16384, -16384)*1056)
        saved = measure_stereo_selection(self.wav, score=score, origin=0)
        args = dict(expected_result_id=saved["resultId"], blocks_per_point=1,
                    correlation_floor_dbfs=-80, below_correlation=0, min_duration_ms=22)
        partial = stereo_selection_bands(self.wav, saved, **args)
        run, = partial["correlationIntervals"]
        self.assertEqual(run["frames"], [1024, 2080])
        self.assertEqual(set(run["sourceTicks"]), {"2080"})
        full = stereo_selection_bands(self.wav, saved, score=score, **args)
        run, = full["correlationIntervals"]
        self.assertEqual(set(run["sourceTicks"]), {"1024", "2080"})
        for frame, tick in run["sourceTicks"].items():
            self.assertEqual(Fraction(*map(int, tick)), Fraction(int(frame), 50))
        args["min_duration_ms"] = 22.001
        self.assertEqual(stereo_selection_bands(self.wav, saved, **args)["correlationIntervals"], [])

    def test_negative_interval_options_and_empty(self):
        self.loss_fixture(48000, 2)
        saved = measure_stereo_selection(self.wav, end=0)
        args = dict(blocks_per_point=1, correlation_floor_dbfs=-60, below_correlation=0)
        report = stereo_selection_bands(self.wav, saved, expected_result_id=saved["resultId"], **args)
        self.assertEqual(report["correlationIntervals"], [])
        with patch("stereo_selection._snapshot", side_effect=AssertionError):
            for invalid in (dict(blocks_per_point=None), dict(correlation_floor_dbfs=None),
                            dict(below_correlation=None, min_duration_ms=1), dict(min_duration_ms=-1),
                            dict(min_duration_ms=True), dict(below_correlation=True),
                            dict(below_correlation=.1), dict(below_correlation=-1.1),
                            dict(below_correlation=math.nan)):
                with self.assertRaises(ValueError):
                    stereo_selection_bands(self.wav, {}, expected_result_id="", **dict(args, **invalid))

    def test_correlation_floor_preserves_measurements(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                scale = 1 << (8*width-1)
                pairs = [(scale//2, -1)]*1024 + [(1, 0)]*1024 + [(1, 1)]
                with wave.open(str(self.wav), "wb") as w:
                    w.setparams((2, width, rate, 0, "NONE", ""))
                    w.writeframes(b"".join(x.to_bytes(width, "little", signed=True)
                                           for pair in pairs for x in pair))
                saved = measure_stereo_selection(self.wav, frames_per_window=1024, below_retained=.5)
                pin = saved["resultId"]
                args = dict(expected_result_id=pin, blocks_per_point=1)
                prior = stereo_selection_bands(self.wav, saved, include_correlation=True, **args)
                report = stereo_selection_bands(self.wav, saved, correlation_floor_dbfs=-60, **args)
                self.assertEqual(json.loads(json.dumps(report, allow_nan=False)), report)
                self.assertEqual(report.pop("correlationFloorDbfs"), dict(left=-60, right=-60))
                first, second, tail = report["points"]
                self.assertAlmostEqual(first["correlation"], -1)
                self.assertEqual(first["correlationLevel"], dict(status="below", left="meets", right="below"))
                self.assertEqual(first["bands"][0]["correlationLevel"], first["correlationLevel"])
                self.assertEqual(first["bands"][1]["correlationLevel"],
                                 dict(status="silent", left="silent", right="silent"))
                self.assertEqual(second["correlationLevel"], dict(status="silent", left="below", right="silent"))
                self.assertIsNone(second["correlation"])
                self.assertEqual(tail["correlationLevel"], dict(status="below", left="below", right="below"))
                self.assertAlmostEqual(tail["correlation"], 1)
                interval = stereo_loss_bands(self.wav, saved, expected_result_id=pin, interval_index=0,
                                             correlation_floor_dbfs=-60)
                self.assertEqual(interval["bands"], first["bands"])
                self.assertEqual(interval["correlationLevel"], first["correlationLevel"])
                for row in [report, *report["points"]]:
                    for entry in [row, *row["bands"]]:
                        entry.pop("correlationLevel")
                self.assertEqual(report, prior)

    def test_correlation_floor_boundary_and_empty(self):
        self.loss_fixture(48000, 2)
        def measure(start, end, floor):
            saved = measure_stereo_selection(self.wav, start=start, end=end)
            return stereo_selection_bands(self.wav, saved, expected_result_id=saved["resultId"],
                                           correlation_floor_dbfs=floor)
        report = measure(3, 7, -60)
        left, right = (report["levels"][c]["dbfs"] for c in ("left", "right"))
        equal = measure(3, 7, [left, right])
        self.assertEqual(equal["correlationLevel"], dict(status="meets", left="meets", right="meets"))
        above = measure(3, 7, (math.nextafter(left, 0), right))
        self.assertEqual(above["correlationLevel"], dict(status="below", left="below", right="meets"))
        self.assertEqual(above["correlation"], equal["correlation"])
        self.assertEqual(measure(3, 3, 0)["correlationLevel"],
                         dict(status="unmeasured", left=None, right=None))

    def test_invalid_correlation_floors(self):
        with patch("stereo_selection._snapshot", side_effect=AssertionError):
            for bad in (True, .1, "-60", [], [-1], [-60, 1], [None, -50], [0, 0, 0],
                        math.nan, -math.inf, math.inf, -10**400):
                with self.assertRaises(ValueError):
                    stereo_selection_bands(self.wav, {}, expected_result_id="", correlation_floor_dbfs=bad)
                with self.assertRaises(ValueError):
                    stereo_loss_bands(self.wav, {}, expected_result_id="", interval_index=0,
                                      correlation_floor_dbfs=bad)
            with self.assertRaises(ValueError):
                stereo_selection_bands(self.wav, {}, expected_result_id="", include_correlation=1,
                                       correlation_floor_dbfs=-60)

    def test_band_correlation_sign_and_weight(self):
        from onset_compare import windowed_fft
        for rate in (44100, 48000):
            for width in (2, 3):
                scale = 1 << (8*width-1)
                # Equal channel levels, opposite polarities. Second point has 1/4 the power.
                pairs = [(4, 4)]*1024 + [(2, -2)]*1024 + [(1, 0)]
                with wave.open(str(self.wav), "wb") as w:
                    w.setparams((2, width, rate, 0, "NONE", ""))
                    w.writeframes(b"".join((x*scale//8).to_bytes(width, "little", signed=True)
                                           for pair in pairs for x in pair))
                saved = measure_stereo_selection(self.wav, frames_per_window=1024, below_retained=.5)
                pin = saved["resultId"]
                with patch("stereo_selection.windowed_fft", wraps=windowed_fft) as fft:
                    report = stereo_selection_bands(self.wav, saved, expected_result_id=pin,
                                                    blocks_per_point=1, include_correlation=True)
                self.assertEqual(fft.call_count, 12)
                self.assertEqual(json.loads(json.dumps(report, allow_nan=False)), report)
                first, second, last = report["points"]
                for row, sign in ((first, 1), (second, -1)):
                    self.assertAlmostEqual(row["correlation"], sign)
                    self.assertAlmostEqual(row["bands"][0]["correlation"], sign)
                    self.assertIsNone(row["bands"][1]["correlation"])
                    self.assertEqual(row["channelBalance"]["balance"], 0)
                self.assertIsNone(last["correlation"])
                self.assertEqual(last["crossEnergy"], 0)
                self.assertAlmostEqual(report["correlation"], saved["summary"]["correlation"])
                self.assertAlmostEqual(report["crossEnergy"], 192/rate)
                interval = stereo_loss_bands(self.wav, saved, expected_result_id=pin, interval_index=0,
                                             include_correlation=True)
                self.assertEqual(interval["bands"], second["bands"])
                previous = stereo_selection_bands(self.wav, saved, expected_result_id=pin,
                                                  blocks_per_point=1, include_balance=True)
                for row in [report, *report["points"]]:
                    for item in [row, *row["bands"]]:
                        item.pop("crossEnergy")
                        item.pop("correlation")
                self.assertEqual(report, previous)

    def test_band_correlation_quadrature_and_empty(self):
        with wave.open(str(self.wav), "wb") as w:
            w.setparams((2, 3, 48000, 0, "NONE", ""))
            pairs = [(1, 0), (0, 1), (-1, 0), (0, -1)]*256 + [(1, -8388608)]
            w.writeframes(b"".join(x.to_bytes(3, "little", signed=True) for pair in pairs for x in pair))
        def read(start, end):
            saved = measure_stereo_selection(self.wav, start=start, end=end)
            return stereo_selection_bands(self.wav, saved, expected_result_id=saved["resultId"],
                                          include_correlation=True)
        self.assertAlmostEqual(read(0, 1024)["bands"][-1]["correlation"], 0)
        self.assertAlmostEqual(read(1024, 1025)["correlation"], -1)
        empty = read(0, 0)
        self.assertIsNone(empty["correlation"])
        self.assertIsNone(empty["crossEnergy"])
        with patch("stereo_selection._snapshot", side_effect=AssertionError):
            for invalid in (1, None, "true"):
                with self.assertRaises(ValueError):
                    stereo_selection_bands(self.wav, {}, expected_result_id="", include_correlation=invalid)
                with self.assertRaises(ValueError):
                    stereo_loss_bands(self.wav, {}, expected_result_id="", interval_index=0,
                                      include_correlation=invalid)

    def test_band_balance_swapped_and_history(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                scale = 1 << (8*width-1)
                for sign in (1, -1):
                    # First block: 2:1 DC amplitude. Last frame reverses direction.
                    pairs = [(scale//4, scale//2)]*1024 + [(-scale, 0)]
                    if sign < 0:
                        pairs = [(r, l) for l, r in pairs]
                    with wave.open(str(self.wav), "wb") as w:
                        w.setparams((2, width, rate, 0, "NONE", ""))
                        w.writeframes(b"".join(x.to_bytes(width, "little", signed=True)
                                               for pair in pairs for x in pair))
                    saved = measure_stereo_selection(self.wav, frames_per_window=1024, below_retained=1)
                    args = dict(expected_result_id=saved["resultId"], include_balance=True)
                    report = stereo_selection_bands(self.wav, saved, blocks_per_point=1, **args)
                    self.assertEqual(json.loads(json.dumps(report, allow_nan=False)), report)
                    first, tail = report["points"]
                    low, gap, high = first["bands"]
                    self.assertEqual(first["channelBalance"], low["channelBalance"])
                    self.assertAlmostEqual(low["channelBalance"]["balance"], sign*.6)
                    self.assertAlmostEqual(low["channelBalance"]["rightMinusLeftDb"], sign*6.02059991328)
                    self.assertEqual(gap["channelBalance"], dict(status="silent", balance=None,
                                                                 rightMinusLeftDb=None))
                    self.assertEqual(tail["channelBalance"], dict(status="left-only" if sign > 0 else "right-only",
                                                                  balance=-sign, rightMinusLeftDb=None))
                    self.assertAlmostEqual(report["channelBalance"]["balance"], sign*(256-65)/(256+65))
                    self.assertAlmostEqual(report["channelBalance"]["rightMinusLeftDb"],
                                           sign*10*math.log10(256/65))
                    interval = stereo_loss_bands(self.wav, saved, interval_index=0, **args)
                    self.assertEqual(interval["channelBalance"], report["channelBalance"])
                    self.assertEqual(interval["bands"], report["bands"])
                    prior = stereo_selection_bands(self.wav, saved, expected_result_id=saved["resultId"],
                                                    blocks_per_point=1, include_channels=True)
                    for row in (report, first, tail):
                        for entry in [row, *row["bands"]]:
                            entry.pop("channelBalance")
                    self.assertEqual(report, prior)

    def test_balance_center_extreme_empty_and_options(self):
        with wave.open(str(self.wav), "wb") as w:
            w.setparams((2, 3, 48000, 0, "NONE", ""))
            w.writeframes(b"".join(x.to_bytes(3, "little", signed=True) for x in (1, -1, 1, -8388608)))
        def read(start, end):
            saved = measure_stereo_selection(self.wav, start=start, end=end)
            return stereo_selection_bands(self.wav, saved, expected_result_id=saved["resultId"],
                                          include_balance=True)
        self.assertIsNone(read(0, 0)["channelBalance"])
        center = read(0, 1)
        self.assertEqual(center["monoFoldDown"]["status"], "cancelled")
        self.assertEqual(center["channelBalance"], dict(status="measured", balance=0, rightMinusLeftDb=0))
        extreme = read(1, 2)["channelBalance"]
        self.assertEqual(extreme["status"], "measured")
        self.assertAlmostEqual(extreme["rightMinusLeftDb"], 20*math.log10(8388608))
        with patch("stereo_selection._snapshot", side_effect=AssertionError):
            for invalid in (1, None, "true"):
                with self.assertRaises(ValueError):
                    stereo_selection_bands(self.wav, {}, expected_result_id="", include_balance=invalid)
                with self.assertRaises(ValueError):
                    stereo_loss_bands(self.wav, {}, expected_result_id="", interval_index=0,
                                      include_balance=invalid)

    def test_channel_bands_match_pcm_and_history(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                raw = fixture(self.wav, rate, width)
                saved = measure_stereo_selection(self.wav, start=53, end=2194)
                args = dict(expected_result_id=saved["resultId"], blocks_per_point=1)
                before = stereo_selection_bands(self.wav, saved, include_levels=True, **args)
                report = stereo_selection_bands(self.wav, saved, include_channels=True, **args)
                self.assertEqual(json.loads(json.dumps(report, allow_nan=False)), report)
                for row in [report, *report["points"]]:
                    a, b = row["frames"] if "frames" in row else row["processedFrames"]
                    for offset, key in enumerate(("left", "right")):
                        samples = [int.from_bytes(raw[i:i+width], "little", signed=True)
                                   for i in range((2*a+offset)*width, 2*b*width, 2*width)]
                        power = sum(x*x for x in samples)/((b-a)*(1 << (16*width-2)))
                        self.assertTrue(math.isclose(row["levels"][key]["rms"], math.sqrt(power),
                                                     rel_tol=1e-13))
                        self.assertAlmostEqual(row["levels"][key]["dbfs"], 10*math.log10(power), places=11)
                    for entry in [row, *row["bands"]]:
                        energy = entry.pop("channelEnergy")
                        self.assertTrue(math.isclose((energy["left"]+energy["right"])/2,
                                                     entry["monoFoldDown"]["channelMeanEnergy"],
                                                     rel_tol=1e-12))
                        for key in ("left", "right"):
                            entry["levels"].pop(key)
                self.assertEqual(report, before)

    def test_channel_bands_extremes_and_swap(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                scale = 1 << (8*width-1)
                for loud, quiet in (("left", "right"), ("right", "left")):
                    # DC on one channel and a one-LSB Nyquist signal on the other.
                    pairs = [(-scale, 1), (-scale, -1)]*512 + [(0, 1)]
                    if loud == "right":
                        pairs = [(r, l) for l, r in pairs]
                    with wave.open(str(self.wav), "wb") as w:
                        w.setparams((2, width, rate, 0, "NONE", ""))
                        w.writeframes(b"".join(x.to_bytes(width, "little", signed=True)
                                               for pair in pairs for x in pair))
                    saved = measure_stereo_selection(self.wav, frames_per_window=1024, below_retained=.6)
                    args = dict(expected_result_id=saved["resultId"], include_channels=True)
                    report = stereo_selection_bands(self.wav, saved, blocks_per_point=1, **args)
                    interval = stereo_loss_bands(self.wav, saved, interval_index=0, **args)
                    self.assertEqual(interval["bands"], report["bands"])
                    self.assertEqual(interval["levels"], report["levels"])
                    first, tail = report["points"]
                    low, gap, high = [b["levels"] for b in first["bands"]]
                    self.assertEqual(low[loud], dict(rms=1, dbfs=0))
                    self.assertEqual(high[loud], dict(rms=0, dbfs=None))
                    self.assertEqual(low[quiet], dict(rms=0, dbfs=None))
                    self.assertAlmostEqual(high[quiet]["dbfs"], -20*math.log10(scale))
                    self.assertEqual(gap[quiet]["rms"], 0)
                    self.assertEqual(tail["levels"][loud], dict(rms=0, dbfs=None))
                    self.assertEqual(tail["levels"][quiet]["rms"], 1/scale)

    def test_channel_bands_empty_and_options(self):
        self.loss_fixture(48000, 2)
        saved = measure_stereo_selection(self.wav, end=0)
        report = stereo_selection_bands(self.wav, saved, expected_result_id=saved["resultId"],
                                         include_channels=True)
        self.assertIsNone(report["levels"])
        self.assertEqual(report["bands"], [])
        with patch("stereo_selection._snapshot", side_effect=AssertionError):
            for invalid in (1, 0, None, "true"):
                with self.assertRaises(ValueError):
                    stereo_selection_bands(self.wav, {}, expected_result_id="", include_channels=invalid)
                with self.assertRaises(ValueError):
                    stereo_loss_bands(self.wav, {}, expected_result_id="", interval_index=0,
                                      include_channels=invalid)

    def test_band_levels_real_frame_count_and_silence(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                scale = 1 << (8*width-1)
                def pair(l, r):
                    return b"".join(x.to_bytes(width, "little", signed=True) for x in (l, r))
                with wave.open(str(self.wav), "wb") as w:
                    w.setparams((2, width, rate, 0, "NONE", ""))
                    w.writeframes(pair(-scale, -scale) + pair(scale//2, scale//2)*1025)
                saved = measure_stereo_selection(self.wav, start=1)
                args = dict(expected_result_id=saved["resultId"], blocks_per_point=1)
                default = stereo_selection_bands(self.wav, saved, **args)
                report = stereo_selection_bands(self.wav, saved, include_levels=True, **args)
                self.assertEqual(json.loads(json.dumps(report, allow_nan=False)), report)
                full, tail = report["points"]
                self.assertEqual(tail["paddedFrames"], 1023)
                for row in (report, full, tail):
                    self.assertAlmostEqual(row["levels"]["input"]["rms"], .5)
                    self.assertAlmostEqual(row["levels"]["mid"]["dbfs"], -6.020599913279624)
                    self.assertEqual(row["levels"]["side"], dict(rms=0, dbfs=None))
                self.assertEqual(full["bands"][1]["levels"]["input"], dict(rms=0, dbfs=None))
                for row in (report, full, tail):
                    row.pop("levels")
                    for band in row["bands"]:
                        band.pop("levels")
                self.assertEqual(report, default)

    def test_band_levels_dc_nyquist_and_interval(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                scale = 1 << (8*width-1)
                with wave.open(str(self.wav), "wb") as w:
                    w.setparams((2, width, rate, 0, "NONE", ""))
                    w.writeframes(b"".join((x*scale//8).to_bytes(width, "little", signed=True)
                                           for x in (3, -1, -1, 3))*512)
                saved = measure_stereo_selection(self.wav, frames_per_window=1024, below_retained=.5)
                args = dict(expected_result_id=saved["resultId"], include_levels=True)
                report = stereo_selection_bands(self.wav, saved, **args)
                interval = stereo_loss_bands(self.wav, saved, interval_index=0, **args)
                self.assertEqual(report["levels"], interval["levels"])
                self.assertEqual(report["bands"], interval["bands"])
                low, gap, high = [b["levels"] for b in report["bands"]]
                self.assertAlmostEqual(low["mid"]["rms"], 1/8)
                self.assertAlmostEqual(high["side"]["dbfs"], -12.041199826559248)
                self.assertIsNone(high["mid"]["dbfs"])
                self.assertIsNone(gap["input"]["dbfs"])
                self.assertAlmostEqual(report["levels"]["input"]["rms"], math.sqrt(5)/8)
                self.assertAlmostEqual(report["levels"]["mid"]["dbfs"]-report["levels"]["input"]["dbfs"],
                                       report["monoFoldDown"]["changeDb"])

    def test_band_levels_empty_full_scale_and_invalid(self):
        with wave.open(str(self.wav), "wb") as w:
            w.setparams((2, 2, 48000, 0, "NONE", ""))
            w.writeframes(struct.pack("<hh", -32768, -32768))
        for end in (0, 1):
            saved = measure_stereo_selection(self.wav, end=end)
            report = stereo_selection_bands(self.wav, saved, expected_result_id=saved["resultId"],
                                            include_levels=True)
            if end:
                self.assertEqual(report["levels"]["input"], dict(rms=1, dbfs=0))
            else:
                self.assertIsNone(report["levels"])
        with patch("stereo_selection._snapshot", side_effect=AssertionError):
            for invalid in (1, 0, None, "true"):
                with self.assertRaises(ValueError):
                    stereo_selection_bands(self.wav, {}, expected_result_id="", include_levels=invalid)
                with self.assertRaises(ValueError):
                    stereo_loss_bands(self.wav, {}, expected_result_id="", interval_index=0,
                                      include_levels=invalid)

    def test_band_point_limits(self):
        self.loss_fixture(48000, 2)
        saved = measure_stereo_selection(self.wav, start=7, end=7)
        def measure(n):
            return stereo_selection_bands(self.wav, saved, expected_result_id=saved["resultId"],
                                          blocks_per_point=n)
        self.assertEqual(measure(1)["points"], [])
        for invalid in (True, 0, -1, 1.0, 2**31):
            with self.assertRaises(ValueError):
                measure(invalid)
        with wave.open(str(self.wav), "wb") as w:
            w.setparams((2, 2, 48000, 0, "NONE", ""))
            w.writeframes(bytes(4*(4096*1024+1)))
        with patch("stereo_selection._stereo_sums", return_value=(0, 0, 0)):
            saved = measure_stereo_selection(self.wav)
        with patch("stereo_selection._read_pcm_blocks", side_effect=AssertionError):
            with self.assertRaisesRegex(ValueError, "4096"):
                measure(1)

    def test_selection_bands_without_detection(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                fixture(self.wav, rate, width)
                baseline = None
                for settings in ({}, dict(frames_per_window=127),
                                 dict(frames_per_window=4096, below_retained=0)):
                    saved = measure_stereo_selection(self.wav, start=53, end=8591, **settings)
                    report = stereo_selection_bands(self.wav, json.loads(json.dumps(saved)),
                                                    expected_result_id=saved["resultId"])
                    self.assertEqual(report["paddedFrames"], 9*1024-8538)
                    self.assertEqual(report["processedFrames"], [53, 8591])
                    for key in ("sourceId", "resultId", "sampleRate", "sampleBits", "layout",
                                "requestedFrames", "pendingFrames", "mapping", "sourceTicks"):
                        self.assertEqual(report[key], saved[key])
                    self.assertNotIn("intervalIndex", report)
                    if baseline is None:
                        baseline = report["bands"]
                    self.assertEqual(report["bands"], baseline)
                    fold = report["monoFoldDown"]
                    expected = saved["summary"]["monoFoldDown"]
                    for name in ("channelMean", "mono"):
                        self.assertTrue(math.isclose(fold[name+"Energy"], expected[name+"Power"]*8538/rate,
                                                     rel_tol=1e-13))
                    self.assertTrue(math.isclose(fold["retained"], expected["retained"], rel_tol=1e-13))

    def test_selection_bands_silent_empty_and_center(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                with wave.open(str(self.wav), "wb") as w:
                    w.setparams((2, width, rate, 0, "NONE", ""))
                    w.writeframes(b"".join(x.to_bytes(width, "little", signed=True)
                                           for x in (1, -1, 0, 0, 42, 42, 1, -1)))
                def measure(start, end, splits=(250, 4000)):
                    saved = measure_stereo_selection(self.wav, start=start, end=end)
                    return stereo_selection_bands(self.wav, saved, expected_result_id=saved["resultId"],
                                                  splits_hz=splits)
                empty = measure(4, 4)
                self.assertEqual(empty["bands"], [])
                self.assertIsNone(empty["monoFoldDown"])
                self.assertIsNone(empty["lostEnergy"])
                self.assertEqual(empty["paddedFrames"], 0)
                with self.assertRaises(ValueError):
                    measure(4, 4, [rate/2])
                silent = measure(1, 2)
                self.assertEqual(silent["lostEnergy"], 0)
                self.assertTrue(all(b["monoFoldDown"]["status"] == "silent" for b in silent["bands"]))
                center = measure(2, 3, [rate/4])
                self.assertEqual(len(center["bands"]), 2)
                for b in center["bands"] + [center]:
                    self.assertEqual(b["lostEnergy"], 0)
                    self.assertEqual(b["monoFoldDown"]["retained"], 1)
                    self.assertEqual(b["monoFoldDown"]["changeDb"], 0)

    def test_selection_bands_match_interval_and_reject_stale(self):
        self.loss_fixture(48000, 3)
        saved = measure_stereo_selection(self.wav, start=3, end=11, frames_per_window=4,
                                         below_retained=.5)
        pin = saved["resultId"]
        whole = stereo_selection_bands(self.wav, saved, expected_result_id=pin)
        one = stereo_loss_bands(self.wav, saved, expected_result_id=pin, interval_index=0, include_mono=True)
        for key in ("bands", "lostEnergy", "monoFoldDown", "method", "paddedFrames"):
            self.assertEqual(whole[key], one[key])
        with self.assertRaises(ValueError):
            stereo_selection_bands(self.wav, saved, expected_result_id="stale")
        with self.assertRaises(ValueError):
            stereo_selection_bands(self.wav, dict(saved, processedFrames=[0, 11]), expected_result_id=pin)
        raw = self.wav.read_bytes()
        self.wav.write_bytes(raw[:-1]+bytes([raw[-1] ^ 1]))
        with self.assertRaises(ValueError):
            stereo_selection_bands(self.wav, saved, expected_result_id=pin)

    def test_band_tones_and_edges(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                scale = 1 << (8*width-1)
                # DC, two tones exactly on split frequencies and Nyquist.
                values = [round(scale*(.0625 + .25*math.cos(2*math.pi*8*i/1024)
                                      + .125*math.sin(2*math.pi*128*i/1024) + .03125*(-1)**i))
                          for i in range(2048)]
                with wave.open(str(self.wav), "wb") as w:
                    w.setparams((2, width, rate, 0, "NONE", ""))
                    w.writeframes(b"".join(v.to_bytes(width, "little", signed=True)
                                           for x in [1]+values+[1] for v in (x, -x)))
                saved = measure_stereo_selection(self.wav, start=1, end=2049, frames_per_window=321,
                                                 below_retained=.5)
                report = stereo_loss_bands(self.wav, saved, expected_result_id=saved["resultId"],
                                           interval_index=0, splits_hz=[rate/128, rate/8, rate*.49])
                self.assertEqual(report["paddedFrames"], 0)
                self.assertEqual([b["binRange"] for b in report["bands"]],
                                 [[0, 8], [8, 128], [128, 502], [502, 513]])
                for band, power in zip(report["bands"], [.0625**2, .25**2/2, .125**2/2, .03125**2]):
                    self.assertAlmostEqual(band["lostEnergy"]*rate/2048, power, delta=1/scale)
                total = sum(x*x for x in values)/(scale*scale*rate)
                self.assertTrue(math.isclose(report["lostEnergy"], total, rel_tol=1e-13))

    def test_band_tail_and_rank(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                self.loss_fixture(rate, width)
                saved = measure_stereo_selection(self.wav, start=3, end=29, frames_per_window=4,
                                                 below_retained=.5)
                pin = saved["resultId"]
                ranked = rank_stereo_intervals(saved, expected_result_id=pin,
                                               current_source_id=saved["sourceId"])
                for row in ranked["ranked"]:
                    report = stereo_loss_bands(self.wav, saved, expected_result_id=pin,
                                               interval_index=row["intervalIndex"])
                    a, b = row["interval"]["frames"]
                    self.assertEqual(report["interval"], row["interval"])
                    self.assertEqual(report["paddedFrames"], 1024-(b-a))
                    self.assertTrue(math.isclose(report["lostEnergy"], row["lostEnergy"], rel_tol=1e-13))
                    self.assertEqual([band["highHz"] for band in report["bands"]], [250, 4000, rate/2])
                    self.assertEqual(json.loads(json.dumps(report, allow_nan=False)), report)

    def test_band_mono_states_and_aggregate(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                scale = 1 << (8*width-1)
                # Mid only at DC, no input in the middle, side only at Nyquist.
                with wave.open(str(self.wav), "wb") as w:
                    w.setparams((2, width, rate, 0, "NONE", ""))
                    pair = b"".join((x*scale//8).to_bytes(width, "little", signed=True)
                                    for x in (3, -1, -1, 3))
                    w.writeframes(pair*1024)
                saved = measure_stereo_selection(self.wav, frames_per_window=512, below_retained=.5)
                args = dict(expected_result_id=saved["resultId"], interval_index=0)
                original = stereo_loss_bands(self.wav, saved, **args)
                self.assertNotIn("monoFoldDown", original)
                self.assertEqual(original, stereo_loss_bands(self.wav, saved, include_mono=False, **args))
                report = stereo_loss_bands(self.wav, saved, include_mono=True, **args)
                self.assertEqual(report["method"], "mid-side-rect-fft/1")
                self.assertEqual(json.loads(json.dumps(report, allow_nan=False)), report)
                self.assertEqual(report["lostEnergy"], original["lostEnergy"])
                low, gap, high = [b["monoFoldDown"] for b in report["bands"]]
                self.assertEqual((low["status"], low["retained"], low["changeDb"]), ("measured", 1, 0))
                self.assertEqual(gap, dict(status="silent", channelMeanEnergy=0, monoEnergy=0,
                                           retained=None, lostFraction=None, changeDb=None))
                self.assertEqual((high["status"], high["retained"], high["lostFraction"], high["changeDb"]),
                                 ("cancelled", 0, 1, None))
                total = report["monoFoldDown"]
                self.assertAlmostEqual(total["retained"], .2)
                self.assertAlmostEqual(total["changeDb"], -6.989700043360188)
                self.assertAlmostEqual(total["monoEnergy"], 2048/(64*rate))
                self.assertAlmostEqual(total["channelMeanEnergy"], 5*2048/(64*rate))

    def test_band_mono_tail_and_half_lsb(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                scale = 1 << (8*width-1)
                # One half-LSB of mid in the last frame survives near-full side energy.
                pairs = [(scale-1, 1-scale)]*1024 + [(scale-1, -scale)]
                with wave.open(str(self.wav), "wb") as w:
                    w.setparams((2, width, rate, 0, "NONE", ""))
                    w.writeframes(b"".join(x.to_bytes(width, "little", signed=True)
                                           for pair in pairs for x in pair))
                saved = measure_stereo_selection(self.wav, frames_per_window=1025, below_retained=.5)
                report = stereo_loss_bands(self.wav, saved, expected_result_id=saved["resultId"],
                                           interval_index=0, splits_hz=[rate/4], include_mono=True)
                mid = 1/(4*scale**2*rate)
                for band, weight in zip(report["bands"], (511, 513)):
                    self.assertTrue(math.isclose(band["monoFoldDown"]["monoEnergy"],
                                                 mid*weight/1024, rel_tol=1e-13))
                total = report["monoFoldDown"]
                self.assertEqual(total["status"], "measured")
                self.assertTrue(math.isclose(total["monoEnergy"], mid, rel_tol=1e-13))
                for key in ("retained", "changeDb"):
                    self.assertTrue(math.isclose(total[key], saved["summary"]["monoFoldDown"][key],
                                                 rel_tol=1e-13))

    def test_band_invalid_mono_option(self):
        with patch("stereo_selection._snapshot", side_effect=AssertionError):
            for invalid in (0, 1, None, "true"):
                with self.assertRaises(ValueError):
                    stereo_loss_bands(self.wav, {}, expected_result_id="", interval_index=0,
                                      include_mono=invalid)

    def test_band_impulse_and_rejections(self):
        with wave.open(str(self.wav), "wb") as w:
            w.setparams((2, 2, 44100, 0, "NONE", ""))
            w.writeframes(bytes(4096)+struct.pack("<hh", 16384, -16384))
        saved = measure_stereo_selection(self.wav, frames_per_window=1025, below_retained=.5)
        def bands(edges, index=0, pin=saved["resultId"]):
            return stereo_loss_bands(self.wav, saved, expected_result_id=pin, interval_index=index,
                                     splits_hz=edges)
        report = bands([11025])
        self.assertEqual(report["paddedFrames"], 1023)
        for band, weight in zip(report["bands"], (511, 513)):
            self.assertAlmostEqual(band["lostEnergy"], .25*weight/(1024*44100), places=17)
        for edges in ([], [0], [22050], [24000], [True], [math.nan], [1, 2], [300, 200],
                      [100, 100], [100]*33, None):
            with self.assertRaises(ValueError):
                bands(edges)
        with self.assertRaises(ValueError):
            bands([250], index=1)
        with self.assertRaises(ValueError):
            bands([250], pin="wrong")
        self.loss_fixture(44100, 2)
        with self.assertRaises(ValueError):
            bands([250])

    def test_rank_duration_ties_and_refilter(self):
        # Short full cancellation loses less than a longer, partially retained run.
        pairs = [(2, -2), (2, 2), (3, -1), (3, -1), (2, 2), (2, -2)]
        with wave.open(str(self.wav), "wb") as w:
            w.setparams((2, 2, 48000, 0, "NONE", ""))
            w.writeframes(b"".join(struct.pack("<hh", *p) for p in pairs))
        saved = measure_stereo_selection(self.wav, frames_per_window=1, below_retained=.5)
        pins = dict(expected_result_id=saved["resultId"], current_source_id=saved["sourceId"])
        rows = rank_stereo_intervals(saved, **pins)["ranked"]
        self.assertEqual([r["intervalIndex"] for r in rows], [1, 0, 2])
        self.assertEqual(rows[0]["lostEnergy"], 2*rows[1]["lostEnergy"])
        updated = refilter_stereo_selection(saved, **pins, below_retained=.1)
        with self.assertRaises(ValueError):
            rank_stereo_intervals(updated, **pins)
        pins["expected_result_id"] = updated["resultId"]
        rows = rank_stereo_intervals(updated, **pins)["ranked"]
        self.assertEqual([r["interval"]["frames"] for r in rows], [[0, 1], [5, 6]])
        updated["windows"][0]["sidePowerFraction"] = 0
        with self.assertRaises(ValueError):
            rank_stereo_intervals(updated, **pins)

    def test_rank_disabled_empty_and_stale_source(self):
        self.loss_fixture(48000, 2)
        for threshold in (None, 0):
            result = measure_stereo_selection(self.wav, frames_per_window=2, below_retained=threshold)
            pins = dict(expected_result_id=result["resultId"], current_source_id=result["sourceId"])
            if threshold is None:
                with self.assertRaises(ValueError):
                    rank_stereo_intervals(result, **pins)
            else:
                self.assertEqual(rank_stereo_intervals(result, **pins)["ranked"], [])
                pins["current_source_id"] = "stale"
                with self.assertRaises(ValueError):
                    rank_stereo_intervals(result, **pins)

    def test_batch_matches_singles_from_one_read(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                self.loss_fixture(rate, width)
                result = measure_stereo_selection(self.wav, start=3, end=29, frames_per_window=4,
                                                  below_retained=.5)
                saved = json.loads(json.dumps(result))
                pin = result["resultId"]
                requests = [[2, 7, 40], [0, 21, 2], [1, 0, 0], [2, 7, 40], [2, 0, 0]]
                expected = [audition_stereo_interval(self.wav, saved, expected_result_id=pin,
                                                      interval_index=i, pre_frames=a, post_frames=b)
                            for i, a, b in requests]
                with patch("onset_ms_pcm.bounded", wraps=bounded) as read:
                    pairs = audition_stereo_intervals(self.wav, saved, expected_result_id=pin,
                                                       requests=requests)
                read.assert_called_once_with(self.wav, 64 << 20)
                self.assertEqual(pairs, expected)
                pairs[0]["interval"]["frames"].clear()
                pairs[0]["contextFrames"].clear()
                self.assertEqual(pairs[3], expected[3])
                self.assertEqual(saved, result)

    def test_batch_preflight_and_pcm_budget(self):
        for width in (2, 3):
            self.loss_fixture(48000, width)
            result = measure_stereo_selection(self.wav, start=3, end=29, frames_per_window=4,
                                              below_retained=.5)
            def batch(requests):
                return audition_stereo_intervals(self.wav, result, expected_result_id=result["resultId"],
                                                 requests=requests)
            row = (1, 99, 99)
            limit = 2*26*(2*width+4)
            with patch("stereo_selection._MAX_PAIR_BYTES", limit):
                self.assertEqual(len(batch([row, row])), 2)
            with patch("stereo_selection._pcm_range", side_effect=AssertionError):
                with patch("stereo_selection._MAX_PAIR_BYTES", limit-1), self.assertRaises(ValueError):
                    batch([row, row])
                for invalid in ([], None, [row]*4097, [row, (0, 1)], [row, (3, 0, 0)],
                                [row, (True, 0, 0)], [row, (0, 0, -1)], [row, "abc"]):
                    with self.assertRaises(ValueError):
                        batch(invalid)

    def test_invalid_context_before_file_access(self):
        with patch("stereo_selection._snapshot", side_effect=AssertionError):
            for key in ("pre_frames", "post_frames"):
                for value in (-1, 1.0, True, "1", None):
                    with self.assertRaises(ValueError):
                        audition_stereo_interval(self.wav, {}, expected_result_id="", interval_index=0,
                                                 **{key: value})

    def test_interval_requires_current_selection_and_wav(self):
        self.loss_fixture(48000, 2)
        def extract(saved, pin, index):
            return audition_stereo_interval(self.wav, saved, expected_result_id=pin, interval_index=index)
        for threshold in (None, 0, .5):
            result = measure_stereo_selection(self.wav, start=3, end=29, frames_per_window=4,
                                              below_retained=threshold)
            pin = result["resultId"]
            if threshold != .5:
                with self.assertRaises(ValueError):
                    extract(result, pin, 0)
        for index in (-1, True, 3, 1.0):
            with self.assertRaises(ValueError):
                extract(result, pin, index)
        with self.assertRaises(ValueError):
            extract(result, "wrong", 0)
        altered = json.loads(json.dumps(result))
        altered["intervals"][0]["frames"][0] += 1
        with self.assertRaises(ValueError):
            extract(altered, pin, 0)
        raw = self.wav.read_bytes()
        self.wav.write_bytes(raw[:-1]+bytes([raw[-1] ^ 1]))
        with self.assertRaises(ValueError):
            extract(result, pin, 0)

    def test_direct_loss_boundaries_and_evidence(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                self.loss_fixture(rate, width)
                options = dict(start=3, end=29, frames_per_window=4)
                original = measure_stereo_selection(self.wav, **options)
                self.assertNotIn("intervals", original)
                with patch("onset_ms_pcm._review", side_effect=AssertionError):
                    result = measure_stereo_selection(self.wav, **options, below_retained=.5)
                self.assertEqual(result["summary"], original["summary"])
                self.assertEqual(result["windows"], original["windows"])
                self.assertNotEqual(result["resultId"], original["resultId"])
                self.assertEqual(result["processedFrames"], [3, 29])
                self.assertEqual([r["frames"] for r in result["intervals"]],
                                 [[3, 11], [15, 19], [23, 29]])
                self.assertEqual([r["windowRange"] for r in result["intervals"]],
                                 [[0, 2], [3, 4], [5, 7]])
                self.assertEqual([r["minWindow"] for r in result["intervals"]], [1, 3, 5])
                for r in result["intervals"]:
                    self.assertIsNone(r["sourceTicks"])
                    self.assertEqual(r["minRetained"], 0)
                self.assertEqual(result["windows"][2]["monoFoldDown"]["status"], "silent")
                self.assertEqual(result["windows"][4]["monoFoldDown"]["retained"], .5)
                self.assertEqual(json.loads(json.dumps(result, allow_nan=False)), result)

    def test_direct_loss_filters_and_empty(self):
        self.loss_fixture(48000, 2)
        options = dict(start=3, end=29, frames_per_window=4, below_retained=.5)
        result = measure_stereo_selection(self.wav, **options, min_duration_ms=.125)
        self.assertEqual(result["minDurationFrames"], 6)
        self.assertEqual([r["frames"] for r in result["intervals"]], [[3, 11], [23, 29]])
        gated = measure_stereo_selection(self.wav, **options, min_duration_ms=.125,
                                        min_input_power=.02)
        self.assertEqual([r["frames"] for r in gated["intervals"]], [[3, 11]])
        empty = measure_stereo_selection(self.wav, start=3, end=3, frames_per_window=4,
                                         below_retained=.5)
        self.assertEqual(empty["intervals"], [])
        self.assertIsNone(empty["summary"])
        none = measure_stereo_selection(self.wav, frames_per_window=1, below_retained=0)
        self.assertEqual(none["intervals"], [])

    def test_direct_loss_tempo_and_marker_parity(self):
        from onset_ms_pcm import review_record
        from onset_ms_markers import marker_mono_loss_intervals, propose_markers
        generate(self.root/"guide", 44100)
        score = self.root/"guide"/"guide.ostf"
        core = json.loads(score.read_bytes())
        core["timeline"]["tempoChanges"].append(dict(at=480, bpm=60))
        score.write_text(json.dumps(core), encoding="utf8")
        for rate in (44100, 48000):
            fixture(self.wav, rate, 3)
            record = review_record(self.wav, 500, 2, start=31, windows=1,
                                   pre_frames=127, post_frames=511)
            proposal = propose_markers(self.wav, record, score, origin=360)
            ids = [proposal["candidates"][0]["id"]]
            options = dict(origin=360, frames_per_window=128, below_retained=.5)
            marker, = marker_mono_loss_intervals(self.wav, record, score, proposal, ids, **options)
            result = measure_stereo_selection(self.wav, start=1952, end=6686, score=score, **options)
            self.assertEqual(result["intervals"], marker["intervals"])
            self.assertEqual(result["windows"], marker["windows"])
            run, = result["intervals"]
            self.assertLess(run["frames"][0], rate/8)
            self.assertGreater(run["frames"][1], rate/8)
            for frame, tick in zip(run["frames"], run["sourceTicks"]):
                sec = Fraction(frame, rate)
                self.assertEqual(Fraction(*map(int, tick)), 360+480*(sec+min(sec, Fraction(1, 8))))

    def test_direct_loss_rejects_invalid_settings_before_io(self):
        with patch("stereo_selection._snapshot") as snapshot:
            for options in (dict(below_retained=.5), dict(min_duration_ms=1),
                            dict(min_input_power=.01), dict(min_input_power=False),
                            dict(frames_per_window=4, below_retained=float("nan")),
                            dict(frames_per_window=4, below_retained=.5, min_duration_ms=-1)):
                with self.assertRaises(ValueError):
                    measure_stereo_selection(self.wav, **options)
            snapshot.assert_not_called()

    def test_refilter_json_and_repeat_without_files(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                self.loss_fixture(rate, width)
                args = dict(start=3, end=29, frames_per_window=4)
                initial = measure_stereo_selection(self.wav, **args)
                saved = json.loads(json.dumps(initial, sort_keys=True, allow_nan=False))
                for settings in (dict(below_retained=.5, min_input_power=.02, min_duration_ms=.125),
                                 dict(below_retained=.75), dict(below_retained=0)):
                    direct = measure_stereo_selection(self.wav, **args, **settings)
                    before = json.dumps(saved)
                    with patch("stereo_selection._snapshot", side_effect=AssertionError), \
                            patch("stereo_selection._stereo_sums", side_effect=AssertionError), \
                            patch("stereo_selection._map_frames", side_effect=AssertionError):
                        changed = refilter_stereo_selection(saved, expected_result_id=saved["resultId"],
                                                            current_source_id=initial["sourceId"], **settings)
                    self.assertEqual(changed, direct)
                    self.assertEqual(json.dumps(saved), before)
                    changed["windows"][0]["monoFoldDown"]["retained"] = 99
                    self.assertEqual(json.dumps(saved), before)
                    saved = direct

    def test_refilter_maps_new_endpoints_across_tempo(self):
        generate(self.root/"guide", 44100)
        score = self.root/"guide"/"guide.ostf"
        core = json.loads(score.read_bytes())
        core["timeline"]["tempoChanges"].append(dict(at=480, bpm=60))
        score.write_text(json.dumps(core), encoding="utf8")
        fixture(self.wav, 44100, 3)
        args = dict(start=1952, end=6686, frames_per_window=128, score=score, origin=360)
        saved = measure_stereo_selection(self.wav, **args, below_retained=0)
        expected = measure_stereo_selection(self.wav, **args, below_retained=.5)
        self.assertEqual(saved["intervals"], [])
        with patch("pathlib.Path.open", side_effect=AssertionError):
            result = refilter_stereo_selection(saved, expected_result_id=saved["resultId"],
                                               current_source_id=saved["sourceId"], below_retained=.5)
        self.assertEqual(result, expected)
        run, = result["intervals"]
        pair = audition_stereo_interval(self.wav, result, expected_result_id=result["resultId"],
                                        interval_index=0)
        self.assertEqual(pair["interval"]["sourceTicks"], run["sourceTicks"])
        padded = audition_stereo_interval(self.wav, result, expected_result_id=result["resultId"],
                                          interval_index=0, pre_frames=17, post_frames=13)
        self.assertEqual(padded["interval"], run)
        ranked = rank_stereo_intervals(result, expected_result_id=result["resultId"],
                                       current_source_id=result["sourceId"])
        self.assertEqual(ranked["ranked"][0]["interval"]["sourceTicks"], run["sourceTicks"])
        self.assertNotEqual(padded["contextFrames"], run["frames"])
        self.assertEqual(run["sourceTicks"], [saved["sourceTicks"][str(f)] for f in run["frames"]])
        run["sourceTicks"][0][0] = "changed"
        self.assertEqual(result["sourceTicks"], saved["sourceTicks"])

    def test_refilter_pins_and_modified_measurements(self):
        self.loss_fixture(48000, 2)
        saved = measure_stereo_selection(self.wav, frames_per_window=4, below_retained=.5)
        pins = dict(expected_result_id=saved["resultId"], current_source_id=saved["sourceId"])
        other = measure_stereo_selection(self.wav, start=1, frames_per_window=4)
        with self.assertRaises(ValueError):
            refilter_stereo_selection(other, **pins, below_retained=.5)
        for key in ("expected_result_id", "current_source_id"):
            with self.assertRaises(ValueError):
                refilter_stereo_selection(saved, **dict(pins, **{key: "stale"}), below_retained=.5)
        for field in ("windows", "intervals", "summary", "processedFrames", "sourceTicks"):
            altered = json.loads(json.dumps(saved))
            if field == "windows":
                altered[field][0]["monoFoldDown"]["retained"] = .123
            else:
                altered[field] = "changed"
            with self.assertRaises(ValueError):
                refilter_stereo_selection(altered, **pins, below_retained=.5)
        for invalid in (None, True, float("nan"), 1.1):
            with self.assertRaises(ValueError):
                refilter_stereo_selection(saved, **pins, below_retained=invalid)

    def test_refilter_empty_and_summary_only(self):
        self.loss_fixture(48000, 2)
        for size in (None, 8):
            saved = measure_stereo_selection(self.wav, start=2, end=2, frames_per_window=size)
            options = dict(expected_result_id=saved["resultId"], current_source_id=saved["sourceId"],
                           below_retained=.5)
            if size is None:
                with self.assertRaises(ValueError):
                    refilter_stereo_selection(saved, **options)
            else:
                result = refilter_stereo_selection(saved, **options)
                self.assertEqual(result["intervals"], [])
                self.assertIsNone(result["summary"])

    def test_invalid_bounds_and_limits(self):
        fixture(self.wav, 48000, 2)
        with patch("stereo_selection._stereo_sums") as read:
            for options in (dict(start=True), dict(start=-1), dict(start=2, end=1), dict(end=10409),
                            dict(frames_per_window=0), dict(frames_per_window=False), dict(origin=0),
                            dict(score=self.wav), dict(end=4097, frames_per_window=1),
                            dict(expected_source_id="old")):
                with self.assertRaises(ValueError):
                    measure_stereo_selection(self.wav, **options)
            read.assert_not_called()
        result = measure_stereo_selection(self.wav, end=4096, frames_per_window=1)
        self.assertEqual(len(result["windows"]), 4096)
