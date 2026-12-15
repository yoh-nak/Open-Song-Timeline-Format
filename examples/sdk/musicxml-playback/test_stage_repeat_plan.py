"""Verify explicit measure mapping and byte-preserving Core repeat staging."""

from copy import deepcopy
import json
from pathlib import Path
import re
import unittest
from zipfile import ZIP_STORED

from ostf_sdk import SdkError, open_project, read_core_visit_note_window
from ostf_sdk.conversion import (
    preview_musicxml_ostfp_repeat, preview_musicxml_repeat, stage_musicxml_ostfp_repeat, stage_musicxml_repeat,
)

from check_native_region_tempo import SAMPLE_RATE, WAVE_FRAMES, recorded_wav
from stage_ostfp_initial_tempo import LIMITS
from stage_ostfp_repeat_plan import preview_ostfp_repeat_import, stage_ostfp_repeat_import
from stage_repeat_plan import TempoError, plan_repeat_import, stage_repeat_import
from test_ostfp_tempo_stage import ASSET_PATH, PRODUCTION_PATH, SCORE_PATH, digest, fixture


DIRECTORY = Path(__file__).parent
XML = (DIRECTORY / "repeat-order.musicxml").read_bytes()
CORE = (DIRECTORY / "repeat-target.ostf").read_bytes()
MAPPING = (DIRECTORY / "repeat-measure-map.json").read_bytes()
PLAN_ID = "from-musicxml"


def wire(value):
    return json.dumps(value, separators=(",", ":")).encode()


def repeat_package(*, recording_mode=None, **options):
    target = json.loads(CORE)

    def replace_target(score):
        resources = score["resources"]
        score.clear()
        score.update(target)
        score["resources"] = resources

    def route_target(production):
        production["channels"][0]["trackId"] = target["tracks"][0]["id"]
        if recording_mode is not None:
            channel = {key: value for key, value in production["channels"][0].items() if key != "trackId"}
            production["channels"].append({**channel, "id": "recording", "kind": "audioTrack", "audioChannels": 1})
            production["assets"] = [{
                "id": "recorded-audio", "purpose": "audioSource", "uri": "../" + ASSET_PATH,
                "sha256": digest(wav), "mediaType": "audio/wav", "sampleRateHz": SAMPLE_RATE,
                "frameCount": WAVE_FRAMES, "audioChannels": 1,
            }]
            production["audioRegions"] = [{
                "id": "recorded-phrase", "channelId": "recording", "sourceAssetId": "recorded-audio",
                "startTick": 720, "durationTicks": 960, "playbackMode": recording_mode,
                "sourceStartFrame": 2000, "sourceFrameCount": 7000, "gainDb": 0, "mute": False,
            }]

    def bind_recording(manifest):
        manifest["bindings"].append({"assetId": "wave", "documentPath": PRODUCTION_PATH,
                                     "resourceKind": "productionAsset", "resourceId": "recorded-audio"})

    if recording_mode is not None:
        wav = recorded_wav()
        options |= {"audio_bytes": wav, "modify_manifest": bind_recording}

    return fixture(modify_score=replace_target, modify_production=route_target, **options)


class RepeatPlanPackageTest(unittest.TestCase):
    def test_multipart_notation_export_matches_playback_and_refuses_disagreement(self):
        fixture_dir = DIRECTORY / "notation-multipart"
        xml = (fixture_dir / "export.musicxml").read_bytes()
        base = (fixture_dir / "score.ostf").read_bytes()
        expected = json.loads((fixture_dir / "expected.json").read_bytes())
        self.assertEqual(digest(xml), expected["musicXmlSha256"])
        self.assertEqual(digest((fixture_dir / "playback.mid").read_bytes()), expected["midiSha256"])
        preview = preview_musicxml_repeat(xml, base, MAPPING, plan_id=PLAN_ID)
        self.assertEqual(preview["ppq"], expected["ppq"])
        self.assertEqual([(item["sourceLocation"]["partId"], item["sourceLocation"]["measure"])
                          for item in preview["diagnostics"]], [("P1", "2"), ("P1", "4"), ("P2", "2"), ("P2", "4")])
        options = {"plan_id": PLAN_ID, "accepted": preview}
        refused = stage_musicxml_repeat(xml, base, MAPPING, **options)
        self.assertEqual(refused.status, "rejected")
        self.assertIsNone(refused.candidate)
        result = stage_musicxml_repeat(xml, base, MAPPING, allow_omissions=True, **options)
        self.assertEqual(result.status, "partial")
        candidate = result.candidate.copy_bytes()
        self.assertEqual(result.report["source"]["sha256"], expected["musicXmlSha256"])
        tempo = json.loads(candidate)["timeline"]["tempoChanges"][0]
        self.assertEqual(tempo["at"], 0)
        self.assertEqual(round(60_000_000 / tempo["bpm"]), expected["tempoMicrosecondsPerQuarter"])
        gates = read_core_visit_note_window(candidate, PLAN_ID, 0, 3840, 65536, 5000)
        observed = {track: [[gate.performance_start_tick, gate.note.pitch] for gate in gates if gate.note.track_id == track]
                    for track in expected["noteOnsetsByTrack"]}
        self.assertEqual(observed, expected["noteOnsetsByTrack"])
        self.assertEqual(len(gates), sum(map(len, observed.values())))

        first, second = xml.split(b'<part id="P2">', 1)
        without_markers = re.sub(rb"<(?:repeat|ending)\b[^>]*(?:/>|>[^<]*</ending>)", b"", second)
        marker = re.search(rb'<barline location="left">\s*<bar-style>heavy-light</bar-style>\s*'
                           rb'<repeat direction="forward"/>\s*</barline>', second)[0]
        earlier_start = second.replace(marker, b"", 1).replace(b"<note ", marker + b"<note ", 1)
        for replacement in (without_markers, earlier_start):
            changed = first + b'<part id="P2">' + replacement
            with self.assertRaises(TempoError) as refused:
                preview_musicxml_repeat(changed, base, MAPPING, plan_id=PLAN_ID)
            self.assertEqual(refused.exception.code, "navigation-conflict")
            self.assertIn("P2", str(refused.exception))

    def test_notation_app_export_requires_approval_for_ending_layout(self):
        xml = (DIRECTORY / "notation-app-export.musicxml").read_bytes()
        plan_id = PLAN_ID
        preview = preview_musicxml_repeat(xml, CORE, MAPPING, plan_id=plan_id)
        self.assertEqual([(item["code"], item["sourceLocation"]["measure"]) for item in preview["diagnostics"]],
                         [("ending-formatting-not-imported", "2"), ("ending-formatting-not-imported", "4")])
        strict = stage_musicxml_repeat(xml, CORE, MAPPING, plan_id=plan_id, accepted=preview)
        self.assertEqual(strict.status, "rejected")
        self.assertIsNone(strict.candidate)
        outcome = stage_musicxml_repeat(xml, CORE, MAPPING, plan_id=plan_id, accepted=preview, allow_omissions=True)
        self.assertEqual(outcome.status, "partial")
        self.assertEqual(outcome.report["source"]["sha256"], digest(xml))
        reopened = json.loads(outcome.candidate.copy_bytes())
        visits = next(plan["visits"] for plan in reopened["performancePlans"] if plan["id"] == plan_id)
        self.assertEqual([visit["sourceRange"]["start"] for visit in visits],
                         [480, 960, 1440, 1920, 960, 2400, 2880, 3360])

    def test_standard_partwise_doctype_keeps_exact_source_identity(self):
        declaration = (b'<!DOCTYPE score-partwise PUBLIC\n'
                       b' "-//Recordare//DTD MusicXML 4.0 Partwise//EN"\n'
                       b' "http://www.musicxml.org/dtds/partwise.dtd">')
        with_doctype = XML.replace(b"<score-partwise", declaration + b"\n<score-partwise", 1)
        for base, preview, stage in (
            (CORE, preview_musicxml_repeat, stage_musicxml_repeat),
            (repeat_package(compression=ZIP_STORED)[0], preview_musicxml_ostfp_repeat, stage_musicxml_ostfp_repeat),
        ):
            with self.subTest(preview=preview.__name__):
                plain = preview(XML, base, MAPPING, plan_id=PLAN_ID)
                accepted = preview(with_doctype, base, MAPPING, plan_id=PLAN_ID)
                self.assertEqual(accepted, {**plain, "sourceSha256": digest(with_doctype)})
                before = stage(XML, base, MAPPING, plan_id=PLAN_ID, accepted=plain)
                after = stage(with_doctype, base, MAPPING, plan_id=PLAN_ID, accepted=accepted)
                self.assertEqual(after.candidate.copy_bytes(), before.candidate.copy_bytes())
                self.assertEqual(after.report["source"]["sha256"], digest(with_doctype))
                with self.assertRaises(TempoError) as failure:
                    stage(XML, base, MAPPING, plan_id=PLAN_ID, accepted=accepted)
                self.assertEqual(failure.exception.code, "source-changed")
                for invalid in (declaration[:-1] + b' [<!ENTITY name "x">]>', declaration * 2,
                                declaration.replace(b"www.musicxml.org", b"example.invalid")):
                    with self.assertRaises(TempoError) as failure:
                        preview(with_doctype.replace(declaration, invalid), base, MAPPING, plan_id=PLAN_ID)
                    self.assertEqual(failure.exception.code, "unsupported-document")

    def test_formatting_loss_requires_explicit_permission_for_core_and_package(self):
        xml = XML.replace(b'<repeat direction="forward"/>', b'<repeat direction="forward" winged="straight"/>')
        xml = xml.replace(b'<ending number="1" type="start"/>', b'<ending number="1" type="start">First pass</ending>')
        package, _, wave = repeat_package(recording_mode="native")
        expected = [
            ("repeat-formatting-not-imported", "1", 1, 1),
            ("ending-formatting-not-imported", "2", 1, 1),
        ]
        for base, preview_repeat, stage_repeat, options in (
            (CORE, preview_musicxml_repeat, stage_musicxml_repeat, {}),
            (package, preview_musicxml_ostfp_repeat, stage_musicxml_ostfp_repeat, {"review_recordings": True}),
        ):
            with self.subTest(preview=preview_repeat.__name__):
                plain = preview_repeat(XML, base, MAPPING, plan_id=PLAN_ID, **options)
                original = stage_repeat(XML, base, MAPPING, plan_id=PLAN_ID, accepted=plain, **options)
                preview = preview_repeat(xml, base, MAPPING, plan_id=PLAN_ID, **options)
                self.assertEqual(preview["plan"], plain["plan"])
                losses = preview["diagnostics"]
                self.assertEqual([(item["code"], item["sourceLocation"]["measure"],
                                   item["sourceLocation"]["measureChild"], item["sourceLocation"]["barlineChild"])
                                  for item in losses], expected)
                rejected = stage_repeat(xml, base, MAPPING, plan_id=PLAN_ID, accepted=preview, **options)
                self.assertEqual(rejected.status, "rejected")
                self.assertIsNone(rejected.candidate)
                self.assertNotIn("output", rejected.report)
                self.assertEqual(rejected.report["losses"], losses)
                partial = stage_repeat(xml, base, MAPPING, plan_id=PLAN_ID, accepted=preview, allow_omissions=True, **options)
                self.assertEqual(partial.status, "partial")
                self.assertEqual(partial.report["losses"], losses)
                self.assertEqual(partial.candidate.copy_bytes(), original.candidate.copy_bytes())
                if options:
                    reopened = open_project(partial.candidate.copy_bytes(), LIMITS)
                    self.assertEqual(reopened.read_member(ASSET_PATH).copy_bytes(), wave)
                without_diagnostics = {key: value for key, value in preview.items() if key != "diagnostics"}
                with self.assertRaises(TempoError) as failure:
                    stage_repeat(xml, base, MAPPING, plan_id=PLAN_ID, accepted=without_diagnostics,
                                 allow_omissions=True, **options)
                self.assertEqual(failure.exception.code, "repeat-preview-mismatch")

    def test_review_native_recording_across_repeat_and_source_exhaustion(self):
        package, _, wave = repeat_package(recording_mode="native")
        with self.assertRaises(TempoError) as failure:
            preview_ostfp_repeat_import(XML, package, MAPPING, plan_id=PLAN_ID)
        self.assertEqual(failure.exception.code, "companion-review")
        options = {"plan_id": PLAN_ID, "review_recordings": True}
        preview = preview_ostfp_repeat_import(XML, package, MAPPING, **options)
        review = preview["recordingReview"]
        self.assertEqual(review["recordings"], [{
            "regionId": "recorded-phrase", "sourceTicks": [720, 1680], "sourceWindow": [2000, 9000],
            "sampleRateHz": SAMPLE_RATE, "wavSha256": digest(wave),
        }])
        slices = [(row["visitId"], *row["slices"]) for row in review["visits"] if row["slices"]]
        self.assertEqual(slices, [
            ("visit-0", {"regionId": "recorded-phrase", "sourceTicks": [720, 960], "performanceTicks": [240, 480],
                         "idealSourceFrames": ["2000", "4000"], "exhaustion": "within-window"}),
            ("visit-1", {"regionId": "recorded-phrase", "sourceTicks": [960, 1440], "performanceTicks": [480, 960],
                         "idealSourceFrames": ["4000", "8000"], "exhaustion": "within-window"}),
            ("visit-2", {"regionId": "recorded-phrase", "sourceTicks": [1440, 1680], "performanceTicks": [960, 1200],
                         "idealSourceFrames": ["8000", "10000"], "exhaustion": "reaches-window-end"}),
            ("visit-4", {"regionId": "recorded-phrase", "sourceTicks": [960, 1440], "performanceTicks": [1920, 2400],
                         "idealSourceFrames": ["4000", "8000"], "exhaustion": "within-window"}),
        ])
        replacement = deepcopy(preview)
        replacement["recordingReview"]["visits"][1]["slices"][0]["idealSourceFrames"][0] = "0"
        with self.assertRaises(TempoError) as failure:
            stage_ostfp_repeat_import(XML, package, MAPPING, accepted=replacement, **options)
        self.assertEqual(failure.exception.code, "repeat-preview-mismatch")
        candidate = stage_ostfp_repeat_import(XML, package, MAPPING, accepted=preview, **options)
        reopened = open_project(candidate, LIMITS)
        self.assertEqual(reopened.read_member(ASSET_PATH).copy_bytes(), wave)
        reused = preview_ostfp_repeat_import(XML, candidate, MAPPING, **options)
        self.assertEqual(reused["recordingReview"], review)
        self.assertEqual(stage_ostfp_repeat_import(XML, candidate, MAPPING, accepted=reused, **options), candidate)

    def test_review_does_not_accept_fit_recordings(self):
        package, _, _ = repeat_package(recording_mode="fit")
        with self.assertRaises(TempoError) as failure:
            preview_ostfp_repeat_import(XML, package, MAPPING, plan_id=PLAN_ID, review_recordings=True)
        self.assertEqual(failure.exception.code, "companion-review")

    def test_rebind_score_and_production_and_keep_asset_bytes(self):
        for production in (False, True):
            with self.subTest(production=production):
                package, score, audio = repeat_package(production=production)
                preview = preview_ostfp_repeat_import(XML, package, MAPPING, plan_id=PLAN_ID)
                self.assertEqual(preview["changedMembers"], ["manifest.json", SCORE_PATH] +
                                 ([PRODUCTION_PATH] if production else []))
                staged = stage_ostfp_repeat_import(XML, package, MAPPING, plan_id=PLAN_ID, accepted=preview)
                before = open_project(package, LIMITS)
                after = open_project(staged, LIMITS)
                revised = after.score.original.copy_bytes()
                self.assertEqual(revised.replace(b"," + wire(preview["plan"]), b"", 1), score)
                self.assertEqual(after.read_member(ASSET_PATH).copy_bytes(), audio)
                manifest = before.read_member("manifest.json").copy_bytes()
                expected_manifest = manifest.replace(digest(score).encode(), digest(revised).encode())
                if production:
                    routing = before.read_member(PRODUCTION_PATH).copy_bytes()
                    revised_routing = after.read_member(PRODUCTION_PATH).copy_bytes()
                    self.assertEqual(revised_routing, routing.replace(digest(score).encode(), digest(revised).encode()))
                    expected_manifest = expected_manifest.replace(digest(routing).encode(), digest(revised_routing).encode())
                self.assertEqual(after.read_member("manifest.json").copy_bytes(), expected_manifest)
                reused = preview_ostfp_repeat_import(XML, staged, MAPPING, plan_id=PLAN_ID)
                self.assertEqual((reused["action"], reused["changedMembers"]), ("reuse", []))
                self.assertEqual(stage_ostfp_repeat_import(XML, staged, MAPPING, plan_id=PLAN_ID, accepted=reused), staged)

    def test_reject_stale_archive_and_changed_member_approval(self):
        package, _, _ = repeat_package()
        preview = preview_ostfp_repeat_import(XML, package, MAPPING, plan_id=PLAN_ID)
        changed, _, _ = repeat_package(modify_manifest=lambda value: value.update(title="Another edit"))
        with self.assertRaises(TempoError) as failure:
            stage_ostfp_repeat_import(XML, changed, MAPPING, plan_id=PLAN_ID, accepted=preview)
        self.assertEqual(failure.exception.code, "package-changed")
        for source, mapping, code in ((XML + b" ", MAPPING, "source-changed"),
                                      (XML, MAPPING + b" ", "mapping-changed")):
            with self.subTest(code=code), self.assertRaises(TempoError) as failure:
                stage_ostfp_repeat_import(source, package, mapping, plan_id=PLAN_ID, accepted=preview)
            self.assertEqual(failure.exception.code, code)
        with self.assertRaises(TempoError) as failure:
            stage_ostfp_repeat_import(XML, package, MAPPING, plan_id=PLAN_ID,
                                      accepted=preview | {"changedMembers": [SCORE_PATH]})
        self.assertEqual(failure.exception.code, "repeat-preview-mismatch")

        for malformed in (float("nan"), object()):
            with self.subTest(malformed=malformed), self.assertRaises(TempoError) as failure:
                stage_ostfp_repeat_import(XML, package, MAPPING, plan_id=PLAN_ID,
                                          accepted=preview | {"changedMembers": malformed})
            self.assertEqual(failure.exception.code, "repeat-preview-mismatch")

        with self.assertRaises(TempoError) as failure:
            stage_ostfp_repeat_import(XML, b"invalid ZIP", MAPPING, plan_id=PLAN_ID, accepted=preview)
        self.assertEqual(failure.exception.code, "package-changed")

    def test_reuse_bytearray_returns_immutable_exact_bytes(self):
        package, _, _ = repeat_package()
        preview = preview_ostfp_repeat_import(XML, package, MAPPING, plan_id=PLAN_ID)
        staged = stage_ostfp_repeat_import(XML, package, MAPPING, plan_id=PLAN_ID, accepted=preview)
        mutable_archive = bytearray(staged)
        preview = preview_ostfp_repeat_import(XML, mutable_archive, MAPPING, plan_id=PLAN_ID)
        reused = stage_ostfp_repeat_import(XML, mutable_archive, MAPPING, plan_id=PLAN_ID, accepted=preview)
        self.assertIsInstance(reused, bytes)
        self.assertEqual(reused, staged)
        self.assertEqual(mutable_archive, staged)

    def test_reject_undeclared_members(self):
        package, _, _ = repeat_package(extra_members=(("unlisted.txt", b"retain"),))
        with self.assertRaisesRegex(SdkError, "Undeclared ZIP member"):
            preview_ostfp_repeat_import(XML, package, MAPPING, plan_id=PLAN_ID)


class RepeatPlanStageTest(unittest.TestCase):
    def test_preview_and_stage_at_positive_source_offset(self):
        score = CORE.replace(b'"bpm": 120', b'"bpm": 120.000')
        preview = plan_repeat_import(XML, score, MAPPING, plan_id=PLAN_ID)
        self.assertEqual((preview["action"], preview["measureRanges"][0]["sourceRange"]),
                         ("insert", {"start": 480, "duration": 480}))
        candidate = stage_repeat_import(XML, score, MAPPING, plan_id=PLAN_ID, accepted=preview)
        self.assertEqual(candidate.replace(b"," + wire(preview["plan"]), b"", 1), score)
        expected = json.loads(score)
        expected["performancePlans"].append(preview["plan"])
        self.assertEqual(json.loads(candidate), expected)
        gates = read_core_visit_note_window(candidate, PLAN_ID, 0, 3840, 65536, 3000)
        self.assertEqual([(gate.note.id, gate.note.start_tick, gate.performance_start_tick) for gate in gates], [
            ("note-0", 480, 0), ("note-1", 960, 480), ("note-2", 1440, 960), ("note-3", 1920, 1440),
            ("note-1", 960, 1920), ("note-4", 2400, 2400), ("note-5", 2880, 2880), ("note-6", 3360, 3360),
        ])
        reopened = plan_repeat_import(XML, candidate, MAPPING, plan_id=PLAN_ID)
        self.assertEqual(reopened["action"], "reuse")
        self.assertEqual(stage_repeat_import(XML, candidate, MAPPING, plan_id=PLAN_ID, accepted=reopened), candidate)

    def test_stage_creates_array_when_absent_or_empty(self):
        for empty in (False, True):
            with self.subTest(empty=empty):
                core = json.loads(CORE)
                del core["performancePlans"]
                before = wire(core | {"performancePlans": []}) if empty else wire(core)
                preview = plan_repeat_import(XML, before, MAPPING, plan_id=PLAN_ID)
                output = stage_repeat_import(XML, before, MAPPING, plan_id=PLAN_ID, accepted=preview)
                self.assertEqual(json.loads(output), core | {"performancePlans": [preview["plan"]]})

    def test_preview_rejects_missing_duplicate_or_unmapped_measure_ids(self):
        for mode in ("omitted", "repeated", "unknown", "different-part"):
            with self.subTest(mode=mode):
                mapping = json.loads(MAPPING)
                if mode == "omitted":
                    mapping["measures"].pop()
                elif mode == "repeated":
                    mapping["measures"][1]["coreSectionId"] = mapping["measures"][0]["coreSectionId"]
                elif mode == "unknown":
                    mapping["measures"][0]["notationMeasureId"] = "absent"
                else:
                    mapping["notationPartId"] = "other-part"
                with self.assertRaises(TempoError) as failure:
                    plan_repeat_import(XML, CORE, wire(mapping), plan_id=PLAN_ID)
                self.assertEqual(failure.exception.code,
                                 "invalid-repeat-mapping" if mode in ("omitted", "repeated") else "repeat-target-measure")

    def test_wrong_order_and_clock_do_not_stage(self):
        for mode in ("order", "start", "length", "notation-length", "fractional-notation", "duplicate-section"):
            with self.subTest(mode=mode):
                core = json.loads(CORE)
                if mode == "order":
                    core["notation"]["measures"][2]["order"] = 8
                elif mode == "start":
                    core["timeline"]["sections"][2]["start"] -= 1
                elif mode == "length":
                    core["timeline"]["sections"][2]["duration"] -= 1
                elif mode == "notation-length":
                    core["notation"]["measures"][2]["durationQuarter"]["numerator"] = 2
                elif mode == "fractional-notation":
                    core["notation"]["measures"][2]["durationQuarter"]["numerator"] = 1.5
                else:
                    core["timeline"]["sections"].append(deepcopy(core["timeline"]["sections"][1]))
                expected = {"order": "repeat-target-order", "duplicate-section": "repeat-target-measure"}
                with self.assertRaises(TempoError) as failure:
                    plan_repeat_import(XML, wire(core), MAPPING, plan_id=PLAN_ID)
                self.assertEqual(failure.exception.code, expected.get(mode, "repeat-target-clock"))

    def test_existing_plan_with_same_id_must_match(self):
        with self.assertRaises(TempoError) as failure:
            plan_repeat_import(XML, CORE, MAPPING, plan_id="lead-in-plan")
        self.assertEqual(failure.exception.code, "repeat-plan-conflict")

    def test_stage_rejects_stale_inputs_or_forged_preview(self):
        preview = plan_repeat_import(XML, CORE, MAPPING, plan_id=PLAN_ID)
        for xml, score, mapping, reason in (
            (XML + b" ", CORE, MAPPING, "source-changed"),
            (XML, CORE + b" ", MAPPING, "base-changed"),
            (XML, CORE, MAPPING + b" ", "mapping-changed"),
        ):
            with self.subTest(reason=reason), self.assertRaises(TempoError) as failure:
                stage_repeat_import(xml, score, mapping, plan_id=PLAN_ID, accepted=preview)
            self.assertEqual(failure.exception.code, reason)
        forged = deepcopy(preview)
        forged["plan"]["visits"][0]["sourceRange"]["start"] += 1
        with self.assertRaises(TempoError) as failure:
            stage_repeat_import(XML, CORE, MAPPING, plan_id=PLAN_ID, accepted=forged)
        self.assertEqual(failure.exception.code, "repeat-preview-mismatch")


if __name__ == "__main__":
    unittest.main()
