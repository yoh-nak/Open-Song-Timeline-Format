# SPDX-License-Identifier: MIT
import hashlib
import json
from pathlib import Path
import runpy
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from ostf_sdk import SdkError, read_core_note_window, read_core_source_tick_positions, stage_core_note_placements
from ostf_sdk.core import CoreNotePlacement
from ostf_sdk.core import read_core_source_tick_positions as grouped_source_tick_positions
from ostf_sdk.core import stage_core_note_placements as grouped_stage_note_placements


EXAMPLE = Path(__file__).with_name("preview-audio-note-alignment.py")
MODULE = runpy.run_path(str(EXAMPLE))
preview = MODULE["preview_audio_note_alignment"]
stage = MODULE["stage_audio_note_alignment"]
SCORE = EXAMPLE.parents[1] / "6.0" / "a-path-into-the-chorus.ostf"
STAGING_SCORE = EXAMPLE.with_name("composition-with-intro.ostf")


def encode(data):
    return json.dumps(data).encode("utf-8")


def score_bytes():
    score = json.loads(SCORE.read_bytes())
    score["timeline"]["tempoChanges"] = [{"at": 0, "bpm": 120}, {"at": 960, "bpm": 60}]
    return encode(score)


def analysis_report():
    return {
        "resultVersion": 1,
        "minNoteWindows": 1,
        "hopFrames": 512,
        "windows": [{"startFrame": start, "frameCount": 512, "channel": 0, "sampleRateHz": 48000}
                    for start in (1024, 1536, 2048)],
        "noteCandidates": [{"midiPitch": 69, "startFrame": 1024, "endFrameExclusive": 2560, "windowCount": 3}],
    }


class NoteAlignmentTest(unittest.TestCase):
    def test_public_clock_at_origin_tempo_boundary_and_duplicate_frame(self):
        self.assertIs(grouped_source_tick_positions, read_core_source_tick_positions)
        frames = [0, 1999, 2000, 2000, 2001, 2025]
        positions = read_core_source_tick_positions(score_bytes(), frames, 48_000, 880, 1_000_000, 20)
        self.assertEqual([(row.audio_frame, row.numerator, row.denominator) for row in positions], [
            (0, "880", "1"), (1999, "23999", "25"), (2000, "960", "1"),
            (2000, "960", "1"), (2001, "48001", "50"), (2025, "1921", "2"),
        ])
        for bad_frames in ([1, 0], [-1], [True], [1 << 53]):
            with self.subTest(frames=bad_frames), self.assertRaises(SdkError) as error:
                read_core_source_tick_positions(score_bytes(), bad_frames, 48_000, 880, 1_000_000, 20)
            self.assertEqual(error.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        with self.assertRaises(SdkError) as error:
            read_core_source_tick_positions(score_bytes(), frames, 48_000, 880, 1_000_000, 2)
        self.assertEqual(error.exception.diagnostic.code, "SDK.RESOURCE_LIMIT")

    def test_exact_fraction_across_tempo_change_with_nonzero_origin(self):
        core, analysis = score_bytes(), encode(analysis_report())
        result = preview(core, analysis, wav_origin_tick=880)
        self.assertEqual(result["scoreSha256"], hashlib.sha256(core).hexdigest())
        self.assertEqual(result["analysisSha256"], hashlib.sha256(analysis).hexdigest())
        self.assertEqual(result["noteCandidates"], [{
            "midiPitch": 69, "startFrame": 1024, "endFrameExclusive": 2560,
            "startSourceTick": {"numerator": "23024", "denominator": "25"},
            "endSourceTickExclusive": {"numerator": "4856", "denominator": "5"},
        }])

    def test_boundary_with_decimal_tempo(self):
        score = json.loads(score_bytes())
        score["timeline"]["tempoChanges"][1]["bpm"] = 60.125
        alignment = preview(encode(score), encode(analysis_report()), wav_origin_tick=960)
        start = alignment["noteCandidates"][0]["startSourceTick"]
        # 960 + 1024 frames × 60.125 × 960 / (60 × 48000).
        self.assertEqual(start, {"numerator": "367696", "denominator": "375"})
        # At frame zero the authored change lands on the exact same Tick.
        report = analysis_report()
        for window in report["windows"]:
            window["startFrame"] -= 1024
        report["noteCandidates"][0].update(startFrame=0, endFrameExclusive=1536)
        first = preview(encode(score), encode(report), wav_origin_tick=960)["noteCandidates"][0]
        self.assertEqual(first["startSourceTick"], {"numerator": "960", "denominator": "1"})

    def test_refuses_mixed_clock_overlapping_or_unaligned_candidates(self):
        for field, value in (("channel", 1), ("sampleRateHz", 44100), ("frameCount", 1024)):
            with self.subTest(field=field), self.assertRaises(ValueError):
                report = analysis_report()
                report["windows"][1][field] = value
                preview(score_bytes(), encode(report), wav_origin_tick=0)
        for start, end in ((1025, 2560), (1024, 2561)):
            with self.subTest(start=start, end=end), self.assertRaises(ValueError):
                report = analysis_report()
                report["noteCandidates"][0].update(startFrame=start, endFrameExclusive=end)
                preview(score_bytes(), encode(report), wav_origin_tick=0)
        report = analysis_report()
        report["noteCandidates"] *= 2
        with self.assertRaises(ValueError):
            preview(score_bytes(), encode(report), wav_origin_tick=0)

    def test_sdk_rejects_invalid_tempo_map(self):
        score = json.loads(score_bytes())
        score["timeline"]["tempoChanges"][1]["bpm"] = 0
        with self.assertRaises(SdkError):
            preview(encode(score), encode(analysis_report()), wav_origin_tick=0)

    def test_snap_reports_errors_and_collapsed_candidate_without_losing_original(self):
        core, analysis = score_bytes(), encode(analysis_report())
        mapped = preview(core, analysis, wav_origin_tick=880, snap_ticks=48)["noteCandidates"][0]
        self.assertEqual(mapped["gridPreview"], {
            "status": "mapped", "startTick": 912, "endTickExclusive": 960,
            "startErrorTicks": {"numerator": "-224", "denominator": "25"},
            "endErrorTicks": {"numerator": "-56", "denominator": "5"},
        })
        collapsed = preview(core, analysis, wav_origin_tick=880, snap_ticks=240)["noteCandidates"][0]
        self.assertEqual(collapsed["gridPreview"], {"status": "collapsed", "atTick": 960})
        self.assertEqual(collapsed["endSourceTickExclusive"], mapped["endSourceTickExclusive"])
        for invalid in (0, True, -1):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                preview(core, analysis, wav_origin_tick=0, snap_ticks=invalid)

    def test_snap_ties_select_even_grid_index(self):
        core, analysis = score_bytes(), encode(analysis_report())
        score = json.loads(core)
        score["ppq"] = 480
        score["timeline"]["tempoChanges"] = [{"at": 0, "bpm": 120}]
        report = json.loads(analysis)
        report["hopFrames"] = 25
        for index, window in enumerate(report["windows"]):
            window.update(startFrame=50 + 25 * index, frameCount=25)
        report["noteCandidates"][0].update(startFrame=50, endFrameExclusive=125)
        aligned = preview(encode(score), encode(report), wav_origin_tick=0, snap_ticks=2)["noteCandidates"][0]
        self.assertEqual(aligned["gridPreview"]["startTick"], 0)
        self.assertEqual(aligned["gridPreview"]["endTickExclusive"], 2)

    def test_cli_keeps_input_files_and_matches_python(self):
        with TemporaryDirectory() as directory:
            score = Path(directory) / "score.ostf"
            analysis = Path(directory) / "notes.json"
            core, report = score_bytes(), encode(analysis_report())
            score.write_bytes(core)
            analysis.write_bytes(report)
            result = subprocess.run(
                [sys.executable, str(EXAMPLE), str(score), str(analysis), "--wav-origin-tick", "880"],
                check=True, capture_output=True, text=True,
            )
            self.assertEqual(json.loads(result.stdout), preview(core, report, wav_origin_tick=880))
            self.assertEqual(score.read_bytes(), core)
            self.assertEqual(analysis.read_bytes(), report)


class NoteStagingTest(unittest.TestCase):
    def setUp(self):
        self.core = STAGING_SCORE.read_bytes()
        self.analysis = encode(analysis_report())
        self.review = self.review_for(self.core)

    def review_for(self, core, *, spacing=24):
        return encode(preview(core, self.analysis, wav_origin_tick=1440, snap_ticks=spacing))

    def test_public_staging_checks_identity_order_and_distinct_ids(self):
        self.assertIs(stage_core_note_placements, grouped_stage_note_placements)
        options = dict(track_id="lead", clip_id="lead-1", expected_sha256=hashlib.sha256(self.core).hexdigest(),
                       max_input_bytes=1_000_000, max_checks=20_000)
        first = CoreNotePlacement("new.a", 1440, 1464, 69)
        second = CoreNotePlacement("new.b", 1464, 1512, 72)
        output = stage_core_note_placements(self.core, (first, second), **options).copy_bytes()
        rows = read_core_note_window(output, 1440, 2880, 1_000_000, 20_000, "lead", "lead-1")
        self.assertEqual([(row.id, row.start_tick, row.end_tick, row.pitch) for row in rows], [
            ("new.a", 1440, 1464, 69), ("new.b", 1464, 1512, 72),
        ])
        for notes in ((second, first), (first, CoreNotePlacement("new.a", 1464, 1512, 69)),
                      (first, CoreNotePlacement("new.b", 1460, 1512, 69))):
            with self.subTest(notes=notes), self.assertRaises(SdkError) as error:
                stage_core_note_placements(self.core, notes, **options)
            self.assertEqual(error.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        with self.assertRaises(SdkError) as error:
            stage_core_note_placements(self.core + b" ", (first,), **options)
        self.assertEqual(error.exception.diagnostic.code, "SDK.STALE_ARTIFACT")

    def test_stages_only_the_selected_note_array_and_reopens(self):
        output = stage(self.core, self.analysis, self.review, track_id="lead", clip_id="lead-1")
        note, = read_core_note_window(output, 1440, 2880, 1_000_000, 20_000, "lead", "lead-1")
        self.assertEqual((note.start_tick, note.end_tick, note.pitch, note.velocity), (1464, 1488, 69, None))
        marker = b'"id": "lead-1", "start": 1440, "duration": 1440, "notes": ['
        prefix, suffix = self.core.split(marker)
        self.assertTrue(output.startswith(prefix + marker))
        self.assertTrue(output.endswith(suffix))
        inserted = output[len(prefix) + len(marker):-len(suffix)]
        self.assertEqual(json.loads(inserted), {"id": note.id, "start": 24, "duration": 24, "pitch": 69})

    def test_stale_or_tampered_review_and_unsafe_destination_are_refused(self):
        changed = json.loads(self.review)
        changed["noteCandidates"][0]["gridPreview"]["endTickExclusive"] += 24
        for core, report, review in ((self.core + b" ", self.analysis, self.review),
                                     (self.core, self.analysis + b" ", self.review),
                                     (self.core, self.analysis, encode(changed)),
                                     (self.core, self.analysis, self.review_for(self.core, spacing=480))):
            with self.subTest(core=core is self.core, review=review is self.review), self.assertRaises(ValueError):
                stage(core, report, review, track_id="lead", clip_id="lead-1")
        for clip_id in ("intro-lead", "lead-2"):
            with self.subTest(clip_id=clip_id), self.assertRaises(ValueError):
                stage(self.core, self.analysis, self.review, track_id="lead", clip_id=clip_id)

    def test_refuses_overlap_even_with_a_disabled_note(self):
        score = json.loads(self.core)
        score["tracks"][0]["clips"].append({
            "id": "disabled-sibling", "start": 1440, "duration": 1440, "enabled": False,
            "notes": [{"id": "existing", "start": 24, "duration": 24, "pitch": 69}],
        })
        core = encode(score)
        with self.assertRaisesRegex(ValueError, "overlaps"):
            stage(core, self.analysis, self.review_for(core), track_id="lead", clip_id="lead-1")

    def test_cli_requires_unused_output(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            core, report, review, output = (root / name for name in ("score.ostf", "notes.json", "review.json", "new.ostf"))
            inputs = {core: self.core, report: self.analysis, review: self.review}
            for path, data in inputs.items():
                path.write_bytes(data)
            command = [sys.executable, str(EXAMPLE), str(core), str(report), "--review", str(review),
                       "--track", "lead", "--clip", "lead-1", "--stage-output", str(output)]
            subprocess.run(command, check=True, capture_output=True)
            staged = output.read_bytes()
            self.assertEqual(staged, stage(self.core, self.analysis, self.review, track_id="lead", clip_id="lead-1"))
            refusal = subprocess.run(command, check=False, capture_output=True)
            self.assertEqual(refusal.returncode, 2)
            self.assertEqual(output.read_bytes(), staged)
            for path, data in inputs.items():
                self.assertEqual(path.read_bytes(), data)


if __name__ == "__main__":
    unittest.main()
