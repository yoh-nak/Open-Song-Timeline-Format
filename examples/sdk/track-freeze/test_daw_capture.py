"""Check capture verification with synthetic exports, independent of DAW availability."""

from hashlib import sha256
import json
from math import log10
from pathlib import Path
from runpy import run_path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from ostf_sdk import (stage_draft_track_freeze, stage_draft_track_rerender, stage_draft_track_unfreeze,
                      stage_draft_track_unfreeze_all)

HERE = Path(__file__).resolve().parent
CHECKER = HERE / "check-daw-capture.py"
CHECK = run_path(str(CHECKER))
SIGNAL = run_path(str(HERE / "check-signal.py"))
FIXTURE = HERE.parent / "mixer-sends/two-sends.ostfp"
POLARITY = "fixture-polarity"
MOCK_ADAPTER = """
from pathlib import Path
from shutil import copyfile
import json
import sys
from time import sleep

source, mode, request_path, output = sys.argv[1:]
source, request_path, output = map(Path, (source, request_path, output))
assert request_path.is_absolute() and output.is_absolute() and not any(output.iterdir())
request = json.loads(request_path.read_bytes())
assert request["mode"] == "track-freeze" and request["captureVersion"] in (1, 2, 3, 4)
assert request["channelId"] == "source" and request["trackKind"] == "audio"
if request["captureVersion"] == 2:
    assert request["deviceId"] == "fixture-polarity" and request["deviceEditTrace"] == "device-edits.json"
else:
    assert "deviceId" not in request and "deviceEditTrace" not in request
if request["captureVersion"] == 3:
    assert request["rerenderTrace"] == "rerender.json" and request["rerenderWinnerGain"] == 0.25
if request["captureVersion"] == 4:
    batch = request["allTrackUnfreeze"]
    assert batch["trace"] == "all-track-unfreeze.json" and batch["midiChannelId"] == "melody"
    assert batch["midiEndTick"] == 61440 and batch["midiFrameCount"] == 360000
    for stage in batch["midiStages"]:
        name = f"{stage}-{batch['midiStem']}.wav"
        copyfile(source / name, output / name)
    copyfile(source / batch["trace"], output / batch["trace"])
assert request["sourceInterval"] == {"startTick": 0, "endTick": 3840, "ppq": 960, "bpm": 128}
assert request["pcm"] == {"sampleRateHz": 12000, "channels": 1, "bitsPerSample": 16, "frameCount": 22500}
if mode == "fail":
    sys.exit(17)
if mode == "slow":
    sleep(10)
for stage in request["stages"]:
    copyfile(source / f"{stage}.ostfp", output / f"{stage}.ostfp")
    for stem in request["stems"]:
        name = f"{stage}-{stem}.wav"
        if mode != "missing" or name != "compound-redo-master.wav":
            copyfile(source / name, output / name)
for key in ("deviceEditTrace", "rerenderTrace"):
    if key in request:
        name = request[key]
        copyfile(source / name, output / name)
"""


def invoke_adapter(test_case, captures, mode, *, device_edit=None, occupied=False, adapter_timeout=900, rerender=False,
                   all_track_midi=None):
    folder = TemporaryDirectory(prefix="ostf mock freeze adapter ")
    test_case.addCleanup(folder.cleanup)
    root = Path(folder.name)
    adapter = root / "mock adapter.py"
    adapter.write_text(MOCK_ADAPTER, encoding="utf-8")
    output = root / "capture output"
    evidence = root / "verified.json"
    if occupied:
        output.mkdir()
        (output / "stale.txt").write_text("prior capture", encoding="utf-8")
    profile = ["--device-edit", device_edit] if device_edit is not None else []
    if rerender:
        profile.append("--rerender")
    if all_track_midi is not None:
        profile.extend(["--all-track-unfreeze", all_track_midi])
    result = subprocess.run([
        sys.executable, CHECKER, output, "--channel", "source", "--track-kind", "audio",
        *profile, "--host-build", "synthetic adapter", "--host-adapter", adapter,
        "--adapter-arg", captures, "--adapter-arg", mode, "--adapter-timeout", str(adapter_timeout),
        "--evidence", evidence,
    ], capture_output=True, text=True, timeout=60)
    return result, adapter, output, evidence


def make_capture(root, original, channel, samples, end_tick, device_edit=False):
    limits = SIGNAL["LIMITS"]
    render = SIGNAL["wave_bytes"](samples)
    frozen = stage_draft_track_freeze(
        original, limits, render, channel_id=channel, render_asset_id="fixture-freeze",
        end_tick=end_tick, input_project_sha256=sha256(original).hexdigest(),
    ).output.copy_bytes()
    mixed = SIGNAL["rewrite"](frozen, lambda _, row: row.update(gainDb=SIGNAL["HALF_DB"]), channel)
    restored = stage_draft_track_unfreeze(
        mixed, limits, channel_id=channel, expected_project_sha256=sha256(mixed).hexdigest(),
    ).output.copy_bytes()
    stages = dict(zip(CHECK["STAGES"], (original, frozen, mixed, mixed, restored, mixed), strict=True))
    if device_edit:
        def enable(production, _):
            production["automation"][0]["points"][0]["value"] = True

        edited = SIGNAL["rewrite"](restored, enable, channel)
        stages.update(zip(CHECK["EDIT_STAGES"], (mixed, mixed, edited, mixed, edited), strict=True))
        steps = ("undo", *CHECK["EDIT_STAGES"])
        outcomes = ("baseline", "rejected", "rejected", "saved", "saved", "saved")
        revisions = (0, 0, 0, 1, 2, 3)
        rows = [{"stage": stage, "outcome": outcome, "projectRevision": 10 + revision,
                 "storageRevision": 4 + revision, "projectSha256": sha256(stages[stage]).hexdigest()}
                for stage, outcome, revision in zip(steps, outcomes, revisions, strict=True)]
        (root / "device-edits.json").write_text(json.dumps({"stages": rows}), encoding="utf-8")
    for stage, package in stages.items():
        (root / f"{stage}.ostfp").write_bytes(package)
        gain = 1.0 if stage in ("live", "frozen") else 0.5
        polarity = -1 if stage in ("compound-edit", "compound-redo") else 1
        for kind, scale in zip(CHECK["STEMS"], (polarity, 0.5 * polarity, 0.5 * gain * polarity,
                                                (0.5 + 1.5 * gain) * polarity), strict=True):
            wav = SIGNAL["wave_bytes"]([round(sample * scale) for sample in samples])
            (root / f"{stage}-{kind}.wav").write_bytes(wav)


class CaptureTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = TemporaryDirectory(prefix="ostf-freeze-capture-")
        cls.addClassCleanup(cls.temp.cleanup)
        cls.root = Path(cls.temp.name)
        original = SIGNAL["rewrite"](FIXTURE.read_bytes(), SIGNAL["configure"])
        project = SIGNAL["_open_draft_track_freeze_archive"](original, SIGNAL["LIMITS"])
        cls.samples = SIGNAL["render_chain"](project, [])
        make_capture(cls.root, original, SIGNAL["CHANNEL"], cls.samples, SIGNAL["END"])

    def replace(self, filename, data):
        path = self.root / filename
        self.addCleanup(path.write_bytes, path.read_bytes())
        path.write_bytes(data)

    def run_cli(self, evidence):
        return subprocess.run([sys.executable, CHECKER, self.root, "--channel", SIGNAL["CHANNEL"],
                               "--host-build", "synthetic test fixture", "--evidence", evidence],
                              capture_output=True, text=True, timeout=60)

    def test_complete_capture_writes_evidence(self):
        evidence = self.root / "verified.json"
        result = self.run_cli(evidence)
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(evidence.read_bytes())
        self.assertEqual(data["hostBuild"], "synthetic test fixture")
        self.assertEqual(data["captureVersion"], 1)
        self.assertEqual(data["trackKind"], "midi")
        self.assertEqual(len(data["captureSha256"]), 30)
        self.assertEqual(data["captureSha256"]["mixed.ostfp"], data["captureSha256"]["undo.ostfp"])

    def test_unfreeze_preserves_the_exact_send_gain(self):
        archive = (self.root / "unfrozen.ostfp").read_bytes()
        project = SIGNAL["_open_draft_track_freeze_archive"](archive, SIGNAL["LIMITS"])
        path = SIGNAL["PATH"]
        original = project.read_member(path).copy_bytes()
        prefix, marker, sends = original.partition(b'"sends":[')
        gain = str(SIGNAL["HALF_DB"]).encode()
        before = b'"gainDb":' + gain
        self.assertTrue(marker and before in sends)
        manifest = json.loads(project.read_member("manifest.json").copy_bytes())

        def rebundle(suffix):
            payload = prefix + marker + sends.replace(before, before + suffix, 1)
            data = SIGNAL["ByteSequence"].capture(payload, len(payload))
            next(row for row in manifest["documents"] if row["path"] == path)["sha256"] = data.identify().sha256
            return SIGNAL["_write_production_archive"](
                project, path, data, SIGNAL["encode"](manifest), SIGNAL["LIMITS"],
            ).copy_bytes()

        self.replace("unfrozen.ostfp", rebundle(b"0"))
        CHECK["verify_capture"](self.root, SIGNAL["CHANNEL"])
        self.replace("unfrozen.ostfp", rebundle(b"00000000001"))
        with self.assertRaisesRegex(ValueError, "unfrozen: unexpected Production change"):
            CHECK["verify_capture"](self.root, SIGNAL["CHANNEL"])

    def test_stale_save_must_preserve_current_zip(self):
        # Same musical bytes with an extra ZIP comment are still a different save.
        original = (self.root / "mixed.ostfp").read_bytes()
        self.replace("stale.ostfp", original[:-2] + b"\x01\x00!")
        with self.assertRaisesRegex(ValueError, "stale: expected exact bytes"):
            CHECK["verify_capture"](self.root, SIGNAL["CHANNEL"])

    def test_post_fader_tap_cannot_use_the_pre_fader_signal(self):
        self.replace("mixed-post-send.wav", (self.root / "mixed-pre-send.wav").read_bytes())
        evidence = self.root / "failed.json"
        result = self.run_cli(evidence)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("mixed post-send: frame", result.stderr)
        self.assertFalse(evidence.exists())

    def test_frozen_input_cannot_mix_live_and_render(self):
        self.replace("frozen-pre-fader.wav", SIGNAL["wave_bytes"]([sample * 2 for sample in self.samples]))
        with self.assertRaisesRegex(ValueError, "frozen pre-fader input: frame"):
            CHECK["verify_capture"](self.root, SIGNAL["CHANNEL"])


class AudioCaptureTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = TemporaryDirectory(prefix="ostf-audio-freeze-capture-")
        cls.addClassCleanup(temp.cleanup)
        cls.root = Path(temp.name)

        original = SIGNAL["rewrite"](FIXTURE.read_bytes(), configure_recording, "source")
        project = SIGNAL["_open_draft_track_freeze_archive"](original, SIGNAL["LIMITS"])
        wav = project.resolve_resource("production.json", "productionAsset", "source-audio")
        cls.original_samples = list(CHECK["pcm16"](wav.copy_bytes(), "test recording"))
        cls.samples = [0] * 3750 + cls.original_samples[1500:16500] + [0] * 3750
        make_capture(cls.root, original, "source", cls.samples, 3840)

    def test_audio_capture_matches_the_bound_original_region(self):
        evidence = self.root / "verified.json"
        result = subprocess.run([sys.executable, CHECKER, self.root, "--channel", "source", "--track-kind", "audio",
                                 "--host-build", "synthetic audio fixture", "--evidence", evidence],
                                capture_output=True, text=True, timeout=60)
        self.assertEqual(result.returncode, 0, result.stderr)
        proof = json.loads(evidence.read_bytes())
        self.assertEqual(proof["trackKind"], "audio")
        self.assertEqual(len(proof["captureSha256"]), 30)
        replay = subprocess.run([sys.executable, CHECKER, self.root, "--channel", "source", "--track-kind", "audio",
                                 "--verify-evidence", evidence], capture_output=True, text=True, timeout=60)
        self.assertEqual(replay.returncode, 0, replay.stderr)

    def test_capture_report_verifies_host_files_and_source_commit(self):
        with TemporaryDirectory(prefix="ostf-freeze-host-evidence-") as folder:
            binary = Path(folder) / "daw.exe"
            transaction_log = Path(folder) / "transactions.jsonl"
            evidence = Path(folder) / "report.json"
            binary.write_bytes(b"fixture build")
            transaction_log.write_bytes(b'{"stage":"frozen"}\n')
            commit = "a" * 40
            command = [sys.executable, CHECKER, self.root, "--channel", "source", "--track-kind", "audio"]
            bindings = ["--host-evidence", binary, transaction_log, "--source-commit", commit]
            result = subprocess.run([*command, *bindings, "--host-build", "fixture", "--evidence", evidence],
                                    capture_output=True, text=True, timeout=60)
            self.assertEqual(result.returncode, 0, result.stderr)
            report_bytes = evidence.read_bytes()
            report = json.loads(report_bytes)
            self.assertEqual(report["sourceCommit"], commit)
            self.assertEqual(report["hostExecutableSha256"], sha256(binary.read_bytes()).hexdigest())
            self.assertEqual(report["hostTransactionLogSha256"], sha256(transaction_log.read_bytes()).hexdigest())
            replay = [*command, *bindings, "--verify-evidence", evidence]
            result = subprocess.run(replay, capture_output=True, text=True, timeout=60)
            self.assertEqual(result.returncode, 0, result.stderr)

            request = CHECK["capture_request"]("source", "audio", None)
            with self.assertRaisesRegex(ValueError, "source commit differs"):
                CHECK["verify_evidence"](report, request, report["captureSha256"], source_commit="b" * 40)
            with self.assertRaisesRegex(ValueError, "checker differs"):
                CHECK["verify_evidence"]({**report, "checkerSha256": "0" * 64}, request,
                                         report["captureSha256"], source_commit=commit)
            transaction_log.write_bytes(b'{"stage":"mixed"}\n')
            result = subprocess.run(replay, capture_output=True, text=True, timeout=60)
            self.assertEqual(result.returncode, 1)
            self.assertIn("differs from recorded hostTransactionLogSha256", result.stderr)
            self.assertEqual(evidence.read_bytes(), report_bytes)

    def test_adapter_runs_the_base_capture(self):
        result, _, _, evidence = invoke_adapter(self, self.root, "copy")
        self.assertEqual(result.returncode, 0, result.stderr)
        proof = json.loads(evidence.read_bytes())
        self.assertEqual(proof["captureVersion"], 1)
        self.assertEqual(proof["captureRequest"]["stages"], list(CHECK["STAGES"]))
        self.assertEqual(len(proof["captureSha256"]), 30)

    def test_audio_capture_detects_wrong_source_offset(self):
        path = self.root / "live-pre-fader.wav"
        self.addCleanup(path.write_bytes, path.read_bytes())
        wrong = [0] * 3750 + self.original_samples[:15000] + [0] * 3750
        path.write_bytes(SIGNAL["wave_bytes"](wrong))
        with self.assertRaisesRegex(ValueError, "live original region: frame"):
            CHECK["verify_capture"](self.root, "source", "audio")

    def test_audio_unfreeze_detects_a_changed_region(self):
        path = self.root / "unfrozen.ostfp"
        prior = path.read_bytes()
        self.addCleanup(path.write_bytes, prior)
        changed = SIGNAL["rewrite"](prior, lambda production, _: production["audioRegions"][0].update(
            sourceStartFrame=1501,
        ), "source")
        path.write_bytes(changed)
        with self.assertRaisesRegex(ValueError, "unfrozen: unexpected Production change"):
            CHECK["verify_capture"](self.root, "source", "audio")


def configure_recording(production, channel):
    post = channel["sends"][0]
    post.update(enabled=True, gainDb=SIGNAL["HALF_DB"])
    channel["sends"].append({**post, "id": "recording-pre", "preFader": True})
    production["audioRegions"][0].update(
        startTick=640, durationTicks=2560, sourceStartFrame=1500, sourceFrameCount=15000,
    )


def make_all_track_capture(root):
    audio_input = SIGNAL["rewrite"](FIXTURE.read_bytes(), configure_recording, "source")
    original = SIGNAL["rewrite"](audio_input, SIGNAL["configure"])
    project = SIGNAL["_open_draft_track_freeze_archive"](original, SIGNAL["LIMITS"])
    wav = project.resolve_resource("production.json", "productionAsset", "source-audio")
    audio_samples = [0] * 3750 + list(CHECK["pcm16"](wav.copy_bytes(), "source"))[1500:16500] + [0] * 3750
    midi_wav = SIGNAL["wave_bytes"](SIGNAL["render_chain"](project, []))
    make_capture(root, original, "source", audio_samples, 3840)
    base = (root / "undo.ostfp").read_bytes()
    both = stage_draft_track_freeze(
        base, SIGNAL["LIMITS"], midi_wav, channel_id="melody", render_asset_id="midi-freeze",
        end_tick=SIGNAL["END"], input_project_sha256=sha256(base).hexdigest(),
    ).output.copy_bytes()
    gain = CHECK["COMPETING_GAIN"]
    winner = SIGNAL["rewrite"](both, lambda _, row: row.update(gainDb=20 * log10(gain)), "source")
    live = stage_draft_track_unfreeze_all(
        winner, SIGNAL["LIMITS"], expected_project_sha256=sha256(winner).hexdigest(),
    ).output.copy_bytes()
    stages = CHECK["BATCH_STAGES"]
    packages = (both, winner, winner, winner, live, winner, live)
    for stage, package in zip(stages, packages, strict=True):
        (root / f"{stage}.ostfp").write_bytes(package)
        (root / f"{stage}-midi-pre-fader.wav").write_bytes(midi_wav)
        fader = 0.5 if stage == "batch-frozen" else gain
        for kind, scale in zip(CHECK["STEMS"], (1, 0.5, 0.5 * fader, 0.5 + 1.5 * fader), strict=True):
            (root / f"{stage}-{kind}.wav").write_bytes(SIGNAL["wave_bytes"]([round(sample * scale) for sample in audio_samples]))
    outcomes = ("baseline", "saved", "saved", "rejected", "rejected", "saved", "saved", "saved")
    revisions = (0, 1, 2, 2, 2, 3, 4, 5)
    rows = []
    for stage, package, outcome, revision in zip(("undo", *stages), (base, *packages), outcomes, revisions, strict=True):
        selected = {} if stage in ("batch-live", "batch-redo") else {"source": "fixture-freeze"}
        if stage not in ("undo", "batch-live", "batch-redo"):
            selected["melody"] = "midi-freeze"
        row = {"stage": stage, "outcome": outcome, "projectRevision": 10 + revision, "storageRevision": 4 + revision,
               "projectSha256": sha256(package).hexdigest(), "selectedRenderAssetIds": selected}
        if stage in ("batch-conflict", "batch-stale", "batch-live"):
            row["expectedProjectSha256"] = sha256(winner if stage == "batch-live" else both).hexdigest()
        rows.append(row)
    (root / "all-track-unfreeze.json").write_text(json.dumps({"stages": rows}), encoding="utf-8")


class AllTrackCaptureTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = TemporaryDirectory(prefix="ostf-all-track-capture-")
        cls.addClassCleanup(temp.cleanup)
        cls.root = Path(temp.name)
        make_all_track_capture(cls.root)

    def replace(self, name, content):
        path = self.root / name
        self.addCleanup(path.write_bytes, path.read_bytes())
        path.write_bytes(content)

    def verify(self):
        return CHECK["verify_capture"](self.root, "source", "audio", all_track_midi="melody")

    def test_all_track_profile_collects_both_inputs_with_adapter(self):
        result, _, output, evidence = invoke_adapter(self, self.root, "copy", all_track_midi="melody")
        self.assertEqual(result.returncode, 0, result.stderr)
        proof = json.loads(evidence.read_bytes())
        self.assertEqual(proof["captureVersion"], 4)
        self.assertEqual(proof["midiChannelId"], "melody")
        self.assertEqual(len(proof["captureSha256"]), 73)
        self.assertIn("batch-redo-midi-pre-fader.wav", proof["captureSha256"])
        replay = subprocess.run([sys.executable, CHECKER, output, "--channel", "source", "--track-kind", "audio",
                                 "--all-track-unfreeze", "melody", "--verify-evidence", evidence],
                                capture_output=True, text=True, timeout=60)
        self.assertEqual(replay.returncode, 0, replay.stderr)

    def test_partial_unfreeze_cannot_be_recorded_as_all_live(self):
        partial = stage_draft_track_unfreeze(
            (self.root / "batch-winner.ostfp").read_bytes(), SIGNAL["LIMITS"], channel_id="source",
            expected_project_sha256=sha256((self.root / "batch-winner.ostfp").read_bytes()).hexdigest(),
        ).output
        self.replace("batch-live.ostfp", partial.copy_bytes())
        with self.assertRaisesRegex(ValueError, "batch-live: expected both tracks live"):
            self.verify()

    def test_undo_cannot_rewrite_the_restored_zip(self):
        archive = (self.root / "batch-undo.ostfp").read_bytes()
        self.replace("batch-undo.ostfp", archive[:-2] + b"\x01\x00!")
        with self.assertRaisesRegex(ValueError, "batch-undo: expected exact saved ZIP bytes"):
            self.verify()

    def test_rejected_all_track_edit_cannot_advance_storage_revision(self):
        trace = json.loads((self.root / "all-track-unfreeze.json").read_bytes())
        conflict = next(row for row in trace["stages"] if row["stage"] == "batch-conflict")
        conflict["storageRevision"] += 1
        self.replace("all-track-unfreeze.json", json.dumps(trace).encode())
        with self.assertRaisesRegex(ValueError, "unexpected revision change at batch-conflict"):
            self.verify()

    def test_live_midi_input_must_match_the_deterministic_source(self):
        samples = CHECK["pcm16"]((self.root / "batch-live-midi-pre-fader.wav").read_bytes(), "live MIDI")
        self.replace("batch-live-midi-pre-fader.wav", SIGNAL["wave_bytes"]([-sample for sample in samples]))
        with self.assertRaisesRegex(ValueError, "batch-live MIDI versus deterministic render"):
            self.verify()


def make_rerender_capture(root, original, channel, samples, end_tick):
    make_capture(root, original, channel, samples, end_tick)
    base = (root / "undo.ostfp").read_bytes()
    gain = CHECK["COMPETING_GAIN"]
    winner = SIGNAL["rewrite"](base, lambda _, row: row.update(gainDb=20 * log10(gain)), channel)
    replaced = stage_draft_track_rerender(
        winner, SIGNAL["LIMITS"], SIGNAL["wave_bytes"](samples),
        channel_id=channel, render_asset_id="new-freeze", end_tick=end_tick,
        input_project_sha256=sha256(winner).hexdigest(),
    ).output.copy_bytes()
    stages = CHECK["RERENDER_STAGES"]
    packages = (winner, winner, winner, replaced, winner, replaced)
    scales = (1, 0.5, 0.5 * gain, 0.5 + 1.5 * gain)
    wavs = {kind: SIGNAL["wave_bytes"]([round(sample * scale) for sample in samples])
            for kind, scale in zip(CHECK["STEMS"], scales, strict=True)}
    for stage, package in zip(stages, packages, strict=True):
        (root / f"{stage}.ostfp").write_bytes(package)
        for kind, wav in wavs.items():
            (root / f"{stage}-{kind}.wav").write_bytes(wav)

    outcomes = ("baseline", "saved", "rejected", "rejected", "saved", "saved", "saved")
    revisions = (0, 1, 1, 1, 2, 3, 4)
    rows = []
    for stage, outcome, revision, package in zip(("undo", *stages), outcomes, revisions, (base, *packages), strict=True):
        row = {"stage": stage, "outcome": outcome, "projectRevision": 10 + revision,
               "storageRevision": 4 + revision, "projectSha256": sha256(package).hexdigest(),
               "selectedRenderAssetId": "new-freeze" if stage in ("rerender-saved", "rerender-redo") else "fixture-freeze"}
        if stage in ("rerender-save-conflict", "rerender-stale", "rerender-saved"):
            row["inputProjectSha256"] = sha256(winner if stage == "rerender-saved" else base).hexdigest()
        rows.append(row)
    (root / "rerender.json").write_text(json.dumps({"stages": rows}), encoding="utf-8")


class RerenderCaptureTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = TemporaryDirectory(prefix="ostf-rerender-capture-")
        cls.addClassCleanup(temp.cleanup)
        cls.root = Path(temp.name)
        original = SIGNAL["rewrite"](FIXTURE.read_bytes(), configure_recording, "source")
        project = SIGNAL["_open_draft_track_freeze_archive"](original, SIGNAL["LIMITS"])
        wav = project.resolve_resource("production.json", "productionAsset", "source-audio")
        samples = [0] * 3750 + list(CHECK["pcm16"](wav.copy_bytes(), "source"))[1500:16500] + [0] * 3750
        make_rerender_capture(cls.root, original, "source", samples, 3840)

    def replace(self, name, content):
        path = self.root / name
        self.addCleanup(path.write_bytes, path.read_bytes())
        path.write_bytes(content)

    def test_rerender_adapter_audio(self):
        result, _, output, evidence = invoke_adapter(self, self.root, "copy", rerender=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        proof = json.loads(evidence.read_bytes())
        self.assertEqual(proof["captureVersion"], 3)
        self.assertEqual(proof["captureRequest"]["rerenderTrace"], "rerender.json")
        self.assertEqual(len(proof["captureSha256"]), 61)
        replay = subprocess.run([sys.executable, CHECKER, output, "--channel", "source", "--track-kind", "audio",
                                 "--rerender", "--verify-evidence", evidence], capture_output=True, text=True, timeout=60)
        self.assertEqual(replay.returncode, 0, replay.stderr)

    def test_rerender_midi(self):
        with TemporaryDirectory(prefix="ostf-midi-rerender-capture-") as folder:
            root = Path(folder)
            original = SIGNAL["rewrite"](FIXTURE.read_bytes(), SIGNAL["configure"])
            project = SIGNAL["_open_draft_track_freeze_archive"](original, SIGNAL["LIMITS"])
            samples = SIGNAL["render_chain"](project, [])
            make_rerender_capture(root, original, SIGNAL["CHANNEL"], samples, SIGNAL["END"])
            self.assertEqual(len(CHECK["verify_capture"](root, SIGNAL["CHANNEL"], rerender=True)), 61)

    def test_replacement_cannot_pin_the_stale_snapshot(self):
        def use_stale_input(production, _):
            production["trackFreezes"][0]["inputProjectSha256"] = sha256((self.root / "undo.ostfp").read_bytes()).hexdigest()

        original = (self.root / "rerender-saved.ostfp").read_bytes()
        self.replace("rerender-saved.ostfp", SIGNAL["rewrite"](original, use_stale_input, "source"))
        with self.assertRaisesRegex(ValueError, "rerender-saved: invalid replacement record or input digest"):
            CHECK["verify_capture"](self.root, "source", "audio", rerender=True)

    def test_rerender_undo_requires_exact_archive(self):
        original = (self.root / "rerender-undo.ostfp").read_bytes()
        self.replace("rerender-undo.ostfp", original[:-2] + b"\x01\x00!")
        with self.assertRaisesRegex(ValueError, "rerender-undo: expected exact saved ZIP bytes"):
            CHECK["verify_capture"](self.root, "source", "audio", rerender=True)

    def test_replacement_keeps_the_winning_fader_in_master_audio(self):
        self.replace("rerender-saved-master.wav", (self.root / "mixed-master.wav").read_bytes())
        with self.assertRaisesRegex(ValueError, "rerender-saved master: frame"):
            CHECK["verify_capture"](self.root, "source", "audio", rerender=True)

    def test_redo_requires_selection_of_the_new_asset_even_with_equal_pcm(self):
        trace = json.loads((self.root / "rerender.json").read_bytes())
        trace["stages"][-1]["selectedRenderAssetId"] = "fixture-freeze"
        self.replace("rerender.json", json.dumps(trace).encode())
        with self.assertRaisesRegex(ValueError, "wrong selected render at rerender-redo"):
            CHECK["verify_capture"](self.root, "source", "audio", rerender=True)


def add_polarity(production, channel):
    channel["deviceIds"].append(POLARITY)
    production["devices"].append({
        "id": POLARITY, "role": "effect", "enabled": False, "bypass": False,
        "plugin": {"format": "builtin", "pluginId": POLARITY, "name": "Fixture polarity"},
    })
    production["automation"] = [
        {"id": "polarity-enabled", "target": {"kind": "deviceControl", "deviceId": POLARITY, "parameter": "enabled"},
         "valueType": "boolean", "interpolation": "step", "points": [{"atTick": 0, "value": False}]}
    ]


class DeviceEditCaptureTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = TemporaryDirectory(prefix="ostf-device-edit-capture-")
        cls.addClassCleanup(temp.cleanup)
        cls.root = Path(temp.name)
        original = SIGNAL["rewrite"](FIXTURE.read_bytes(), configure_recording, "source")
        original = SIGNAL["rewrite"](original, add_polarity, "source")
        project = SIGNAL["_open_draft_track_freeze_archive"](original, SIGNAL["LIMITS"])
        wav = project.resolve_resource("production.json", "productionAsset", "source-audio")
        samples = [0] * 3750 + list(CHECK["pcm16"](wav.copy_bytes(), "source"))[1500:16500] + [0] * 3750
        make_capture(cls.root, original, "source", samples, 3840, device_edit=True)

    def replace(self, name, content):
        path = self.root / name
        self.addCleanup(path.write_bytes, path.read_bytes())
        path.write_bytes(content)

    def test_adapter_runs_and_records_request_and_capture_hashes(self):
        result, adapter, output, evidence = invoke_adapter(self, self.root, "copy", device_edit=POLARITY)
        self.assertEqual(result.returncode, 0, result.stderr)
        proof = json.loads(evidence.read_bytes())
        self.assertEqual(proof["adapterSha256"], sha256(adapter.read_bytes()).hexdigest())
        request_bytes = json.dumps(proof["captureRequest"], ensure_ascii=False, indent=2).encode() + b"\n"
        self.assertEqual(proof["captureRequestSha256"], sha256(request_bytes).hexdigest())
        self.assertEqual(len(proof["captureSha256"]), 56)
        self.assertEqual(proof["captureSha256"]["compound-edit.ostfp"],
                         sha256((output / "compound-edit.ostfp").read_bytes()).hexdigest())

        replay = [sys.executable, CHECKER, output, "--channel", "source", "--track-kind", "audio",
                  "--device-edit", POLARITY, "--verify-evidence", evidence]
        replayed = subprocess.run(replay, capture_output=True, text=True, timeout=60)
        self.assertEqual(replayed.returncode, 0, replayed.stderr)
        self.assertIn("11 archive checkpoints and 44 audio captures verified against the report", replayed.stdout)
        wave_path = output / "live-master.wav"
        original = wave_path.read_bytes()
        # An additional RIFF chunk changes the capture bytes without changing its decoded PCM.
        extension = b"JUNK\x02\x00\x00\x00\x00\x00"
        changed = original[:4] + (len(original) + len(extension) - 8).to_bytes(4, "little") + original[8:] + extension
        wave_path.write_bytes(changed)
        hashes = CHECK["verify_capture"](output, "source", "audio", POLARITY)
        self.assertNotEqual(hashes[wave_path.name], proof["captureSha256"][wave_path.name])
        rejected = subprocess.run(replay, capture_output=True, text=True, timeout=60)
        self.assertNotEqual(rejected.returncode, 0)
        self.assertIn("live-master.wav: SHA-256 differs from the report.", rejected.stderr)
        self.assertEqual(json.loads(evidence.read_bytes()), proof)

        request = CHECK["capture_request"]("source", "audio", POLARITY)
        with self.assertRaisesRegex(ValueError, "capture profile differs"):
            CHECK["verify_evidence"]({**proof, "deviceId": "other"}, request, proof["captureSha256"])
        with self.assertRaisesRegex(ValueError, "recorded adapter request differs"):
            CHECK["verify_evidence"]({**proof, "captureRequestSha256": "0" * 64}, request, proof["captureSha256"])

    def test_adapter_nonzero_exit_does_not_write_evidence(self):
        result, _, _, evidence = invoke_adapter(self, self.root, "fail", device_edit=POLARITY)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("exit status 17", result.stderr)
        self.assertFalse(evidence.exists())

    def test_incomplete_adapter_capture_does_not_write_evidence(self):
        result, _, _, evidence = invoke_adapter(self, self.root, "missing", device_edit=POLARITY)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("compound-redo-master.wav", result.stderr)
        self.assertFalse(evidence.exists())

    def test_adapter_timeout_does_not_write_evidence(self):
        result, _, _, evidence = invoke_adapter(self, self.root, "slow", device_edit=POLARITY, adapter_timeout=1)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("1-second timeout", result.stderr)
        self.assertFalse(evidence.exists())

    def test_adapter_does_not_start_in_an_occupied_directory(self):
        result, _, output, evidence = invoke_adapter(self, self.root, "copy", device_edit=POLARITY, occupied=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Adapter capture directory must be empty", result.stderr)
        self.assertEqual([path.name for path in output.iterdir()], ["stale.txt"])
        self.assertFalse(evidence.exists())

    def test_extended_audio_capture_writes_v2_evidence(self):
        evidence = self.root / "verified-edit.json"
        result = subprocess.run([sys.executable, CHECKER, self.root, "--channel", "source", "--track-kind", "audio",
                                 "--device-edit", POLARITY, "--host-build", "synthetic audio fixture",
                                 "--evidence", evidence], capture_output=True, text=True, timeout=60)
        self.assertEqual(result.returncode, 0, result.stderr)
        proof = json.loads(evidence.read_bytes())
        self.assertEqual(proof["captureVersion"], 2)
        self.assertEqual(proof["deviceId"], POLARITY)
        self.assertEqual(len(proof["captureSha256"]), 56)

    def test_extended_midi_capture(self):
        def configure(production, channel):
            SIGNAL["configure"](production, channel)
            production["devices"].pop()
            channel["deviceIds"].pop()
            add_polarity(production, channel)

        def instrument_only(production, channel):
            production["devices"].pop()
            channel["deviceIds"].pop()
            production.pop("automation")

        with TemporaryDirectory(prefix="ostf-midi-edit-capture-") as folder:
            root = Path(folder)
            original = SIGNAL["rewrite"](FIXTURE.read_bytes(), configure)
            # Use the synthetic instrument alone to compute the disabled-insert baseline.
            signal_input = SIGNAL["rewrite"](original, instrument_only)
            instrument = SIGNAL["_open_draft_track_freeze_archive"](signal_input, SIGNAL["LIMITS"])
            samples = SIGNAL["render_chain"](instrument, [])
            make_capture(root, original, SIGNAL["CHANNEL"], samples, SIGNAL["END"], device_edit=True)
            self.assertEqual(len(CHECK["verify_capture"](root, SIGNAL["CHANNEL"], "midi", POLARITY)), 56)

    def test_rejected_edit_cannot_advance_revision(self):
        trace = json.loads((self.root / "device-edits.json").read_bytes())
        trace["stages"][1]["projectRevision"] += 1
        self.replace("device-edits.json", json.dumps(trace).encode())
        with self.assertRaisesRegex(ValueError, "unexpected revision change at edit-denied"):
            CHECK["verify_capture"](self.root, "source", "audio", POLARITY)

    def test_compound_edit_requires_the_changed_pre_fader_signal(self):
        self.replace("compound-edit-pre-fader.wav", (self.root / "unfrozen-pre-fader.wav").read_bytes())
        with self.assertRaisesRegex(ValueError, "compound-edit pre-fader input: frame"):
            CHECK["verify_capture"](self.root, "source", "audio", POLARITY)

    def test_compound_undo_preserves_the_exact_frozen_zip(self):
        changed = (self.root / "compound-undo.ostfp").read_bytes()
        self.replace("compound-undo.ostfp", changed[:-2] + b"\x01\x00!")
        with self.assertRaisesRegex(ValueError, "compound-undo: expected exact bytes"):
            CHECK["verify_capture"](self.root, "source", "audio", POLARITY)


if __name__ == "__main__":
    unittest.main()
