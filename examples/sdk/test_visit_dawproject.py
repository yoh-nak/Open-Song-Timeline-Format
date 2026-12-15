# SPDX-License-Identifier: MIT
"""Check the bounded Visit handoff and its review and loss behavior."""

from contextlib import redirect_stderr, redirect_stdout
from importlib import import_module
from io import BytesIO, StringIO
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from xml.etree.ElementTree import fromstring
from zipfile import ZipFile

from ostf_sdk import package_score
from ostf_sdk.conversion import preview_musicxml_repeat, stage_musicxml_repeat


EXPORT = import_module("export-visit-dawproject")
REOPEN = import_module("check-dawproject-reopen")
DELIVERY = import_module("check-dawproject-note-delivery")
DIRECTORY = Path(__file__).with_name("musicxml-playback")
FIXTURE = DIRECTORY / "notation-multipart"
PLAN = "from-musicxml"


class VisitDawprojectTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        base = (FIXTURE / "score.ostf").read_bytes()
        xml = (FIXTURE / "input.musicxml").read_bytes()
        mapping = (DIRECTORY / "repeat-measure-map.json").read_bytes()
        accepted = preview_musicxml_repeat(xml, base, mapping, plan_id=PLAN)
        result = stage_musicxml_repeat(xml, base, mapping, plan_id=PLAN, accepted=accepted)
        cls.score = result.candidate.copy_bytes()
        cls.source = cls.pack(cls.score)

    @staticmethod
    def pack(score):
        return package_score(score, EXPORT.LIMITS, "visit-export", "Repeat test").original.copy_bytes()

    def test_two_tracks_match_independent_onsets_in_the_dawproject(self):
        review = EXPORT.preview(self.source, PLAN)
        self.assertEqual(review["defaultedVelocities"], 16)
        self.assertIn("performance-plan-editability", review["omitted"])
        payload = EXPORT.write_bundle(review)
        self.assertEqual(payload, EXPORT.write_bundle(review))
        with ZipFile(BytesIO(payload)) as bundle:
            self.assertEqual(bundle.namelist(), ["project.xml", "metadata.xml"])
            doc = fromstring(bundle.read("project.xml"))
        self.assertEqual(doc.find("Transport/Tempo").get("value"), "108")
        self.assertEqual(doc.find("Transport/TimeSignature").attrib, {"numerator": "1", "denominator": "4"})
        names = {track.get("id"): track.get("name").lower() for track in doc.findall("Structure/Track")}
        observed = {}
        for lane in doc.findall("Arrangement/Lanes/Lanes"):
            notes = lane.findall("Clips/Clip/Notes/Note")
            self.assertTrue(all(note.get("duration") == "1.0" and note.get("channel") == "0" for note in notes))
            observed[names[lane.get("track")]] = [[int(float(note.get("time")) * 480), int(note.get("key"))] for note in notes]
        baseline = json.loads((FIXTURE / "expected.json").read_bytes())
        self.assertEqual(observed, baseline["noteOnsetsByTrack"])

    def test_extra_note_fields_and_rounded_beat_boundaries_are_refused(self):
        core = json.loads(self.score)
        note = core["tracks"][0]["clips"][0]["notes"][0]
        note["probability"] = 0.5
        with self.assertRaisesRegex(ValueError, "Note note-0: unsupported fields probability") as refusal:
            EXPORT.preview(self.pack(json.dumps(core).encode()), PLAN)
        self.assertEqual(refusal.exception.findings[0]["pointer"], "/tracks/0/clips/0/notes/0/probability")
        note.pop("probability")
        note["start"] += 1
        with self.assertRaisesRegex(ValueError, "beat clock would round"):
            EXPORT.preview(self.pack(json.dumps(core).encode()), PLAN)

    def test_midi_events_receive_individual_refusal_locations_before_saving(self):
        core = json.loads(self.score)
        clip = core["tracks"][0]["clips"][0]
        clip["midiEvents"] = [
            {"id": "pedal", "type": "controlChange", "start": 0, "channel": 1, "controller": 64, "value": 127},
            {"id": "bend", "type": "pitchBend", "start": 1, "channel": 1, "value14": 8250},
        ]
        clip["notes"][0]["probability"] = 0.5
        source_bytes = self.pack(json.dumps(core).encode())
        with TemporaryDirectory() as directory:
            root = Path(directory)
            source, output, receipt = (root / name for name in ("source.ostfp", "output.dawproject", "review.json"))
            source.write_bytes(source_bytes)
            output.write_bytes(b"prior file")
            receipt.write_text("{}")
            args = ["export-visit-dawproject.py", str(source), "--plan-id", PLAN, "--accept", str(receipt), "--output", str(output)]
            report = StringIO()
            with patch.object(sys, "argv", args), redirect_stdout(report), self.assertRaises(SystemExit) as refused:
                EXPORT.main()
            self.assertEqual(refused.exception.code, 1)
            findings = json.loads(report.getvalue())["findings"]
            self.assertEqual([(item["code"], item["targetId"], item["pointer"]) for item in findings], [
                ("DAWPROJECT_MIDI_EVENT_UNSUPPORTED", "pedal", "/tracks/0/clips/0/midiEvents/0"),
                ("DAWPROJECT_MIDI_EVENT_UNSUPPORTED", "bend", "/tracks/0/clips/0/midiEvents/1"),
                ("DAWPROJECT_FIELD_UNSUPPORTED", "note-0", "/tracks/0/clips/0/notes/0/probability"),
            ])
            self.assertEqual(source.read_bytes(), source_bytes)
            self.assertEqual(output.read_bytes(), b"prior file")

    def test_same_pitch_overlap_is_reviewable_and_both_gates_are_written(self):
        core = json.loads(self.score)
        clip = core["tracks"][0]["clips"][0]
        first = clip["notes"][0]
        clip["notes"].insert(1, {**first, "id": "second-gate", "start": first["start"] + 240, "duration": 240})
        review = EXPORT.preview(self.pack(json.dumps(core).encode()), PLAN)
        findings = review["playbackFindings"]
        self.assertTrue(all(row["code"] == "DAWPROJECT_SAME_PITCH_OVERLAP" and row["pitch"] == first["pitch"]
                            for row in findings))
        start = findings[0]["performanceTick"]
        self.assertEqual(start, 240)
        with ZipFile(BytesIO(EXPORT.write_bundle(review))) as bundle:
            doc = fromstring(bundle.read("project.xml"))
        notes = doc.findall("Arrangement/Lanes/Lanes/Clips/Clip/Notes/Note")
        self.assertTrue(any(row.get("time") == "0.5" and row.get("duration") == "0.5"
                            and int(row.get("key")) == first["pitch"] for row in notes))
        isolated = EXPORT.preview(self.pack(json.dumps(core).encode()), PLAN, isolate_overlaps=True)
        route, = isolated["overlapRouting"]["routes"]
        self.assertTrue(isolated["overlapRouting"]["requiresSeparateInstrumentInstances"])
        self.assertEqual(route["sourceTrackId"], review["tracks"][0]["trackId"])
        self.assertEqual(isolated["tracks"][1]["trackId"], route["isolatedTrackId"])
        merged = sorted((note["start"], note["end"], note["pitch"], note["velocity"])
                        for track in isolated["tracks"][:2] for note in track["notes"])
        original = sorted((note["start"], note["end"], note["pitch"], note["velocity"])
                          for note in review["tracks"][0]["notes"])
        self.assertEqual(merged, original)
        for track in isolated["tracks"][:2]:
            ends = {}
            for note in track["notes"]:
                self.assertLessEqual(ends.get(note["pitch"], 0), note["start"])
                ends[note["pitch"]] = note["end"]
        with ZipFile(BytesIO(EXPORT.write_bundle(isolated))) as bundle:
            xml = fromstring(bundle.read("project.xml"))
        isolated_track = next(track for track in xml.findall("Structure/Track")
                              if track.get("name") == route["isolatedTrackName"])
        lane = next(lane for lane in xml.findall("Arrangement/Lanes/Lanes")
                    if lane.get("track") == isolated_track.get("id"))
        self.assertEqual(lane.find("Clips/Clip/Notes/Note").get("duration"), "0.5")

    def test_replay_distinct_clocks_and_reject_a_changed_release(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "capture"
            source.mkdir()
            review = EXPORT.preview(self.source, PLAN)
            project = EXPORT.write_bundle(review)
            project_hash = EXPORT.digest(project)
            (source / "source.ostfp").write_bytes(self.source)
            (source / "handoff.dawproject").write_bytes(project)
            (source / "review.json").write_text(json.dumps({**review, "dawprojectSha256": project_hash}))
            for role, scale in (("primary", 1), ("peer", 2)):
                host = source / role
                host.mkdir()
                observation = {"implementation": role, "dawprojectSha256": project_hash,
                               "ppq": review["ppq"] * scale, "phases": {}}
                for phase in REOPEN.PHASES:
                    payload = f"synthetic {role}/{phase}".encode()
                    (host / f"{phase}.project").write_bytes(payload)
                    gates = {track["name"]: [[note["start"] * scale, note["end"] * scale, note["pitch"], note["velocity"]]
                                             for note in track["notes"]] for track in review["tracks"]}
                    observation["phases"][phase] = {"nativeSha256": EXPORT.digest(payload), "tempoBpm": review["tempo"],
                                                    "meter": review["meter"], "noteGates": gates}
                (host / "observation.json").write_text(json.dumps(observation))
            retained = root / "relocated"
            self.assertEqual(REOPEN.verify(source, retained), REOPEN.verify(retained))
            changed = retained / "peer/observation.json"
            observation["phases"]["after"]["noteGates"]["Cello"][-1][1] += 1
            changed.write_text(json.dumps(observation))
            with self.assertRaisesRegex(ValueError, "peer/after: saved note gates differ on Cello"):
                REOPEN.verify(retained, root / "refused")
            self.assertFalse((root / "refused").exists())
            self.assertEqual((source / "handoff.dawproject").read_bytes(), project)

    def test_replay_isolated_routes_against_reviewed_score(self):
        core = json.loads(self.score)
        clip = core["tracks"][0]["clips"][0]
        first = clip["notes"][0]
        clip["notes"].insert(1, {**first, "id": "isolation-control", "start": first["start"] + 240, "duration": 240})
        source = self.pack(json.dumps(core).encode())
        review = EXPORT.preview(source, PLAN, isolate_overlaps=True)
        route, = review["overlapRouting"]["routes"]
        project = EXPORT.write_bundle(review)
        project_hash = EXPORT.digest(project)
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "source.ostfp").write_bytes(source)
            (root / "handoff.dawproject").write_bytes(project)
            (root / "review.json").write_text(json.dumps({**review, "dawprojectSha256": project_hash}))
            for role, scale in (("primary", 2), ("peer", 1)):
                host = root / role
                host.mkdir()
                phases = {}
                for phase in REOPEN.PHASES:
                    native = f"synthetic/{role}/{phase}".encode()
                    (host / f"{phase}.project").write_bytes(native)
                    phases[phase] = {"nativeSha256": EXPORT.digest(native), "tempoBpm": review["tempo"],
                                     "meter": review["meter"], "noteGates": {
                        track["name"]: [[note["start"] * scale, note["end"] * scale, note["pitch"], note["velocity"]]
                                        for note in track["notes"]]
                        for track in review["tracks"]
                    }}
                observation = {"implementation": role, "dawprojectSha256": project_hash,
                               "ppq": review["ppq"] * scale, "phases": phases}
                (host / "observation.json").write_text(json.dumps(observation))
            verified = REOPEN.verify(root, reviewed_score=True)
            self.assertEqual(verified["reference"], "reviewed-ostfp")
            self.assertEqual(verified["overlapRouting"]["routes"], [route])
            self.assertEqual(verified["tracks"][route["isolatedTrackName"]], 1)
            with self.assertRaisesRegex(ValueError, "Use --reviewed-score"):
                REOPEN.verify(root)
            delivery = root / "delivery"
            (delivery / "peer").mkdir(parents=True)
            rate, pitch = 48000, first["pitch"]
            target = route["sourceTrackId"]
            expected = DELIVERY.expected_notes(review, target, pitch, rate)
            (delivery / "capture.json").write_text(json.dumps({
                "dawprojectSha256": project_hash, "sourceTrackId": target, "pitch": pitch,
                "hosts": {"peer": {"protocol": "vst3", "sampleRate": rate, "instrumentSha256": "1" * 64,
                                   "requiredProcessMode": 2,
                                   "tracks": list(expected),
                                   "nativeSha256": {phase: row["nativeSha256"] for phase, row in phases.items()}}},
            }))
            isolated_release = None
            for phase in REOPEN.PHASES:
                for index, notes in enumerate(expected.values()):
                    events = sorted((note[key], kind, i, note)
                                    for i, note in enumerate(notes)
                                    for kind, key in ((0, "startFrame"), (1, "endFrame")))
                    payload = {"sampleRate": rate, "omitted": 0, "events": [
                        {"type": kind, "noteId": i, "bus": 0, "channel": note["channel"], "key": pitch,
                         "expressionTypeId": -1, "blockError": 0, "processMode": 2,
                         "projectBlockFrame": frame, "offset": 0,
                         "value": note["velocity"] / 127 if kind == 0 else 0}
                        for frame, kind, i, note in events]}
                    trace = delivery / "peer" / f"{phase}-{index}.json"
                    trace.write_text(json.dumps(payload))
                    if phase == "after" and index == 1:
                        isolated_release = trace
            self.assertEqual(DELIVERY.verify(root, delivery)["status"], "matched")
            payload = json.loads(isolated_release.read_bytes())
            payload["events"][-1]["projectBlockFrame"] -= 1
            payload["events"][-1]["processMode"] = 0
            isolated_release.write_text(json.dumps(payload))
            delivery_result = DELIVERY.verify(root, delivery)
            self.assertEqual(delivery_result["status"], "mismatch")
            diagnostics = delivery_result["hosts"]["peer"]["phases"]["after"]["diagnostics"]
            self.assertEqual(diagnostics[0]["code"], "vst3-note-release-frame")
            self.assertEqual(diagnostics[1]["code"], "vst3-process-mode")
            self.assertEqual(diagnostics[1]["actual"], [0, 2])
            moved = observation["phases"]["after"]["noteGates"]
            moved[review["tracks"][0]["name"]].extend(moved.pop(route["isolatedTrackName"]))
            (root / "peer/observation.json").write_text(json.dumps(observation))
            with self.assertRaisesRegex(ValueError, "peer/after: track names differ"):
                REOPEN.verify(root, reviewed_score=True)

    def test_unreviewed_or_stale_export_never_writes_destination(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "source.ostfp"
            receipt = root / "preview.json"
            output = root / "output.dawproject"
            source.write_bytes(self.source)
            review = EXPORT.preview(self.source, PLAN)
            review["sourceSha256"] = "0" * 64
            receipt.write_text(json.dumps(review), encoding="utf-8")
            args = ["export-visit-dawproject.py", str(source), "--plan-id", PLAN, "--accept", str(receipt), "--output", str(output)]
            with patch.object(sys, "argv", args), redirect_stderr(StringIO()), self.assertRaises(SystemExit) as refused:
                EXPORT.main()
            self.assertEqual(refused.exception.code, 1)
            self.assertFalse(output.exists())
            self.assertEqual(source.read_bytes(), self.source)
            receipt.write_text(json.dumps(EXPORT.preview(self.source, PLAN)), encoding="utf-8")
            output.write_bytes(b"prior file")
            with patch.object(sys, "argv", args), redirect_stdout(StringIO()), redirect_stderr(StringIO()), self.assertRaises(SystemExit):
                EXPORT.main()
            self.assertEqual(output.read_bytes(), b"prior file")

    def test_instance_addressing_requires_a_complete_unambiguous_gate(self):
        note = {"startFrame": 6667, "endFrame": 20000, "channel": 0, "pitch": 60}
        address = {"noteId": -1, "port": 0, "channel": 0, "key": 60}
        events = [{**address, "type": 0, "frame": 6667}, {**address, "type": 1, "frame": 20000}]
        result = DELIVERY.assess_instance_gates({"split": [note]}, {"split": events})
        self.assertEqual(result["diagnostics"], [])
        self.assertEqual(result["gates"][0]["noteId"], -1)
        wrong = {**events[1], "channel": -1}
        result = DELIVERY.assess_instance_gates({"split": [note]}, {"split": [events[0], wrong]})
        self.assertEqual(result["diagnostics"][0]["code"], "clap-isolated-gate-address")
        result = DELIVERY.assess_instance_gates({"split": [note]}, {"split": events[:1]})
        self.assertEqual(result["diagnostics"][0]["code"], "note-event-count")


if __name__ == "__main__":
    unittest.main()
