# SPDX-License-Identifier: MIT
"""Check declarative receiver snapshots without claiming a live DAW capture."""

from base64 import b64encode
from copy import deepcopy
from importlib import import_module
from io import BytesIO
import json
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from xml.etree import ElementTree
from zipfile import ZipFile

receiver = import_module("check-retained-dawproject-capture")
evidence = import_module("check-retained-dawproject-evidence")
exporter = import_module("export-retained-dawproject")
web_audio = import_module("check-retained-dawproject-web-audio")
rate_conversion = import_module("check-retained-rate-conversion")
pcm_window = import_module("check-retained-host-pcm-window")
lane_upgrade = import_module("upgrade-retained-dawproject")
IDENTITY = {
    "dawprojectSha256": "a" * 64, "savedHostProjectSha256": "b" * 64,
    "exportWaveSha256": "c" * 64, "hostBuildDeclared": "Authored control",
}
REPORT = {**IDENTITY, "targetFrameRange": [12000, 42000], "exportFrameRange": [0, 43200]}
RECEIPT = {
    **IDENTITY, "format": receiver.HOST_TIMELINE_FORMAT, "exportFrameRange": REPORT["exportFrameRange"],
    "sampleRateHz": 48000,
    "stages": [{"stage": stage, "clipFrameRange": frames} for stage, frames in (
        ("import", [0, 30000]), ("place", [12000, 42000]), ("undo", [0, 30000]),
        ("redo", [12000, 42000]), ("reopen", [12000, 42000]),
    )],
}


class RetainedReceivingTimelineTests(unittest.TestCase):
    def test_retained_pair_keeps_each_opened_digest_and_requires_common_source(self):
        def capture(host, project, source):
            return {"targetFrameRange": [12000, 42000]}, {
                "receiving-timeline.json": json.dumps({"hostBuildDeclared": host}).encode(),
                "export.json": json.dumps({"dawprojectSha256": receiver.digest(project),
                                           "archiveIdentity": {"sha256": source}}).encode(),
                "handoff.dawproject": project,
            }

        primary = capture("Primary", b"legacy", "source-archive")
        peer = capture("Peer", b"current", "source-archive")
        with patch.object(evidence.UPGRADE, "upgrade", return_value=(b"current", "track")):
            with patch.object(evidence, "verify", side_effect=[primary, peer]):
                report, files = evidence.verify_pair(Path("primary"), Path("peer"))
                self.assertEqual(report["hosts"]["Primary"]["openedDawprojectSha256"], receiver.digest(b"legacy"))
                self.assertEqual(report["hosts"]["Peer"]["openedDawprojectSha256"], receiver.digest(b"current"))
                self.assertEqual(files["primary/handoff.dawproject"], b"legacy")
                self.assertEqual(files["peer/handoff.dawproject"], b"current")
            with patch.object(evidence, "verify", side_effect=[primary, capture("Peer", b"current", "other")]):
                with self.assertRaisesRegex(ValueError, "did not use the same source"):
                    evidence.verify_pair(Path("primary"), Path("peer"))
            with patch.object(evidence, "verify", side_effect=[primary, primary]):
                with self.assertRaisesRegex(ValueError, "distinct receiving host"):
                    evidence.verify_pair(Path("primary"), Path("peer"))

    def test_audio_import_requires_the_exact_embedded_wave(self):
        wave = b"embedded WAV"
        for declared in (None, receiver.digest(b"another WAV")):
            with self.subTest(declared=declared), self.assertRaises(receiver.ReceivingHandoffError) as stale:
                evidence.check_import_mode({"inputMode": "audio-media", "inputWaveSha256": declared}, wave, "f" * 64)
            self.assertEqual(stale.exception.report["findings"][0]["pointer"], "/inputWaveSha256")
        host = {"inputMode": "audio-media", "inputWaveSha256": receiver.digest(wave)}
        self.assertEqual(evidence.check_import_mode(host, wave, "f" * 64), "audio-media")

    def test_peer_comparison_requires_a_direct_dawproject_import(self):
        for mode in ("native-resave", "audio-media"):
            capture = ({}, {"receiving-timeline.json": json.dumps({"inputMode": mode}).encode()})
            with self.subTest(mode=mode), patch.object(evidence, "verify", side_effect=[capture, capture]):
                with self.assertRaisesRegex(ValueError, "second direct import"):
                    evidence.verify_pair(Path("primary"), Path("peer"))

    def test_saved_binding_requires_review_and_matches_exact_project_and_frame_types(self):
        files = {"saved.project": b"native save"}
        capture = {"dawprojectSha256": "a" * 64, "receivingTimeline": {"receiptSha256": "b" * 64},
                   "sampleRateHz": 48000, "exportWaveSha256": "c" * 64}
        report = {"channels": {"mono": capture}, "targetFrameRange": [0, 100], "savedMediaSha256": "d" * 64}
        with self.assertRaises(receiver.ReceivingHandoffError) as missing:
            evidence.saved_binding(report, files)
        self.assertEqual(missing.exception.report["findings"][0]["code"], "HANDOFF_SOURCE_REVIEW_REQUIRED")
        report["reviewedSource"] = {"archiveSha256": "e" * 64, "receiptSha256": "f" * 64}
        capture["retainedRenderReview"] = {
            "status": "verified",
            "subjects": {name: {"sha256": "1" * 64, "byteLength": 32}
                         for name in receiver.RETAINED_RENDER_SUBJECT_NAMES},
        }
        record = evidence.saved_binding(report, files)
        evidence.check_saved_binding(json.loads(json.dumps(record)), record)
        for field, replacement in (("targetFrameRange", [False, 100]),
                                   ("savedProject", {"sha256": "2" * 64, "byteLength": 11})):
            with self.subTest(field=field), self.assertRaises(receiver.ReceivingHandoffError) as stale:
                evidence.check_saved_binding({**record, field: replacement}, record)
            self.assertEqual(stale.exception.report["findings"][0]["pointer"], f"/{field}")

    def test_replacement_compares_reviewed_clip_after_checking_previous_native_save(self):
        previous = {"format": "binding", "dawprojectSha256": "a" * 64, "savedProject": {"sha256": "b" * 64},
                    "source": {"archiveSha256": "c" * 64}, "retainedRenderSubjects": {"input": "d" * 64},
                    "sampleRateHz": 48000, "targetFrameRange": [12000, 42000], "reopenedWaveSha256": "e" * 64}
        current = {**previous, "savedProject": {"sha256": "f" * 64}, "reopenedWaveSha256": "1" * 64}
        with patch.object(evidence, "verify", return_value=({}, {})), patch.object(evidence, "saved_binding", return_value=previous):
            with patch.object(evidence.EXPORT, "read_bounded", return_value=json.dumps(previous).encode()):
                verified = evidence.verify_replacement(Path("old"), Path("old.json"), current)
                self.assertEqual(verified["previousSavedProject"], previous["savedProject"])
                for field, value in (("previousSavedHostProjectSha256", "0" * 64),
                                     ("targetFrameRange", [12001, 42001]), ("sampleRateHz", 44100),
                                     ("retainedRenderSubjects", {"input": "2" * 64})):
                    with self.subTest(field=field), self.assertRaises(receiver.ReceivingHandoffError) as stale:
                        evidence.verify_replacement(Path("old"), Path("old.json"), {**current, field: value})
                    self.assertEqual(stale.exception.report["findings"][0]["pointer"], f"/{field}")
            with patch.object(evidence.EXPORT, "read_bounded", return_value=json.dumps(current).encode()):
                with self.assertRaises(receiver.ReceivingHandoffError) as stale:
                    evidence.verify_replacement(Path("old"), Path("old.json"), current)
                self.assertEqual(stale.exception.report["findings"][0]["pointer"], "/savedProject")

    def test_native_resave_preserves_range_and_identifies_previous_project(self):
        first, end = REPORT["targetFrameRange"]
        parent = "f" * 64
        stages = [{"stage": stage, "clipFrameRange": [first, end]} for stage in ("open", "edit", "reopen")]
        receipt = {**RECEIPT, "inputMode": "native-resave", "stages": stages,
                   "previousSavedHostProjectSha256": parent}
        result = receiver.check_host_timeline(receipt, REPORT)
        self.assertEqual(result["previousSavedHostProjectSha256"], parent)
        self.assertEqual(result["stages"], ["open", "edit", "reopen"])
        for invalid in (None, REPORT["savedHostProjectSha256"], "not-a-digest"):
            with self.subTest(invalid=invalid), self.assertRaises(receiver.ReceivingHandoffError) as error:
                receiver.check_host_timeline({**receipt, "previousSavedHostProjectSha256": invalid}, REPORT)
            self.assertEqual(error.exception.report["findings"][0]["pointer"], "/previousSavedHostProjectSha256")
        bad_stages = [stages[0], {**stages[1], "clipFrameRange": [first + 1, end + 1]}, stages[-1]]
        with self.assertRaises(receiver.ReceivingHandoffError) as moved:
            receiver.check_host_timeline({**receipt, "stages": bad_stages}, REPORT)
        diagnostic = moved.exception.report["findings"][0]
        self.assertEqual(diagnostic["code"], "HANDOFF_CLIP_RANGE_CHANGED")
        self.assertEqual(diagnostic["pointer"], "/stages/1/clipFrameRange")
        bad_stages[1]["clipFrameRange"] = [True, end]
        with self.assertRaises(receiver.ReceivingHandoffError) as malformed:
            receiver.check_host_timeline({**receipt, "stages": bad_stages}, REPORT)
        self.assertEqual(malformed.exception.report["findings"][0]["code"], "SDK.INVALID_STRUCTURE")

    def test_evidence_reuses_only_the_saved_exporter_version(self):
        payload = exporter.dawproject_payload(b"fixture", 12000, 30000, application_version="1.0.0")
        self.assertEqual(evidence.replay_application_version(payload), "1.0.0")
        invalid = exporter.dawproject_payload(b"fixture", 12000, 30000, application_version="metadata")
        with self.assertRaisesRegex(ValueError, "recorded version"):
            evidence.replay_application_version(invalid)

    def test_retained_evidence_declares_mixdown_encoding_and_channel_gains(self):
        profile = {"mediaEncoding": "pcm16", "mixdownEncoding": "float32", "gainsDb": [-3]}
        _, mono = evidence.audio_profile(json.dumps(profile))
        self.assertEqual(mono, (("mono", -3, None),))
        _, stereo = evidence.audio_profile(json.dumps({**profile, "gainsDb": [-3, 0]}))
        self.assertEqual(stereo, (("left", -3, "left"), ("right", 0, "right")))
        _, exact = evidence.audio_profile(json.dumps({**profile, "mixdownEncoding": "pcm16", "gainsDb": []}))
        self.assertEqual(exact, (("mono", None, None),))
        for invalid in ({"gainsDb": []}, {"gainsDb": [False]}, {"gainsDb": [float("nan")]},
                        {"gainsDb": [-3, 0, 0]}, {"mediaEncoding": "float64"}, {"mixdownEncoding": "pcm16"}):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                evidence.audio_profile(json.dumps({**profile, **invalid}))

    def test_handoff_binds_original_archive_and_preset_even_when_audio_matches(self):
        coverage = {"sourceChannelId": "source", "startTick": 240, "durationTicks": 960}
        preset = {"id": "required-preset", "status": "verified-host-bytes",
                  "identity": {"sha256": "e" * 64, "byteLength": 39}}
        source = {"archiveIdentity": {"sha256": "a" * 64, "byteLength": 100},
                  "receiptSha256": "b" * 64, "waveSha256": "c" * 64, "pcmSha256": "d" * 64,
                  "coverage": coverage, "suppliedPreset": preset}
        route = [12000, 42000]
        handoff = {key: source[key] for key in ("archiveIdentity", "receiptSha256", "waveSha256",
                                                "pcmSha256", "suppliedPreset")}
        handoff.update(format="OSTF-RetainedDawprojectHandoff-1", dawprojectSha256="f" * 64,
                       targetFrameRange=route, sampleRateHz=48000, wavePath=receiver.WAVE_PATH,
                       sourceTickCoverage=coverage)
        receiver.verify_export_handoff(handoff, source, handoff["dawprojectSha256"], route)
        project_pin = handoff["dawprojectSha256"]
        subjects = {name: {"sha256": "a" * 64, "byteLength": 100}
                    for name in receiver.RETAINED_RENDER_SUBJECT_NAMES}
        authored = {**handoff, "retainedRenderSubjects": subjects}
        verified_source = {**source, "retainedRenderSubjects": subjects}
        self.assertEqual(receiver.verify_export_handoff(authored, source, project_pin, route),
                         {"status": "source-review-required"})
        self.assertEqual(receiver.verify_export_handoff(authored, verified_source, project_pin, route),
                         {"status": "verified", "subjects": subjects})
        changed_dsp = {**subjects, "dsp": {"sha256": "b" * 64, "byteLength": 100}}
        with self.assertRaises(receiver.ReceivingHandoffError) as stale:
            receiver.verify_export_handoff({**authored, "retainedRenderSubjects": changed_dsp},
                                           verified_source, project_pin, route)
        self.assertEqual(stale.exception.report["findings"][0]["code"], "SDK.STALE_ARTIFACT")
        self.assertEqual(stale.exception.report["findings"][0]["pointer"], "/retainedRenderSubjects/dsp")
        with self.assertRaises(receiver.ReceivingHandoffError) as absent:
            receiver.verify_export_handoff(handoff, verified_source, project_pin, route)
        self.assertEqual(absent.exception.report["findings"][0]["code"], "SDK.INVALID_STRUCTURE")
        for changed, field in (({**source, "archiveIdentity": {"sha256": "0" * 64}}, "archiveIdentity"),
                               ({**source, "receiptSha256": "0" * 64}, "receiptSha256"),
                               ({**source, "suppliedPreset": None}, "suppliedPreset")):
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, field):
                receiver.verify_export_handoff(handoff, changed, handoff["dawprojectSha256"], route)
        companion = {"reviewedRequiredCompanions": [{"id": "layout", "memberPath": "layout.json"}]}
        receiver.verify_export_handoff({**handoff, **companion}, {**source, **companion},
                                       handoff["dawprojectSha256"], route)
        with self.assertRaisesRegex(ValueError, "reviewedRequiredCompanions"):
            receiver.verify_export_handoff(handoff, {**source, **companion}, handoff["dawprojectSha256"], route)
        baked = {"bakedAutomationLaneIds": ["input-gain-linear"]}
        receiver.verify_export_handoff({**handoff, **baked}, {**source, **baked}, handoff["dawprojectSha256"], route)
        with self.assertRaisesRegex(ValueError, "bakedAutomationLaneIds"):
            receiver.verify_export_handoff(handoff, {**source, **baked}, handoff["dawprojectSha256"], route)

    def test_native_reader_rejects_incomplete_or_stale_pins_before_decoding(self):
        native = import_module("check-retained-wav-native-reader")
        raw, receipt = b"unparsed OSTFP", b"unparsed receipt"
        source_pin, receipt_pin = receiver.digest(raw), receiver.digest(receipt)
        for archive, handoff, message in (
            (source_pin, None, "Supply both"),
            ("0" * 64, receipt_pin, "SDK.STALE_ARTIFACT"),
            (source_pin, "0" * 64, "HANDOFF_RECEIPT_MISMATCH"),
        ):
            with self.subTest(message=message):
                with self.assertRaisesRegex(ValueError, message):
                    native.check(Path("not-opened"), raw, receipt, b"", expected_archive_sha256=archive,
                                 expected_receipt_sha256=handoff)

    def test_process_capture_uses_exact_export_identity_and_stereo_extent(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            export, pcm, receipt = (root / name for name in ("export.wav", "loopback.raw", "capture.json"))
            expected = struct.pack("<6f", 0, 0, .125, -.125, 0, 0)
            fmt = struct.pack("<HHIIHH", 3, 2, 48000, 384000, 8, 32)
            body = b"WAVEfmt " + struct.pack("<I", len(fmt)) + fmt
            body += b"data" + struct.pack("<I", len(expected)) + expected
            payload = b"RIFF" + struct.pack("<I", len(body)) + body
            export.write_bytes(payload)
            pcm.write_bytes(bytes(8) + expected + bytes(8))
            receipt.write_text(json.dumps({"processId": 2, "sampleRateHz": 48000, "channels": 2,
                                           "frames": 5, "packets": 1, "discontinuities": 0,
                                           "timestampErrors": 0}), encoding="utf8")
            report = {"exportFrameRange": [500, 503], "exportWaveSha256": receiver.digest(payload)}
            observed = receiver.check_process_playback(report, export, pcm, receipt, 1)
            self.assertEqual(observed["captureFrameRange"], [1, 4])
            self.assertEqual(observed["exportTimelineFrameRange"], [500, 503])
            self.assertTrue(observed["sampleValuesExactlyEqual"])
            self.assertFalse(receiver.check_process_playback(report, export, pcm, receipt, 2)["matches"])
            with self.assertRaisesRegex(ValueError, "export has changed"):
                receiver.check_process_playback({**report, "exportWaveSha256": "0" * 64}, export, pcm, receipt, 1)

    def test_legacy_lane_upgrade_preserves_media_and_is_idempotent(self):
        wave = receiver.encode_mono_pcm16(struct.pack("<hhh", 8192, -4096, 0))
        current = exporter.dawproject_payload(wave, 12000, 3)
        with ZipFile(BytesIO(current)) as original:
            xml = ElementTree.fromstring(original.read("project.xml"))
            lanes = xml.find("Arrangement/Lanes")
            track_lane = lanes[0]
            clips = track_lane[0]
            clips.set("track", track_lane.get("track"))
            lanes[0] = clips
            legacy = BytesIO()
            with ZipFile(legacy, "w") as archive:
                archive.writestr("project.xml", ElementTree.tostring(xml, encoding="utf-8"))
                archive.writestr("metadata.xml", original.read("metadata.xml"))
                archive.writestr(receiver.WAVE_PATH, wave)
            updated, track = lane_upgrade.upgrade(legacy.getvalue())
            self.assertEqual(track, "retained-track")
            self.assertNotEqual(legacy.getvalue(), updated)
            with ZipFile(BytesIO(updated)) as archive:
                self.assertEqual(archive.read(receiver.WAVE_PATH), wave)
                self.assertEqual(archive.read("metadata.xml"), original.read("metadata.xml"))
                self.assertEqual(archive.read("project.xml"), original.read("project.xml"))
        self.assertEqual(lane_upgrade.upgrade(updated), (updated, track))

    def test_daw_rate_conversion_requires_a_declared_end_rounding_policy(self):
        self.assertEqual(rate_conversion.output_range(12000, 42000, 44100, "up"), (11025, 38588))
        self.assertEqual(rate_conversion.output_range(12000, 42000, 44100, "down"), (11025, 38587))
        self.assertEqual(rate_conversion.output_range(12000, 42000, 96000, "up"), (24000, 84000))
        with self.assertRaisesRegex(ValueError, "whole frame"):
            rate_conversion.output_range(12001, 42001, 44100, "up")

    def test_converted_pcm_window_requires_exact_media_and_explicit_tail(self):
        checkpoint = "c" * 64
        source = struct.pack("<16h", 0, 0, 0, 0, 10, 20, 30, 40, 50, 0, 0, 0, 0, 0, 0, 0)
        converted = struct.pack("<5h", 10, 30, 50, 7, 3)
        mix = bytes(4) + converted + bytes(2)
        report = {
            "checkpointIdentity": {"sha256": checkpoint},
            "targetFrameRange": [4, 9],
            "playbackAudio": {"sampleRateHz": 48000, "frameCount": 5},
            "pcmWindow": {"frameRange": [0, 16], "sampleRateHz": 48000,
                          "pcm16leBase64": b64encode(source).decode("ascii"),
                          "pcmIdentity": pcm_window.byte_identity(source)},
        }
        with TemporaryDirectory() as directory:
            root = Path(directory)
            report_path, media, mixdown = (root / name for name in ("window.json", "converted.wav", "mix.wav"))
            report_path.write_text(json.dumps(report), encoding="utf-8")
            media.write_bytes(receiver.encode_mono_pcm16(converted, 24000))
            mixdown.write_bytes(receiver.encode_mono_pcm16(mix, 24000))
            verified = pcm_window.compare_window(report_path, mixdown, checkpoint,
                convert=(media, receiver.digest(media.read_bytes()), "up", 2))
            self.assertEqual(verified["frameRange"], [0, 8])
            self.assertEqual(verified["conversion"]["convertedClipFrameRange"], [2, 5])
            self.assertEqual(verified["conversion"]["tailFrames"], 2)
            with self.assertRaises(pcm_window.PlaybackRefused) as stale:
                pcm_window.compare_window(report_path, mixdown, checkpoint, convert=(media, "0" * 64, "up", 2))
            self.assertEqual(stale.exception.report["code"], "SDK.STALE_ARTIFACT")
            media.write_bytes(receiver.encode_mono_pcm16(converted[:6], 24000))
            with self.assertRaises(pcm_window.PlaybackRefused) as missing_tail:
                pcm_window.compare_window(report_path, mixdown, checkpoint,
                    convert=(media, receiver.digest(media.read_bytes()), "up", 0))
            failure = missing_tail.exception.report
            self.assertEqual((failure["code"], failure["frame"], failure["zone"]),
                             ("HANDOFF_PCM_MISMATCH", 5, "outside-clip"))
            self.assertEqual(mixdown.read_bytes(), receiver.encode_mono_pcm16(mix, 24000))

    def test_window_report_pin_refuses_changed_pcm_before_reading_media(self):
        checkpoint = "c" * 64
        archive = {"sha256": "a" * 64, "byteLength": 100}
        source = struct.pack("<4h", 0, 10, 20, 0)
        report = {
            "archiveIdentity": archive,
            "checkpointIdentity": {"sha256": checkpoint},
            "targetFrameRange": [1, 3],
            "playbackAudio": {"sampleRateHz": 48000, "frameCount": 2},
            "pcmWindow": {"frameRange": [0, 4], "sampleRateHz": 48000,
                          "pcm16leBase64": b64encode(source).decode("ascii"),
                          "pcmIdentity": pcm_window.byte_identity(source)},
        }
        encoded = json.dumps(report).encode()
        pin = receiver.digest(encoded)
        with TemporaryDirectory() as directory:
            root = Path(directory)
            report_path, mixdown = root / "window.json", root / "mix.wav"
            report_path.write_bytes(encoded)
            mix = receiver.encode_mono_pcm16(source, 48000)
            mixdown.write_bytes(mix)
            verified = pcm_window.compare_window(report_path, mixdown, checkpoint, report_sha256=pin,
                                                 archive_identity=archive)
            self.assertEqual(verified["windowReportIdentity"], pcm_window.byte_identity(encoded))
            with self.assertRaises(pcm_window.PlaybackRefused) as invalid:
                pcm_window.compare_window(report_path, mixdown, checkpoint, report_sha256="invalid")
            self.assertEqual(invalid.exception.report["code"], "SDK.INVALID_ARGUMENT")

            with patch.object(pcm_window.wave, "open", side_effect=AssertionError("opened the mixdown")):
                with self.assertRaises(pcm_window.PlaybackRefused) as foreign:
                    pcm_window.compare_window(report_path, mixdown, checkpoint, report_sha256=pin,
                                              archive_identity={**archive, "sha256": "b" * 64})
            self.assertEqual(foreign.exception.report["pointer"], "/archiveIdentity")

            altered = struct.pack("<4h", 0, 100, 200, 0)
            report["pcmWindow"]["pcm16leBase64"] = b64encode(altered).decode("ascii")
            report["pcmWindow"]["pcmIdentity"] = pcm_window.byte_identity(altered)
            report_path.write_text(json.dumps(report), encoding="utf-8")
            with patch.object(pcm_window.wave, "open", side_effect=AssertionError("opened the mixdown")):
                with self.assertRaises(pcm_window.PlaybackRefused) as stale:
                    pcm_window.compare_window(report_path, mixdown, checkpoint, report_sha256=pin)
            failure = stale.exception.report
            self.assertEqual((failure["code"], failure["targetId"], failure["pointer"]),
                             ("SDK.STALE_ARTIFACT", "window-report", "/windowReportIdentity/sha256"))
            self.assertEqual(mixdown.read_bytes(), mix)

    def test_web_audio_preflights_reviewed_window_before_opening_project(self):
        checkpoint = "c" * 64
        archive = {"sha256": "a" * 64, "byteLength": 100}
        observation = {"archiveIdentity": archive, "sampleRateHz": 4, "sourceFrameRange": [1, 3]}
        source = struct.pack("<8h", 0, 10, 20, 0, 0, 0, 0, 0)
        report = {
            "archiveIdentity": archive, "checkpointIdentity": {"sha256": checkpoint},
            "targetFrameRange": [1, 3], "playbackAudio": {"sampleRateHz": 4, "frameCount": 2},
            "pcmWindow": {"frameRange": [0, 8], "sampleRateHz": 4,
                          "pcm16leBase64": b64encode(source).decode("ascii"),
                          "pcmIdentity": pcm_window.byte_identity(source)},
        }
        encoded = json.dumps(report).encode()
        pin = receiver.digest(encoded)
        with TemporaryDirectory() as directory:
            root = Path(directory)
            window, source_report = root / "window.json", root / "source.json"
            output = root / "capture"
            window.write_bytes(encoded)
            web_audio.preflight_reviewed_window(observation, window, checkpoint, pin)
            for changed, digest, pointer in (
                (observation, "0" * 64, "/windowReportIdentity/sha256"),
                ({**observation, "archiveIdentity": None}, pin, "/archiveIdentity"),
                ({**observation, "archiveIdentity": {**archive, "sha256": "b" * 64}}, pin, "/archiveIdentity"),
                ([], pin, ""),
                ({**observation, "sampleRateHz": 8}, pin, "/pcmWindow/sampleRateHz"),
                ({**observation, "sourceFrameRange": [2, 4]}, pin, "/targetFrameRange"),
            ):
                with self.subTest(pointer=pointer, observation=changed):
                    source_report.write_text(json.dumps(changed), encoding="utf-8")
                    args = ["receiver", str(root / "unavailable-browser"), str(root / "unavailable-project"),
                            str(source_report), str(output), "--pcm16-window", "--reviewed-window", str(window),
                            "--expected-project-sha256", "a" * 64, "--expected-window-report-sha256", digest,
                            "--expected-checkpoint-sha256", checkpoint]
                    with patch.object(sys, "argv", args), patch.object(web_audio, "check") as opened, \
                            patch.object(sys, "stderr") as diagnostic, self.assertRaises(SystemExit) as stopped:
                        web_audio.main()
                    self.assertEqual(stopped.exception.code, 1)
                    opened.assert_not_called()
                    self.assertEqual(json.loads(diagnostic.write.call_args.args[0])["pointer"], pointer)
                    self.assertFalse(output.exists())

    def test_web_audio_frame_range_cross_rate_keeps_start_and_floors_end(self):
        self.assertEqual(web_audio.target_frame_range(12000, 42000, 48000, 48000), (12000, 42000))
        self.assertEqual(web_audio.target_frame_range(12000, 42000, 48000, 44100), (11025, 38587))
        with self.assertRaisesRegex(ValueError, "start must map to a whole output frame"):
            web_audio.target_frame_range(12001, 42001, 48000, 44100)

    def test_web_audio_refuses_changed_project_before_parsing_or_launch(self):
        with TemporaryDirectory() as directory:
            project = Path(directory) / "retained.dawproject"
            project.write_bytes(b"Not a zip")
            with patch.object(web_audio, "browser_capture") as capture:
                with self.assertRaises(web_audio.PlaybackRefused) as stale:
                    web_audio.check(Path("browser"), project, {}, expected_project_sha256="0" * 64)
                capture.assert_not_called()
            self.assertEqual((stale.exception.report["code"], stale.exception.report["pointer"]),
                             ("SDK.STALE_ARTIFACT", "/dawprojectSha256"))

    def test_web_audio_refuses_stale_media_before_launching_receiver(self):
        source_pcm = struct.pack("<h", 42) * 320
        wave = receiver.encode_mono_pcm16(source_pcm)
        with TemporaryDirectory() as directory:
            project = Path(directory) / "retained.dawproject"
            altered_wave = receiver.encode_mono_pcm16(struct.pack("<h", -42) * 320)
            project.write_bytes(exporter.dawproject_payload(altered_wave, 12000, 320))
            observation = {"sourceFrameRange": [12000, 12320], "sampleRateHz": 48000,
                           "waveSha256": web_audio.digest(wave), "pcmSha256": web_audio.digest(source_pcm)}
            with patch.object(web_audio, "browser_capture") as capture:
                with self.assertRaisesRegex(ValueError, "differs from the verified OSTFP observation"):
                    web_audio.check(Path("browser"), project, observation, 44100)
                capture.assert_not_called()

    def test_relocated_native_media_requires_exact_authorized_samples(self):
        placement = import_module("place-external-ostfp-audio")
        wave = receiver.encode_mono_pcm16(struct.pack("<5h", 0, 128, -256, 512, 0))
        report = {"waveSha256": receiver.digest(wave), "sourceFrameRange": [1, 4]}

        def float_wave(samples):
            pcm = struct.pack(f"<{len(samples)}f", *(sample / 32768 for sample in samples))
            fmt = struct.pack("<HHIIHH", 3, 1, 48000, 48000 * 4, 4, 32)
            body = b"WAVEfmt " + struct.pack("<I", len(fmt)) + fmt + b"data" + struct.pack("<I", len(pcm)) + pcm
            return b"RIFF" + struct.pack("<I", len(body)) + body

        pcm16 = receiver.encode_mono_pcm16(struct.pack("<3h", 128, -256, 512))
        for wav, encoding in ((pcm16, "pcm16"), (float_wave([128, -256, 512]), "float32")):
            checked = placement.inspect_native_media(report, wave, wav)
            self.assertEqual((checked["status"], checked["encoding"], checked["frameCount"]),
                             ("exact-samples", encoding, 3))
        for wav, pointer in ((float_wave([128, -255, 512]), "/nativeMedia/pcm"),
                             (float_wave([128, -256]), "/nativeMedia/frameCount")):
            with self.assertRaises(placement.SdkError) as refused:
                placement.inspect_native_media(report, wave, wav)
            self.assertEqual((refused.exception.diagnostic.code, refused.exception.pointer),
                             ("SDK.STALE_ARTIFACT", pointer))

    def test_external_placement_exports_only_the_authorized_crop(self):
        placement = import_module("place-external-ostfp-audio")
        pcm = struct.pack("<6h", 0, 100, 200, 300, 400, 0)
        wave = receiver.encode_mono_pcm16(pcm)
        report = {"waveSha256": receiver.digest(wave), "targetFrameRange": [2, 5],
                  "sourceFrameRange": [1, 4]}
        with TemporaryDirectory() as directory:
            output = Path(directory) / "saved.dawproject"
            result = placement.export_dawproject(report, wave, output)
            saved = output.read_bytes()
            self.assertEqual(result["sha256"], receiver.digest(saved))
            with ZipFile(output) as bundle:
                self.assertEqual(set(bundle.namelist()), {"project.xml", "metadata.xml", "audio/external.wav"})
                crop = bundle.read("audio/external.wav")
                self.assertEqual(crop, receiver.encode_mono_pcm16(pcm[2:8]))
                self.assertEqual(result["croppedWaveSha256"], receiver.digest(crop))
                clip = ElementTree.fromstring(bundle.read("project.xml")).find(".//Clip")
                self.assertEqual(round(float(clip.attrib["time"]) * 48000), 2)
            with self.assertRaises(placement.SdkError):
                placement.export_dawproject({**report, "waveSha256": "0" * 64}, wave, output)
            with self.assertRaises(FileExistsError):
                placement.export_dawproject(report, wave, output)
            self.assertEqual(output.read_bytes(), saved)

    def test_export_scopes_the_audio_to_a_parent_track_lane(self):
        wave = receiver.encode_mono_pcm16(struct.pack("<hhh", 8192, -4096, 0))
        package = exporter.dawproject_payload(wave, 12000, 3)
        with ZipFile(BytesIO(package)) as archive:
            self.assertEqual(archive.read(receiver.WAVE_PATH), wave)
            project = ElementTree.fromstring(archive.read("project.xml"))
        track = project.find("Structure/Track[@id='retained-track']")
        self.assertIsNotNone(track)
        arrangement = project.find("Arrangement/Lanes")
        self.assertIsNone(arrangement.find("Clips"))
        lane = arrangement.find("Lanes[@track='retained-track']")
        self.assertEqual(lane.get("timeUnit"), "seconds")
        clips = lane.find("Clips")
        self.assertIsNone(clips.get("track"))
        clip = clips.find("Clip")
        self.assertEqual(clip.get("time"), "0.25")
        self.assertEqual(round(float(clip.get("duration")) * receiver.RATE), 3)
        self.assertEqual(clip.find("Audio/File").attrib, {"path": receiver.WAVE_PATH, "external": "false"})

    def test_float_render_uses_declared_gain_and_preserves_surrounding_silence(self):
        source = struct.pack("<hh", 8192, -4096)
        gain = 10 ** (-3 / 20)
        capture = struct.pack("<ffff", 0, gain / 4, -gain / 8, 0)
        first, peak = receiver.compare_float_render(capture, source, 10, 11, 13, -3)
        self.assertIsNone(first)
        self.assertLess(peak, receiver.FLOAT_TOLERANCE)
        self.assertEqual(receiver.compare_float_render(capture, source, 10, 11, 13, 0)[0], 11)
        noisy = struct.pack("<f", 1e-10) + capture[4:]
        self.assertEqual(receiver.compare_float_render(noisy, source, 10, 11, 13, -3)[0], 10)
        shifted = capture[4:] + bytes(4)
        self.assertEqual(receiver.compare_float_render(shifted, source, 10, 11, 13, -3)[0], 10)
        stereo = b"".join(struct.pack("<ff", 0, value) for (value,) in struct.iter_unpack("<f", capture))
        self.assertIsNone(receiver.compare_float_render(stereo, source, 10, 11, 13, -3, "right")[0])
        self.assertEqual(receiver.compare_float_render(stereo, source, 10, 11, 13, -3, "left")[0], 11)
        with self.assertRaisesRegex(ValueError, "Non-finite Float32 sample at frame 12"):
            receiver.compare_float_render(capture[:8] + struct.pack("<f", float("nan")) + capture[12:],
                                          source, 10, 11, 13, -3)
        with self.assertRaisesRegex(ValueError, "finite positive scale"):
            receiver.compare_float_render(capture, source, 10, 11, 13, float("inf"))

    def test_float_wave_requires_complete_mono_48_khz_frames(self):
        samples = struct.pack("<f", 0.25)
        fmt = struct.pack("<HHIIHH", 3, 1, 48000, 192000, 4, 32)

        def wave(header, data_chunk):
            body = b"WAVEfmt " + struct.pack("<I", len(header)) + header + data_chunk
            return b"RIFF" + struct.pack("<I", len(body)) + body

        data = b"data" + struct.pack("<I", len(samples)) + samples
        self.assertEqual(receiver.float32_wave(wave(fmt, data), 1), (1, samples))
        extensible = (struct.pack("<HHIIHHHHI", 65534, 1, 48000, 192000, 4, 32, 22, 32, 4)
                      + receiver.FLOAT_WAVE_SUBTYPE)
        self.assertEqual(receiver.float32_wave(wave(extensible, data), 1), (1, samples))
        stereo = (struct.pack("<HHIIHHHHI", 65534, 2, 48000, 384000, 8, 32, 22, 32, 3)
                  + receiver.FLOAT_WAVE_SUBTYPE)
        stereo_data = b"data" + struct.pack("<I", len(samples) * 2) + samples * 2
        self.assertEqual(receiver.float32_wave(wave(stereo, stereo_data), 2), (1, samples * 2))
        with self.assertRaises(ValueError):
            receiver.float32_wave(wave(stereo, stereo_data), 1)
        bad_rate = struct.pack("<HHIIHH", 3, 1, 44100, 176400, 4, 32)
        for bad in (wave(fmt, data)[:-1], wave(fmt, data + data), wave(bad_rate, data)):
            with self.subTest(payload=bad), self.assertRaises(ValueError):
                receiver.float32_wave(bad, 1)

    def test_prepare_media_binds_source_and_keeps_placement_separate(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            project, timeline_path, source_path, output = map(root.joinpath, ("test.dawproject", "timeline.json", "source.json", "media"))
            pcm = b"\x01\x00" * 3
            wave = receiver.encode_mono_pcm16(pcm)
            with ZipFile(project, "w") as archive:
                archive.writestr(receiver.WAVE_PATH, wave)
            timeline = {"format": "OSTF-RetainedDawprojectReopened-1",
                        "dawprojectSha256": receiver.digest(project.read_bytes()),
                        "targetFrameRange": [12, 15], "waveSha256": receiver.digest(wave)}
            source = {"format": "OSTF-RetainedWaveNativeReaderObservation-1", "sampleRateHz": receiver.RATE,
                      "archiveIdentity": {"sha256": "a" * 64}, "waveSha256": timeline["waveSha256"],
                      "sourceFrameRange": timeline["targetFrameRange"], "pcmSha256": receiver.digest(pcm)}
            timeline_path.write_text(json.dumps(timeline), encoding="utf-8")
            source_path.write_text(json.dumps({**source, "pcmSha256": "0" * 64}), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "retained PCM"):
                receiver.prepare_receiving_media(project, timeline_path, source_path, output)
            self.assertFalse(output.exists())
            wide = [1_000_000, 1_000_003]
            timeline_path.write_text(json.dumps({**timeline, "targetFrameRange": wide}), encoding="utf-8")
            source_path.write_text(json.dumps({**source, "sourceFrameRange": wide}), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "export extent"):
                receiver.prepare_receiving_media(project, timeline_path, source_path, output)
            self.assertFalse(output.exists())
            timeline_path.write_text(json.dumps(timeline), encoding="utf-8")
            source_path.write_text(json.dumps(source), encoding="utf-8")
            result = receiver.prepare_receiving_media(project, timeline_path, source_path, output)
            self.assertEqual(result["importFrameRange"], [0, 3])
            self.assertEqual(result["targetFrameRange"], [12, 15])
            self.assertEqual((output / "retained.wav").read_bytes(), wave)
            self.assertEqual(receiver.mono_pcm16((output / "silent-extent.wav").read_bytes()), (143, bytes(286)))

    def test_reviewed_export_replays_audio_without_a_native_observation(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            wave = receiver.encode_mono_pcm16(b"\x01\x00" * 3)
            pcm = receiver.mono_pcm16(wave)[1]
            project = root / "handoff.dawproject"
            bundle = exporter.dawproject_payload(wave, 12, 3)
            project.write_bytes(bundle)
            timeline = root / "project-timeline.json"
            timeline.write_text(json.dumps({"format": "OSTF-RetainedDawprojectReopened-1",
                "dawprojectSha256": receiver.digest(bundle), "targetFrameRange": [12, 15],
                "waveSha256": receiver.digest(wave)}), encoding="utf-8")
            reviewed = {"targetFrameRange": [12, 15], "sourceTickCoverage": {"startTick": 240},
                        "waveSha256": receiver.digest(wave), "pcmSha256": receiver.digest(pcm),
                        "sampleRateHz": receiver.RATE, "archiveIdentity": {"sha256": "a" * 64}}
            saved = root / "saved.project"
            saved.write_bytes(b"authored receiving project")
            captured = root / "reopened.wav"
            captured.write_bytes(receiver.encode_mono_pcm16(bytes(24) + pcm + bytes(2)))
            report = receiver.check(project, timeline, root / "absent.json", saved, captured, 0,
                                    "Authored control", reviewed_export=reviewed)
            self.assertTrue(report["matches"])
            self.assertEqual(report["sourceVerification"], "reviewed-ostfp-and-receipt-replay")
            with self.assertRaisesRegex(ValueError, "different retained audio"):
                receiver.check(project, timeline, root / "absent.json", saved, captured, 0, "Authored control",
                               reviewed_export={**reviewed, "targetFrameRange": [11, 14]})
            with self.assertRaisesRegex(ValueError, "Supply both"):
                evidence.verify(root, expected_archive_sha256=reviewed["archiveIdentity"]["sha256"])

    def test_prepare_cli_reports_missing_media_without_modifying_existing_output(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            good_project = root / "valid.dawproject"
            damaged_project = root / "incomplete.dawproject"
            timeline_path = root / "timeline.json"
            source_path = root / "source.json"
            output = root / "media"
            pcm = b"\x01\x00" * 3
            wave = receiver.encode_mono_pcm16(pcm)
            good_project.write_bytes(exporter.dawproject_payload(wave, 12, 3))
            with ZipFile(good_project) as valid, ZipFile(damaged_project, "w") as damaged:
                for member in valid.infolist():
                    if member.filename != receiver.WAVE_PATH:
                        damaged.writestr(member, valid.read(member))
            original = damaged_project.read_bytes()
            sha256 = receiver.digest(original)
            timeline = {"format": "OSTF-RetainedDawprojectReopened-1",
                        "dawprojectSha256": receiver.digest(good_project.read_bytes()),
                        "targetFrameRange": [12, 15], "waveSha256": receiver.digest(wave)}
            source = {"format": "OSTF-RetainedWaveNativeReaderObservation-1", "sampleRateHz": receiver.RATE,
                      "archiveIdentity": {"sha256": "a" * 64}, "waveSha256": timeline["waveSha256"],
                      "sourceFrameRange": timeline["targetFrameRange"], "pcmSha256": receiver.digest(pcm)}
            timeline_path.write_text(json.dumps(timeline), encoding="utf-8")
            source_path.write_text(json.dumps(source), encoding="utf-8")
            receiver.prepare_receiving_media(good_project, timeline_path, source_path, output)
            saved = {item.name: item.read_bytes() for item in output.iterdir()}
            command = [sys.executable, "-B", str(Path(receiver.__file__)), "--prepare-receiving-media",
                       str(output), str(damaged_project), str(timeline_path), str(source_path)]

            stale = subprocess.run(command, capture_output=True)
            self.assertEqual(stale.returncode, 2, stale.stderr)
            self.assertEqual(stale.stdout, b"")
            stale_report = json.loads(stale.stderr)
            self.assertEqual(stale_report["dawprojectSha256"], sha256)
            self.assertEqual(stale_report["findings"][0]["code"], "SDK.STALE_ARTIFACT")

            timeline_path.write_text(json.dumps({**timeline, "dawprojectSha256": sha256}), encoding="utf-8")
            missing = subprocess.run(command, capture_output=True)
            self.assertEqual(missing.returncode, 2, missing.stderr)
            self.assertEqual(missing.stdout, b"")
            self.assertEqual(json.loads(missing.stderr), {"status": "refused", "dawprojectSha256": sha256,
                "findings": [{"code": "SDK.UNRESOLVED_RESOURCE", "memberPath": receiver.WAVE_PATH,
                              "cause": "The retained WAV member is missing."}]})
            self.assertEqual(damaged_project.read_bytes(), original)
            self.assertEqual({item.name: item.read_bytes() for item in output.iterdir()}, saved)

    def test_exact_receipt_reports_declared_basis(self):
        result = receiver.check_host_timeline(RECEIPT, REPORT)
        self.assertEqual(result["inputMode"], "audio-media")
        self.assertEqual(result["stages"], ["import", "place", "undo", "redo", "reopen"])
        self.assertEqual(result["basis"], "declared-host-timeline-observations")

    def test_direct_import_preserves_placement_and_undo_restores_it(self):
        direct = {**RECEIPT, "inputMode": "dawproject", "stages": [
            {"stage": stage, "clipFrameRange": frames} for stage, frames in (
                ("import", [12000, 42000]), ("move", [0, 30000]),
                ("undo", [12000, 42000]), ("reopen", [12000, 42000]),
            )
        ]}
        self.assertEqual(receiver.check_host_timeline(direct, REPORT)["inputMode"], "dawproject")
        for stage in (0, 2, 3):
            wrong = deepcopy(direct)
            wrong["stages"][stage]["clipFrameRange"] = [0, 30000]
            with self.subTest(stage=stage), self.assertRaisesRegex(ValueError, "different clip range"):
                receiver.check_host_timeline(wrong, REPORT)
        with self.assertRaises(ValueError):
            receiver.check_host_timeline({**RECEIPT, "inputMode": "dawproject"}, REPORT)
        with self.assertRaisesRegex(ValueError, "inputMode"):
            receiver.check_host_timeline({**direct, "inputMode": None}, REPORT)

    def test_wrong_export_clock_and_identity_are_refused(self):
        for change in ({"exportFrameRange": [1, 43201]}, {"sampleRateHz": 48000.0},
                       {"hostBuildDeclared": "Different host"}, {"savedHostProjectSha256": "d" * 64}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                receiver.check_host_timeline({**RECEIPT, **change}, REPORT)

    def test_bad_undo_and_reopen_are_refused(self):
        for stage, frames in ((2, [12000, 42000]), (3, [12000, 41999]), (4, [12001, 42001])):
            wrong = deepcopy(RECEIPT)
            wrong["stages"][stage]["clipFrameRange"] = frames
            with self.subTest(stage=stage), self.assertRaisesRegex(ValueError, "different clip range"):
                receiver.check_host_timeline(wrong, REPORT)

    def test_missing_or_misordered_stage_is_refused(self):
        for stages in (RECEIPT["stages"][:-1], list(reversed(RECEIPT["stages"]))):
            with self.subTest(stages=stages), self.assertRaises(ValueError):
                receiver.check_host_timeline({**RECEIPT, "stages": stages}, REPORT)


if __name__ == "__main__":
    unittest.main()
