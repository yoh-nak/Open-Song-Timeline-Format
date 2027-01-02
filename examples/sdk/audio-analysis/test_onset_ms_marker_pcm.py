# SPDX-License-Identifier: MIT
import json
import math
from fractions import Fraction
from pathlib import Path
from struct import iter_unpack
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

    def pair(self, rate=48000, width=2):
        x = [0]*2048
        x[1024] = 12345
        raw = b"".join(v.to_bytes(width, "little", signed=True)
                       for g in (-1, -1, 1, -1, -1) for a in x for v in (a, a*g))
        with wave.open(str(self.wav), "wb") as w:
            w.setparams((2, width, rate, 0, "NONE", ""))
            w.writeframes(raw)
        record = review_record(self.wav, 500, 2, windows=1, pre_frames=2048, post_frames=2048)
        proposal = markers.propose_markers(self.wav, record, self.score, origin=360)
        return raw, record, proposal

    def test_waveform_original_frames(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                raw = fixture(self.wav, rate, width)
                record, proposal = self.prepare()
                candidate, = proposal["candidates"]
                result, = markers.marker_waveforms(self.wav, record, self.score, proposal,
                                                   [candidate["id"]], origin=360,
                                                   frames_per_window=4100)
                self.assertEqual(result["marker"], candidate["marker"])
                self.assertEqual(result["audition"], candidate["audition"])
                self.assertEqual(result["sourceId"], proposal["source"]["sourceId"])
                self.assertNotIn("clip", result)
                self.assertEqual(json.loads(json.dumps(result, allow_nan=False)), result)
                self.assertEqual([(w["startFrame"], w["frames"]) for w in result["windows"]],
                                 [(1952, 4100), (6052, 634)])
                for w in result["windows"]:
                    a = w["startFrame"]
                    for ch in range(2):
                        offsets = [(2*i+ch)*width for i in range(a, a+w["frames"])]
                        values = [int.from_bytes(raw[i:i+width], "little", signed=True)
                                  / (1 << (8*width-1)) for i in offsets]
                        for name, value in [("min", min(values)), ("max", max(values))]:
                            self.assertEqual(w[name+"Linear"][ch], value)
                            self.assertEqual(w[name+"Frame"][ch], a+values.index(value))
                        self.assertEqual(w["peakLinear"][ch], max(map(abs, values)))

    def test_waveform_batch_limits_and_ties(self):
        _, record, proposal = self.pair()
        ids = [c["id"] for c in reversed(proposal["candidates"])]

        def summary(size, selected=ids):
            return markers.marker_waveforms(self.wav, record, self.score, proposal, selected,
                                            origin=360, frames_per_window=size)

        with patch.object(markers, "_window") as window:
            for size in (False, 0, -1, 1.5, 2, 2**31):
                with self.assertRaises(ValueError):
                    summary(size)
            with self.assertRaises(ValueError):
                summary(4096, [ids[0], "stale"])
            window.assert_not_called()
        first, second = summary(3)
        self.assertEqual(len(first["windows"])+len(second["windows"]), 4096)
        self.assertEqual(first["windows"][0]["minFrame"], [4096, 4096])
        self.assertEqual(first["windows"][0]["maxFrame"], [4096, 4096])
        self.assertEqual(second["windows"][0]["startFrame"], 0)
        first, second = summary(8192)
        self.assertEqual([first["candidateId"], second["candidateId"]], ids)
        self.assertEqual(first["windows"][0]["maxFrame"], [5120, 5120])
        self.assertEqual(second["windows"][0]["minFrame"], [0, 1024])
        self.assertEqual(second["windows"][0]["maxFrame"], [1024, 5120])

    def test_compare_marker_with_context(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                raw, record, proposal = self.pair(rate, width)
                ids = [c["id"] for c in reversed(proposal["candidates"])]
                args = self.wav, record, self.score, proposal, ids
                with patch.object(markers, "_recheck_snapshot", wraps=markers._recheck_snapshot) as replay, \
                        patch.object(markers, "_stereo_sums", wraps=markers._stereo_sums) as sums:
                    both = markers.aggregate_marker_stereo(
                        *args, origin=360, scope="both", expected_proposal_id=proposal["proposalId"])
                    replay.assert_called_once()
                    self.assertEqual(sum(c.args[2] for c in sums.call_args_list), 10240)
                self.assertEqual(both["audition"], markers.aggregate_marker_stereo(*args, origin=360))
                self.assertEqual(both["marker"], markers.aggregate_marker_stereo(
                    *args, origin=360, scope="marker"))
                self.assertEqual(both["marker"]["aggregation"], "marker-union")
                self.assertEqual(both["audition"]["aggregation"], "audition-union")
                self.check_aggregate(both["marker"], raw, width, [(0, 4096), (6144, 10240)], proposal)
                self.check_aggregate(both["audition"], raw, width, [(0, 10240)], proposal)
                self.assertEqual(both["marker"]["correlation"], -1)
                self.assertAlmostEqual(both["audition"]["correlation"], -3/5)

    def test_compare_separated_and_equal_spans(self):
        raw, _, _ = self.pair()
        for pre, post in [(0, 0), (201, 101)]:
            record = review_record(self.wav, 500, 2, windows=1, pre_frames=pre, post_frames=post)
            proposal = markers.propose_markers(self.wav, record, self.score, origin=360)
            ids = [c["id"] for c in proposal["candidates"]]
            both = markers.aggregate_marker_stereo(self.wav, record, self.score, proposal,
                                                    ids, origin=360, scope="both")
            self.check_aggregate(both["marker"], raw, 2, [(0, 4096), (6144, 10240)], proposal)
            self.check_aggregate(both["audition"], raw, 2,
                                 [(0, 4096+post), (6144-pre, 10240)], proposal)
            if pre == post == 0:
                self.assertEqual(both["marker"], dict(both["audition"], aggregation="marker-union"))

    def test_compare_nonzero_start_and_invalid_requests(self):
        raw = fixture(self.wav, 44100, 3)
        record, proposal = self.prepare()
        args = self.wav, record, self.score, proposal, [proposal["candidates"][0]["id"]]
        both = markers.aggregate_marker_stereo(*args, origin=360, scope="both")
        self.check_aggregate(both["marker"], raw, 3, [(2079, 6175)], proposal)
        self.check_aggregate(both["audition"], raw, 3, [(1952, 6686)], proposal)
        with patch.object(markers, "_stereo_sums") as read:
            for invalid in (None, False, "markers", "context"):
                with self.assertRaises(ValueError):
                    markers.aggregate_marker_stereo(*args, origin=360, scope=invalid)
            with self.assertRaises(ValueError):
                markers.aggregate_marker_stereo(*args, origin=361, scope="both")
            read.assert_not_called()

    def test_aggregate_overlap_and_order(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                raw, record, proposal = self.pair(rate, width)
                ids = [c["id"] for c in reversed(proposal["candidates"])]
                args = self.wav, record, self.score, proposal
                with patch.object(markers, "_recheck_snapshot", wraps=markers._recheck_snapshot) as replay:
                    total = markers.aggregate_marker_stereo(
                        *args, ids, origin=360, expected_proposal_id=proposal["proposalId"])
                    replay.assert_called_once()
                self.assertEqual(total["candidateIds"], ids)
                forward = markers.aggregate_marker_stereo(*args, ids[::-1], origin=360)
                self.assertEqual(total, dict(forward, candidateIds=ids))
                self.assertEqual(total["frames"], 10240)
                self.assertEqual(total["ranges"][0]["frames"], [0, 10240])
                self.assertAlmostEqual(total["correlation"], -3/5)
                self.assertAlmostEqual(total["sidePowerFraction"], 4/5)
                self.check_aggregate(total, raw, width, [(0, 10240)], proposal)

    def check_aggregate(self, total, raw, width, spans, proposal):
        self.assertEqual(total["frames"], sum(b-a for a, b in spans))
        self.assertEqual([r["frames"] for r in total["ranges"]], [list(s) for s in spans])
        for r in total["ranges"]:
            self.assertEqual(r["sourceTicks"], [proposal["sourceTicks"][str(f)] for f in r["frames"]])
        self.assertEqual(json.loads(json.dumps(total, allow_nan=False)), total)
        data = b"".join(raw[a*2*width:b*2*width] for a, b in spans)
        values = [int.from_bytes(data[i:i+width], "little", signed=True)/(1 << (8*width-1))
                  for i in range(0, len(data), width)]
        left, right = values[::2], values[1::2]
        mid = [(l+r)/2 for l, r in zip(left, right)]
        side = [(l-r)/2 for l, r in zip(left, right)]
        for key, samples in zip(("leftRms", "rightRms", "midRms", "sideRms"),
                                (left, right, mid, side)):
            self.assertAlmostEqual(total[key], math.sqrt(math.fsum(x*x for x in samples)/len(samples)))
        cross = math.fsum(l*r for l, r in zip(left, right))
        self.assertAlmostEqual(total["correlation"], cross/(len(left)*total["leftRms"]*total["rightRms"]))
        self.assertAlmostEqual(total["sidePowerFraction"],
                               total["sideRms"]**2/(total["midRms"]**2+total["sideRms"]**2))

    def test_aggregate_gap_touch_and_containment(self):
        raw, _, _ = self.pair()
        # The in-phase impulse at 5120 is excluded only in the first case.
        for pre, post, spans in [(200, 101, [(0, 4197), (5944, 10240)]),
                                 (1024, 1024, [(0, 10240)]),
                                 (10240, 10240, [(0, 10240)])]:
            record = review_record(self.wav, 500, 2, windows=1, pre_frames=pre, post_frames=post)
            proposal = markers.propose_markers(self.wav, record, self.score, origin=360)
            ids = [c["id"] for c in proposal["candidates"]]
            self.assertEqual(len(ids), 2)
            total = markers.aggregate_marker_stereo(self.wav, record, self.score, proposal, ids,
                                                     origin=360)
            self.check_aggregate(total, raw, 2, spans, proposal)

    def test_aggregate_weights_disjoint_audio_by_energy(self):
        raw, _, _ = self.pair()
        data = bytearray(raw)
        # A quiet second alert and a strong in-phase pulse inside the first context.
        for frame, left, right in [(4200, 26000, 26000), (7168, 1600, -1600),
                                   (9216, 1600, -1600)]:
            data[4*frame:4*frame+4] = b"".join(v.to_bytes(2, "little", signed=True)
                                               for v in (left, right))
        with wave.open(str(self.wav), "wb") as w:
            w.setparams((2, 2, 48000, 0, "NONE", ""))
            w.writeframes(data)
        record = review_record(self.wav, 500, 2, windows=1, pre_frames=200, post_frames=201)
        proposal = markers.propose_markers(self.wav, record, self.score, origin=360)
        ids = [c["id"] for c in proposal["candidates"]]
        total = markers.aggregate_marker_stereo(self.wav, record, self.score, proposal, ids, origin=360)
        self.check_aggregate(total, data, 2, [(0, 4297), (5944, 10240)], proposal)
        self.assertGreater(total["correlation"], 0)

    def test_aggregate_subset_and_invalid_selection(self):
        raw, record, proposal = self.pair()
        args = self.wav, record, self.score, proposal
        a, b = [c["id"] for c in proposal["candidates"]]
        single = markers.aggregate_marker_stereo(*args, [b], origin=360)
        self.check_aggregate(single, raw, 2, [(4096, 10240)], proposal)
        with patch.object(markers, "_stereo_sums") as read:
            for ids in ([], [a, a], [a, "stale"]):
                with self.assertRaises(ValueError):
                    markers.aggregate_marker_stereo(*args, ids, origin=360)
            with self.assertRaises(ValueError):
                markers.aggregate_marker_stereo(*args, [a, b], origin=361)
            with self.assertRaises(ValueError):
                markers.aggregate_marker_stereo(*args, [a, b], origin=360, expected_proposal_id="old")
            read.assert_not_called()

    def loss_selection(self, rate=48000, width=2, size=256, threshold=.5):
        raw, record, proposal = self.pair(rate, width)
        ids = [c["id"] for c in reversed(proposal["candidates"])]
        saved = markers.prepare_mono_loss_review(
            self.wav, record, self.score, proposal, ids, origin=360, frames_per_window=size)
        options = dict(expected_cache_id=saved["cacheId"], current_proposal_id=proposal["proposalId"],
                       below_retained=threshold)
        row = markers.refilter_mono_loss(saved, **options, intervals_only=True)[0]
        return raw, (self.wav, saved, row, row["intervals"][-1]), options

    def test_mono_preview_power_and_sync(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                raw, args, options = self.loss_selection(rate, width, size=4000, threshold=.6)
                budget = 6144*(2*width+4)
                with patch.object(markers, "_snapshot", wraps=markers._snapshot) as snapshot:
                    result = markers.audition_mono_loss(*args, **options, include_mono=True,
                                                        max_pcm_bytes=budget)
                    snapshot.assert_called_once()
                preview = result.pop("monoClip")
                self.assertEqual(result, markers.audition_mono_loss(*args, **options))
                clip = result["clip"]
                for key in ("frames", "sampleRate", "sourceId"):
                    self.assertEqual(preview[key], clip[key])
                self.assertEqual(preview["sampleFormat"], "float32le")
                self.assertEqual(preview["layout"], ["M"])
                self.assertEqual(preview["method"], "half-sum/1")
                self.assertEqual(preview["sampleBits"], 32)
                self.assertEqual(len(clip["pcm"])+len(preview["pcm"]), budget)
                samples = [x for x, in iter_unpack("<f", preview["pcm"])]
                self.assertEqual(len(samples), 6144)
                self.assertEqual(clip["pcm"], raw[4096*2*width:10240*2*width])
                self.assertEqual(samples[1024], 12345/(1 << (width*8-1)))
                self.assertEqual(sum(x != 0 for x in samples), 1)
                for window in result["windows"]:
                    start = window["startFrame"]-4096
                    part = samples[start:start+window["frames"]]
                    self.assertEqual(len(part), window["frames"])
                    power = math.fsum(x*x for x in part)/len(part)
                    self.assertEqual(power, window["monoFoldDown"]["monoPower"])
                with patch.object(markers, "_pcm_range") as extract:
                    with self.assertRaisesRegex(ValueError, "byte limit"):
                        markers.audition_mono_loss(*args, **options, include_mono=True,
                                                   max_pcm_bytes=budget-1)
                    extract.assert_not_called()

    def test_mono_preview_half_lsb_and_cancellation(self):
        for width in (2, 3):
            raw = bytearray(fixture(self.wav, 48000, width))
            top = (1 << (width*8-1))-1
            pairs = [(top, 1-top), (-top, top-1), (top, -top), (0, 0)]*4
            payload = b"".join(x.to_bytes(width, "little", signed=True)
                               for pair in pairs for x in pair)
            pos = 1952*2*width
            raw[pos:pos+len(payload)] = payload
            with wave.open(str(self.wav), "wb") as w:
                w.setparams((2, width, 48000, 0, "NONE", ""))
                w.writeframes(raw)
            record, proposal = self.prepare()
            ids = [proposal["candidates"][0]["id"]]
            saved = markers.prepare_mono_loss_review(self.wav, record, self.score, proposal,
                                                     ids, origin=360, frames_per_window=16)
            options = dict(expected_cache_id=saved["cacheId"],
                           current_proposal_id=proposal["proposalId"], below_retained=.5)
            row, = markers.refilter_mono_loss(saved, **options, intervals_only=True)
            detail = markers.audition_mono_loss(self.wav, saved, row, row["intervals"][0],
                                                **options, include_mono=True)
            self.assertEqual(detail["clip"]["pcm"], payload)
            values = [x for x, in iter_unpack("<f", detail["monoClip"]["pcm"])]
            tiny = 2**(-8*width)
            self.assertEqual(values, [tiny, -tiny, 0., 0.]*4)
            self.assertEqual(detail["windows"][0]["monoFoldDown"]["monoPower"], tiny*tiny/2)

    def test_mono_preview_opt_in(self):
        _, args, options = self.loss_selection()
        with patch.object(markers, "_snapshot") as snapshot:
            for invalid in (0, 1, None, "true"):
                with self.assertRaises(ValueError):
                    markers.audition_mono_loss(*args, **options, include_mono=invalid)
            snapshot.assert_not_called()
        self.assertNotIn("monoClip", markers.audition_mono_loss(*args, **options, include_mono=False))
        detail = markers.audition_mono_loss(*args, **options, include_mono=True)
        self.assertNotEqual(detail["clip"]["pcm"], bytes(1024))
        self.assertEqual(detail["monoClip"]["pcm"], bytes(1024))

    def test_audition_mono_loss_exact_pcm(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                raw, args, options = self.loss_selection(rate, width)
                size = 256*2*width
                with patch.object(markers, "_recheck_snapshot", side_effect=AssertionError), \
                        patch.object(markers, "_snapshot", wraps=markers._snapshot) as snapshot:
                    result = markers.audition_mono_loss(*args, **options, max_pcm_bytes=size)
                    snapshot.assert_called_once()
                clip = result.pop("clip")
                self.assertEqual(result, markers.mono_loss_evidence(*args[1:], **options))
                self.assertEqual(clip["sourceId"], result["sourceId"])
                self.assertEqual(clip["frames"], [9216, 9472])
                self.assertEqual(clip["layout"], ["L", "R"])
                self.assertEqual(clip["sampleBits"], 8*width)
                self.assertEqual(clip["sampleRate"], rate)
                self.assertEqual(clip["pcm"], raw[9216*2*width:9472*2*width])
                self.assertNotEqual(clip["pcm"], bytes(size))
                with self.assertRaisesRegex(ValueError, "byte limit"):
                    markers.audition_mono_loss(*args, **options, max_pcm_bytes=size-1)

    def test_audition_mono_loss_tail_and_multiple_windows(self):
        for threshold, start in ((.5, 8096), (.6, 4096)):
            raw, args, options = self.loss_selection(size=4000, threshold=threshold)
            result = markers.audition_mono_loss(*args, **options)
            self.assertEqual(result["clip"]["frames"], [start, 10240])
            self.assertEqual(result["clip"]["pcm"], raw[start*4:10240*4])
            self.assertEqual(result["windows"][-1]["frames"], 2144)

    def test_audition_mono_loss_rejects_stale_selection(self):
        _, args, options = self.loss_selection()
        with patch.object(markers, "_snapshot") as snapshot:
            for limit in (False, 0, 2.5, (64 << 20)+1):
                with self.assertRaises(ValueError):
                    markers.audition_mono_loss(*args, **options, max_pcm_bytes=limit)
            for change in (dict(current_proposal_id="old"), dict(expected_cache_id="old"),
                           dict(below_retained=.4)):
                with self.assertRaises(ValueError):
                    markers.audition_mono_loss(*args, **dict(options, **change))
            with self.assertRaises(ValueError):
                markers.audition_mono_loss(*args[:3], dict(args[3], frames=[0, 10240]), **options)
            snapshot.assert_not_called()
        data = bytearray(self.wav.read_bytes())
        data[-1] ^= 1  # outside the requested interval, same format and length
        self.wav.write_bytes(data)
        with patch.object(markers, "_pcm_range") as extract:
            with self.assertRaisesRegex(ValueError, "WAV does not match"):
                markers.audition_mono_loss(*args, **options)
            extract.assert_not_called()

    def test_audition_mono_loss_replacement_after_validation(self):
        raw, args, options = self.loss_selection()
        original = markers._pcm_range

        def replace(*params):
            fixture(self.wav, 44100, 3)
            return original(*params)

        with patch.object(markers, "_pcm_range", replace):
            clip = markers.audition_mono_loss(*args, **options)["clip"]
        self.assertEqual(clip["pcm"], raw[9216*4:9472*4])
        with self.assertRaises(ValueError):
            markers.audition_mono_loss(*args, **options)

    def test_mono_loss_evidence_order_and_isolation(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                _, record, proposal = self.pair(rate, width)
                ids = [c["id"] for c in proposal["candidates"]]
                saved = markers.prepare_mono_loss_review(
                    self.wav, record, self.score, proposal, ids, origin=360, frames_per_window=256)
                options = dict(expected_cache_id=saved["cacheId"], current_proposal_id=proposal["proposalId"],
                               below_retained=.5, min_input_power=1e-12, min_duration_ms=1)
                rows = markers.refilter_mono_loss(saved, **options, intervals_only=True)
                before = json.dumps([saved, rows], sort_keys=True)
                for row in reversed(rows):
                    source = saved["views"][ids.index(row["candidateId"])]
                    run = json.loads(json.dumps(row["intervals"][-1], sort_keys=True))
                    with patch.object(markers, "_snapshot", side_effect=AssertionError), \
                            patch.object(markers, "_read_pcm_blocks", side_effect=AssertionError):
                        detail = markers.mono_loss_evidence(saved, row, run, **options)
                    first, stop = run["windowRange"]
                    self.assertGreater(first, 0)
                    self.assertEqual(detail["windows"], source["windows"][first:stop])
                    self.assertEqual(detail["interval"], run)
                    self.assertEqual(detail["candidateId"], source["candidateId"])
                    self.assertEqual(detail["cacheId"], saved["cacheId"])
                    self.assertNotIn("intervals", detail)
                    self.assertEqual(detail["windowCount"], 24)
                    self.assertEqual(detail["minWindowOffset"], 0)
                    self.assertEqual(json.loads(json.dumps(detail, allow_nan=False)), detail)
                    detail["windows"][0]["monoFoldDown"]["status"] = "changed"
                    detail["interval"]["frames"][0] = -1
                    self.assertEqual(json.dumps([saved, rows], sort_keys=True), before)

    def test_mono_loss_evidence_multiple_windows_and_tail(self):
        _, record, proposal = self.pair()
        args = self.wav, record, self.score, proposal, [proposal["candidates"][1]["id"]]
        saved = markers.prepare_mono_loss_review(*args, origin=360, frames_per_window=4000)
        options = dict(expected_cache_id=saved["cacheId"], current_proposal_id=proposal["proposalId"],
                       below_retained=.6)
        row, = markers.refilter_mono_loss(saved, **options, intervals_only=True)
        run, = row["intervals"]
        result = markers.mono_loss_evidence(saved, row, run, **options)
        self.assertEqual([w["frames"] for w in result["windows"]], [4000, 2144])
        self.assertEqual(result["minWindowOffset"], 1)
        self.assertEqual(result["windows"][1]["monoFoldDown"]["retained"], run["minRetained"])

    def test_mono_loss_evidence_rejects_changed_references(self):
        _, record, proposal = self.pair()
        ids = [c["id"] for c in proposal["candidates"]]
        saved = markers.prepare_mono_loss_review(
            self.wav, record, self.score, proposal, ids, origin=360, frames_per_window=256)
        options = dict(expected_cache_id=saved["cacheId"], current_proposal_id=proposal["proposalId"],
                       below_retained=.5)
        a, b = markers.refilter_mono_loss(saved, **options, intervals_only=True)
        run = a["intervals"][0]
        for bad in (dict(run, windowRange=[-1, 24]), dict(run, frames=[0, 1]),
                    dict(run, minWindow=False), dict(run, minRetained=.1),
                    dict(run, sourceTicks=[]), b["intervals"][0], None):
            with self.assertRaises(ValueError):
                markers.mono_loss_evidence(saved, a, bad, **options)
        for row in (dict(a, candidateId=b["candidateId"]), dict(a, cacheId="stale"),
                    dict(a, intervals=[run]), dict(a, windowCount=1), {}):
            with self.assertRaises(ValueError):
                markers.mono_loss_evidence(saved, row, run, **options)
        for change in (dict(current_proposal_id="old"), dict(expected_cache_id="old"),
                       dict(below_retained=.4), dict(min_duration_ms=1), dict(min_input_power=.5)):
            with self.assertRaises(ValueError):
                markers.mono_loss_evidence(saved, a, run, **dict(options, **change))
        saved["views"][0]["windows"][0]["frames"] += 1
        with self.assertRaises(ValueError):
            markers.mono_loss_evidence(saved, a, run, **options)

    def test_refilter_intervals_only_preserves_evidence(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                _, record, proposal = self.pair(rate, width)
                ids = [c["id"] for c in reversed(proposal["candidates"])]
                saved = markers.prepare_mono_loss_review(
                    self.wav, record, self.score, proposal, ids, origin=360, frames_per_window=256)
                before = json.dumps(saved, allow_nan=False)
                options = dict(expected_cache_id=saved["cacheId"], current_proposal_id=proposal["proposalId"],
                               below_retained=.5, min_input_power=1e-12, min_duration_ms=1)
                full = markers.refilter_mono_loss(saved, **options)
                with patch.object(markers, "_snapshot", side_effect=AssertionError):
                    short = markers.refilter_mono_loss(saved, **options, intervals_only=True)
                self.assertEqual([v["candidateId"] for v in short], ids)
                self.assertEqual(json.loads(json.dumps(short, allow_nan=False)), short)
                self.assertLess(len(json.dumps(short)), len(json.dumps(full)))
                for row, original, source in zip(short, full, saved["views"], strict=True):
                    self.assertEqual(row["cacheId"], saved["cacheId"])
                    self.assertEqual(row["windowCount"], 24)
                    self.assertNotIn("windows", row)
                    self.assertEqual(len(row["intervals"]), 2)
                    self.assertEqual({k: v for k, v in row.items() if k not in ("cacheId", "windowCount")},
                                     {k: v for k, v in original.items() if k != "windows"})
                    for run in row["intervals"]:
                        a, b = run["windowRange"]
                        first, last = source["windows"][a], source["windows"][b-1]
                        self.assertEqual(run["frames"], [first["startFrame"], last["startFrame"]+last["frames"]])
                        self.assertEqual(run["sourceTicks"], [saved["sourceTicks"][str(f)] for f in run["frames"]])
                        self.assertEqual(source["windows"][run["minWindow"]]["monoFoldDown"]["retained"],
                                         run["minRetained"])
                short[0]["intervals"][0]["sourceTicks"][0][0] = "changed"
                self.assertEqual(json.dumps(saved, allow_nan=False), before)

    def test_refilter_intervals_only_empty_and_invalid(self):
        _, record, proposal = self.pair()
        saved = markers.prepare_mono_loss_review(self.wav, record, self.score, proposal,
                                                [proposal["candidates"][1]["id"]],
                                                origin=360, frames_per_window=4000)
        options = dict(expected_cache_id=saved["cacheId"], current_proposal_id=proposal["proposalId"],
                       below_retained=.5, min_duration_ms=45)
        self.assertEqual(markers.refilter_mono_loss(saved, **options),
                         markers.refilter_mono_loss(saved, **options, intervals_only=False))
        empty, = markers.refilter_mono_loss(saved, **options, intervals_only=True)
        self.assertEqual(empty["intervals"], [])
        self.assertEqual(empty["windowCount"], 2)
        for bad in (1, "yes", None):
            with self.assertRaises(ValueError):
                markers.refilter_mono_loss(saved, **options, intervals_only=bad)
        with self.assertRaises(ValueError):
            markers.refilter_mono_loss(saved, intervals_only=True,
                                       **dict(options, current_proposal_id="stale"))
        saved["views"][0]["windows"][0]["monoFoldDown"]["retained"] = 0
        with self.assertRaises(ValueError):
            markers.refilter_mono_loss(saved, **options, intervals_only=True)

    def test_refilter_matches_fresh_without_io(self):
        core = json.loads(self.score.read_bytes())
        core["timeline"]["tempoChanges"].append(dict(at=480, bpm=60))
        self.score.write_text(json.dumps(core), encoding="utf8")
        for rate in (44100, 48000):
            for width in (2, 3):
                _, record, proposal = self.pair(rate, width)
                ids = [c["id"] for c in reversed(proposal["candidates"])]
                args = self.wav, record, self.score, proposal, ids
                with patch.object(markers, "_recheck_snapshot", wraps=markers._recheck_snapshot) as replay:
                    cache = markers.prepare_mono_loss_review(
                        *args, origin=360, frames_per_window=4000,
                        expected_proposal_id=proposal["proposalId"])
                    replay.assert_called_once()
                saved = json.loads(json.dumps(cache, sort_keys=True, allow_nan=False))
                for settings in (dict(below_retained=0), dict(below_retained=.5, min_duration_ms=45),
                                 dict(below_retained=1, min_input_power=1e-12)):
                    direct = markers.marker_mono_loss_intervals(
                        *args, origin=360, frames_per_window=4000, **settings)
                    with patch("builtins.open", side_effect=AssertionError), \
                            patch.object(markers, "_snapshot", side_effect=AssertionError), \
                            patch.object(markers, "_read_pcm_blocks", side_effect=AssertionError), \
                            patch.object(markers, "read_core_source_tick_positions", side_effect=AssertionError):
                        result = markers.refilter_mono_loss(
                            saved, expected_cache_id=cache["cacheId"],
                            current_proposal_id=proposal["proposalId"], **settings)
                    self.assertEqual(result, direct)
                    result[0]["windows"][0]["monoFoldDown"]["retained"] = 99
                    if result[0]["intervals"]:
                        result[0]["intervals"][0]["sourceTicks"][0][0] = "changed"
                    self.assertEqual(saved, cache)

    def test_refilter_rejects_stale_or_modified_snapshot(self):
        _, record, proposal = self.pair()
        ids = [c["id"] for c in proposal["candidates"]]
        args = self.wav, record, self.score, proposal
        cache = markers.prepare_mono_loss_review(*args, ids, origin=360, frames_per_window=2000)
        moved = markers.propose_markers(self.wav, record, self.score, origin=361)
        pins = dict(expected_cache_id=cache["cacheId"], current_proposal_id=proposal["proposalId"])
        with self.assertRaises(ValueError):
            markers.refilter_mono_loss(cache, below_retained=1,
                                       **dict(pins, current_proposal_id=moved["proposalId"]))
        with self.assertRaises(ValueError):
            markers.refilter_mono_loss(cache, below_retained=1, min_duration_ms=-1, **pins)
        for change in ("power", "tick", "order", "id"):
            saved = json.loads(json.dumps(cache))
            if change == "power":
                saved["views"][0]["windows"][0]["monoFoldDown"]["retained"] = .2
            elif change == "tick":
                saved["sourceTicks"]["2000"][0] = "0"
            elif change == "order":
                saved["views"].reverse()
            else:
                saved["cacheId"] = "wrong"
            with self.assertRaises(ValueError):
                markers.refilter_mono_loss(saved, below_retained=.5, **pins)
        other = markers.prepare_mono_loss_review(*args, ids, origin=360, frames_per_window=4000)
        with self.assertRaises(ValueError):
            markers.refilter_mono_loss(other, below_retained=1, **pins)

    def test_loss_power_floor_splits_before_duration(self):
        raw = bytearray(fixture(self.wav, 48000, 2))
        # At the floor, below, above for two windows, silence, then at the floor.
        levels = [4096, 4095, 4097, 4097, 0, 4096, 0]
        payload = b"".join(v.to_bytes(2, "little", signed=True)
                           for x in levels for _ in range(16) for v in (x, -x))
        raw[1952*4:1952*4+len(payload)] = payload
        with wave.open(str(self.wav), "wb") as w:
            w.setparams((2, 2, 48000, 0, "NONE", ""))
            w.writeframes(raw)
        record, proposal = self.prepare()
        args = self.wav, record, self.score, proposal, [proposal["candidates"][0]["id"]]

        def measure(**options):
            view, = markers.marker_mono_loss_intervals(*args, origin=360, frames_per_window=16,
                                                       below_retained=.5, **options)
            return view

        default = measure()
        self.assertEqual(default, measure(min_input_power=0, min_duration_ms=0))
        self.assertNotIn("minDurationFrames", default)
        self.assertEqual(default["intervals"][0]["frames"], [1952, 2016])
        floor = (4096/32768)**2
        gated = measure(min_input_power=floor)
        self.assertEqual(gated["minInputPower"], floor)
        self.assertEqual(gated["windows"], default["windows"])
        self.assertEqual([r["frames"] for r in gated["intervals"][:3]],
                         [[1952, 1968], [1984, 2016], [2032, 2048]])
        kept = measure(min_input_power=floor, min_duration_ms=.5)
        self.assertEqual(kept["minDurationFrames"], 24)
        self.assertEqual(kept["intervals"][0], gated["intervals"][1])
        self.assertEqual(kept["intervals"][0]["windowRange"], [2, 4])
        self.assertEqual(kept["intervals"][0]["minWindow"], 2)
        self.assertFalse(any(i["frames"][0] == 2032 for i in kept["intervals"]))

    def test_loss_duration_counts_actual_tail_at_source_rate(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                _, record, proposal = self.pair(rate, width)
                args = self.wav, record, self.score, proposal, [proposal["candidates"][1]["id"]]
                view, = markers.marker_mono_loss_intervals(
                    *args, origin=360, frames_per_window=4000, below_retained=.5,
                    min_input_power=1e-12, min_duration_ms=45)
                self.assertEqual(view["minDurationMs"], 45)
                self.assertEqual(view["minDurationFrames"], 1985 if rate == 44100 else 2160)
                self.assertEqual([r["frames"] for r in view["intervals"]],
                                 [[8096, 10240]] if rate == 44100 else [])
                self.assertEqual(view["windows"][-1]["frames"], 2144)

    def test_loss_duration_inclusive_boundary(self):
        _, record, proposal = self.pair()
        args = self.wav, record, self.score, proposal, [proposal["candidates"][0]["id"]]
        for duration, expected in [(80, [[0, 3840]]), (80.001, [])]:
            view, = markers.marker_mono_loss_intervals(
                *args, origin=360, frames_per_window=1920, below_retained=.5,
                min_duration_ms=duration)
            self.assertEqual([r["frames"] for r in view["intervals"]], expected)

    def test_loss_invalid_filters_before_replay(self):
        with patch.object(markers, "_snapshot") as snapshot:
            for name, high in (("min_input_power", 1.01), ("min_duration_ms", 2**31)):
                for invalid in (high, -1, False, None, float("nan"), float("inf"), "1"):
                    with self.assertRaises(ValueError):
                        markers.marker_mono_loss_intervals(
                            self.wav, {}, self.score, {}, ["id"], origin=360,
                            frames_per_window=512, below_retained=.5, **{name: invalid})
            snapshot.assert_not_called()

    def test_loss_silence_threshold_and_earliest_minimum(self):
        raw = bytearray(fixture(self.wav, 48000, 3))
        # Retention: 0.1, 0, 0, silence, 0, 0.5, 0, 1.
        cases = [(3000, -1500), (3000, -3000), (3000, -3000), (0, 0),
                 (3000, -3000), (3000, 0), (3000, -3000), (3000, 3000)]
        payload = b"".join(x.to_bytes(3, "little", signed=True)
                           for pair in cases for _ in range(12) for x in pair)
        raw[1952*6:1952*6+len(payload)] = payload
        with wave.open(str(self.wav), "wb") as w:
            w.setparams((2, 3, 48000, 0, "NONE", ""))
            w.writeframes(raw)
        record, proposal = self.prepare()
        args = self.wav, record, self.score, proposal, [proposal["candidates"][0]["id"]]
        view, = markers.marker_mono_loss_intervals(*args, origin=360, frames_per_window=12,
                                                   below_retained=.5)
        intervals = view["intervals"]
        self.assertEqual([i["frames"] for i in intervals[:3]],
                         [[1952, 1988], [2000, 2012], [2024, 2036]])
        self.assertEqual(intervals[0]["windowRange"], [0, 3])
        self.assertEqual(intervals[0]["minWindow"], 1)
        self.assertEqual(intervals[0]["minRetained"], 0)
        self.assertEqual(view["windows"][3]["monoFoldDown"]["status"], "silent")
        self.assertEqual(view["windows"][5]["monoFoldDown"]["retained"], .5)
        empty, = markers.marker_mono_loss_intervals(*args, origin=360, frames_per_window=12,
                                                    below_retained=0)
        self.assertEqual(empty["intervals"], [])

    def test_loss_ranges_and_tempo(self):
        core = json.loads(self.score.read_bytes())
        core["timeline"]["tempoChanges"].append(dict(at=480, bpm=60))
        self.score.write_text(json.dumps(core), encoding="utf8")
        for rate in (44100, 48000):
            for width in (2, 3):
                raw, record, proposal = self.pair(rate, width)
                ids = [c["id"] for c in reversed(proposal["candidates"])]
                with patch.object(markers, "_recheck_snapshot", wraps=markers._recheck_snapshot) as replay:
                    views = markers.marker_mono_loss_intervals(
                        self.wav, record, self.score, proposal, ids, origin=360,
                        frames_per_window=2000, below_retained=1,
                        expected_proposal_id=proposal["proposalId"])
                    replay.assert_called_once()
                self.assertEqual([v["candidateId"] for v in views], ids)
                self.assertEqual(json.loads(json.dumps(views, allow_nan=False)), views)
                for view, span in zip(views, [[6096, 10096], [0, 4000]]):
                    interval, = view["intervals"]
                    self.assertEqual(interval["frames"], span)
                    for frame, tick in zip(span, interval["sourceTicks"]):
                        sec = Fraction(frame, rate)
                        expected = 360 + 480*(sec + min(sec, Fraction(1, 8)))
                        self.assertEqual(Fraction(*map(int, tick)), expected)
                    for window in view["windows"]:
                        a = window["startFrame"]
                        b = a+window["frames"]
                        values = [int.from_bytes(raw[i:i+width], "little", signed=True)
                                  for i in range(a*2*width, b*2*width, width)]
                        energy = sum(x*x for x in values)
                        mono = sum((l+r)**2 for l, r in zip(values[::2], values[1::2]))
                        self.assertEqual(span[0] <= a < span[1], 0 <= mono < 2*energy)

    def test_loss_short_tail_and_invalid_requests(self):
        _, record, proposal = self.pair()
        args = self.wav, record, self.score, proposal, [proposal["candidates"][1]["id"]]
        view, = markers.marker_mono_loss_intervals(*args, origin=360, frames_per_window=4000,
                                                   below_retained=.5)
        self.assertEqual(view["intervals"][0]["frames"], [8096, 10240])
        with patch.object(markers, "_snapshot") as snapshot:
            for bad in (True, -1, 1.01, None, "0.3", float("nan"), float("inf")):
                with self.assertRaises(ValueError):
                    markers.marker_mono_loss_intervals(*args, origin=360, frames_per_window=4000,
                                                       below_retained=bad)
            snapshot.assert_not_called()
        for origin, size in [(361, 4000), (360, 1)]:
            with self.assertRaises(ValueError):
                markers.marker_mono_loss_intervals(*args, origin=origin, frames_per_window=size,
                                                   below_retained=.5)

    def test_loss_rejects_changed_score_at_tick_lookup(self):
        _, record, proposal = self.pair()
        ids = [proposal["candidates"][0]["id"]]
        with patch.object(markers, "bounded", return_value=self.score.read_bytes()+b" "):
            with self.assertRaisesRegex(ValueError, "Score changed"):
                markers.marker_mono_loss_intervals(self.wav, record, self.score, proposal, ids,
                                                   origin=360, frames_per_window=2048,
                                                   below_retained=.5)

    def test_mono_reference_and_context(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                raw, record, proposal = self.pair(rate, width)
                ids = [c["id"] for c in proposal["candidates"]]
                args = self.wav, record, self.score, proposal, ids
                baseline = markers.aggregate_marker_stereo(*args, origin=360, scope="both")
                with patch.object(markers, "_recheck_snapshot", wraps=markers._recheck_snapshot) as replay:
                    both = markers.aggregate_marker_stereo(*args, origin=360, scope="both",
                                                           include_mono=True)
                    replay.assert_called_once()
                self.assertEqual(json.loads(json.dumps(both, allow_nan=False)), both)
                for scope in ("marker", "audition"):
                    result = both[scope]
                    mono = result.pop("monoFoldDown")
                    self.assertEqual(result, baseline[scope])
                    data = b"".join(raw[a*2*width:b*2*width]
                                    for a, b in (r["frames"] for r in result["ranges"]))
                    samples = [int.from_bytes(data[i:i+width], "little", signed=True)
                               / (1 << (width*8-1)) for i in range(0, len(data), width)]
                    folded = [(l+r)/2 for l, r in zip(samples[::2], samples[1::2])]
                    reference = math.fsum(x*x for x in samples)/len(samples)
                    power = math.fsum(x*x for x in folded)/len(folded)
                    self.assertEqual(mono["monoPower"], power)
                    self.assertEqual(mono["channelMeanPower"], reference)
                    self.assertEqual(mono["retained"], power/reference)
                    if scope == "marker":
                        self.assertEqual(mono["status"], "cancelled")
                        self.assertIsNone(mono["changeDb"])
                    else:
                        self.assertEqual(mono["status"], "measured")
                        self.assertAlmostEqual(mono["changeDb"], 20*math.log10(math.sqrt(power/reference)))

    def test_mono_windows_and_near_cancellation(self):
        raw = bytearray(fixture(self.wav, 48000, 3))
        top = (1 << 23)-1
        cases = [(0, 0), (top, 0), (0, top), (top, top), (top, -top), (top, 1-top)]
        payload = b"".join(x.to_bytes(3, "little", signed=True)
                           for pair in cases for _ in range(16) for x in pair)
        raw[1952*6:1952*6+len(payload)] = payload
        with wave.open(str(self.wav), "wb") as w:
            w.setparams((2, 3, 48000, 0, "NONE", ""))
            w.writeframes(raw)
        record, proposal = self.prepare()
        args = self.wav, record, self.score, proposal, [proposal["candidates"][0]["id"]]
        view, = markers.marker_stereo_metrics(*args, origin=360, frames_per_window=16,
                                              include_mono=True)
        rows = [w["monoFoldDown"] for w in view["windows"]]
        self.assertEqual([m["status"] for m in rows[:6]],
                         ["silent", "measured", "measured", "measured", "cancelled", "measured"])
        self.assertEqual([m["retained"] for m in rows[:5]], [None, .5, .5, 1, 0])
        self.assertIsNone(rows[0]["changeDb"])
        self.assertIsNone(rows[4]["changeDb"])
        self.assertEqual(rows[3]["changeDb"], 0)
        for m in rows[1:3]:
            self.assertAlmostEqual(m["changeDb"], -3.01029995664)
        self.assertEqual(rows[5]["monoPower"], 2**-48)
        self.assertTrue(math.isfinite(rows[5]["changeDb"]))
        self.assertLess(rows[5]["changeDb"], -140)
        self.assertEqual(view["windows"][-1]["frames"], 14)
        original, = markers.marker_stereo_metrics(*args, origin=360, frames_per_window=16)
        for w in view["windows"]:
            del w["monoFoldDown"]
        self.assertEqual(view, original)

    def test_mono_requires_boolean(self):
        with patch.object(markers, "_snapshot") as snapshot:
            for flag in (None, 1, "false"):
                args = self.wav, {}, self.score, {}, ["id"]
                with self.assertRaises(ValueError):
                    markers.marker_stereo_metrics(*args, origin=360, frames_per_window=1, include_mono=flag)
                with self.assertRaises(ValueError):
                    markers.aggregate_marker_stereo(*args, origin=360, include_mono=flag)
            snapshot.assert_not_called()

    def test_stereo_metrics_against_raw_pcm(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                raw = fixture(self.wav, rate, width)
                record, proposal = self.prepare()
                candidate, = proposal["candidates"]
                view, = markers.marker_stereo_metrics(
                    self.wav, record, self.score, proposal, [candidate["id"]],
                    origin=360, frames_per_window=4100, expected_proposal_id=proposal["proposalId"])
                self.assertEqual(view["audition"], candidate["audition"])
                self.assertEqual(view["measurement"], "stereo-rms-zero-lag-dc/1")
                self.assertEqual([(w["startFrame"], w["frames"]) for w in view["windows"]],
                                 [(1952, 4100), (6052, 634)])
                for w in view["windows"]:
                    a = w["startFrame"]
                    b = a+w["frames"]
                    samples = [int.from_bytes(raw[i:i+width], "little", signed=True)
                               / (1 << (width*8-1)) for i in range(a*2*width, b*2*width, width)]
                    pairs = list(zip(samples[::2], samples[1::2]))
                    mid = [(l+r)/2 for l, r in pairs]
                    side = [(l-r)/2 for l, r in pairs]
                    for key, values in (("leftRms", samples[::2]), ("rightRms", samples[1::2]),
                                        ("midRms", mid), ("sideRms", side)):
                        power = math.fsum(v*v for v in values)/len(pairs)
                        self.assertAlmostEqual(w[key], math.sqrt(power), places=14)
                    dot = math.fsum(l*r for l, r in pairs)/len(pairs)
                    self.assertAlmostEqual(w["correlation"], dot/(w["leftRms"]*w["rightRms"]))
                    ratio = w["sideRms"]**2/(w["sideRms"]**2+w["midRms"]**2)
                    self.assertAlmostEqual(w["sidePowerFraction"], ratio)

    def test_stereo_metrics_silence_dc_and_low_bit(self):
        raw = bytearray(fixture(self.wav, 48000, 3))
        top = (1 << 23)-1
        cases = [(0, 0), (top, 0), (0, top), (top, top), (top, -top), (top, top-1)]
        values = [p for p in cases for _ in range(16)] + [(top, top), (top, -top)]*8
        payload = b"".join(v.to_bytes(3, "little", signed=True) for p in values for v in p)
        raw[1952*6:1952*6+len(payload)] = payload
        with wave.open(str(self.wav), "wb") as w:
            w.setparams((2, 3, 48000, 0, "NONE", ""))
            w.writeframes(raw)
        record, proposal = self.prepare()
        view, = markers.marker_stereo_metrics(self.wav, record, self.score, proposal,
                                              [proposal["candidates"][0]["id"]],
                                              origin=360, frames_per_window=16)
        rows = json.loads(json.dumps(view, allow_nan=False))["windows"]
        self.assertEqual(rows[0]["startFrame"], 1952)
        self.assertEqual([w["correlation"] for w in rows[:7]], [None, None, None, 1, -1, 1, 0])
        self.assertEqual([w["sidePowerFraction"] for w in rows[:5]], [None, .5, .5, 0, 1])
        self.assertEqual(rows[0]["midRms"], 0)
        self.assertEqual(rows[5]["sideRms"], 2**-24)
        self.assertEqual(rows[6]["sidePowerFraction"], .5)

    def test_stereo_metrics_overlap_and_limits(self):
        _, record, proposal = self.pair()
        ids = [c["id"] for c in reversed(proposal["candidates"])]
        args = self.wav, record, self.score, proposal, ids
        with patch.object(markers, "_recheck_snapshot", wraps=markers._recheck_snapshot) as replay:
            views = markers.marker_stereo_metrics(*args, origin=360, frames_per_window=8192)
            replay.assert_called_once()
        self.assertEqual([v["candidateId"] for v in views], ids)
        for view in views:
            window, = view["windows"]
            self.assertEqual(window["frames"], 6144)
            self.assertAlmostEqual(window["correlation"], -1/3)
            self.assertAlmostEqual(window["sidePowerFraction"], 2/3)
        with patch.object(markers, "_stereo_metrics") as measure:
            for size in (True, 0, 2):
                with self.assertRaises(ValueError):
                    markers.marker_stereo_metrics(*args, origin=360, frames_per_window=size)
            with self.assertRaises(ValueError):
                markers.marker_stereo_metrics(*args, origin=361, frames_per_window=8192)
            measure.assert_not_called()

    def test_scope_synchronous_impulses(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                raw = bytearray(fixture(self.wav, rate, width))
                scale = 1 << (8*width-1)
                # Two independent channels, with a late winner after a decoder boundary.
                for frame, channel, value in [(2100, 0, scale-1), (6049, 1, -scale),
                                               (6685, 0, -scale), (6686, 1, -scale)]:
                    i = (frame*2+channel)*width
                    raw[i:i+width] = value.to_bytes(width, "little", signed=True)
                with wave.open(str(self.wav), "wb") as w:
                    w.setparams((2, width, rate, 0, "NONE", ""))
                    w.writeframes(raw)
                record, proposal = self.prepare()
                candidate, = proposal["candidates"]
                view, = markers.marker_scope_points(
                    self.wav, record, self.score, proposal, [candidate["id"]],
                    origin=360, frames_per_window=4100, expected_proposal_id=proposal["proposalId"])
                self.assertEqual(view["audition"], candidate["audition"])
                self.assertEqual(view["marker"], candidate["marker"])
                self.assertEqual(view["sourceId"], proposal["source"]["sourceId"])
                self.assertEqual(json.loads(json.dumps(view, allow_nan=False)), view)
                self.assertEqual([(p["startFrame"], p["frames"], p["sourceFrame"])
                                  for p in view["points"]], [(1952, 4100, 6049), (6052, 634, 6685)])
                for point in view["points"]:
                    j = point["sourceFrame"]*2*width
                    expected = [int.from_bytes(raw[i:i+width], "little", signed=True)/scale
                                for i in (j, j+width)]
                    self.assertEqual(point["pairLinear"], expected)

    def test_scope_batch_and_ties(self):
        _, record, proposal = self.pair()
        ids = [c["id"] for c in reversed(proposal["candidates"])]
        args = self.wav, record, self.score, proposal, ids
        with patch.object(markers, "_recheck_snapshot", wraps=markers._recheck_snapshot) as replay:
            views = markers.marker_scope_points(*args, origin=360, frames_per_window=8192)
            replay.assert_called_once()
        self.assertEqual([v["candidateId"] for v in views], ids)
        points = [v["points"][0] for v in views]
        self.assertEqual([p["sourceFrame"] for p in points], [5120, 1024])
        x = 12345/32768
        self.assertEqual([p["pairLinear"] for p in points], [[x, x], [x, -x]])
        views = markers.marker_scope_points(*args, origin=360, frames_per_window=3)
        self.assertEqual(sum(len(v["points"]) for v in views), 4096)
        self.assertEqual(views[0]["points"][0], dict(startFrame=4096, frames=3,
                                                     sourceFrame=4096, pairLinear=[0., 0.]))
        with patch.object(markers, "_scope_point") as read:
            for size in (False, 0, 2):
                with self.assertRaises(ValueError):
                    markers.marker_scope_points(*args, origin=360, frames_per_window=size)
            with self.assertRaises(ValueError):
                markers.marker_scope_points(*args, origin=361, frames_per_window=8192)
            read.assert_not_called()

    def test_recheck_saved_waveforms(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                _, record, proposal = self.pair(rate, width)
                ids = [c["id"] for c in reversed(proposal["candidates"])]
                args = self.wav, record, self.score, proposal, ids
                fine = markers.marker_waveforms(*args, origin=360, frames_per_window=41)
                coarse = [markers.coarsen_marker_waveform(v, frames_per_window=410) for v in fine]
                saved = json.loads(json.dumps(coarse, sort_keys=True))
                with patch.object(markers, "_recheck_snapshot", wraps=markers._recheck_snapshot) as replay:
                    fresh = markers.recheck_marker_waveforms(
                        *args, saved, origin=360, frames_per_window=410,
                        expected_proposal_id=proposal["proposalId"])
                    replay.assert_called_once()
                self.assertEqual(fresh, coarse)
                fresh[0]["windows"][0]["minFrame"][0] = -1
                self.assertEqual(saved, coarse)

    def test_recheck_rejects_changed_values_and_bindings(self):
        _, record, proposal = self.pair()
        ids = [c["id"] for c in proposal["candidates"]]
        args = self.wav, record, self.score, proposal, ids
        views = markers.marker_waveforms(*args, origin=360, frames_per_window=2048)

        def check(saved, **kwargs):
            return markers.recheck_marker_waveforms(*args, saved, origin=360,
                                                    frames_per_window=2048, **kwargs)

        with patch.object(markers, "_snapshot") as snapshot:
            for invalid in (None, views[:1], views[::-1], views*2, [views[0], {}],
                            [views[0], dict(views[1], framesPerWindow=512)],
                            [views[0], dict(views[1], windows=views[1]["windows"]*1366)]):
                with self.assertRaises(ValueError):
                    check(invalid)
            snapshot.assert_not_called()
        for key in ("sourceId", "mappingId", "reviewId", "proposalId"):
            with self.assertRaises(ValueError):
                check([views[0], dict(views[1], **{key: "changed"})])
        for change in ({"maxFrame": [5121, 5121]}, {"frames": 2048.0},
                       {"minLinear": [float("nan"), 0]}, {"extra": True}):
            modified = json.loads(json.dumps(views))
            modified[1]["windows"][0].update(change)
            with self.assertRaises(ValueError):
                check(modified)
        with self.assertRaises(ValueError):
            check(views, expected_proposal_id="different")
        self.assertEqual(check(views), views)

    def test_recheck_changed_inputs(self):
        fixture(self.wav, 44100, 3)
        record, proposal = self.prepare()
        ids = [proposal["candidates"][0]["id"]]
        args = self.wav, record, self.score, proposal, ids
        views = markers.marker_waveforms(*args, origin=360, frames_per_window=512)
        with self.assertRaises(ValueError):
            markers.recheck_marker_waveforms(*args, views, origin=361, frames_per_window=512)
        changed, _ = self.prepare(pre=128)
        with self.assertRaises(ValueError):
            markers.recheck_marker_waveforms(self.wav, changed, self.score, proposal, ids,
                                             views, origin=360, frames_per_window=512)
        score = self.score.read_bytes()
        self.score.write_bytes(score + b" ")
        with self.assertRaises(ValueError):
            markers.recheck_marker_waveforms(*args, views, origin=360, frames_per_window=512)
        self.score.write_bytes(score)
        # Even a byte outside the displayed interval changes the source identity.
        data = bytearray(self.wav.read_bytes())
        data[-1] ^= 1
        self.wav.write_bytes(data)
        with self.assertRaises(ValueError):
            markers.recheck_marker_waveforms(*args, views, origin=360, frames_per_window=512)

    def test_coarsen_matches_direct_after_json(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                fixture(self.wav, rate, width)
                record, proposal = self.prepare()
                ids = [proposal["candidates"][0]["id"]]

                def direct(size):
                    return markers.marker_waveforms(self.wav, record, self.score, proposal,
                                                    ids, origin=360, frames_per_window=size)[0]

                source = direct(41)
                expected = direct(4100)
                cached = json.loads(json.dumps(source))
                with patch.object(markers, "_snapshot", side_effect=AssertionError), \
                        patch.object(markers, "_read_pcm_blocks", side_effect=AssertionError):
                    middle = markers.coarsen_marker_waveform(cached, frames_per_window=410)
                    result = markers.coarsen_marker_waveform(middle, frames_per_window=4100)
                    self.assertEqual(result, expected)
                    self.assertEqual(result["windows"][-1]["frames"], 634)
                    self.assertEqual(result, markers.coarsen_marker_waveform(
                        cached, frames_per_window=4100))
                result["marker"]["frames"][0] = 0
                result["windows"][0]["minFrame"][0] = 0
                self.assertEqual(cached, source)

    def test_coarsen_ties_and_overlapping_auditions(self):
        _, record, proposal = self.pair()
        ids = [c["id"] for c in reversed(proposal["candidates"])]
        args = self.wav, record, self.score, proposal, ids
        views = markers.marker_waveforms(*args, origin=360, frames_per_window=3)
        merged = [markers.coarsen_marker_waveform(v, frames_per_window=9000) for v in views]
        self.assertEqual(merged, markers.marker_waveforms(*args, origin=360, frames_per_window=9000))
        self.assertEqual(merged[0]["windows"][0]["maxFrame"], [5120, 5120])
        self.assertEqual(merged[1]["windows"][0]["minFrame"], [0, 1024])

    def test_coarsen_invalid_coverage(self):
        _, record, proposal = self.pair()
        view, = markers.marker_waveforms(self.wav, record, self.score, proposal,
                                         [proposal["candidates"][0]["id"]],
                                         origin=360, frames_per_window=100)
        for size in (True, 0, 50, 150, 200., 2**31):
            with self.assertRaises(ValueError):
                markers.coarsen_marker_waveform(view, frames_per_window=size)
        for change in ({"startFrame": 101}, {"frames": 99}, {"minFrame": [0, 0]},
                       {"maxLinear": [float("nan"), 0]}, {"peakLinear": [1, 0]},
                       {"maxFrame": []}):
            broken = json.loads(json.dumps(view))
            broken["windows"][1].update(change)
            with self.assertRaises(ValueError):
                markers.coarsen_marker_waveform(broken, frames_per_window=200)
        view["windows"].pop()
        with self.assertRaises(ValueError):
            markers.coarsen_marker_waveform(view, frames_per_window=200)

    def test_batch_replays_once(self):
        for rate, width in ((44100, 3), (48000, 2)):
            raw, record, proposal = self.pair(rate, width)
            ids = [c["id"] for c in reversed(proposal["candidates"])]
            size = 2 * 6144 * 2 * width
            with patch.object(markers, "_recheck_snapshot", wraps=markers._recheck_snapshot) as replay:
                results = markers.audition_markers(
                    self.wav, record, self.score, proposal, ids, origin=360,
                    expected_proposal_id=proposal["proposalId"], max_pcm_bytes=size)
                replay.assert_called_once()
            self.assertEqual([r["candidateId"] for r in results], ids)
            self.assertEqual(results, [self.get(record, proposal, cid) for cid in ids])
            self.assertEqual(results[0]["clip"]["pcm"], raw[4096*2*width:])
            self.assertEqual(results[1]["clip"]["pcm"], raw[:6144*2*width])
            with patch.object(markers, "_clip") as extract:
                with self.assertRaisesRegex(ValueError, "byte limit"):
                    markers.audition_markers(self.wav, record, self.score, proposal,
                                             ids, origin=360, max_pcm_bytes=size-1)
                extract.assert_not_called()

    def test_batch_rejects_whole_selection(self):
        _, record, proposal = self.pair()
        a, b = [c["id"] for c in proposal["candidates"]]
        moved = markers.propose_markers(self.wav, record, self.score, origin=361)
        stale = moved["candidates"][1]["id"]

        def batch(ids, **kwargs):
            return markers.audition_markers(self.wav, record, self.score, proposal,
                                            ids, origin=360, **kwargs)

        with patch.object(markers, "_clip") as extract:
            for ids in ([], a, {a, b}, [a, a], [a, None], [a, stale], [a, "missing"]):
                with self.assertRaises(ValueError):
                    batch(ids)
            for limit in (0, True, 1.5, (64 << 20)+1):
                with self.assertRaises(ValueError):
                    batch((a, b), max_pcm_bytes=limit)
            with self.assertRaises(ValueError):
                batch((a, b), expected_proposal_id=moved["proposalId"])
            extract.assert_not_called()

    def test_reverse_selection_overlapping_context(self):
        raw, record, proposal = self.pair()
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
