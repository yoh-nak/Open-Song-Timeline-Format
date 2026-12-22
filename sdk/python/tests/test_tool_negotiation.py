from contextlib import redirect_stdout
from copy import deepcopy
from io import StringIO
import json
import os
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory
import unittest

installed = os.environ.get("OSTF_TEST_INSTALLED_PYTHON")
sys.path.insert(0, str(Path(installed).resolve() if installed else Path(__file__).resolve().parents[1] / "src"))
from ostf_sdk import DRAFT_VST3_TOOL_DISCOVERY_ID, negotiate_draft_tool, parse_draft_scale_additions, parse_draft_tool_description, stage_draft_scale_additions
from ostf_sdk import inspect_ostfp_production_host_extension, write_draft_core_scale_additions, write_ostfp_scale_additions
from ostf_sdk import write_draft_core_comp_output_velocities
from ostf_sdk import DraftOstfpScaleHost, write_ostfp_comp_output_velocities, write_ostfp_note_splits
from ostf_sdk import validate_candidate_audio_take_groups, validate_ostfp_audio_take_groups, parse_draft_note_splits, stage_draft_note_splits, write_draft_core_note_splits
from ostf_sdk import DraftClipVelocityEdit, inspect_draft_core_comp_note_links, plan_draft_velocity_clip_edits, resolve_draft_core_comp_output_notes, resolve_draft_core_velocity_comp_spans, resolve_draft_velocity_comp_spans, resolve_draft_velocity_owner_notes, resolve_draft_velocity_owner_spans, resolve_draft_velocity_target_range, write_draft_core_velocity_batch, write_ostfp_velocity_batch
from ostf_sdk import DraftVelocityChange, SdkError, inspect_core, parse_draft_velocity_changes, resolve_draft_velocity_scope, write_draft_core_note_velocities
from ostf_sdk import ByteSequence, OstfpLimits, OstfpVelocityEditReviewError, inspect_ostfp, inspect_ostfp_velocity_edit_scope, write_ostfp_note_velocities
from ostf_sdk._zip import _write_stored_ostfp
from ostf_sdk.tools import encode_draft_tool_proposal_request, parse_draft_tool_proposal_request


class ToolNegotiationTest(unittest.TestCase):
    def assert_audio_take_groups_cli(self, package, report):
        from ostf_sdk.validate_cli import main as validate_main
        with TemporaryDirectory() as directory:
            input_path = Path(directory) / "input.ostfp"
            original = package.copy_bytes()
            input_path.write_bytes(original)
            stdout = StringIO()
            with redirect_stdout(stdout):
                self.assertEqual(validate_main(["--audio-take-groups", "--auto", str(input_path)]),
                                 1 if report.diagnostics else 0)
            self.assertEqual(json.loads(stdout.getvalue()), {
                "reportVersion": 1, "stage": "audio-take-groups", "scope": report.scope,
                "productionPresent": report.production_present, "error": None, "diagnostics": [
                    {"code": row.code, "documentPath": row.document_path, "pointer": row.pointer, "subjectId": row.subject_id}
                    for row in report.diagnostics]})
            self.assertEqual(input_path.read_bytes(), original)

    def test_shared_tool_proposal_request(self):
        path = Path(__file__).resolve().parents[2] / "fixtures" / "tool-negotiation-cases.json"
        fixture = json.loads(path.read_bytes())
        host, tool = fixture["host"], fixture["tool"]
        operation, target = "example.org/quantize-clip-v1", "clip-selection"
        input_json = b'{"clipId":"clip1", "startTick":1.21e2}'
        features = ["edit-transaction"]
        wire = encode_draft_tool_proposal_request(host, tool, target, features, operation, input_json)
        self.assertEqual(wire, b'{"revision":2,"operation":"example.org/quantize-clip-v1",'
                         b'"target":"clip-selection","input":' + input_json + b'}')
        self.assertEqual(parse_draft_tool_proposal_request(wire), {
            "revision": 2, "operation": operation, "target": target, "input": {"clipId": "clip1", "startTick": 121}})
        for scope, supplied_features, payload, code in (
                (target, [], input_json, "SDK.INVALID_ARGUMENT"),
                ("note-selection", features, input_json, "SDK.INVALID_ARGUMENT"),
                (target, features, bytes(65536), "SDK.RESOURCE_LIMIT"),
                (target, features, b'null,"extra":1', "SDK.INVALID_STRUCTURE")):
            with self.assertRaises(SdkError) as raised:
                encode_draft_tool_proposal_request(host, tool, scope, supplied_features, operation, payload)
            self.assertEqual(raised.exception.diagnostic.code, code)
        with self.assertRaises(SdkError) as raised:
            parse_draft_tool_proposal_request(b'{"revision":1,"operation":"a","target":"b","input":null,"input":1}')
        self.assertEqual(raised.exception.diagnostic.code, "SDK.DUPLICATE_KEY")

    def test_standalone_note_split_rewrites_only_selected_direct_note(self):
        path = Path(__file__).resolve().parents[2] / "fixtures" / "tool-velocity-core-cases.json"
        fixture = json.loads(path.read_text(encoding="utf-8"))
        source, target = fixture["source"].encode(), fixture["target"]
        identity = ByteSequence.capture(source, 100000).identify()
        proposal = json.dumps([{"noteId": "n2", "strokes": [
            {"startTick": 800, "endTick": 900, "velocity": 70},
            {"startTick": 920, "endTick": 1040, "velocity": 80},
        ]}]).encode()
        saved = write_draft_core_note_splits(source, identity, 100000, target["trackId"], target["clipId"],
                                            ["n2"], proposal, ["n2.split"])
        data = saved.output.copy_bytes()
        self.assertEqual(json.loads(data)["tracks"][0]["clips"][0]["notes"][1:3], [
            {"id": "n2", "start": 800, "duration": 100, "pitch": 60, "velocity": 70},
            {"id": "n2.split", "start": 920, "duration": 120, "pitch": 60, "velocity": 80},
        ])
        replacement = b",".join(json.dumps(note, separators=(",", ":")).encode()
                                for note in json.loads(data)["tracks"][0]["clips"][0]["notes"][1:3])
        with_release = source.replace(b'"id": "n2"', b'"id": "n2", "releaseVelocity": 0')
        released = write_draft_core_note_splits(with_release, ByteSequence.capture(with_release, 100000).identify(),
                                               100000, target["trackId"], target["clipId"], ["n2"], proposal, ["n2.split"])
        release_notes = json.loads(released.output.copy_bytes())["tracks"][0]["clips"][0]["notes"][1:3]
        self.assertEqual([note["releaseVelocity"] for note in release_notes], [0, 0])
        for attributes, accepted in (
            ({"probability": 0, "velocity": 70, "velocityDeviation": -12}, True),
            ({"probability": 1, "velocity": 70, "velocityDeviation": 0}, True),
            ({"probability": 0.5}, False),
            ({"velocity": 40, "velocityDeviation": 47}, True),
            ({"velocity": 40, "velocityDeviation": 50}, False),
            ({"velocityDeviation": 0}, False),
        ):
            with self.subTest(attributes=attributes):
                modified = re.sub(rb'\{\s*"id": "n2"[^}]*\}',
                                  lambda row: json.dumps({**json.loads(row[0]), **attributes}).encode(), source, count=1)
                args = (modified, ByteSequence.capture(modified, 100000).identify(), 100000,
                        target["trackId"], target["clipId"], ["n2"], proposal, ["n2.split"])
                if accepted:
                    strokes = json.loads(write_draft_core_note_splits(*args).output.copy_bytes())["tracks"][0]["clips"][0]["notes"][1:3]
                    for stroke in strokes:
                        self.assertEqual(stroke.get("probability"), attributes.get("probability"))
                        self.assertEqual(stroke["velocityDeviation"], attributes["velocityDeviation"])
                else:
                    with self.assertRaises(SdkError) as error:
                        write_draft_core_note_splits(*args)
                    self.assertEqual(error.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        self.assertEqual(data, re.sub(rb'\{\s*"id": "n2"[^}]*\}', replacement, source, count=1))
        with self.assertRaises(SdkError) as error:
            write_draft_core_note_splits(source, identity, 100000, target["trackId"], target["clipId"],
                                         ["n1"], proposal, ["n2.split"])
        self.assertEqual(error.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")

    def test_note_split_checks_order_and_selected_note_intervals(self):
        path = Path(__file__).resolve().parents[2] / "fixtures" / "tool-note-split-cases.json"
        sample = json.loads(path.read_text(encoding="utf-8"))
        selection, proposal = sample["selection"], sample["proposal"]
        encode = lambda value: json.dumps(value).encode()
        self.assertEqual(json.loads(json.dumps(parse_draft_note_splits(encode(proposal), selection))), proposal)
        self.assertEqual(stage_draft_note_splits(encode(proposal), selection, 7, 7, ["existing"], ["n1.split.1"]),
                         ({"sourceNoteId": "n1", "notes": ({**proposal[0]["strokes"][0], "noteId": "n1"},
                           {**proposal[0]["strokes"][1], "noteId": "n1.split.1"})},))
        with self.assertRaises(SdkError) as error:
            stage_draft_note_splits(encode(proposal), selection, 7, 8, [], ["n1.split.1"])
        self.assertEqual(error.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
        for ids in ([], ["existing"], ["n2"]):
            with self.assertRaises(SdkError) as error:
                stage_draft_note_splits(encode(proposal), selection, 7, 7, ["existing"], ids)
            self.assertEqual(error.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        group = proposal[0]
        with self.assertRaises(SdkError) as error:
            parse_draft_note_splits(encode([{**group, "noteId": "unselected"}]), selection)
        self.assertEqual(error.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        first, second = group["strokes"]
        for stroke in ({**second, "startTick": 409}, {**second, "endTick": 561}, {**second, "velocity": 128}):
            with self.assertRaises(SdkError) as error:
                parse_draft_note_splits(encode([{**group, "strokes": [first, stroke]}]), selection)
            self.assertEqual(error.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")

    def test_adopted_take_ownership_partitions_ranges(self):
        first = {"trackId": "t", "clipId": "c1", "takeId": "a", "startTick": 0, "endTick": 480}
        second = {"trackId": "t", "clipId": "c2", "takeId": "b", "startTick": 480, "endTick": 960}
        spans = resolve_draft_velocity_owner_spans(240, 720, [second, first])
        self.assertEqual(spans, ({**first, "startTick": 240}, {**second, "endTick": 720}))
        notes = [{"id": "boundary", "startTick": 480}]
        self.assertEqual([len(resolve_draft_velocity_scope(notes, row["startTick"], row["endTick"], 96)) for row in spans],
                         [0, 1])
        first_source = {**first, "notes": [{"id": "boundary", "startTick": 300, "velocity": 60}]}
        second_source = {**second, "notes": notes, "selectedNoteIds": ["boundary"]}
        resolved = resolve_draft_velocity_owner_notes(240, 720, [second, first], [second_source, first_source], 96)
        self.assertEqual([(row["clipId"], row["takeId"], row["notes"][0]["before"]) for row in resolved],
                         [("c1", "a", 60), ("c2", "b", None)])
        targets = [{**first, "targetTrackId": "t", "targetClipId": "c1"},
                   {**second, "targetTrackId": "t", "targetClipId": "c2"}]
        proposals = [{**first, "change": DraftVelocityChange("boundary", 60, 70)},
                     {**second, "change": DraftVelocityChange("boundary", None, 80)}]
        batch = plan_draft_velocity_clip_edits(resolved, targets, proposals)
        self.assertEqual([(edit.clip_id, edit.changes[0].after) for edit in batch], [("c1", 70), ("c2", 80)])
        for destinations, code in (([targets[0]], "SDK.UNRESOLVED_RESOURCE"),
                                   ([targets[0], {**targets[1], "targetClipId": "c1"}], "SDK.INVALID_ARGUMENT")):
            with self.assertRaises(SdkError) as error:
                plan_draft_velocity_clip_edits(resolved, destinations, proposals)
            self.assertEqual(error.exception.diagnostic.code, code)
        for owners, code in (([first_source], "SDK.UNRESOLVED_RESOURCE"), ([first_source, first_source], "SDK.INVALID_STRUCTURE")):
            with self.assertRaises(SdkError) as error:
                resolve_draft_velocity_owner_notes(240, 720, [first, second], owners, 96)
            self.assertEqual(error.exception.diagnostic.code, code)
        for start, code in ((481, "SDK.UNRESOLVED_RESOURCE"), (479, "SDK.INVALID_STRUCTURE")):
            with self.assertRaises(SdkError) as error:
                resolve_draft_velocity_owner_spans(240, 720, [first, {**second, "startTick": start}])
            self.assertEqual(error.exception.diagnostic.code, code)

    def test_velocity_target_ranges_resolve_chord_and_section(self):
        path = Path(__file__).resolve().parents[2] / "fixtures" / "tool-velocity-core-cases.json"
        score = json.loads(json.loads(path.read_text(encoding="utf-8"))["source"])
        chord = {"id": "chord.1", "label": "C", "start": 240, "duration": 720}
        score["harmony"]["chords"] = [chord]
        source = json.dumps(score).encode()
        self.assertEqual(resolve_draft_velocity_target_range(source, 100000, "section", "lite.section.1"),
                         {"startTick": 0, "endTick": 3840})
        span = resolve_draft_velocity_target_range(source, 100000, "chord", "chord.1", (480, 800))
        self.assertEqual(span, {"startTick": 480, "endTick": 800})
        notes = [{**note, "startTick": note["start"]} for note in score["tracks"][0]["clips"][0]["notes"]]
        self.assertEqual(resolve_draft_velocity_scope(notes, span["startTick"], span["endTick"], 96), ())
        self.assertIsNone(resolve_draft_velocity_target_range(source, 100000, "chord", "chord.1", (960, 1200)))
        score["version"] = "6.0.0"
        candidate = json.dumps(score).encode()
        self.assertEqual(resolve_draft_velocity_target_range(candidate, 100000, "chord", "chord.1", (480, 800)), span)
        self.assertEqual(resolve_draft_velocity_target_range(candidate, 100000, "section", "lite.section.1"),
                         {"startTick": 0, "endTick": 3840})
        score["harmony"]["chords"].append(chord)
        with self.assertRaises(SdkError) as error:
            resolve_draft_velocity_target_range(json.dumps(score).encode(), 100000, "chord", "chord.1")
        self.assertEqual(error.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")

    def test_velocity_batch_checks_clip_owners_and_score_identity(self):
        path = Path(__file__).resolve().parents[2] / "fixtures" / "tool-velocity-core-cases.json"
        comp = json.loads(path.with_name("tool-adopted-velocity-cases.json").read_text(encoding="utf-8"))
        score = json.loads(json.loads(path.read_text(encoding="utf-8"))["source"])
        track = score["tracks"][0]
        clip = track["clips"][0]
        other = {**clip, "id": "other", "notes": [{**note, "id": note["id"] + ".other"} for note in clip["notes"]]}
        other["start"] = 480
        other["duration"] -= 480
        track["clips"].append(other)
        source = json.dumps(score).encode()
        identity = ByteSequence.capture(source, 100000).identify()
        span = resolve_draft_velocity_target_range(source, 100000, "section", comp["sectionId"],
                                                   (comp["startTick"], comp["endTick"]))
        spans = resolve_draft_velocity_comp_spans(comp["trackId"], comp["compRegions"], span["startTick"], span["endTick"])
        adopted = json.loads(source)
        clip_list = adopted["tracks"][0]["clips"]
        for item in clip_list:
            item["enabled"] = False
        clip_list.append({"id": "output", "start": 0, "duration": 3840, "enabled": True,
                          "notes": [{**clip_list[0]["notes"][0], "id": "output.note"}]})
        regions = [{**region, "clipId": comp["destinations"][index]} for index, region in enumerate(comp["compRegions"])]
        selected = {"id": "selected", "outputClipIds": ["output"], "noteBoundary": "truncate",
                    "noteLinks": [{"sourceNoteId": "n1", "outputNoteId": "output.note"}],
                    "compRegions": [*regions, {"id": "rest", "kind": "silence", "startTick": 960, "durationTicks": 2880}]}
        adopted["takeGroups"] = [{"id": "group", "trackId": track["id"], "startTick": 0, "durationTicks": 3840,
                                 "activeCompId": "selected", "takes": [{"id": row["takeId"], "clipIds": [row["clipId"]]} for row in regions],
                                 "comps": [selected]}]
        self.assertEqual(resolve_draft_core_velocity_comp_spans(json.dumps(adopted).encode(), 100000, 10000,
                         "group", "selected", span["startTick"], span["endTick"]),
                         tuple({**row, "clipId": comp["destinations"][index]} for index, row in enumerate(spans)))
        other_output = {**clip_list[2], "id": "preview-output", "enabled": False,
                        "notes": [{**clip_list[2]["notes"][0], "id": "preview.note"}]}
        clip_list.append(other_output)
        adopted["takeGroups"][0]["comps"].append({**selected, "id": "preview", "outputClipIds": [other_output["id"]],
            "noteLinks": [{"sourceNoteId": "n1", "outputNoteId": "preview.note"}],
            "compRegions": [{**region, "id": "preview." + region["id"]} for region in selected["compRegions"]]})
        before_preview = json.dumps(adopted).encode()
        preview_identity = ByteSequence.capture(before_preview, 100000).identify()
        written_preview = write_draft_core_comp_output_velocities(before_preview, preview_identity, 100000, 10000,
            "group", "preview", ["preview.note"], [DraftVelocityChange("preview.note", 60, 74)])
        expected_preview = deepcopy(adopted)
        expected_preview["tracks"][0]["clips"][-1]["notes"][0]["velocity"] = 74
        self.assertEqual(written_preview.output.copy_bytes(), json.dumps(expected_preview).encode())

        def extension_for(identifier):
            return {"org.example.annotation": {"version": "1", "status": "current", "data": {"provenance": "Comp test"},
                    "dependencies": {"scope": "objects", "refs": [{"type": "note", "id": identifier}]}}}

        def edit_preview(identifier):
            extended = ByteSequence.capture(json.dumps({**adopted, "extensions": extension_for(identifier)}).encode(), 100000)
            return write_draft_core_comp_output_velocities(extended.copy_bytes(), extended.identify(), 100000, 10000,
                "group", "preview", ["preview.note"], [DraftVelocityChange("preview.note", 60, 74)])

        with self.assertRaises(SdkError) as error:
            edit_preview("preview.note")
        self.assertEqual(error.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        self.assertEqual(error.exception.pointer, "/extensions/org.example.annotation")
        self.assertEqual(edit_preview("n1").output.copy_bytes(),
                         json.dumps({**expected_preview, "extensions": extension_for("n1")}).encode())

        reopened_preview = resolve_draft_core_comp_output_notes(written_preview.output.copy_bytes(), 100000, 10000,
                                                               "group", "preview", ["preview.note"])
        self.assertEqual(reopened_preview[0]["before"], 74)
        with self.assertRaises(SdkError) as error:
            write_draft_core_comp_output_velocities(before_preview, preview_identity, 100000, 10000,
                "group", "preview", ["preview.note"], [DraftVelocityChange("output.note", 60, 74)])
        self.assertEqual(error.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        preview_limits = OstfpLimits(max_archive_bytes=100000, max_expanded_bytes=100000, max_members=16)
        production_text = json.dumps({"profile": "OSTF-Production-Session", "profileVersion": "0.7.0",
            "score": {"formatVersion": "5.4.0", "sha256": preview_identity.sha256},
            "channels": [{"id": "master", "kind": "master", "audioChannels": 2, "gainDb": 0, "pan": 0,
                          "mute": False, "solo": False, "soloSafe": False, "deviceIds": []}]})
        production = ByteSequence.capture(production_text.encode(), 100000)
        preview_manifest = {"packageFormat": "OSTFP", "packageVersion": "1.4.0", "projectId": "preview", "title": "Preview",
            "score": {"path": "score.ostf", "format": "OSTF", "version": "5.4.0", "sha256": preview_identity.sha256},
            "documents": [{"id": "production", "path": "production.json", "role": "productionSession",
                           "family": "OSTF-Production-Session", "version": "0.7.0", "sha256": production.identify().sha256}],
            "assets": [], "bindings": []}
        preview_archive = _write_stored_ostfp("score.ostf", ByteSequence.capture(b"application/vnd.ostf-project+zip", 100000),
            ByteSequence.capture(json.dumps(preview_manifest).encode(), 100000), written_preview.original,
            [("production.json", production)], preview_limits)
        preview_archive_identity = preview_archive.identify()
        preview_edits = [DraftVelocityChange("preview.note", 60, 74)]
        saved_preview = write_ostfp_comp_output_velocities(preview_archive.copy_bytes(), preview_archive_identity,
            preview_limits, 10000, "group", "preview", ["preview.note"], preview_edits)
        reopened_package = inspect_ostfp(saved_preview.copy_bytes(), preview_limits)
        self.assertEqual(reopened_package.score.original.copy_bytes(), written_preview.output.copy_bytes())
        self.assertEqual(reopened_package.read_member("production.json").copy_bytes().decode(),
            production_text.replace(preview_identity.sha256, reopened_package.score.original.identify().sha256))
        with self.assertRaises(SdkError) as error:
            write_ostfp_comp_output_velocities(saved_preview.copy_bytes(), preview_archive_identity,
                preview_limits, 10000, "group", "preview", ["preview.note"], preview_edits)
        self.assertEqual(error.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
        from ostf_sdk import inspect_native_ostfp_candidate, migrate_draft_ostfp_to_candidate, migrate_ostfp_to_native_draft

        draft = migrate_ostfp_to_native_draft(preview_archive.copy_bytes(), preview_limits)
        archive = migrate_draft_ostfp_to_candidate(draft.output.copy_bytes(), preview_limits).output
        saved = write_ostfp_comp_output_velocities(archive.copy_bytes(), archive.identify(),
            preview_limits, 10000, "group", "preview", ["preview.note"], preview_edits, candidate=True)
        candidate = inspect_native_ostfp_candidate(saved.copy_bytes(), preview_limits)
        notes = resolve_draft_core_comp_output_notes(candidate.score.original.copy_bytes(), 100000, 10000, "group", "preview", ["preview.note"])
        self.assertEqual(notes[0]["before"], 74)
        with self.assertRaises(SdkError) as error:
            write_ostfp_comp_output_velocities(archive.copy_bytes(), archive.identify(),
                preview_limits, 10000, "group", "preview", ["n2"], [DraftVelocityChange("n2", 60, 74)], candidate=True)
        self.assertEqual(error.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        adopted["version"] = "5.2.0"
        self.assertEqual(resolve_draft_core_velocity_comp_spans(json.dumps(adopted).encode(), 100000, 10000,
                         "group", "selected", span["startTick"], span["endTick"]),
                         tuple({**row, "clipId": comp["destinations"][index]} for index, row in enumerate(spans)))
        links = inspect_draft_core_comp_note_links(json.dumps(adopted).encode(), 100000, 10000, "group", "selected")
        self.assertEqual(links["noteLinks"], tuple(selected["noteLinks"]))
        self.assertEqual(resolve_draft_core_comp_output_notes(json.dumps(adopted).encode(), 100000, 10000,
                         "group", "selected", ["output.note"]),
                         ({"trackId": track["id"], "clipId": "output", "noteId": "output.note", "before": 60},))
        with self.assertRaises(SdkError) as error:
            resolve_draft_core_comp_output_notes(json.dumps(adopted).encode(), 100000, 10000, "group", "selected", ["n1"])
        self.assertEqual(error.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        selected["noteLinks"][0]["outputNoteId"] = "missing"
        with self.assertRaisesRegex(SdkError, "unresolved-comp-note-link"):
            inspect_draft_core_comp_note_links(json.dumps(adopted).encode(), 100000, 10000, "group", "selected")
        selected["noteLinks"][0]["outputNoteId"] = "output.note"
        selected["compRegions"][0]["clipId"] = "unknown"
        with self.assertRaisesRegex(SdkError, "unresolved-comp-source"):
            resolve_draft_core_velocity_comp_spans(json.dumps(adopted).encode(), 100000, 10000,
                                                   "group", "selected", span["startTick"], span["endTick"])
        with self.assertRaises(SdkError) as error:
            resolve_draft_velocity_comp_spans(comp["trackId"],
                [comp["compRegions"][0], {"kind": "silence", "startTick": 480, "durationTicks": 480}],
                span["startTick"], span["endTick"])
        self.assertEqual(error.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        owners = [{**owner, "selectedNoteIds": [comp["noteIds"][index]],
                   "notes": [{**note, "startTick": track["clips"][index]["start"] + note["start"]}
                             for note in track["clips"][index]["notes"]]}
                  for index, owner in enumerate(spans)]
        candidates = resolve_draft_velocity_owner_notes(span["startTick"], span["endTick"], spans,
                                                        owners, comp["defaultVelocity"])
        self.assertEqual([[note["startTick"] for note in row["notes"]] for row in candidates], [[320], [800]])
        targets = [{**owner, "targetTrackId": track["id"], "targetClipId": comp["destinations"][index]}
                   for index, owner in enumerate(spans)]
        proposals = [{**row, "change": DraftVelocityChange(row["notes"][0]["noteId"], row["notes"][0]["before"], comp["after"][index])}
                     for index, row in enumerate(candidates)]
        first, second = plan_draft_velocity_clip_edits(candidates, targets, proposals)
        output = write_draft_core_velocity_batch(source, identity, 100000, [first, second])
        changed = json.loads(output.output.copy_bytes())
        self.assertEqual([entry["notes"][0]["velocity"] for entry in changed["tracks"][0]["clips"]], comp["after"])
        self.assertEqual([entry["notes"][1:] for entry in changed["tracks"][0]["clips"]],
                         [entry["notes"][1:] for entry in track["clips"]])
        stale = DraftClipVelocityEdit(track["id"], "other", ["n1.other"], [DraftVelocityChange("n1.other", 61, 80)])
        for data, edits, code in ((source, [first, first], "SDK.INVALID_ARGUMENT"),
                                  (source, [first, stale], "SDK.STALE_ARTIFACT"),
                                  (output.output.copy_bytes(), [first, second], "SDK.STALE_ARTIFACT")):
            with self.assertRaises(SdkError) as error:
                write_draft_core_velocity_batch(data, identity, 100000, edits)
            self.assertEqual(error.exception.diagnostic.code, code)
        self.assertEqual(output.original.copy_bytes(), source)
        limits = OstfpLimits(max_archive_bytes=100000, max_expanded_bytes=100000, max_members=16)
        asset = ByteSequence.capture(b"local attachment", 100000)
        manifest = {"packageFormat": "OSTFP", "packageVersion": "1.4.0", "projectId": "batch", "title": "Batch",
                    "score": {"path": "score.ostf", "format": "OSTF", "version": "5.4.0", "sha256": identity.sha256},
                    "documents": [], "assets": [{"id": "local", "path": "local.bin", "purpose": "other",
                    "mediaType": "application/octet-stream", "sha256": asset.identify().sha256,
                    "sizeBytes": asset.byte_length}], "bindings": []}
        archive = _write_stored_ostfp("score.ostf", ByteSequence.capture(b"application/vnd.ostf-project+zip", 100000),
            ByteSequence.capture(json.dumps(manifest).encode(), 100000), output.original, [("local.bin", asset)], limits)
        archive_identity = archive.identify()
        saved = write_ostfp_velocity_batch(archive.copy_bytes(), archive_identity, limits, [first, second])
        reopened = inspect_ostfp(saved.copy_bytes(), limits)
        self.assertEqual(reopened.score.original.copy_bytes(), output.output.copy_bytes())
        self.assertEqual(reopened.read_member("local.bin").copy_bytes(), asset.copy_bytes())
        for data, edits in ((saved.copy_bytes(), [first, second]), (archive.copy_bytes(), [first, stale])):
            with self.assertRaises(SdkError) as error:
                write_ostfp_velocity_batch(data, archive_identity, limits, edits)
            self.assertEqual(error.exception.diagnostic.code, "SDK.STALE_ARTIFACT")

        from ostf_sdk import inspect_native_ostfp_candidate, migrate_draft_ostfp_to_candidate, migrate_ostfp_to_native_draft

        draft = migrate_ostfp_to_native_draft(archive.copy_bytes(), limits)
        candidate = migrate_draft_ostfp_to_candidate(draft.output.copy_bytes(), limits).output
        candidate_identity = candidate.identify()
        before = inspect_native_ostfp_candidate(candidate.copy_bytes(), limits)
        score_bytes = before.score.original
        expected_candidate = write_draft_core_velocity_batch(score_bytes.copy_bytes(), score_bytes.identify(),
                                                             limits.max_expanded_bytes, [first, second])
        saved_candidate = write_ostfp_velocity_batch(candidate.copy_bytes(), candidate_identity, limits,
                                                    [first, second], candidate=True)
        after = inspect_native_ostfp_candidate(saved_candidate.copy_bytes(), limits)
        self.assertEqual(after.score.original.copy_bytes(), expected_candidate.output.copy_bytes())
        for path in before.member_paths:
            if path not in (before.score_path, "manifest.json"):
                self.assertEqual(after.read_member(path).copy_bytes(), before.read_member(path).copy_bytes())
        for data, edits in ((candidate.copy_bytes(), [first, stale]), (saved_candidate.copy_bytes(), [first, second])):
            with self.assertRaises(SdkError) as error:
                write_ostfp_velocity_batch(data, candidate_identity, limits, edits, candidate=True)
            self.assertEqual(error.exception.diagnostic.code, "SDK.STALE_ARTIFACT")

        extension = {"version": "1", "status": "current", "data": {}, "dependencies": {
            "scope": "objects", "refs": [{"type": "note", "id": second.changes[0].note_id}],
        }}
        extended = ByteSequence.capture(
            json.dumps({**score, "extensions": {"org.example.annotation": extension}}).encode(), 100000)
        allowed = write_draft_core_velocity_batch(extended.copy_bytes(), extended.identify(), 100000, [first])
        self.assertEqual([entry["notes"][0]["velocity"] for entry in json.loads(allowed.output.copy_bytes())["tracks"][0]["clips"]],
                         [comp["after"][0], track["clips"][1]["notes"][0]["velocity"]])
        with self.assertRaises(SdkError) as error:
            write_draft_core_velocity_batch(extended.copy_bytes(), extended.identify(), 100000, [first, second])
        self.assertEqual(error.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        self.assertEqual(error.exception.pointer, "/extensions/org.example.annotation")
        extended_manifest = {**manifest, "score": {**manifest["score"], "sha256": extended.identify().sha256}}
        extended_archive = _write_stored_ostfp("score.ostf", ByteSequence.capture(b"application/vnd.ostf-project+zip", 100000),
            ByteSequence.capture(json.dumps(extended_manifest).encode(), 100000), extended, [("local.bin", asset)], limits)
        package_bytes = bytearray(extended_archive.copy_bytes())
        with self.assertRaises(SdkError) as error:
            write_ostfp_velocity_batch(package_bytes, extended_archive.identify(), limits, [first, second])
        self.assertEqual(error.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        self.assertEqual(error.exception.pointer, "/extensions/org.example.annotation")
        self.assertEqual(package_bytes, extended_archive.copy_bytes())
        rejected_source = inspect_ostfp(package_bytes, limits)
        self.assertEqual(rejected_source.score.original.copy_bytes(), extended.copy_bytes())
        self.assertEqual(rejected_source.read_member("local.bin").copy_bytes(), asset.copy_bytes())

    def test_velocity_scope_retains_missing_authored_values(self):
        notes = [{"id": "earlier", "startTick": 479}, {"id": "at-start", "startTick": 480},
                 {"id": "inside", "startTick": 750, "velocity": 60}, {"id": "at-end", "startTick": 960, "velocity": 70}]
        self.assertEqual(resolve_draft_velocity_scope(notes, 480, 960, 96), (
            {"noteId": "at-start", "startTick": 480, "before": None, "effectiveVelocity": 96},
            {"noteId": "inside", "startTick": 750, "before": 60, "effectiveVelocity": 60},
        ))
        self.assertEqual([note["noteId"] for note in resolve_draft_velocity_scope(notes, 480, 960, 96, ["inside", "at-end"])],
                         ["inside"])
        self.assertEqual(resolve_draft_velocity_scope(notes, 480, 960, 96, []), ())
        with self.assertRaises(SdkError) as error:
            resolve_draft_velocity_scope(notes, 480, 960, 96, ["other-take"])
        self.assertEqual(error.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")

    def test_scale_additions_stay_inside_host_range(self):
        scale = {"id": "scale.1", "start": 480, "duration": 480, "tonic": {"step": "C", "alter": 0},
                 "intervals": [0, 2, 4, 7, 9]}
        self.assertEqual(parse_draft_scale_additions(json.dumps([scale]).encode(), 480, 960), (scale,))
        for rows in ([{**scale, "duration": 481}], [{**scale, "intervals": [2, 4]}], [scale, scale]):
            with self.assertRaises(SdkError) as error:
                parse_draft_scale_additions(json.dumps(rows).encode(), 480, 960)
            self.assertEqual(error.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
        source = json.dumps([scale]).encode()
        adjacent = {"id": "old", "start": 0, "duration": 480}
        self.assertEqual(stage_draft_scale_additions(source, 480, 960, 3, 3, [adjacent]), (scale,))
        for malformed in ([None], [{"start": 0, "duration": 480}], [adjacent, adjacent]):
            with self.assertRaisesRegex(SdkError, "Invalid or ambiguous existing Scale ID"):
                stage_draft_scale_additions(source, 480, 960, 3, 3, malformed)
        with self.assertRaisesRegex(SdkError, "Invalid existing Scale placement"):
            stage_draft_scale_additions(source, 480, 960, 3, 3, [{"id": "missing-timing"}])
        with self.assertRaises(SdkError) as error:
            stage_draft_scale_additions(source, 480, 960, 3, 4, [])
        self.assertEqual(error.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
        for existing in ({**adjacent, "duration": 481}, {**adjacent, "id": scale["id"]}):
            with self.assertRaises(SdkError) as error:
                stage_draft_scale_additions(source, 480, 960, 3, 3, [existing])
            self.assertEqual(error.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
        path = Path(__file__).resolve().parents[2] / "fixtures" / "tool-velocity-core-cases.json"
        score = json.loads(path.read_text(encoding="utf-8"))["source"]
        from ostf_sdk import encode_draft_scale_context, read_draft_scale_context
        context_score = json.loads(score)
        lead = {"id": "lead", "start": 0, "duration": 481, "label": "C"}
        context_score["harmony"]["chords"] = [{**lead, "id": "before", "duration": 480}, lead,
                                               {**lead, "id": "after", "start": 960}]
        context_bytes = json.dumps(context_score).encode()
        context = read_draft_scale_context(context_bytes, 100000, 480, 960)
        self.assertEqual(context.chords, (lead,))
        self.assertEqual(json.loads(encode_draft_scale_context(context)),
                         {"ppq": context_score["ppq"], "startTick": 480, "endTick": 960, "chords": [lead], "scales": []})
        from dataclasses import replace
        with self.assertRaises(SdkError) as oversized:
            encode_draft_scale_context(replace(context, chords=({**lead, "label": "和" * 23000},)))
        self.assertEqual(oversized.exception.diagnostic.code, "SDK.RESOURCE_LIMIT")
        self.assertEqual(context.ppq, context_score["ppq"])
        self.assertEqual(context.original.copy_bytes(), context_bytes)
        context_score["harmony"]["chords"].append(lead)
        with self.assertRaisesRegex(SdkError, "ambiguous Chord"):
            read_draft_scale_context(json.dumps(context_score).encode(), 100000, 480, 960)
        identity = ByteSequence.capture(score.encode(), 100000).identify()
        written = write_draft_core_scale_additions(score.encode(), identity, 100000, 480, 960, source)
        expected = score.replace('"scales": []', '"scales": [' + json.dumps(scale, separators=(",", ":")) + ']')
        self.assertEqual(written.output.copy_bytes(), expected.encode())
        self.assertEqual(read_draft_scale_context(written.output.copy_bytes(), 100000, 480, 960).scales, (scale,))
        with self.assertRaises(SdkError) as error:
            write_draft_core_scale_additions(written.output.copy_bytes(), identity, 100000, 480, 960, source)
        self.assertEqual(error.exception.diagnostic.code, "SDK.STALE_ARTIFACT")

    def test_negotiation_never_grants_substrings_or_malformed_requirements(self):
        from ostf_sdk.tools import encode_draft_tool_proposal_request
        row = {"operation": "listen", "target": "track", "requiredHostFeatures": ["stop"]}
        host = {"revisions": [1], "operations": [dict(row, requiredHostFeatures=[])]}
        tool = {"revisions": [1], "operations": [row]}
        for features in ("nonstop", "stop", b"stop", ["nonstop"]):
            self.assertIsNone(negotiate_draft_tool(host, tool, "track", features))
            with self.assertRaises(SdkError) as error:
                encode_draft_tool_proposal_request(host, tool, "track", features, "listen", b"{}")
            self.assertEqual(error.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        for bad in ("stop", "", b"", None, [""], [None], {}):
            invalid = dict(tool, operations=[dict(row, requiredHostFeatures=bad)])
            self.assertIsNone(negotiate_draft_tool(host, invalid, "track", ["", *"stop", "stop"]))
        self.assertIsNone(negotiate_draft_tool(host, dict(tool, revisions=[True]), "track", ["stop"]))
        self.assertIsNone(negotiate_draft_tool(dict(host, revisions=[True]), tool, "track", ["stop"]))

    def test_shared_vectors(self):
        path = Path(__file__).resolve().parents[2] / "fixtures" / "tool-negotiation-cases.json"
        fixture = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(DRAFT_VST3_TOOL_DISCOVERY_ID, fixture["discoveryId"])
        decoded = parse_draft_tool_description(json.dumps(fixture["tool"]).encode())
        for row in fixture["cases"]:
            with self.subTest(target=row["target"], features=row["features"], revisions=row.get("toolRevisions")):
                host = {**fixture["host"], "revisions": row.get("hostRevisions", fixture["host"]["revisions"])}
                tool = {**decoded, "revisions": row.get("toolRevisions", decoded["revisions"])}
                self.assertEqual(negotiate_draft_tool(host, tool, row["target"], row["features"]), row["agreement"])

    def test_invalid_descriptor_bytes(self):
        for source, code in (
            (b'{"revisions":[true],"operations":[]}', "SDK.INVALID_STRUCTURE"),
            (b'{"revisions":[1],"operations":[{"operation":"edit","target":"note-selection"}]}', "SDK.INVALID_STRUCTURE"),
            (b'{"revisions":[1],"revisions":[2],"operations":[]}', "SDK.DUPLICATE_KEY"),
            (b" " * 65537, "SDK.RESOURCE_LIMIT"),
        ):
            with self.subTest(code=code), self.assertRaises(SdkError) as error:
                parse_draft_tool_description(source)
            self.assertEqual(error.exception.diagnostic.code, code)

    def test_core_velocity_round_trip_matches_shared_bytes(self):
        path = Path(__file__).resolve().parents[2] / "fixtures" / "tool-velocity-core-cases.json"
        fixture = json.loads(path.read_text(encoding="utf-8"))
        row = fixture["changes"][0]
        for invalid in ([row, row], [{**row, "revision": 0}]):
            with self.assertRaises(SdkError) as error:
                parse_draft_velocity_changes(json.dumps(invalid).encode())
            self.assertEqual(error.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
        self.assertEqual(parse_draft_velocity_changes(b"[]"), ())
        changes = parse_draft_velocity_changes(json.dumps(fixture["changes"]).encode())
        args = {"track_id": fixture["target"]["trackId"], "clip_id": fixture["target"]["clipId"],
                "selected_note_ids": fixture["selection"], "changes": changes}
        for version in ("5.4.0", "6.0.0-draft.1", "6.0.0"):
            with self.subTest(version=version):
                source = fixture["source"].replace('"version": "5.4.0"', f'"version": "{version}"').encode()
                expected = fixture["expected"].replace('"version": "5.4.0"', f'"version": "{version}"').encode()
                result = write_draft_core_note_velocities(source, 100_000, **args)
                self.assertEqual(result.original.copy_bytes(), source)
                self.assertEqual(result.output.copy_bytes(), expected)
                self.assertEqual(result.inspection.version, version)
                if version == "5.4.0":
                    with TemporaryDirectory() as directory:
                        output = Path(directory) / "edited.ostf"
                        output.write_bytes(result.output.copy_bytes())
                        self.assertEqual(inspect_core(output.read_bytes(), 100_000).original.copy_bytes(), expected)
                with self.assertRaises(SdkError) as error:
                    write_draft_core_note_velocities(result.output.copy_bytes(), 100_000, **args)
                self.assertEqual(error.exception.diagnostic.code, "SDK.STALE_ARTIFACT")

        from ostf_sdk import migrate_core_to_native_draft, project_draft_core_to_baseline

        def with_extension(text):
            return text.replace("{\n", "{\n" + fixture["extensionMember"], 1).encode()

        for version in ("5.4.0", "6.0.0-draft.1", "6.0.0"):
            version_source = fixture["source"].replace('"version": "5.4.0"', f'"version": "{version}"')
            dependent = with_extension(version_source).replace(b'"unverified"', b'"current"').replace(b'"none"', b'"document"')
            with self.assertRaises(SdkError) as error:
                write_draft_core_note_velocities(dependent, 100_000, **args)
            self.assertEqual(error.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
            self.assertEqual(error.exception.pointer, "/extensions/org.example.annotation")

        def dependent_on(text, kind, identifier):
            refs = json.dumps([{"type": kind, "id": identifier}]).encode()
            return with_extension(text).replace(b'"unverified"', b'"current"').replace(
                b'"scope": "none"', b'"scope": "objects", "refs": ' + refs)

        for kind, identifier in (("note", "n1"), ("clip", args["clip_id"]), ("track", args["track_id"]),
                                 ("note", "missing"), ("section", "missing")):
            with self.assertRaises(SdkError) as error:
                write_draft_core_note_velocities(dependent_on(fixture["source"], kind, identifier), 100_000, **args)
            self.assertEqual(error.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
            self.assertEqual(error.exception.pointer, "/extensions/org.example.annotation")
        independent = write_draft_core_note_velocities(dependent_on(fixture["source"], "note", "untouched"), 100_000, **args)
        self.assertEqual(independent.output.copy_bytes(), dependent_on(fixture["expected"], "note", "untouched"))
        section = write_draft_core_note_velocities(dependent_on(fixture["source"], "section", "lite.section.1"), 100_000, **args)
        self.assertEqual(section.output.copy_bytes(), dependent_on(fixture["expected"], "section", "lite.section.1"))

        def with_chord(text):
            return text.replace('"chords": []', '"chords": [{"id":"c1","start":0,"duration":960,"label":"C"}]', 1)

        chord = write_draft_core_note_velocities(dependent_on(with_chord(fixture["source"]), "chord", "c1"), 100_000, **args)
        self.assertEqual(chord.output.copy_bytes(), dependent_on(with_chord(fixture["expected"]), "chord", "c1"))

        migrated = migrate_core_to_native_draft(with_extension(fixture["source"]), 100_000)
        edited = write_draft_core_note_velocities(migrated.output.copy_bytes(), 100_000, **args)
        projected = project_draft_core_to_baseline(edited.output.copy_bytes(), 100_000)
        self.assertEqual(projected.output.copy_bytes(), with_extension(fixture["expected"]))

    def test_ostfp_velocity_save_rebinds_score_and_keeps_asset(self):
        from ostf_sdk import read_draft_scale_context
        root = Path(__file__).resolve().parents[2]
        fixture = json.loads((root / "fixtures/tool-velocity-core-cases.json").read_text(encoding="utf-8"))
        args = {"track_id": fixture["target"]["trackId"], "clip_id": fixture["target"]["clipId"],
                "selected_note_ids": fixture["selection"],
                "changes": [DraftVelocityChange(row["noteId"], row["before"], row["after"]) for row in fixture["changes"]]}
        limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=32)
        authored_chord = {"id": "host-chord", "start": 240, "duration": 480, "label": "G",
                          "root": {"step": "G", "alter": 0}, "intervals": [0, 4, 7]}
        chord_entry = '"chords": [' + json.dumps(authored_chord) + ']'
        score_text = fixture["source"].replace('"chords": []', chord_entry)
        score = ByteSequence.capture(score_text.encode(), 100000)
        asset = ByteSequence.capture(b"attachment bytes", 100000)
        manifest = {"packageFormat": "OSTFP", "packageVersion": "1.4.0", "projectId": "velocity", "title": "Velocity",
                    "score": {"path": "score.ostf", "format": "OSTF", "version": "5.4.0", "sha256": score.identify().sha256},
                    "documents": [], "assets": [{"id": "asset", "path": "asset.bin", "purpose": "other",
                    "mediaType": "application/octet-stream", "sha256": asset.identify().sha256, "sizeBytes": asset.byte_length}],
                    "bindings": []}
        archive = _write_stored_ostfp("score.ostf", ByteSequence.capture(b"application/vnd.ostf-project+zip", 100000),
                                     ByteSequence.capture(json.dumps(manifest).encode(), 100000), score, [("asset.bin", asset)], limits)
        identity = archive.identify()
        split_proposal = json.dumps([{"noteId": "n2", "strokes": [
            {"startTick": 800, "endTick": 900, "velocity": 70}, {"startTick": 920, "endTick": 1040, "velocity": 80},
        ]}]).encode()
        split_args = (args["track_id"], args["clip_id"], ["n2"], split_proposal, ["n2.split"])
        split = write_ostfp_note_splits(archive.copy_bytes(), identity, limits, *split_args)
        split_package = inspect_ostfp(split.copy_bytes(), limits)
        direct_split = write_draft_core_note_splits(score.copy_bytes(), score.identify(), limits.max_expanded_bytes, *split_args)
        self.assertEqual(split_package.score.original.copy_bytes(), direct_split.output.copy_bytes())

        def split_extension(identifier):
            return fixture["extensionMember"].replace('"unverified"', '"current"').replace(
                '"scope": "none"', '"scope": "objects", "refs": ' + json.dumps([{"type": "note", "id": identifier}]))

        def split_with_extension(identifier):
            extended = score_text.replace("{\n", "{\n" + split_extension(identifier), 1).encode()
            identity = ByteSequence.capture(extended, limits.max_expanded_bytes).identify()
            return write_draft_core_note_splits(extended, identity, limits.max_expanded_bytes, *split_args)

        with self.assertRaises(SdkError) as error:
            split_with_extension("n2")
        self.assertEqual(error.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        self.assertEqual(error.exception.pointer, "/extensions/org.example.annotation")
        expected = direct_split.output.copy_bytes().replace(b"{\n", b"{\n" + split_extension("untouched").encode(), 1)
        self.assertEqual(split_with_extension("untouched").output.copy_bytes(), expected)

        def split_package_with_extension(identifier):
            extended = score_text.replace("{\n", "{\n" + split_extension(identifier), 1).encode()
            score_bytes = ByteSequence.capture(extended, limits.max_expanded_bytes)
            declared = {**manifest, "score": {**manifest["score"], "sha256": score_bytes.identify().sha256}}
            extended_archive = _write_stored_ostfp("score.ostf", ByteSequence.capture(b"application/vnd.ostf-project+zip", 100000),
                                                  ByteSequence.capture(json.dumps(declared).encode(), 100000),
                                                  score_bytes, [("asset.bin", asset)], limits)
            return write_ostfp_note_splits(extended_archive.copy_bytes(), extended_archive.identify(), limits, *split_args)

        with self.assertRaises(SdkError) as error:
            split_package_with_extension("n2")
        self.assertEqual(error.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        self.assertEqual(error.exception.pointer, "/extensions/org.example.annotation")
        reopened_extension = inspect_ostfp(split_package_with_extension("untouched").copy_bytes(), limits)
        self.assertEqual(reopened_extension.score.original.copy_bytes(), expected)
        self.assertEqual(reopened_extension.read_member("asset.bin").copy_bytes(), asset.copy_bytes())

        self.assertEqual(split_package.read_member("asset.bin").copy_bytes(), asset.copy_bytes())
        with self.assertRaises(SdkError) as error:
            write_ostfp_note_splits(split.copy_bytes(), identity, limits, *split_args)
        self.assertEqual(error.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
        host_project = inspect_ostfp(archive.copy_bytes(), limits)
        context = read_draft_scale_context(host_project.score.original.copy_bytes(), 100000, 480, 960)
        self.assertEqual(context.chords, (authored_chord,))
        scale = {"id": "scale.1", "start": 480, "duration": 480, "tonic": context.chords[0]["root"],
                 "intervals": [0, 2, 4, 7, 9]}
        wire = json.dumps([scale], separators=(",", ":")).encode()
        staged = stage_draft_scale_additions(wire, 480, 960, 1, 1, context.scales)
        proposal = json.dumps(staged, separators=(",", ":")).encode()
        scaled = write_ostfp_scale_additions(archive.copy_bytes(), identity, limits, 480, 960, proposal)
        scale_package = inspect_ostfp(scaled.copy_bytes(), limits)
        reopened_context = read_draft_scale_context(scale_package.score.original.copy_bytes(), 100000, 480, 960)
        self.assertEqual(reopened_context.chords, (authored_chord,))
        self.assertEqual(reopened_context.scales, (scale,))
        self.assertEqual(scale_package.score.original.copy_bytes(),
                         score.copy_bytes().replace(b'"scales": []', b'"scales": ' + proposal))
        self.assertEqual(scale_package.read_member("asset.bin").copy_bytes(), asset.copy_bytes())
        with self.assertRaises(SdkError) as error:
            write_ostfp_scale_additions(scaled.copy_bytes(), identity, limits, 480, 960, proposal)
        self.assertEqual(error.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
        edited = write_ostfp_note_velocities(archive.copy_bytes(), identity, limits, **args)
        reopened = inspect_ostfp(edited.copy_bytes(), limits)
        self.assertEqual(reopened.score.original.copy_bytes(), fixture["expected"].replace('"chords": []', chord_entry).encode())
        self.assertEqual(reopened.read_member("asset.bin").copy_bytes(), asset.copy_bytes())
        pinned = json.loads(reopened.read_member("manifest.json").copy_bytes())
        self.assertEqual(pinned["score"]["sha256"], reopened.score.original.identify().sha256)
        from ostf_sdk import inspect_native_ostfp_candidate, migrate_draft_ostfp_to_candidate, migrate_ostfp_to_native_draft

        draft = migrate_ostfp_to_native_draft(archive.copy_bytes(), limits)
        candidate = migrate_draft_ostfp_to_candidate(draft.output.copy_bytes(), limits).output
        candidate_before = inspect_native_ostfp_candidate(candidate.copy_bytes(), limits)
        saved = write_ostfp_note_velocities(candidate.copy_bytes(), candidate.identify(), limits, candidate=True, **args)
        candidate_after = inspect_native_ostfp_candidate(saved.copy_bytes(), limits)
        for path in candidate_before.member_paths:
            if path not in (candidate_before.score_path, "manifest.json"):
                self.assertEqual(candidate_after.read_member(path).copy_bytes(), candidate_before.read_member(path).copy_bytes())
        expected_core = write_draft_core_note_velocities(candidate_before.score.original.copy_bytes(), limits.max_expanded_bytes, **args)
        self.assertEqual(candidate_after.score.original.copy_bytes(), expected_core.output.copy_bytes())
        with self.assertRaises(SdkError) as error:
            write_ostfp_note_velocities(saved.copy_bytes(), candidate.identify(), limits, candidate=True, **args)
        self.assertEqual(error.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
        channel = {"audioChannels": 2, "gainDb": 0, "pan": 0, "mute": False, "solo": False, "soloSafe": False, "deviceIds": []}
        production_text = json.dumps({"profile": "OSTF-Production-Session", "profileVersion": "0.7.0",
            "score": {"formatVersion": "5.4.0", "sha256": manifest["score"]["sha256"]},
            "channels": [{**channel, "id": "channel", "kind": "track", "trackId": args["track_id"], "outputChannelId": "master",
                          "sends": [{"id": "send", "targetChannelId": "bus", "gainDb": -6, "preFader": True, "enabled": True}]},
                         {**channel, "id": "bus", "kind": "bus", "outputChannelId": "master"},
                         {**channel, "id": "master", "kind": "master"}],
            "notes": "Mixer settings", "devices": [],
            "assets": [{"id": "memo", "purpose": "other", "uri": "asset.bin",
                        "sha256": manifest["assets"][0]["sha256"], "byteLength": asset.byte_length}],
            "automation": json.loads((Path(__file__).resolve().parents[2] / "fixtures/tool-mixer-automation.json").read_text(encoding="utf-8"))},
            indent=2)
        production = ByteSequence.capture(production_text.encode(), 100000)
        binding = {"documentPath": "production.json", "resourceKind": "productionAsset", "resourceId": "memo", "assetId": "asset"}
        routed_manifest = {**manifest, "bindings": [binding], "documents": [{"id": "production", "path": "production.json", "role": "productionSession",
            "family": "OSTF-Production-Session", "version": "0.7.0", "sha256": production.identify().sha256}]}
        shared_root = json.loads(score.copy_bytes())
        shared_root["resources"] = [{"id": "memo", "kind": "other", "uri": "asset.bin", "sha256": manifest["assets"][0]["sha256"]}]
        shared_score = ByteSequence.capture(json.dumps(shared_root).encode(), 100000)
        shared_score_hash = shared_score.identify().sha256
        shared_production_text = production_text.replace(manifest["score"]["sha256"], shared_score_hash)
        shared_production = ByteSequence.capture(shared_production_text.encode(), 100000)
        shared_manifest = {**routed_manifest, "score": {**manifest["score"], "sha256": shared_score_hash},
                           "bindings": [{"documentPath": "score.ostf", "resourceKind": "coreResource",
                                         "resourceId": "memo", "assetId": "asset"}, binding],
                           "documents": [{**routed_manifest["documents"][0], "sha256": shared_production.identify().sha256}]}
        shared_archive = _write_stored_ostfp("score.ostf", ByteSequence.capture(b"application/vnd.ostf-project+zip", 100000),
            ByteSequence.capture(json.dumps(shared_manifest).encode(), 100000), shared_score,
            [("production.json", shared_production), ("asset.bin", asset)], limits)
        saved_shared = write_ostfp_scale_additions(shared_archive.copy_bytes(), shared_archive.identify(), limits, 480, 960, proposal)
        reopened_shared = inspect_ostfp(saved_shared.copy_bytes(), limits)
        self.assertEqual(reopened_shared.resolve_resource("score.ostf", "coreResource", "memo").copy_bytes(), asset.copy_bytes())
        self.assertEqual(reopened_shared.resolve_resource("production.json", "productionAsset", "memo").copy_bytes(), asset.copy_bytes())
        with self.assertRaisesRegex(SdkError, "No explicit package binding"):
            reopened_shared.resolve_resource("score.ostf", "productionAsset", "memo")
        saved_manifest = json.loads(reopened_shared.read_member("manifest.json").copy_bytes())
        self.assertEqual(saved_manifest["assets"], shared_manifest["assets"])
        self.assertEqual(saved_manifest["bindings"], shared_manifest["bindings"])
        saved_production = reopened_shared.read_member("production.json")
        self.assertEqual(saved_production.copy_bytes().decode(),
                         shared_production_text.replace(shared_score_hash, saved_manifest["score"]["sha256"]))
        self.assertEqual(saved_manifest["documents"][0]["sha256"], saved_production.identify().sha256)
        self.assertEqual(json.loads(reopened_shared.score.original.copy_bytes()),
                         {**shared_root, "harmony": {**shared_root["harmony"], "scales": [scale]}})
        from ostf_sdk import migrate_ostfp_to_native_draft, project_draft_ostfp_to_baseline, restore_draft_migration_source
        migrated_shared = migrate_ostfp_to_native_draft(saved_shared.copy_bytes(), limits)
        projected_shared = project_draft_ostfp_to_baseline(migrated_shared.output.copy_bytes(), limits)
        restored_shared = restore_draft_migration_source(migrated_shared.output.copy_bytes(), limits, limits)
        self.assertEqual(restored_shared.output.copy_bytes(), saved_shared.copy_bytes())
        for project in (migrated_shared.inspection, projected_shared.inspection):
            self.assertEqual(project.resolve_resource("score.ostf", "coreResource", "memo").copy_bytes(), asset.copy_bytes())
            self.assertEqual(project.resolve_resource("production.json", "productionAsset", "memo").copy_bytes(), asset.copy_bytes())
        routed = _write_stored_ostfp("score.ostf", ByteSequence.capture(b"application/vnd.ostf-project+zip", 100000),
            ByteSequence.capture(json.dumps(routed_manifest).encode(), 100000), score,
            [("production.json", production), ("asset.bin", asset)], limits)

        combined_refs = [{"type": "note", "id": "untouched"}, {"type": "section", "id": "lite.section.1"},
                         {"type": "chord", "id": "host-chord"}]
        combined_extension = fixture["extensionMember"].replace('"unverified"', '"current"').replace(
            '"scope": "none"', '"scope": "objects", "refs": ' + json.dumps(combined_refs))
        extension_score = ByteSequence.capture(
            score_text.replace("{\n", "{\n" + combined_extension, 1).encode(), limits.max_expanded_bytes)
        extension_score_hash = extension_score.identify().sha256
        extension_production = ByteSequence.capture(
            production_text.replace(manifest["score"]["sha256"], extension_score_hash).encode(), limits.max_expanded_bytes)
        extension_manifest = {**routed_manifest, "score": {**manifest["score"], "sha256": extension_score_hash},
                              "documents": [{**routed_manifest["documents"][0],
                                             "sha256": extension_production.identify().sha256}]}
        combined = _write_stored_ostfp("score.ostf", ByteSequence.capture(b"application/vnd.ostf-project+zip", 100000),
                                      ByteSequence.capture(json.dumps(extension_manifest).encode(), 100000), extension_score,
                                      [("production.json", extension_production), ("asset.bin", asset)], limits)
        combined_output = write_ostfp_note_splits(combined.copy_bytes(), combined.identify(), limits, *split_args)
        combined_project = inspect_ostfp(combined_output.copy_bytes(), limits)
        self.assertEqual(combined_project.score.original.copy_bytes(),
                         direct_split.output.copy_bytes().replace(b"{\n", b"{\n" + combined_extension.encode(), 1))
        combined_manifest = json.loads(combined_project.read_member("manifest.json").copy_bytes())
        combined_production = combined_project.read_member("production.json")
        self.assertEqual(combined_manifest["score"]["sha256"], combined_project.score.original.identify().sha256)
        self.assertEqual(combined_manifest["documents"][0]["sha256"], combined_production.identify().sha256)
        self.assertEqual(combined_production.copy_bytes().decode(),
                         production_text.replace(manifest["score"]["sha256"], combined_manifest["score"]["sha256"]))
        self.assertEqual(combined_project.resolve_resource("production.json", "productionAsset", "memo").copy_bytes(),
                         asset.copy_bytes())

        routed_split = write_ostfp_note_splits(routed.copy_bytes(), routed.identify(), limits, *split_args)
        reopened_split = inspect_ostfp(routed_split.copy_bytes(), limits)
        self.assertEqual(reopened_split.score.original.copy_bytes(), split_package.score.original.copy_bytes())
        self.assertEqual(reopened_split.read_member("asset.bin").copy_bytes(), asset.copy_bytes())
        self.assertEqual(reopened_split.resolve_resource("production.json", "productionAsset", "memo").copy_bytes(),
                         asset.copy_bytes())
        original_routing = inspect_ostfp(routed.copy_bytes(), limits)
        wave = ByteSequence.capture(bytes.fromhex(
            "524946462600000057415645666d7420100000000100010080bb0000007701000200100064617461020000000000"), 100000)
        wave_hash = wave.identify().sha256
        for sample_rate, frame_count, take_start, output_gain in (
                (48000, 0, None, None), (48000, 1, None, None), (48000, 2, None, None), (0, 0, None, None),
                (48000, 1, 800, None), (48000, 1, 801, None), (48000, 1, 800, 0), (48000, 1, 800, -3),
                (48000, 1, 800, 1), (48000, 1, 800, 2), (48000, 1, 800, 3), (48000, 1, 800, 4), (48000, 1, 800, 5), (48000, 1, 800, 6), (48000, 1, 800, 7), (48000, 1, 800, 8), (48000, 1, 800, 9), (48000, 1, 800, 10), (48000, 1, 800, 11), (48000, 1, 800, 12), (48000, 1, 800, 13), (48000, 1, 800, 14),
                (48000, 1, 800, 15), (48000, 1, 800, 16), (48000, 1, 800, 17), (48000, 1, 800, 18)):
            document = json.loads(production_text)
            document["assets"] = [{"id": "memo", "purpose": "audioSource", "uri": "source.wav", "sha256": wave_hash,
                                   "mediaType": "audio/wav", "byteLength": wave.byte_length,
                                   "sampleRateHz": sample_rate, "frameCount": 1, "audioChannels": 1}]
            if frame_count:
                document["audioRegions"] = [{"id": "region", "channelId": "channel", "sourceAssetId": "memo",
                    "startTick": 800, "durationTicks": 240, "sourceStartFrame": 0, "sourceFrameCount": frame_count,
                    "playbackMode": "fit", "pitchPolicy": "followRate", "gainDb": 0, "mute": False}]
            if take_start is not None:
                document["audioRegions"][0]["mute"] = True
                document["audioTakeGroups"] = [{"id": "group", "channelId": "channel", "startTick": take_start,
                    "durationTicks": 240, "takes": [{"id": "take1", "kind": "take", "audioRegionIds": ["region"]}],
                    "comps": [], "activeCompId": None}]
                if output_gain is not None:
                    document["audioRegions"].append({**document["audioRegions"][0], "id": "output",
                                                     "gainDb": output_gain, "mute": False})
                    group = document["audioTakeGroups"][0]
                    group["activeCompId"] = "comp"
                    group["comps"] = [{"id": "comp", "outputMode": "regions", "outputAudioRegionIds": ["output"],
                        "compRegions": [{"id": "segment", "kind": "source", "startTick": 800, "durationTicks": 240,
                                         "takeId": "take1", "audioRegionId": "region"}]}]
                    if 0 < output_gain < 3:
                        document["audioRegions"][0]["durationTicks"] = 120
                        document["audioRegions"][1].update(durationTicks=120 if output_gain == 1 else 60, gainDb=0)
                        group["comps"][0]["compRegions"][0]["durationTicks"] = 120
                        group["comps"][0]["compRegions"].append(
                            {"id": "silence", "kind": "silence", "startTick": 920, "durationTicks": 120})
                    if 3 <= output_gain <= 7:
                        document["audioRegions"][0]["durationTicks"] = 140
                        document["audioRegions"].append({**document["audioRegions"][0], "id": "right", "startTick": 900})
                        document["audioRegions"][1].update(gainDb=-3 if output_gain == 7 else 0, startTick=801 if output_gain == 4 else 800,
                                                           durationTicks=139 if output_gain == 4 else 140, fadeOutTicks=40)
                        document["audioRegions"].append({**document["audioRegions"][0], "id": "right-output",
                            "startTick": 900, "durationTicks": 140, "mute": False, "fadeInTicks": 40})
                        group["takes"].append({"id": "take2", "kind": "take", "audioRegionIds": ["right"]})
                        comp = group["comps"][0]
                        comp["compRegions"][0]["durationTicks"] = 120
                        comp["compRegions"].append({"id": "right-segment", "kind": "source", "startTick": 920,
                            "durationTicks": 120, "takeId": "take2", "audioRegionId": "right"})
                        comp["outputAudioRegionIds"].append("right-output")
                        comp["transitions"] = [{"atTick": 920, "startTick": 900, "durationTicks": 40, "curve": "linear"}]
                        if output_gain >= 5:
                            group["durationTicks"] = 360
                            third = {**document["audioRegions"][0], "id": "third", "startTick": 1040, "durationTicks": 120}
                            document["audioRegions"].extend([third, {**third, "id": "third-output", "mute": False,
                                                                       "gainDb": -3 if output_gain == 6 else 0}])
                            group["takes"].append({"id": "take3", "kind": "take", "audioRegionIds": ["third"]})
                            comp["compRegions"].append({"id": "third-segment", "kind": "source", "startTick": 1040,
                                "durationTicks": 120, "takeId": "take3", "audioRegionId": "third"})
                            comp["outputAudioRegionIds"].append("third-output")
            rendered = ByteSequence.capture(wave.copy_bytes()[:-2] + bytes((1, 0)), 100000)
            rendered_hash = rendered.identify().sha256
            if output_gain is not None and output_gain >= 8:
                document["audioTakeGroups"][0]["comps"][0]["outputMode"] = "rendered"
            if output_gain is not None and output_gain >= 9:
                document["assets"].append({**document["assets"][0], "id": "render", "uri": "render.wav", "sha256": rendered_hash})
                document["audioRegions"][1]["sourceAssetId"] = "render"
            saved_score = score
            if output_gain is not None and output_gain >= 10:
                planned = json.loads(score.copy_bytes())
                if output_gain == 10:
                    planned["song"]["scale"] = {"id": "song-scale", "tonic": {"step": "C", "alter": 0}, "intervals": [0, 2, 7]}
                    planned["harmony"]["chords"] = [{"id": "verse-chord", "start": 200, "duration": 200, "label": "Cadd9/G",
                        "root": {"step": "C", "alter": 0}, "bass": {"step": "G", "alter": 0}, "intervals": [0, 4, 7, 14],
                        "voicing": {"pitches": [55, 60, 60, 74], "velocities": [80, None, 60, 90]}}]
                    planned["harmony"]["scales"] = [
                        {"id": "early", "start": 200, "duration": 100, "tonic": {"step": "C", "alter": 0}, "intervals": [0, 5, 7],
                         "targets": [{"type": "clip", "id": args["clip_id"]}, {"type": "chord", "id": "verse-chord"}]},
                        {"id": "late", "start": 300, "duration": 100, "tonic": {"step": "G", "alter": 0}, "intervals": [0, 2, 7]},
                    ]
                    planned["song"]["key"] = {"state": "tonal", "tonic": {"step": "C", "alter": 0}, "mode": "major"}
                    planned["timeline"]["keyChanges"] = [
                        {"id": "change", "at": 600, "key": {"state": "tonal", "tonic": {"step": "D", "alter": 0}, "mode": "dorian"}},
                        {"id": "unresolved-after", "at": 800, "key": {"state": "atonal"}},
                    ]
                    owner = next(track for track in planned["tracks"] if track["id"] == args["track_id"])
                    owner["directions"] = [{"id": "role-direction", "type": "playingRole", "start": 800, "duration": 240,
                                             "parameters": {"role": "backing"}},
                        {"id": "register", "type": "pitchRange", "start": 800, "duration": 240,
                         "parameters": {"lowPitch": 61, "highPitch": 70, "constraint": "preferred"}},
                        {"id": "improv", "type": "improvisation", "start": 800, "duration": 240,
                         "parameters": {"adherence": "strict", "pitchSource": {"type": "explicitScale",
                             "scale": {"tonic": {"step": "D", "alter": -1}, "intervals": [0, 2, 7]}}}},
                        {"id": "song-improv", "type": "improvisation", "start": 0, "duration": 200,
                         "parameters": {"adherence": "preferred", "pitchSource": {"type": "songScale"}}},
                        {"id": "key-improv", "type": "improvisation", "start": 400, "duration": 400,
                         "parameters": {"adherence": "strict", "pitchSource": {"type": "effectiveKeyScale"}}},
                        {"id": "harmony-improv", "type": "improvisation", "start": 200, "duration": 200,
                         "parameters": {"adherence": "strict", "pitchSource": {"type": "harmonyScales", "scaleIds": ["late", "early"]}}},
                        {"id": "vendor-point", "type": "vendor", "at": 800,
                         "parameters": {"namespace": "com.example.tools", "name": "cue", "data": {"notes": ["n2"]}}},
                        {"id": "vendor-range", "type": "vendor", "start": 800, "duration": 240,
                         "parameters": {"namespace": "com.example.tools", "name": "cue", "version": "1", "data": {}}}]
                if output_gain >= 15:
                    planned["timeline"]["sections"] = [{"id": "section", "name": "Verse", "start": 800, "duration": 240}]
                planned["performancePlans"] = [{"id": "linear", "mode": "orderedFinite", "defaultRealization": "fixed",
                    "visits": [{"id": visit, "ordinal": ordinal, "sourceRange": {"start": 800, "duration": 240}, "parts": []}
                               for ordinal, visit in enumerate(("first", "second", "third"))]}]
                if output_gain == 10:
                    planned["performancePlans"][0]["visits"][2]["parts"] = [{"trackId": args["track_id"],
                        "realization": "fixed", "role": "solo", "replacesDirectionIds": ["role-direction"]}]
                saved_score = ByteSequence.capture(json.dumps(planned).encode(), 100000)
                document["score"]["sha256"] = saved_score.identify().sha256
                document["audioTakeGroups"][0]["visitSelections"] = [{"performancePlanId": "linear",
                    "visitId": "missing" if output_gain == 11 else "first", "compId": None},
                    {"performancePlanId": "linear", "visitId": "third", "compId": "comp"}]
                if output_gain >= 12:
                    group = document["audioTakeGroups"][0]
                    group["liveSelection"] = {"mode": "weighted", "candidates": [
                        {"compId": "missing" if output_gain == 14 else "comp", "weight": 2}]}
                    group["takeSelectionHistory"] = [{"sequence": 1, "compId": "deleted-comp"},
                        {"sequence": 1 if output_gain == 13 else 2, "compId": None}]
                if output_gain >= 15:
                    group["sectionId"] = "missing" if output_gain == 16 else "section"
                    document["audioRegions"].append({**document["audioRegions"][0], "id": "alternate"})
                    group["takes"].append({"id": "derived", "kind": "variation", "audioRegionIds": ["alternate"],
                        "parentTakeId": "derived" if output_gain == 17 else "take1",
                        "origin": {"kind": "derived", "actorId": "editor", "prompt": ""},
                        "ratings": [{"evaluatorId": "reviewer", "score": 2 if output_gain == 18 else 0.75, "comment": ""}]})
            payload = ByteSequence.capture(json.dumps(document).encode(), 100000)
            audio_manifest = {**routed_manifest, "score": {**routed_manifest["score"], "sha256": document["score"]["sha256"]},
                "documents": [{**routed_manifest["documents"][0], "sha256": payload.identify().sha256}],
                "assets": [{**routed_manifest["assets"][0], "path": "source.wav", "purpose": "audioSource",
                            "mediaType": "audio/wav", "sha256": wave_hash, "sizeBytes": wave.byte_length}]}
            members = [("production.json", payload), ("source.wav", wave)]
            if output_gain is not None and output_gain >= 9:
                audio_manifest["assets"].append({**audio_manifest["assets"][0], "id": "render-bytes",
                                                 "path": "render.wav", "sha256": rendered_hash})
                audio_manifest["bindings"] = [binding, {**binding, "resourceId": "render", "assetId": "render-bytes"}]
                members.append(("render.wav", rendered))
            audio = _write_stored_ostfp("score.ostf", ByteSequence.capture(b"application/vnd.ostf-project+zip", 100000),
                ByteSequence.capture(json.dumps(audio_manifest).encode(), 100000), saved_score,
                members, limits)
            if output_gain == 10:
                automation = [{"id": f"mute-{region_id}", "target": {
                    "kind": "audioRegion", "audioRegionId": region_id, "parameter": "mute"},
                    "valueType": "boolean", "interpolation": "step", "points": [{"atTick": 800, "value": True}]}
                    for region_id in ("region", "output")]
                changed_production = ByteSequence.capture(json.dumps(dict(document, automation=automation)).encode(), 100000)
                changed_manifest = dict(audio_manifest, documents=[
                    dict(audio_manifest["documents"][0], sha256=changed_production.identify().sha256)])
                baseline_with_automation = _write_stored_ostfp(
                    "score.ostf", ByteSequence.capture(b"application/vnd.ostf-project+zip", 100000),
                    ByteSequence.capture(json.dumps(changed_manifest).encode(), 100000), saved_score,
                    [("production.json", changed_production), *members[1:]], limits)
                preserved = inspect_ostfp(baseline_with_automation.copy_bytes(), limits)
                self.assertEqual(preserved.original.copy_bytes(), baseline_with_automation.copy_bytes())
                self.assertEqual(preserved.read_member("production.json").copy_bytes(), changed_production.copy_bytes())
                report = validate_ostfp_audio_take_groups(baseline_with_automation.copy_bytes(), limits)
                self.assertEqual([(row.code, row.document_path, row.pointer, row.subject_id) for row in report.diagnostics],
                                 [("managed-region-automation", "production.json", f"/automation/{i}/target/audioRegionId", region_id)
                                  for i, region_id in enumerate(("region", "output"))])
                self.assert_audio_take_groups_cli(baseline_with_automation, report)
                self.assertEqual(validate_ostfp_audio_take_groups(audio.copy_bytes(), limits).diagnostics, ())
                from ostf_sdk import (CandidateAudioCompRenderReference, CandidateAudioCompSelectionInspection,
                                      inspect_ostfp_audio_comp_selection, write_ostfp_audio_comp_selection)
                cleared = write_ostfp_audio_comp_selection(audio.copy_bytes(), audio.identify(), limits, "group", None)
                reopened = inspect_ostfp(cleared.copy_bytes(), limits)
                saved = json.loads(reopened.read_member("production.json").copy_bytes())
                self.assertIsNone(saved["audioTakeGroups"][0]["activeCompId"])
                self.assertTrue(next(region["mute"] for region in saved["audioRegions"] if region["id"] == "output"))
                self.assertEqual(saved["audioTakeGroups"][0]["visitSelections"], document["audioTakeGroups"][0]["visitSelections"])
                self.assertEqual(reopened.score.original.copy_bytes(), saved_score.copy_bytes())
                self.assertEqual(reopened.read_member("render.wav").copy_bytes(), rendered.copy_bytes())
                self.assertEqual(write_ostfp_audio_comp_selection(cleared.copy_bytes(), cleared.identify(), limits, "group", "comp").copy_bytes(),
                                 audio.copy_bytes())
                model = {"id": "audio-model", "profileVersion": "1.0.0", "sources": [{
                    "id": "recording", "assetId": "memo", "assetSha256": wave_hash, "role": "original", "decoding": "pcm-container"}]}

                def baseline_with_model(audio_model, audio_regions):
                    production = ByteSequence.capture(json.dumps(dict(document, audioModel=audio_model, audioRegions=audio_regions)).encode(), 100000)
                    manifest = dict(audio_manifest, documents=[
                        dict(audio_manifest["documents"][0], sha256=production.identify().sha256)])
                    return _write_stored_ostfp("score.ostf", ByteSequence.capture(b"application/vnd.ostf-project+zip", 100000),
                        ByteSequence.capture(json.dumps(manifest).encode(), 100000), saved_score,
                        [("production.json", production), *members[1:]], limits)

                modeled = baseline_with_model(model, document["audioRegions"])
                edited_model = write_ostfp_audio_comp_selection(modeled.copy_bytes(), modeled.identify(), limits, "group", None)
                modeled_output = inspect_ostfp(edited_model.copy_bytes(), limits)
                self.assertEqual(json.loads(modeled_output.read_member("production.json").copy_bytes())["audioModel"], model)
                model["sources"][0]["assetSha256"] = rendered_hash
                stale_model = baseline_with_model(model, document["audioRegions"])
                with self.assertRaises(SdkError) as failure:
                    write_ostfp_audio_comp_selection(stale_model.copy_bytes(), stale_model.identify(), limits, "group", None)
                self.assertEqual(failure.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
                self.assertEqual(failure.exception.pointer, "/audioModel/sources/0/assetSha256")
                model["sources"][0]["assetSha256"] = wave_hash
                output = next(region for region in document["audioRegions"] if region["id"] == "output")
                render_asset = next(asset for asset in document["assets"] if asset["id"] == "render")
                render_model = dict(model, sources=[*model["sources"], {
                    "id": "stored", "assetId": "render", "assetSha256": rendered_hash, "role": "rendered",
                    "decoding": "pcm-container", "derivedFromSourceIds": ["recording"]}],
                    objects=[{"id": "recorded-object", "kind": "mixture", "provenance": "authored",
                              "isolation": "not-separated", "sourceRange": {
                                  "sourceId": "recording", "startFrame": 0, "frameCount": 1, "channels": [0]}}],
                    editPlans=[{"id": "edit", "inputSourceIds": ["recording"], "analysisIds": [], "hypothesisIds": [], "state": "ready",
                                "operations": [{"id": "gain", "kind": "gain", "gainDb": -3, "targetObjectId": "recorded-object",
                                                "coordinateSpace": "original-source-frames"}]}],
                    renders=[{"id": "render", "editPlanId": "edit", "scoreSha256": document["score"]["sha256"],
                              "engine": {"id": "test/render", "version": "1"},
                              "inputs": [{"sourceId": "recording", "assetSha256": wave_hash}],
                              "coveredAudioRegionIds": ["region"], "outputAudioRegionIds": ["output"],
                              "output": {"sourceId": "stored", "startFrame": 0, "frameCount": render_asset["frameCount"]},
                              "mode": "replacement", "stage": "pre-channel-processing", "determinism": "stored-output-only"}])
                related = baseline_with_model(render_model, document["audioRegions"])
                from ostf_sdk import validate_ostfp_audio_model
                self.assertEqual(validate_ostfp_audio_model(related.copy_bytes(), limits).diagnostics, ())
                review = inspect_ostfp_audio_comp_selection(related.copy_bytes(), limits, "group", None)
                pointer = "/audioModel/renders/0/outputAudioRegionIds/0"
                self.assertEqual(review, CandidateAudioCompSelectionInspection(
                    related.identify(), "production.json", "comp", False,
                    (CandidateAudioCompRenderReference("render", "output", pointer),)))
                with self.assertRaises(SdkError) as failure:
                    write_ostfp_audio_comp_selection(related.copy_bytes(), review.archive_identity, limits, "group", None)
                self.assertEqual(failure.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
                self.assertEqual(failure.exception.pointer, "/audioModel/renders/0/outputAudioRegionIds/0")
                render_model["renders"][0]["outputAudioRegionIds"] = ["independent-output"]
                unrelated = baseline_with_model(render_model, [
                    *document["audioRegions"], dict(output, id="independent-output", startTick=3000, mute=True)])
                with self.assertRaises(SdkError) as failure:
                    write_ostfp_audio_comp_selection(unrelated.copy_bytes(), review.archive_identity, limits, "group", None)
                self.assertEqual(failure.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
                independent_review = inspect_ostfp_audio_comp_selection(unrelated.copy_bytes(), limits, "group", None)
                self.assertEqual(independent_review.render_references, ())
                updated = write_ostfp_audio_comp_selection(unrelated.copy_bytes(), independent_review.archive_identity, limits, "group", None)
                inspected = inspect_ostfp(updated.copy_bytes(), limits)
                self.assertEqual(json.loads(inspected.read_member("production.json").copy_bytes())["audioModel"], render_model)
                self.assertEqual(inspected.read_member("render.wav").copy_bytes(), rendered.copy_bytes())
            if output_gain is not None and output_gain >= 10:
                if output_gain == 11:
                    with self.assertRaisesRegex(SdkError, "unresolved-finite-visit"):
                        write_ostfp_note_velocities(audio.copy_bytes(), audio.identify(), limits, **args)
                elif output_gain in (13, 14, 16, 17, 18):
                    reason = {13: "invalid-history-sequence", 14: "unresolved-live-comp", 16: "unresolved-section-anchor",
                              17: "cyclic-parent-take", 18: "Invalid Production Take rating"}[output_gain]
                    with self.assertRaisesRegex(SdkError, reason):
                        write_ostfp_note_velocities(audio.copy_bytes(), audio.identify(), limits, **args)
                else:
                    before = inspect_ostfp(audio.copy_bytes(), limits)
                    saved = write_ostfp_note_velocities(audio.copy_bytes(), audio.identify(), limits, **args)
                    after = inspect_ostfp(saved.copy_bytes(), limits)
                    for visit, comp_id, selection_source in (("first", None, "visit"), ("second", "comp", "saved"),
                                                               ("third", "comp", "visit")):
                        playback = after.inspect_visit_playback("linear", visit, 120, 1000)
                        self.assertEqual(playback, before.inspect_visit_playback("linear", visit, 120, 1000))
                        self.assertEqual([(group.comp_id, group.source) for group in playback.visit.groups],
                                         [(comp_id, selection_source)])
                    self.assertEqual(after.resolve_resource("production.json", "productionAsset", "render").copy_bytes(),
                                     rendered.copy_bytes())
                    if output_gain == 10:
                        from ostf_sdk import inspect_native_ostfp_candidate, migrate_draft_ostfp_to_candidate, migrate_ostfp_to_native_draft

                        planned_draft = migrate_ostfp_to_native_draft(audio.copy_bytes(), limits)
                        planned_candidate = migrate_draft_ostfp_to_candidate(planned_draft.output.copy_bytes(), limits)
                        candidate_before = planned_candidate.inspection
                        candidate_split = write_ostfp_note_splits(planned_candidate.output.copy_bytes(),
                            planned_candidate.output_identity, limits, *split_args, candidate=True)
                        candidate_after = inspect_native_ostfp_candidate(candidate_split.copy_bytes(), limits)
                        before_audit = validate_candidate_audio_take_groups(planned_candidate.output.copy_bytes(), limits)
                        self.assertTrue(before_audit.production_present)
                        self.assertEqual(before_audit.diagnostics, ())
                        self.assertEqual(validate_candidate_audio_take_groups(candidate_split.copy_bytes(), limits), before_audit)
                        for asset_id in ("memo", "render"):
                            self.assertEqual(candidate_after.resolve_resource("production.json", "productionAsset", asset_id).copy_bytes(),
                                             candidate_before.resolve_resource("production.json", "productionAsset", asset_id).copy_bytes())
                        for visit in ("first", "second", "third"):
                            self.assertEqual(candidate_after.inspect_visit_playback("linear", visit, 120, 1000).visit,
                                             candidate_before.inspect_visit_playback("linear", visit, 120, 1000).visit)
                        self.assertEqual(candidate_after.resolve_resource("production.json", "productionAsset", "render").copy_bytes(),
                                         rendered.copy_bytes())
                        invalid_region_document = json.loads(candidate_after.read_member("production.json").copy_bytes())
                        output_index = next(index for index, row in enumerate(invalid_region_document["audioRegions"])
                                            if row["id"] == "output")
                        def package_with_production(production):
                            invalid_production = ByteSequence.capture(json.dumps(production).encode(), limits.max_expanded_bytes)
                            invalid_manifest = json.loads(candidate_after.read_member("manifest.json").copy_bytes())
                            next(entry for entry in invalid_manifest["documents"] if entry["role"] == "productionSession")["sha256"] = (
                                invalid_production.identify().sha256)
                            reserved = {"mimetype", "manifest.json", candidate_after.score_path}
                            return _write_stored_ostfp(candidate_after.score_path, candidate_after.read_member("mimetype"),
                                ByteSequence.capture(json.dumps(invalid_manifest).encode(), limits.max_expanded_bytes),
                                candidate_after.score.original,
                                [(path, invalid_production if path == "production.json" else candidate_after.read_member(path))
                                 for path in candidate_after.member_paths if path not in reserved], limits)
                        invalid_selection = json.loads(candidate_after.read_member("production.json").copy_bytes())
                        invalid_selection["audioTakeGroups"][0]["activeCompId"] = None
                        inconsistent = package_with_production(invalid_selection)
                        selection_audit = validate_candidate_audio_take_groups(inconsistent.copy_bytes(), limits)
                        self.assertTrue(any(row.code == "conflicting-region" and row.subject_id == "output"
                                            and row.document_path == "production.json"
                                            and row.pointer == f"/audioRegions/{output_index}/mute"
                                            for row in selection_audit.diagnostics))
                        invalid_selection["audioRegions"][output_index]["mute"] = True
                        consistent = package_with_production(invalid_selection)
                        self.assertEqual(validate_candidate_audio_take_groups(consistent.copy_bytes(), limits).diagnostics, ())
                        from ostf_sdk import (CandidateAudioCompRenderReference, CandidateAudioCompSelectionInspection,
                                              inspect_candidate_audio_comp_selection, write_candidate_audio_comp_selection)
                        pin = candidate_split.identify()
                        cleared = write_candidate_audio_comp_selection(candidate_split.copy_bytes(), pin, limits, "group", None)
                        cleared_project = inspect_native_ostfp_candidate(cleared.copy_bytes(), limits)
                        self.assertEqual(json.loads(cleared_project.read_member("production.json").copy_bytes()), invalid_selection)
                        for member in candidate_after.member_paths:
                            if member not in {"production.json", "manifest.json"}:
                                self.assertEqual(cleared_project.read_member(member).copy_bytes(),
                                                 candidate_after.read_member(member).copy_bytes())
                        self.assertEqual(write_candidate_audio_comp_selection(
                            cleared.copy_bytes(), cleared.identify(), limits, "group", None).copy_bytes(), cleared.copy_bytes())
                        self.assertEqual(write_candidate_audio_comp_selection(
                            cleared.copy_bytes(), cleared.identify(), limits, "group", "comp").copy_bytes(),
                            candidate_split.copy_bytes())
                        alternate = json.loads(candidate_after.read_member("production.json").copy_bytes())
                        group = alternate["audioTakeGroups"][0]
                        alternate["audioModel"] = {"id": "audio-model", "profileVersion": "1.0.0", "sources": [
                            {"id": "recording", "assetId": "memo", "assetSha256": wave_hash,
                             "role": "original", "decoding": "pcm-container"}]}
                        group["comps"].append(dict(group["comps"][0], id="alternate-comp",
                                                   outputAudioRegionIds=["alternate-output"],
                                                   compRegions=[dict(row, id=row["id"] + "-alternate")
                                                                for row in group["comps"][0]["compRegions"]]))
                        alternate["audioRegions"].append(dict(alternate["audioRegions"][output_index],
                                                              id="alternate-output", mute=True))
                        two_comps = package_with_production(alternate)
                        switched = write_candidate_audio_comp_selection(
                            two_comps.copy_bytes(), two_comps.identify(), limits, "group", "alternate-comp")
                        reopened = inspect_native_ostfp_candidate(switched.copy_bytes(), limits)
                        for visit, selected, source in (("first", None, "visit"), ("second", "alternate-comp", "saved"),
                                                         ("third", "comp", "visit")):
                            playback = reopened.inspect_visit_playback("linear", visit, 120, 1000)
                            self.assertEqual([(row.comp_id, row.source) for row in playback.visit.groups],
                                             [(selected, source)])
                        group["activeCompId"] = "alternate-comp"
                        alternate["audioRegions"][output_index]["mute"] = True
                        alternate["audioRegions"][-1]["mute"] = False
                        self.assertEqual(switched.copy_bytes(), package_with_production(alternate).copy_bytes())
                        model = alternate["audioModel"]
                        render_region = alternate["audioRegions"][output_index]
                        render_asset = next(asset for asset in alternate["assets"] if asset["id"] == "render")
                        model["sources"].append({"id": "stored", "assetId": "render", "assetSha256": render_asset["sha256"],
                                                 "role": "rendered", "decoding": "pcm-container",
                                                 "derivedFromSourceIds": ["recording"]})
                        model["objects"] = [{"id": "input-object", "kind": "mixture", "provenance": "authored",
                                             "isolation": "not-separated", "sourceRange": {
                                                 "sourceId": "recording", "startFrame": 0, "frameCount": 1, "channels": [0]}}]
                        model["editPlans"] = [{"id": "edit", "inputSourceIds": ["recording"], "analysisIds": [],
                                               "hypothesisIds": [], "state": "ready", "operations": [{
                                                   "id": "gain", "kind": "gain", "gainDb": -3, "targetObjectId": "input-object",
                                                   "coordinateSpace": "original-source-frames"}]}]
                        render_entry = {"id": "saved-render", "editPlanId": "edit", "scoreSha256": alternate["score"]["sha256"],
                                        "engine": {"id": "test/render", "version": "1"},
                                        "inputs": [{"sourceId": "recording", "assetSha256": wave_hash}],
                                        "coveredAudioRegionIds": ["region"], "outputAudioRegionIds": [render_region["id"]],
                                        "output": {"sourceId": "stored", "startFrame": 0, "frameCount": render_asset["frameCount"]},
                                        "mode": "replacement", "stage": "pre-channel-processing",
                                        "determinism": "stored-output-only"}
                        model["renders"] = [render_entry]
                        related = package_with_production(alternate)
                        with self.assertRaisesRegex(SdkError, "saved Audio Model render participant") as failure:
                            write_candidate_audio_comp_selection(
                                related.copy_bytes(), related.identify(), limits, "group", "comp")
                        self.assertEqual(failure.exception.pointer, "/audioModel/renders/0/outputAudioRegionIds/0")
                        related_project = inspect_native_ostfp_candidate(related.copy_bytes(), limits)
                        managed = json.loads(related_project.read_member("production.json").copy_bytes())
                        managed_group = managed["audioTakeGroups"][0]
                        managed_group["activeCompId"] = "comp"
                        managed_group["visitSelections"][1]["compId"] = None
                        managed["audioRegions"][output_index]["mute"] = False
                        managed["audioRegions"][-1]["mute"] = True
                        managed["automation"] = [{"id": "channel-mute", "target": {
                            "kind": "channel", "channelId": "channel", "parameter": "mute"},
                            "valueType": "boolean", "interpolation": "step", "points": [{"atTick": 800, "value": False}]}]
                        managed_package = package_with_production(managed)
                        invalid_automation = json.loads(json.dumps(managed))
                        invalid_automation["automation"][0]["target"] = {
                            "kind": "audioRegion", "audioRegionId": "alternate-output", "parameter": "mute"}
                        automated = package_with_production(invalid_automation)
                        automation_pointer = "/automation/0/target/audioRegionId"
                        automation_audit = validate_candidate_audio_take_groups(automated.copy_bytes(), limits)
                        self.assertTrue(any(row.code == "managed-region-automation" and row.pointer == automation_pointer
                                            and row.document_path == "production.json" and row.subject_id == "alternate-output"
                                            for row in automation_audit.diagnostics))
                        self.assert_audio_take_groups_cli(automated, automation_audit)
                        clean_audit = validate_candidate_audio_take_groups(managed_package.copy_bytes(), limits)
                        self.assertEqual(clean_audit.diagnostics, ())
                        self.assert_audio_take_groups_cli(managed_package, clean_audit)
                        with self.assertRaises(SdkError) as failure:
                            inspect_candidate_audio_comp_selection(automated.copy_bytes(), limits, "group", "alternate-comp")
                        self.assertEqual(failure.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
                        self.assertEqual(failure.exception.pointer, automation_pointer)
                        managed_retired = write_candidate_audio_comp_selection(
                            managed_package.copy_bytes(), managed_package.identify(), limits, "group", "alternate-comp",
                            retire_render_ids=("saved-render",), retirement_history_id="comp-review")
                        managed_project = inspect_native_ostfp_candidate(managed_retired.copy_bytes(), limits)
                        managed_production = json.loads(managed_project.read_member("production.json").copy_bytes())
                        self.assertNotIn(render_region["id"], [region["id"] for region in managed_production["audioRegions"]])
                        self.assertEqual([comp["id"] for comp in managed_production["audioTakeGroups"][0]["comps"]], ["alternate-comp"])
                        with self.assertRaises(SdkError) as failure:
                            inspect_candidate_audio_comp_selection(managed_retired.copy_bytes(), limits, "group", "comp")
                        self.assertEqual(failure.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
                        self.assertEqual(managed_production["audioModel"]["renders"], [])
                        self.assertEqual(managed_production["automation"], managed["automation"])
                        self.assertEqual(managed_project.read_member("history/comp-review.ostfp").copy_bytes(), managed_package.copy_bytes())
                        partial = json.loads(json.dumps(managed))
                        partial["audioRegions"].append(dict(managed["audioRegions"][output_index], id="additional-comp-output"))
                        partial["audioTakeGroups"][0]["comps"][0]["outputAudioRegionIds"].append("additional-comp-output")
                        partial_package = package_with_production(partial)
                        self.assertEqual(validate_candidate_audio_take_groups(partial_package.copy_bytes(), limits).diagnostics, ())
                        with self.assertRaisesRegex(SdkError, "every output"):
                            write_candidate_audio_comp_selection(partial_package.copy_bytes(), partial_package.identify(),
                                limits, "group", "alternate-comp", retire_render_ids=("saved-render",),
                                retirement_history_id="partial-review")
                        partial["audioModel"]["renders"].append(dict(partial["audioModel"]["renders"][0], id="additional-render",
                                                                     outputAudioRegionIds=["additional-comp-output"]))
                        partial["audioTakeGroups"][0]["visitSelections"][1]["compId"] = "alternate-comp"
                        multi = package_with_production(partial)
                        multi_pin = multi.identify()
                        with self.assertRaisesRegex(SdkError, "exactly the affected Render IDs"):
                            write_candidate_audio_comp_selection(multi.copy_bytes(), multi_pin, limits, "group", "alternate-comp",
                                retire_render_ids=("saved-render",), retirement_history_id="multi-review")
                        multi_retired = write_candidate_audio_comp_selection(
                            multi.copy_bytes(), multi_pin, limits, "group", "alternate-comp",
                            retire_render_ids=("saved-render", "additional-render"), retirement_history_id="multi-review")
                        multi_project = inspect_native_ostfp_candidate(multi_retired.copy_bytes(), limits)
                        multi_production = json.loads(multi_project.read_member("production.json").copy_bytes())
                        self.assertEqual([row["id"] for row in multi_production["audioRegions"]], ["region", "alternate-output"])
                        self.assertEqual(multi_production["audioModel"]["renders"], [])
                        visit = multi_project.inspect_visit_playback("linear", "third", 120, 1000)
                        self.assertEqual([(row.comp_id, row.source) for row in visit.visit.groups], [("alternate-comp", "visit")])
                        for asset_id in ("memo", "render"):
                            self.assertEqual(multi_project.resolve_resource("production.json", "productionAsset", asset_id).copy_bytes(),
                                             candidate_after.resolve_resource("production.json", "productionAsset", asset_id).copy_bytes())
                        self.assertEqual(multi_project.read_member("history/multi-review.ostfp").copy_bytes(), multi.copy_bytes())
                        alternate["audioRegions"].append(dict(render_region, id="independent-render", startTick=3000))
                        render_entry["outputAudioRegionIds"] = ["independent-render"]
                        unrelated = package_with_production(alternate)
                        preserved = write_candidate_audio_comp_selection(
                            unrelated.copy_bytes(), unrelated.identify(), limits, "group", "comp")
                        preserved_project = inspect_native_ostfp_candidate(preserved.copy_bytes(), limits)
                        self.assertEqual(json.loads(preserved_project.read_member("production.json").copy_bytes())["audioModel"],
                                         model)
                        self.assertEqual(preserved_project.resolve_resource("production.json", "productionAsset", "render").copy_bytes(),
                                         rendered.copy_bytes())
                        model["sources"][0].update(assetId="render", assetSha256=render_asset["sha256"])
                        model["sources"][1].update(assetId="memo", assetSha256=wave_hash)
                        render_entry["inputs"][0]["assetSha256"] = render_asset["sha256"]
                        render_entry["coveredAudioRegionIds"] = [render_region["id"]]
                        alternate["audioRegions"][-1]["sourceAssetId"] = "memo"
                        affected_input = package_with_production(alternate)
                        self.assertEqual(inspect_candidate_audio_comp_selection(affected_input.copy_bytes(), limits, "group", "comp"),
                            CandidateAudioCompSelectionInspection(affected_input.identify(), "production.json", "alternate-comp", False,
                                (CandidateAudioCompRenderReference("saved-render", render_region["id"],
                                                                  "/audioModel/renders/0/coveredAudioRegionIds/0"),)))
                        with self.assertRaisesRegex(SdkError, "saved Audio Model render participant") as failure:
                            write_candidate_audio_comp_selection(
                                affected_input.copy_bytes(), affected_input.identify(), limits, "group", "comp")
                        self.assertEqual(failure.exception.pointer, "/audioModel/renders/0/coveredAudioRegionIds/0")
                        with self.assertRaisesRegex(SdkError, "Visit, live and automated"):
                            write_candidate_audio_comp_selection(related.copy_bytes(), related.identify(), limits, "group", "comp",
                                retire_render_ids=("saved-render",), retirement_history_id="comp-review")
                        retired = write_candidate_audio_comp_selection(
                            affected_input.copy_bytes(), affected_input.identify(), limits, "group", "comp",
                            retire_render_ids=("saved-render",), retirement_history_id="comp-review")
                        retired_project = inspect_native_ostfp_candidate(retired.copy_bytes(), limits)
                        retired_production = json.loads(retired_project.read_member("production.json").copy_bytes())
                        self.assertEqual(retired_production["audioModel"], dict(model, renders=[]))
                        self.assertEqual(retired_production["audioTakeGroups"][0]["activeCompId"], "comp")
                        self.assertEqual(retired_project.read_member("history/comp-review.ostfp").copy_bytes(), affected_input.copy_bytes())
                        self.assertEqual(retired_project.resolve_resource("production.json", "productionAsset", "render").copy_bytes(),
                                         rendered.copy_bytes())
                        invalid_region_document["audioRegions"][output_index]["sourceFrameCount"] += 1
                        invalid_archive = package_with_production(invalid_region_document)
                        invalid_audit = validate_candidate_audio_take_groups(invalid_archive.copy_bytes(), limits)
                        self.assertTrue(any(row.code == "region-frame-window-outside-asset" and row.document_path == "production.json"
                                            and row.pointer == f"/audioRegions/{output_index}/sourceFrameCount"
                                            for row in invalid_audit.diagnostics))
                        invalid_view = inspect_native_ostfp_candidate(invalid_archive.copy_bytes(), limits)
                        for asset_id in ("memo", "render"):
                            self.assertEqual(invalid_view.resolve_resource("production.json", "productionAsset", asset_id).copy_bytes(),
                                             candidate_after.resolve_resource("production.json", "productionAsset", asset_id).copy_bytes())
                        candidate_score_before = json.loads(candidate_before.score.original.copy_bytes())
                        candidate_score_after = json.loads(candidate_after.score.original.copy_bytes())
                        self.assertEqual(candidate_score_after["performancePlans"], candidate_score_before["performancePlans"])
                        self.assertEqual(candidate_score_after["tracks"][0]["directions"], candidate_score_before["tracks"][0]["directions"])
                        candidate_score_before["performancePlans"][0]["visits"][2]["parts"][0]["replacesDirectionIds"] = ["missing"]
                        invalid_candidate = ByteSequence.capture(json.dumps(candidate_score_before).encode(), limits.max_expanded_bytes)
                        with self.assertRaisesRegex(SdkError, "Invalid playingRole Direction or Visit replacement"):
                            write_draft_core_note_splits(invalid_candidate.copy_bytes(), invalid_candidate.identify(),
                                                        limits.max_expanded_bytes, *split_args)
                        split = write_ostfp_note_splits(audio.copy_bytes(), audio.identify(), limits, *split_args)
                        reopened = inspect_ostfp(split.copy_bytes(), limits)
                        before_score = json.loads(saved_score.copy_bytes())
                        self.assertEqual(json.loads(reopened.score.original.copy_bytes())["performancePlans"],
                                         before_score["performancePlans"])
                        for visit in ("first", "second", "third"):
                            self.assertEqual(reopened.inspect_visit_playback("linear", visit, 120, 1000).visit,
                                             before.inspect_visit_playback("linear", visit, 120, 1000).visit)
                        self.assertEqual(json.loads(reopened.score.original.copy_bytes())["tracks"][0]["directions"],
                                         before_score["tracks"][0]["directions"])
                        part = before_score["performancePlans"][0]["visits"][2]["parts"][0]
                        for replacement in ([], ["missing"]):
                            part["replacesDirectionIds"] = replacement
                            invalid = ByteSequence.capture(json.dumps(before_score).encode(), 100000)
                            with self.assertRaisesRegex(SdkError, "Invalid playingRole Direction or Visit replacement"):
                                write_draft_core_note_splits(invalid.copy_bytes(), invalid.identify(), 100000, *split_args)
                        part["replacesDirectionIds"] = ["role-direction"]
                        owner = next(track for track in before_score["tracks"] if track["id"] == args["track_id"])
                        after_score = json.loads(reopened.score.original.copy_bytes())
                        edited_owner = next(track for track in after_score["tracks"] if track["id"] == args["track_id"])

                        def read_pitch(track):
                            clip = next(clip for clip in track["clips"] if clip["id"] == args["clip_id"])
                            return next(note["pitch"] for note in clip["notes"] if note["id"] == "n2")

                        self.assertEqual(read_pitch(edited_owner), read_pitch(owner))
                        params = owner["directions"][1]["parameters"]
                        params["highPitch"] = 59
                        invalid_pitch = ByteSequence.capture(json.dumps(before_score).encode(), 100000)
                        with self.assertRaisesRegex(SdkError, "Invalid Note split pitch range bounds"):
                            write_draft_core_note_splits(invalid_pitch.copy_bytes(), invalid_pitch.identify(), 100000, *split_args)
                        params["highPitch"] = 70
                        scale = owner["directions"][2]["parameters"]["pitchSource"]["scale"]
                        for intervals in ([2, 7], [0, 2, 2]):
                            scale["intervals"] = intervals
                            invalid_scale = ByteSequence.capture(json.dumps(before_score).encode(), 100000)
                            with self.assertRaisesRegex(SdkError, "Invalid explicitScale"):
                                write_draft_core_note_splits(invalid_scale.copy_bytes(), invalid_scale.identify(), 100000,
                                                             *split_args)
                        scale["intervals"] = [0, 2, 7]
                        song_scale = before_score["song"].pop("scale")
                        missing_scale = ByteSequence.capture(json.dumps(before_score).encode(), 100000)
                        with self.assertRaisesRegex(SdkError, "Unresolved songScale"):
                            write_draft_core_note_splits(missing_scale.copy_bytes(), missing_scale.identify(), 100000, *split_args)
                        before_score["song"]["scale"] = song_scale
                        key = before_score["timeline"]["keyChanges"][0]["key"]
                        key["mode"] = "custom"
                        missing_key = ByteSequence.capture(json.dumps(before_score).encode(), 100000)
                        with self.assertRaisesRegex(SdkError, "Unresolved effectiveKeyScale"):
                            write_draft_core_note_splits(missing_key.copy_bytes(), missing_key.identify(), 100000, *split_args)
                        key["mode"] = "dorian"
                        self.assertEqual(json.loads(reopened.score.original.copy_bytes())["harmony"], before_score["harmony"])
                        harmony_targets = before_score["harmony"]["scales"][0]["targets"]
                        before_score["harmony"]["scales"][0]["targets"] = [{"type": "chord", "id": "missing-chord"}]
                        unresolved = ByteSequence.capture(json.dumps(before_score).encode(), 100000)
                        with self.assertRaisesRegex(SdkError, "unresolved Harmony Scale target"):
                            write_draft_core_note_splits(unresolved.copy_bytes(), unresolved.identify(), 100000, *split_args)
                        before_score["harmony"]["scales"][0]["targets"] = harmony_targets
                        before_score["harmony"]["scales"][1]["start"] = 299
                        overlap = ByteSequence.capture(json.dumps(before_score).encode(), 100000)
                        with self.assertRaisesRegex(SdkError, "Overlapping harmonyScales"):
                            write_draft_core_note_splits(overlap.copy_bytes(), overlap.identify(), 100000, *split_args)
                        before_score["harmony"]["scales"][1]["start"] = 300
                        before_score["harmony"]["scales"][0]["targets"] = [{"type": "note", "id": "n2"}]
                        note_target = ByteSequence.capture(json.dumps(before_score).encode(), 100000)
                        targeted = write_draft_core_note_splits(note_target.copy_bytes(), note_target.identify(), 100000, *split_args)
                        self.assertEqual(json.loads(targeted.output.copy_bytes())["harmony"]["scales"][0]["targets"],
                                         [{"type": "note", "id": "n2"}, {"type": "note", "id": "n2.split"}])
                        unchanged = write_draft_core_note_splits(note_target.copy_bytes(), note_target.identify(), 100000,
                                                                *split_args[:3], b"[]", [])
                        self.assertEqual(unchanged.output.copy_bytes(), note_target.copy_bytes())
                        before_score["harmony"]["scales"][0]["targets"] = [{"type": "clip", "id": args["clip_id"]}]
                        before_score["performancePlans"][0]["visits"][1]["ordinal"] = 0
                        invalid = ByteSequence.capture(json.dumps(before_score).encode(), 100000)
                        with self.assertRaisesRegex(SdkError, "Visit ordinals"):
                            write_draft_core_note_splits(invalid.copy_bytes(), invalid.identify(), 100000, *split_args)
                    if output_gain in (12, 15):
                        live = after.inspect_live_audio_comp("group", unit_draw=0.25)
                        self.assertEqual(live.source, "weighted")
                        self.assertEqual(live, before.inspect_live_audio_comp("group", unit_draw=0.25))
                        omitted_draw = after.inspect_live_audio_comp("group")
                        self.assertEqual((omitted_draw.source, omitted_draw.fallback_reason),
                                         ("fallback", "missing-unit-draw"))
                        self.assertEqual(omitted_draw, before.inspect_live_audio_comp("group"))
                        with self.assertRaises(SdkError) as explicit_none:
                            after.inspect_live_audio_comp("group", unit_draw=None)
                        self.assertEqual(explicit_none.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
                        self.assertEqual(after.read_member("production.json").copy_bytes(),
                            before.read_member("production.json").copy_bytes().replace(
                                document["score"]["sha256"].encode(), after.score.original.identify().sha256.encode(), 1))
                continue
            if output_gain is not None and output_gain >= 8:
                report = validate_ostfp_audio_take_groups(audio.copy_bytes(), limits)
                self.assertEqual([row.code for row in report.diagnostics],
                                 ["rendered-output-reuses-source-asset"] if output_gain == 8 else [])
                if output_gain == 8:
                    with self.assertRaisesRegex(SdkError, "rendered-output-reuses-source-asset"):
                        write_ostfp_note_splits(audio.copy_bytes(), audio.identify(), limits, *split_args)
                else:
                    before = inspect_ostfp(audio.copy_bytes(), limits)
                    saved = write_ostfp_note_splits(audio.copy_bytes(), audio.identify(), limits, *split_args)
                    after = inspect_ostfp(saved.copy_bytes(), limits)
                    self.assertEqual(after.inspect_playback_at(920), before.inspect_playback_at(920))
                    self.assertEqual(after.resolve_resource("production.json", "productionAsset", "memo").copy_bytes(),
                                     wave.copy_bytes())
                    self.assertEqual(after.resolve_resource("production.json", "productionAsset", "render").copy_bytes(),
                                     rendered.copy_bytes())
                    self.assertEqual(after.score.original.copy_bytes(), split_package.score.original.copy_bytes())
                continue
            if output_gain is not None and output_gain >= 3:
                report = validate_ostfp_audio_take_groups(audio.copy_bytes(), limits)
                self.assertEqual(any(row.code == "transition-output-coverage" for row in report.diagnostics), output_gain == 4)
                self.assertEqual(any(row.code == "crop-gain-differs" for row in report.diagnostics), output_gain in (6, 7))
                self.assertFalse(any(row.code in ("crop-phase-differs", "crop-fade-differs") for row in report.diagnostics))
                if output_gain in (3, 5):
                    before = inspect_ostfp(audio.copy_bytes(), limits)
                    saved = write_ostfp_note_splits(audio.copy_bytes(), audio.identify(), limits, *split_args)
                    reopened = inspect_ostfp(saved.copy_bytes(), limits)
                    self.assertEqual(reopened.inspect_playback_at(920), before.inspect_playback_at(920))
                    self.assertEqual(reopened.read_member("source.wav").copy_bytes(), wave.copy_bytes())
                else:
                    with self.assertRaisesRegex(SdkError, "transition-output-coverage|must match its source frames, gain and fades"):
                        write_ostfp_note_splits(audio.copy_bytes(), audio.identify(), limits, *split_args)
                continue
            if sample_rate == 0:
                with self.assertRaisesRegex(SdkError, "Invalid Production audio source sampling metadata"):
                    write_ostfp_note_splits(audio.copy_bytes(), audio.identify(), limits, *split_args)
            elif take_start == 801:
                with self.assertRaisesRegex(SdkError, "candidate-outside-group"):
                    write_ostfp_note_splits(audio.copy_bytes(), audio.identify(), limits, *split_args)
            elif output_gain == 2:
                with self.assertRaisesRegex(SdkError, "outputs must exactly cover its source intervals"):
                    write_ostfp_note_splits(audio.copy_bytes(), audio.identify(), limits, *split_args)
            elif output_gain == -3:
                with self.assertRaisesRegex(SdkError, "Production Comp output must match its source frames, gain and fades"):
                    write_ostfp_note_splits(audio.copy_bytes(), audio.identify(), limits, *split_args)
            elif frame_count == 2:
                with self.assertRaisesRegex(SdkError, "Invalid Production audio region channel, source frames or fades"):
                    write_ostfp_note_splits(audio.copy_bytes(), audio.identify(), limits, *split_args)
            else:
                split_audio = write_ostfp_note_splits(audio.copy_bytes(), audio.identify(), limits, *split_args)
                reopened = inspect_ostfp(split_audio.copy_bytes(), limits)
                self.assertEqual(reopened.resolve_resource("production.json", "productionAsset", "memo").copy_bytes(),
                                 wave.copy_bytes())
                self.assertEqual(reopened.score.original.copy_bytes(), split_package.score.original.copy_bytes())
                if frame_count == 1:
                    before = inspect_ostfp(audio.copy_bytes(), limits)
                    for tick in (799, 800, 920, 1040):
                        self.assertEqual(reopened.inspect_playback_at(tick), before.inspect_playback_at(tick))
                    self.assertEqual(reopened.inspect_playback_at(900).regions[0].id, "region")
                    if output_gain == 1:
                        self.assertEqual(reopened.inspect_playback_at(920).regions, ())
                    if take_start == 800:
                        self.assertEqual(reopened.playback.regions[0].selection, "candidate")
                    if output_gain in (0, 1):
                        self.assertEqual(reopened.playback.regions[1].selection, "selected-comp")
        unbound = _write_stored_ostfp("score.ostf", ByteSequence.capture(b"application/vnd.ostf-project+zip", 100000),
            ByteSequence.capture(json.dumps({**routed_manifest, "bindings": []}).encode(), 100000), score,
            [("production.json", production), ("asset.bin", asset)], limits)
        review = inspect_ostfp_velocity_edit_scope(unbound.copy_bytes(), limits).reviews[0]
        self.assertEqual(review.reasons, ("production-asset-unbound",))
        with self.assertRaisesRegex(SdkError, "companion review"):
            write_ostfp_note_splits(unbound.copy_bytes(), unbound.identify(), limits, *split_args)
        automation = reopened_split.inspect_production_automation(480)
        self.assertEqual(automation, original_routing.inspect_production_automation(480))
        self.assertEqual([lane.value for lane in automation], [-6, False])
        split_production = reopened_split.read_member("production.json")
        self.assertEqual(split_production.copy_bytes().decode(),
                         production_text.replace(manifest["score"]["sha256"], reopened_split.score.original.identify().sha256))
        split_manifest = json.loads(reopened_split.read_member("manifest.json").copy_bytes())
        self.assertEqual(split_manifest["documents"][0]["sha256"], split_production.identify().sha256)
        for bus_output in ("bus", "missing", None):
            invalid_routing = json.loads(production_text)
            if bus_output is None:
                invalid_routing["automation"][1]["target"]["sendId"] = "missing"
            else:
                invalid_routing["channels"][1]["outputChannelId"] = bus_output
            invalid_production = ByteSequence.capture(json.dumps(invalid_routing).encode(), 100000)
            invalid_manifest = {**routed_manifest, "documents": [{**routed_manifest["documents"][0],
                                                                  "sha256": invalid_production.identify().sha256}]}
            invalid_archive = _write_stored_ostfp("score.ostf", ByteSequence.capture(b"application/vnd.ostf-project+zip", 100000),
                ByteSequence.capture(json.dumps(invalid_manifest).encode(), 100000), score,
                [("production.json", invalid_production), ("asset.bin", asset)], limits)
            if bus_output is None:
                with self.assertRaisesRegex(SdkError, "ambiguous Production automation owner"):
                    write_ostfp_note_splits(invalid_archive.copy_bytes(), invalid_archive.identify(), limits, *split_args)
                continue
            with self.assertRaisesRegex(SdkError, "companion review") as error:
                write_ostfp_note_splits(invalid_archive.copy_bytes(), invalid_archive.identify(), limits, *split_args)
            self.assertEqual(error.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
            review = inspect_ostfp_velocity_edit_scope(invalid_archive.copy_bytes(), limits).reviews[0]
            self.assertEqual(review.reasons, ("production-routing-invalid",))
        saved_scale_routing = write_ostfp_scale_additions(routed.copy_bytes(), routed.identify(), limits, 480, 960, proposal)
        reopened_scale_routing = inspect_ostfp(saved_scale_routing.copy_bytes(), limits)
        tool_document = json.loads(production_text)
        tool_document["channels"][0]["deviceIds"] = ["scale-slot", "velocity-slot"]
        tool_document["devices"] = [
            {"id": slot, "role": "utility", "enabled": True, "bypass": True,
             "plugin": {"format": "vst3", "pluginId": slot, "name": "Test utility"}}
            for slot in tool_document["channels"][0]["deviceIds"]
        ]
        state = ByteSequence.capture(b"\x00\xff\x2a", 100000)
        state_hash = state.identify().sha256
        tool_document["devices"][0]["stateAssetId"] = "scale-state"
        tool_document["devices"][0]["bypass"] = False
        tool_document["devices"][0]["onUnavailable"] = "preserveAndBypass"
        tool_document["channels"][0]["deviceIds"].append("synth-slot")
        tool_document["devices"].append({"id": "synth-slot", "role": "instrument", "enabled": True, "bypass": False,
                                         "plugin": {"format": "vst3", "pluginId": "synth", "name": "Test instrument"},
                                         "onUnavailable": "preserveAndSilence"})
        tool_document["devices"].reverse()
        tool_document["assets"].append({"id": "scale-state", "purpose": "pluginState", "uri": "state.bin",
                                        "sha256": state_hash, "byteLength": 3})
        tool_text = json.dumps(tool_document)
        tool_production = ByteSequence.capture(tool_text.encode(), 100000)
        tool_manifest = {**routed_manifest, "documents": [{**routed_manifest["documents"][0],
                                                          "sha256": tool_production.identify().sha256}],
                         "assets": [*routed_manifest["assets"], {"id": "local-state", "path": "state.bin",
                             "purpose": "pluginState", "mediaType": "application/octet-stream", "sha256": state_hash, "sizeBytes": 3}],
                         "bindings": [*routed_manifest["bindings"], {"documentPath": "production.json",
                             "resourceKind": "productionAsset", "resourceId": "scale-state", "assetId": "local-state"}]}
        tool_bundle = _write_stored_ostfp("score.ostf", ByteSequence.capture(b"application/vnd.ostf-project+zip", 100000),
            ByteSequence.capture(json.dumps(tool_manifest).encode(), 100000), score,
            [("production.json", tool_production), ("asset.bin", asset), ("state.bin", state)], limits)
        routed_draft = migrate_ostfp_to_native_draft(tool_bundle.copy_bytes(), limits)
        routed_candidate = migrate_draft_ostfp_to_candidate(routed_draft.output.copy_bytes(), limits).output
        routed_before = inspect_native_ostfp_candidate(routed_candidate.copy_bytes(), limits)
        candidate_base = routed_before.score.original
        referenced_score = json.loads(candidate_base.copy_bytes())
        referenced_score["harmony"]["scales"].append({"id": "split-target", "start": 800, "duration": 240,
            "tonic": authored_chord["root"], "intervals": [0, 2, 7], "targets": [{"type": "note", "id": "n2"}]})
        referenced_bytes = ByteSequence.capture(json.dumps(referenced_score).encode(), limits.max_expanded_bytes)
        referenced_split = write_draft_core_note_splits(referenced_bytes.copy_bytes(), referenced_bytes.identify(),
                                                        limits.max_expanded_bytes, *split_args)
        self.assertEqual(json.loads(referenced_split.output.copy_bytes())["harmony"]["scales"][0]["targets"],
                         [{"type": "note", "id": "n2"}, {"type": "note", "id": "n2.split"}])
        candidate_split = write_draft_core_note_splits(candidate_base.copy_bytes(), candidate_base.identify(),
                                                       limits.max_expanded_bytes, *split_args)
        candidate_zip_identity = routed_candidate.identify()
        saved_candidate_split = write_ostfp_note_splits(routed_candidate.copy_bytes(), candidate_zip_identity,
                                                       limits, *split_args, candidate=True)
        reopened_candidate_split = inspect_native_ostfp_candidate(saved_candidate_split.copy_bytes(), limits)
        self.assertEqual(reopened_candidate_split.score.original.copy_bytes(), candidate_split.output.copy_bytes())
        self.assertEqual(reopened_candidate_split.resolve_resource("production.json", "productionAsset", "scale-state").copy_bytes(),
                         state.copy_bytes())
        self.assertEqual(read_draft_scale_context(reopened_candidate_split.score.original.copy_bytes(),
                                                limits.max_expanded_bytes, 480, 960).chords, (authored_chord,))
        with self.assertRaises(SdkError) as error:
            write_ostfp_note_splits(saved_candidate_split.copy_bytes(), candidate_zip_identity, limits, *split_args, candidate=True)
        self.assertEqual(error.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
        candidate_score = routed_before.score.original
        self.assertEqual(read_draft_scale_context(candidate_score.copy_bytes(), 100000, 480, 960).chords, (authored_chord,))
        candidate_scale = write_draft_core_scale_additions(candidate_score.copy_bytes(), candidate_score.identify(),
                                                          100000, 480, 960, proposal)
        routed_scale = write_ostfp_scale_additions(routed_candidate.copy_bytes(), routed_candidate.identify(),
                                                  limits, 480, 960, proposal, candidate=True)
        candidate_host = DraftOstfpScaleHost(routed_candidate.copy_bytes(), limits, candidate=True)
        candidate_selection = candidate_host.select(480, 960)
        candidate_edit = candidate_host.stage(candidate_selection, proposal)
        competing_edit = candidate_host.stage(candidate_selection, proposal)
        self.assertEqual(candidate_host.commit(candidate_edit).archive.copy_bytes(), routed_scale.copy_bytes())
        with self.assertRaises(SdkError) as error:
            candidate_host.commit(competing_edit)
        self.assertEqual(error.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
        self.assertEqual(candidate_host.undo().archive.copy_bytes(), routed_candidate.copy_bytes())
        reopened_scale = inspect_native_ostfp_candidate(routed_scale.copy_bytes(), limits)
        self.assertEqual(reopened_scale.score.original.copy_bytes(), candidate_scale.output.copy_bytes())
        self.assertEqual(read_draft_scale_context(reopened_scale.score.original.copy_bytes(), 100000, 480, 960).scales, tuple(json.loads(proposal)))
        self.assertEqual(reopened_scale.resolve_resource("production.json", "productionAsset", "scale-state").copy_bytes(),
                         state.copy_bytes())
        with self.assertRaises(SdkError) as error:
            write_ostfp_scale_additions(routed_scale.copy_bytes(), routed_candidate.identify(),
                                       limits, 480, 960, proposal, candidate=True)
        self.assertEqual(error.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
        routed_scope = inspect_ostfp_velocity_edit_scope(routed_candidate.copy_bytes(), limits, candidate=True)
        self.assertEqual(routed_scope.archive_identity, routed_candidate.identify())
        self.assertFalse(routed_scope.package_review_required)
        self.assertEqual(routed_scope.reviews, ())
        candidate_metadata = json.loads(routed_before.read_member("manifest.json").copy_bytes())
        candidate_metadata["metadata"] = {"description": "Requires package review"}
        with_metadata = _write_stored_ostfp(routed_before.score_path, routed_before.read_member("mimetype"),
            ByteSequence.capture(json.dumps(candidate_metadata).encode(), limits.max_expanded_bytes), routed_before.score.original,
            [(path, routed_before.read_member(path)) for path in routed_before.member_paths
             if path not in ("manifest.json", "mimetype", routed_before.score_path)], limits)
        flagged = inspect_ostfp_velocity_edit_scope(with_metadata.copy_bytes(), limits, candidate=True)
        self.assertTrue(flagged.package_review_required)
        with self.assertRaises(SdkError) as error:
            write_ostfp_note_velocities(with_metadata.copy_bytes(), flagged.archive_identity, limits, candidate=True, **args)
        self.assertEqual(error.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        routed_output = write_ostfp_note_velocities(routed_candidate.copy_bytes(), routed_candidate.identify(),
                                                   limits, candidate=True, **args)
        routed_after = inspect_native_ostfp_candidate(routed_output.copy_bytes(), limits)
        old_digest = routed_before.score.original.identify().sha256.encode()
        new_digest = routed_after.score.original.identify().sha256.encode()
        self.assertNotEqual(old_digest, new_digest)
        before_production = routed_before.read_member("production.json")
        after_production = routed_after.read_member("production.json")
        self.assertEqual(after_production.copy_bytes(), before_production.copy_bytes().replace(old_digest, new_digest))
        routed_pins = json.loads(routed_after.read_member("manifest.json").copy_bytes())
        self.assertEqual(routed_pins["documents"][0]["sha256"], after_production.identify().sha256)
        self.assertEqual(routed_after.resolve_resource("production.json", "productionAsset", "memo").copy_bytes(),
                         asset.copy_bytes())

        self.assertEqual(routed_after.resolve_resource("production.json", "productionAsset", "scale-state").copy_bytes(),
                         state.copy_bytes())
        self.assertEqual([(slot.device_id, slot.enabled, slot.bypass, slot.on_unavailable)
                          for slot in routed_after.inspect_production_device_chain("channel")],
                         [("scale-slot", True, False, "preserveAndBypass"), ("velocity-slot", True, True, None),
                          ("synth-slot", True, False, "preserveAndSilence")])
        saved_tools = write_ostfp_scale_additions(tool_bundle.copy_bytes(), tool_bundle.identify(), limits, 480, 960, proposal)
        reopened_tools = inspect_ostfp(saved_tools.copy_bytes(), limits)
        chain = reopened_tools.inspect_production_device_chain("channel")
        self.assertEqual([(slot.device_id, slot.enabled, slot.bypass) for slot in chain],
                         [("scale-slot", True, False), ("velocity-slot", True, True), ("synth-slot", True, False)])
        self.assertEqual(chain[0].plugin["pluginId"], "scale-slot")
        self.assertEqual(chain[0].state.status, "bound")
        self.assertEqual(chain[0].state_bytes.copy_bytes(), state.copy_bytes())
        self.assertIsNone(chain[1].state_bytes)
        self.assertEqual(chain[2].role, "instrument")
        self.assertEqual(chain[2].plugin["pluginId"], "synth")
        self.assertEqual([slot.on_unavailable for slot in chain], ["preserveAndBypass", None, "preserveAndSilence"])
        self.assertEqual(reopened_tools.resolve_resource("production.json", "productionAsset", "scale-state").copy_bytes(),
                         state.copy_bytes())
        tool_manifest["bindings"].pop()
        unbound_state = _write_stored_ostfp("score.ostf", ByteSequence.capture(b"application/vnd.ostf-project+zip", 100000),
            ByteSequence.capture(json.dumps(tool_manifest).encode(), 100000), score,
            [("production.json", tool_production), ("asset.bin", asset), ("state.bin", state)], limits)
        unresolved_slot = inspect_ostfp(unbound_state.copy_bytes(), limits).inspect_production_device_chain("channel")[0]
        self.assertEqual(unresolved_slot.state.status, "unbound")
        self.assertIsNone(unresolved_slot.state_bytes)
        self.assertIn("production-plugin-state-unresolved",
                      inspect_ostfp_velocity_edit_scope(unbound_state.copy_bytes(), limits).reviews[0].reasons)
        self.assertEqual(reopened_tools.score.original.copy_bytes(), scale_package.score.original.copy_bytes())
        self.assertEqual(reopened_tools.read_member("production.json").copy_bytes().decode(),
                         tool_text.replace(manifest["score"]["sha256"], reopened_tools.score.original.identify().sha256))
        self.assertEqual(reopened_scale_routing.score.original.copy_bytes(), scale_package.score.original.copy_bytes())
        self.assertEqual(reopened_scale_routing.read_member("asset.bin").copy_bytes(), asset.copy_bytes())
        scale_production = reopened_scale_routing.read_member("production.json")
        self.assertEqual(scale_production.copy_bytes().decode(),
                         production_text.replace(manifest["score"]["sha256"], reopened_scale_routing.score.original.identify().sha256))
        scale_manifest = json.loads(reopened_scale_routing.read_member("manifest.json").copy_bytes())
        self.assertEqual(scale_manifest["documents"][0]["sha256"], scale_production.identify().sha256)
        scope = inspect_ostfp_velocity_edit_scope(routed.copy_bytes(), limits)
        self.assertEqual(scope.archive_identity, routed.identify())
        self.assertFalse(scope.package_review_required)
        self.assertEqual(scope.reviews, ())
        saved = write_ostfp_note_velocities(routed.copy_bytes(), routed.identify(), limits, **args)
        reopened_routing = inspect_ostfp(saved.copy_bytes(), limits)
        updated_production = reopened_routing.read_member("production.json")
        self.assertEqual(updated_production.copy_bytes().decode(),
                         production_text.replace(manifest["score"]["sha256"], pinned["score"]["sha256"]))
        updated_manifest = json.loads(reopened_routing.read_member("manifest.json").copy_bytes())
        self.assertEqual(updated_manifest["documents"][0]["sha256"], updated_production.identify().sha256)
        self.assertEqual(reopened_routing.read_member("asset.bin").copy_bytes(), asset.copy_bytes())
        opaque_settings = [{"class": "fixture-tool", "name": "Fixture", "state": "opaque", "enabled": False}]
        host_doc = {**json.loads(production_text), "hostExtensions": [
            {"namespace": "org.example.host", "version": "1.0", "data": {"opaqueSettings": opaque_settings}}]}
        host_production = ByteSequence.capture(json.dumps(host_doc, indent=2).encode(), 100000)
        host_manifest = {**routed_manifest, "documents": [{**routed_manifest["documents"][0],
                                                           "sha256": host_production.identify().sha256}]}
        host_archive = _write_stored_ostfp("score.ostf", ByteSequence.capture(b"application/vnd.ostf-project+zip", 100000),
            ByteSequence.capture(json.dumps(host_manifest).encode(), 100000), score,
            [("production.json", host_production), ("asset.bin", asset)], limits)
        with self.assertRaises(SdkError) as error:
            write_ostfp_note_splits(host_archive.copy_bytes(), host_archive.identify(), limits, *split_args)
        self.assertEqual(error.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        extension = inspect_ostfp_production_host_extension(host_archive.copy_bytes(), limits, "org.example.host", "1.0")
        self.assertEqual(extension.data, {"opaqueSettings": opaque_settings})
        self.assertEqual(extension.production.copy_bytes(), host_production.copy_bytes())
        self.assertEqual(extension.original.copy_bytes(), host_archive.copy_bytes())
        self.assertEqual(extension.inspection_scope, "package")
        from ostf_sdk import extract_ostfp_migration_review_companions

        review = extract_ostfp_migration_review_companions(host_archive.copy_bytes(), limits, host_production.byte_length)
        self.assertEqual(review.original.copy_bytes(), host_archive.copy_bytes())
        self.assertEqual(review.original_identity, host_archive.identify())
        self.assertEqual(len(review.entries), 1)
        self.assertEqual(review.entries[0].blocker.code, "draft-production-review-required")
        self.assertEqual(review.entries[0].blocker.path, "production.json")
        self.assertEqual(review.entries[0].bytes.copy_bytes(), host_production.copy_bytes())
        with self.assertRaises(SdkError) as error:
            extract_ostfp_migration_review_companions(host_archive.copy_bytes(), limits, host_production.byte_length - 1)
        self.assertEqual(error.exception.diagnostic.code, "SDK.RESOURCE_LIMIT")
        with self.assertRaises(SdkError) as error:
            migrate_ostfp_to_native_draft(host_archive.copy_bytes(), limits)
        self.assertEqual(error.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        candidate_manifest = json.loads(routed_before.read_member("manifest.json").copy_bytes())
        candidate_doc = json.loads(routed_before.read_member("production.json").copy_bytes())
        candidate_doc["hostExtensions"] = host_doc["hostExtensions"]
        candidate_production = ByteSequence.capture(json.dumps(candidate_doc).encode(), limits.max_expanded_bytes)
        candidate_manifest["documents"][0]["sha256"] = candidate_production.identify().sha256
        host_candidate = _write_stored_ostfp(routed_before.score_path, routed_before.read_member("mimetype"),
            ByteSequence.capture(json.dumps(candidate_manifest).encode(), limits.max_expanded_bytes), routed_before.score.original,
            [(path, candidate_production if path == "production.json" else routed_before.read_member(path))
             for path in routed_before.member_paths if path not in ("manifest.json", "mimetype", routed_before.score_path)], limits)
        candidate_extension = inspect_ostfp_production_host_extension(host_candidate.copy_bytes(), limits,
                                                                    "org.example.host", "1.0", candidate=True)
        self.assertEqual(candidate_extension.data, {"opaqueSettings": opaque_settings})
        self.assertEqual(candidate_extension.production.copy_bytes(), candidate_production.copy_bytes())
        self.assertEqual(candidate_extension.original.copy_bytes(), host_candidate.copy_bytes())
        self.assertIsNone(inspect_ostfp_production_host_extension(host_candidate.copy_bytes(), limits,
                                                                "org.example.host", "2.0", candidate=True))
        with self.assertRaises(SdkError) as error:
            write_ostfp_note_velocities(host_candidate.copy_bytes(), host_candidate.identify(), limits, candidate=True, **args)
        self.assertEqual(error.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        from ostf_sdk import project_candidate_ostfp_to_baseline

        with self.assertRaisesRegex(SdkError, "host extensions require separate projection review") as error:
            project_candidate_ostfp_to_baseline(host_candidate.copy_bytes(), limits)
        self.assertEqual(error.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        from ostf_sdk import (add_candidate_production_host_extension, remove_candidate_production_host_extension,
                              replace_candidate_production_host_extension, transfer_reviewed_production_host_extension)

        replacement_data = {"opaqueSettings": [], "future": {"marker": "retained"}}
        reviewed_payload = json.dumps(replacement_data).encode()
        source_pin, target_pin = host_archive.identify(), routed_candidate.identify()
        transferred = transfer_reviewed_production_host_extension(host_archive.copy_bytes(), source_pin,
            routed_candidate.copy_bytes(), target_pin, limits, "org.example.host", "1.0", reviewed_payload)
        transferred_extension = inspect_ostfp_production_host_extension(transferred.copy_bytes(), limits,
                                                                       "org.example.host", "1.0", candidate=True)
        self.assertEqual(transferred_extension.data, replacement_data)
        self.assertEqual(inspect_native_ostfp_candidate(transferred.copy_bytes(), limits).score.original.copy_bytes(),
                         routed_before.score.original.copy_bytes())
        for old_source, old_target in ((target_pin, target_pin), (source_pin, source_pin)):
            with self.assertRaises(SdkError) as error:
                transfer_reviewed_production_host_extension(host_archive.copy_bytes(), old_source,
                    routed_candidate.copy_bytes(), old_target, limits, "org.example.host", "1.0", reviewed_payload)
            self.assertEqual(error.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
        added = add_candidate_production_host_extension(routed_candidate.copy_bytes(), routed_candidate.identify(),
            limits, "org.example.new-tool", "1", json.dumps(replacement_data).encode())
        added_identity = added.identify()
        added_extension = inspect_ostfp_production_host_extension(added.copy_bytes(), limits, "org.example.new-tool", "1",
                                                                candidate=True)
        self.assertEqual(added_extension.data, replacement_data)
        with self.assertRaises(SdkError) as error:
            add_candidate_production_host_extension(added.copy_bytes(), added_identity, limits, "org.example.new-tool", "1", b"{}")
        self.assertEqual(error.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        removed = remove_candidate_production_host_extension(added.copy_bytes(), added_identity, limits, "org.example.new-tool", "1")
        self.assertIsNone(inspect_ostfp_production_host_extension(removed.copy_bytes(), limits, "org.example.new-tool", "1", candidate=True))
        self.assertEqual(inspect_native_ostfp_candidate(removed.copy_bytes(), limits).score.original.copy_bytes(),
                         routed_before.score.original.copy_bytes())
        host_identity = host_candidate.identify()
        updated = replace_candidate_production_host_extension(host_candidate.copy_bytes(), host_identity, limits,
            "org.example.host", "1.0", json.dumps(replacement_data).encode())
        updated_host = inspect_native_ostfp_candidate(updated.copy_bytes(), limits)
        self.assertEqual(updated_host.score.original.copy_bytes(), routed_before.score.original.copy_bytes())
        self.assertEqual(updated_host.read_member("state.bin").copy_bytes(), state.copy_bytes())
        updated_extension = inspect_ostfp_production_host_extension(updated.copy_bytes(), limits,
                                                                  "org.example.host", "1.0", candidate=True)
        self.assertEqual(updated_extension.data, replacement_data)
        with self.assertRaises(SdkError) as error:
            replace_candidate_production_host_extension(updated.copy_bytes(), host_identity, limits,
                                                        "org.example.host", "1.0", b"{}")
        self.assertEqual(error.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
        legacy_score = ByteSequence.capture(score.copy_bytes().replace(b'"5.4.0"', b'"5.1.0"', 1), 100000)
        legacy_pin = {"formatVersion": "5.1.0", "sha256": legacy_score.identify().sha256}
        legacy_production = ByteSequence.capture(json.dumps({**host_doc, "profileVersion": "0.4.0", "score": legacy_pin}).encode(), 100000)
        legacy_manifest = {**host_manifest, "packageVersion": "1.1.0",
                           "score": {**host_manifest["score"], "version": "5.1.0", "sha256": legacy_pin["sha256"]},
                           "documents": [{**host_manifest["documents"][0], "version": "0.4.0",
                                          "sha256": legacy_production.identify().sha256}]}
        def legacy_package(document):
            return _write_stored_ostfp("score.ostf", ByteSequence.capture(b"application/vnd.ostf-project+zip", 100000),
                ByteSequence.capture(json.dumps(legacy_manifest).encode(), 100000), legacy_score,
                [("production.json", document), ("asset.bin", asset)], limits)
        legacy = inspect_ostfp_production_host_extension(legacy_package(legacy_production).copy_bytes(), limits, "org.example.host", "1.0")
        self.assertEqual(legacy.inspection_scope, "legacy-production")
        self.assertEqual(legacy.data, {"opaqueSettings": opaque_settings})
        altered = ByteSequence.capture(legacy_production.copy_bytes() + b" ", 100000)
        with self.assertRaises(SdkError) as error:
            inspect_ostfp_production_host_extension(legacy_package(altered).copy_bytes(), limits, "org.example.host", "1.0")
        self.assertEqual(error.exception.diagnostic.code, "SDK.INVALID_MANIFEST")
        self.assertIsNone(inspect_ostfp_production_host_extension(host_archive.copy_bytes(), limits, "org.example.host", "2.0"))
        with self.assertRaises(SdkError) as error:
            write_ostfp_scale_additions(host_archive.copy_bytes(), host_archive.identify(), limits, 480, 960, proposal)
        self.assertEqual(error.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        with self.assertRaises(SdkError) as error:
            write_ostfp_note_velocities(edited.copy_bytes(), identity, limits, **args)
        self.assertEqual(error.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
        review_cases = json.loads((root / "fixtures/tool-velocity-review-cases.json").read_text(encoding="utf-8"))
        for name, reviews in review_cases.items():
            fixture_path = root.parent / f"reference/ostf-5.4.0/examples/{name}.ostfp"
            if fixture_path.is_file():
                companion = fixture_path.read_bytes()
                with self.assertRaisesRegex(SdkError, "companion review") as error:
                    write_ostfp_note_splits(companion, ByteSequence.capture(companion, limits.max_archive_bytes).identify(),
                                            limits, *split_args)
                self.assertEqual(error.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
                companion_identity = ByteSequence.capture(companion, limits.max_archive_bytes).identify()
                with self.assertRaises(SdkError) as error:
                    write_ostfp_scale_additions(companion, companion_identity, limits, 480, 960, proposal)
                self.assertEqual(error.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
                scope = inspect_ostfp_velocity_edit_scope(companion, limits)
                self.assertEqual([{"documentPath": row.document_path, "role": row.role, "reasons": list(row.reasons)}
                                  for row in scope.reviews], reviews)
                with self.assertRaises(OstfpVelocityEditReviewError) as error:
                    write_ostfp_note_velocities(companion, ByteSequence.capture(companion, limits.max_archive_bytes).identify(), limits, **args)
                self.assertEqual(error.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
                self.assertEqual([{"documentPath": row.document_path, "role": row.role, "reasons": list(row.reasons)}
                                  for row in error.exception.reviews], reviews)
