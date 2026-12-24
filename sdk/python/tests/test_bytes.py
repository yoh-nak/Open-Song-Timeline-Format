"""Authored tests for later execution; no run is claimed in this starter."""

from base64 import b64decode, b64encode
from concurrent.futures import ThreadPoolExecutor
from contextlib import redirect_stderr, redirect_stdout
from copy import deepcopy
from io import BytesIO, StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import os
import sqlite3
import struct
import sys
import unittest
from zipfile import ZIP_STORED, ZipFile

installed = os.environ.get("OSTF_TEST_INSTALLED_PYTHON")
sdk_root = Path(installed).resolve() if installed else Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(sdk_root))
import ostf_sdk

if installed and Path(ostf_sdk.__file__).resolve().parent != sdk_root / "ostf_sdk":
    raise RuntimeError("Expected to run against the installed OSTF SDK")
from ostf_sdk import (
    inspect_efficient_fragment_request, inspect_efficient_fragment_response, reconstruct_efficient_blob_recipe, resolve_efficient_fragment,
    ByteSequence, LiteCollapseError, LiteConversionLocations, OstfpLimits, SdkError,
    convert_core_to_lite, convert_lite_to_core, convert_ostfp_to_lite, identify_bytes, assemble_efficient_blob, restore_efficient_blob_chunk, inspect_efficient_blob_request, inspect_efficient_blob_chunk, inspect_efficient_inventory_response, project_core_to_lite, project_ostfp_to_lite,
)
from ostf_sdk import (
    inspect_core_migration_source, inspect_native_core_draft, inspect_native_ostfp_draft, inspect_ostfp_migration_source,
    inspect_ostfp, migrate_core_to_native_draft, migrate_ostfp_to_native_draft,
    author_migrated_generation_context, author_migrated_generation_request, extract_ostfp_migration_evidence,
    author_migrated_reproducibility_subject, restore_draft_migration_source,
    inspect_migrated_generation_lineage,
    plan_ostfp_generation_reissue, project_draft_core_to_baseline,
    project_draft_ostfp_to_baseline, verify_baseline_audio_render_projection,
    preview_ostfp_score_title_edit, replace_ostfp_score_title,
    validate_core_resource_structure, validate_ostfp_core_resource_structure, validate_ostfp_resource_structure,
    extract_ostfp_interchange_original, validate_core_interchange, validate_ostfp, validate_ostfp_manifest_asset_structure,
    validate_ostfp_manifest_structure, validate_baseline_active_generation_context,
)
from ostf_sdk import (
    SqliteEfficientCheckpointStorage, initialize_draft_adoption, adopt_draft_generation_candidate,
    adopt_draft_render_replacement_candidate, read_draft_adoption,
    DraftGenerationArtifacts, author_draft_generation_candidate, author_draft_evidence, author_draft_generation_request, author_draft_generation_outcome,
    DraftCandidateReportReissueError,
    verify_draft_generation_request, verify_draft_generation_outcome, verify_draft_generation_package_scope,
    verify_draft_evidence,
)
from ostf_sdk._zip import _write_stored_ostfp
from ostf_sdk import validate_core_special_track_references
from ostf_sdk import author_draft_session_snapshot, verify_draft_session_snapshot, verify_draft_session_lifecycle
from ostf_sdk import inspect_baseline_session_state_event, project_draft_session_lifecycle_to_baseline, verify_baseline_session_state_history
from ostf_sdk import commit_baseline_session_state_event, initialize_baseline_session_history, read_baseline_session_history
from ostf_sdk import check_implementation_offer, inspect_implementation_profile, inspect_implementation_profile_evidence
from ostf_sdk import recompute_implementation_observation_equality, verify_implementation_observation_bindings
from ostf_sdk import inspect_packaged_observation_availability, recompute_packaged_observation, validate_reproducibility_graph
from ostf_sdk.audio_analysis import (
    PCM_WAVE_S16LE_DECODER, PcmComparisonUnavailableError, recompute_implementation_observation_pcm,
    verify_packaged_pcm_audit, verify_packaged_pcm_audit_origins, verify_pcm_audit_record, verify_pcm_audit_scope,
)
from ostf_sdk.convert_cli import _write_new, main as convert_main

VECTORS = json.loads((Path(__file__).resolve().parents[2] / "fixtures" / "byte-cases.json").read_text(encoding="utf-8"))


class ByteContractTests(unittest.TestCase):
    def test_new_cli_output_has_only_one_concurrent_writer(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            output = root / "result.ostf"
            payloads = [b"first score", b"second score"]

            def save(payload):
                try:
                    _write_new(output, payload)
                except FileExistsError:
                    return None
                return payload

            with ThreadPoolExecutor(max_workers=2) as pool:
                winners = [payload for payload in pool.map(save, payloads) if payload is not None]

            self.assertEqual(len(winners), 1)
            self.assertEqual(output.read_bytes(), winners[0])
            self.assertEqual(list(root.iterdir()), [output])

    def test_core_source_frames_keep_decimal_tempo_and_round_ties_to_even(self):
        root = Path(__file__).resolve().parents[3]
        fixture = json.loads((root / "sdk/fixtures/core-source-frame-interop.json").read_bytes())
        read = ostf_sdk.read_core_source_frame_positions
        position = ostf_sdk.CoreSourceFramePosition
        for entry in fixture["cases"]:
            with self.subTest(name=entry["name"]):
                item = fixture["sources"][entry["source"]]
                source = (root / item["path"]).read_bytes()
                if "replace" in item:
                    before, after = (value.encode("utf-8") for value in item["replace"])
                    source = source.replace(before, after, 1)
                data = bytearray(source)
                if "bindingError" in entry:
                    with self.assertRaises(SdkError) as caught:
                        read(data, [entry["tick"]], entry["sampleRateHz"], 65536, 20)
                    self.assertEqual(caught.exception.diagnostic.code, entry["bindingError"])
                else:
                    self.assertEqual(read(data, [entry["tick"]], entry["sampleRateHz"], 65536, 20),
                                     (position(entry["tick"], *entry["fraction"], entry["sampleFrame"]),))
                self.assertEqual(data, source)
        source = (root / "examples/sdk/decimal-clocks.candidate.ostf").read_bytes()
        decimal = source.replace(b"62.5", b"62.500000000000001")
        self.assertEqual(read(decimal, [0, 480, 960, 1440], 48000, 65536, 10), (
            position(0, "0", "1", 0),
            position(480, "1440000000000000000000", "62500000000000001", 23040),
            position(960, "2880000000000000000000", "62500000000000001", 46080),
            position(1440, "3600000000000000011520", "62500000000000001", 57600),
        ))
        tied = source.replace(b"62.5", b"160")
        self.assertEqual([point.sample_frame for point in read(tied, [2, 6, 6], 48000, 65536, 10)], [38, 112, 112])
        baseline = (root / "reference/ostf-5.4.0/examples/02-expanded-song.ostf").read_bytes()
        self.assertEqual(read(baseline, [0, 480, 960], 48000, 65536, 100), (
            position(0, "0", "1", 0), position(480, "11250", "1", 11250), position(960, "22500", "1", 22500),
        ))
        missing = source.replace(b'"at": 0, "bpm"', b'"at": 1, "bpm"')
        for data, ticks, max_checks, code in (
            (decimal, [2, 1], 10, "SDK.INVALID_ARGUMENT"),
            (decimal, [960], 2, "SDK.RESOURCE_LIMIT"),
            (decimal, [(1 << 53) - 1], 10, "SDK.RESOURCE_LIMIT"),
            (missing, [0], 10, "SDK.INVALID_STRUCTURE"),
        ):
            with self.subTest(ticks=ticks, max_checks=max_checks), self.assertRaises(SdkError) as context:
                read(data, ticks, 48000, 65536, max_checks)
            self.assertEqual(context.exception.diagnostic.code, code)

    def test_package_score_creates_a_fresh_project_with_exact_score_bytes(self):
        root = Path(__file__).resolve().parents[3]
        limits = ostf_sdk.OstfpLimits(max_archive_bytes=200000, max_expanded_bytes=200000, max_members=3)
        empty = (root / "examples/sdk/empty-score.ostf").read_bytes()
        fixed = (root / "reference/ostf-5.4.0/examples/02-expanded-song.ostf").read_bytes()
        for source, version in [(empty, "2.0.0"), (fixed, "1.4.0")]:
            original = bytearray(source)
            project = ostf_sdk.package_score(original, limits, "p1", "習作 🎵")
            original[:] = bytes(len(original))
            manifest = json.loads(project.read_member("manifest.json").copy_bytes())
            self.assertEqual(manifest["packageVersion"], version)
            self.assertEqual(manifest["title"], "習作 🎵")
            self.assertEqual(manifest["score"]["sha256"], project.score.original.identify().sha256)
            self.assertEqual(ostf_sdk.open_project(project.original.copy_bytes(), limits).score.original.copy_bytes(), source)
        for project_id, title in [("unsafe/id", "Song"), ("p", "\ud800")]:
            with self.assertRaises(ostf_sdk.SdkError) as error:
                ostf_sdk.package_score(empty, limits, project_id, title)
            self.assertEqual(error.exception.diagnostic.code, "SDK.INVALID_MANIFEST")
        with self.assertRaises(ostf_sdk.SdkError) as error:
            ostf_sdk.package_score(empty, ostf_sdk.OstfpLimits(200000, 2, 200000), "p", "Song")
        self.assertEqual(error.exception.diagnostic.code, "SDK.RESOURCE_LIMIT")

    def test_ostfp_inspection_accepts_published_constructor_arguments(self):
        examples = Path(__file__).resolve().parents[3] / "reference" / "ostf-5.4.0" / "examples"
        project = ostf_sdk.inspect_ostfp((examples / "04-portable-dsp.ostfp").read_bytes(),
                                       OstfpLimits(2000000, 100, 2000000))
        positional_fields = (
            "stored_renderers", "playback", "production_routing", "portable_device_dependencies",
            "original", "score", "score_path", "member_paths", "opaque_document_paths",
            "required_opaque_document_paths", "unresolved_external_asset_ids", "unbound_resources",
            "resource_uses", "dsp_graph_ids", "_members", "_bindings", "_inspect_visit", "_inspect_live",
            "_inspect_automation", "_inspect_playback_at", "_inspect_visit_playback", "_inspect_audio_visit_overrides",
            "_validate_visit_audio_model", "_inspect_production_device_chain", "history", "_prepared_anchor",
        )
        restored = ostf_sdk.OstfpInspection(*(getattr(project, name) for name in positional_fields))
        self.assertEqual(restored.read_member(restored.score_path).copy_bytes(), project.score.original.copy_bytes())
        with self.assertRaises(SdkError) as failure:
            restored.inspect_production_sidechains("detector")
        self.assertEqual(failure.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        device = project.portable_device_dependencies[0].device_id
        self.assertEqual(project.inspect_production_sidechains(device), ())

    def test_open_project_selects_the_edition_and_preserves_original_bytes(self):
        from ostf_sdk import core

        for name in core.__all__:
            self.assertIs(getattr(core, name), getattr(ostf_sdk, name), name)
        limits = ostf_sdk.OstfpLimits(max_archive_bytes=2_000_000, max_expanded_bytes=2_000_000, max_members=100)
        examples = Path(__file__).resolve().parents[3] / "reference" / "ostf-5.4.0" / "examples"
        score = (examples / "02-expanded-song.ostf").read_bytes()
        fixed = (examples / "04-portable-dsp.ostfp").read_bytes()
        draft = ostf_sdk.migrate_ostfp_to_native_draft(fixed, limits)
        candidate = ostf_sdk.migrate_draft_ostfp_to_candidate(draft.output.copy_bytes(), limits)
        for data, version, packaged in (
            (score, "5.4.0", False), (fixed, "5.4.0", True),
            (candidate.inspection.score.original.copy_bytes(), "6.0.0", False),
            (candidate.output.copy_bytes(), "6.0.0", True),
        ):
            with self.subTest(version=version, packaged=packaged):
                original = bytearray(data)
                opened = core.open_project(original, limits)
                original[:] = bytes(len(data))
                self.assertEqual(isinstance(opened, ostf_sdk.OstfpInspection), packaged)
                self.assertEqual((opened.score if packaged else opened).version, version)
                self.assertEqual(opened.original.copy_bytes(), data)
                if packaged:
                    document = core.read_ostfp_document_bytes(data, limits, opened.score_path)
                    self.assertEqual(document.member.copy_bytes(), opened.score.original.copy_bytes())
                    with self.assertRaises(core.SdkError) as missing:
                        core.read_ostfp_document_bytes(data, limits, "missing.ostf")
                    self.assertEqual(missing.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        standalone = (examples.parents[2] / "examples/6.0/a-path-into-the-chorus.ostf").read_bytes()
        self.assertEqual([note.pitch for note in core.read_core_note_window(standalone, 0, 1, 65536, 1000)], [69])
        with self.assertRaises(core.SdkError) as unsupported:
            core.read_core_note_window(score, 0, 1, 65536, 1000)
        self.assertEqual(unsupported.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        with self.assertRaises(ostf_sdk.SdkError) as too_many:
            core.open_project(fixed, ostf_sdk.OstfpLimits(max_archive_bytes=len(fixed), max_expanded_bytes=2_000_000, max_members=1))
        self.assertEqual(too_many.exception.diagnostic.code, "SDK.RESOURCE_LIMIT")
        with self.assertRaises(ostf_sdk.SdkError) as experimental:
            ostf_sdk.open_project(draft.output.copy_bytes(), limits)
        self.assertEqual(experimental.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        with self.assertRaises(ostf_sdk.SdkError) as unknown:
            ostf_sdk.open_project(b'{"format":"OSTF","version":"7.0.0"}', limits)
        self.assertEqual(unknown.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")

    def test_expression_source_lane(self):
        from ostf_sdk import inspect_native_ostfp_candidate, migrate_draft_ostfp_to_candidate, sample_expression_source_lane
        root = Path(__file__).resolve().parents[3]
        vector = json.loads((root / "sdk/fixtures/expression-source-lanes.json").read_bytes())
        source = (root / "reference/ostf-5.4.0/examples" / vector["project"]).read_bytes()
        limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
        fixed = inspect_ostfp(source, limits)
        draft = migrate_ostfp_to_native_draft(source, limits)
        candidate = migrate_draft_ostfp_to_candidate(draft.output.copy_bytes(), limits)
        for project in (fixed, inspect_native_ostfp_candidate(candidate.output.copy_bytes(), limits)):
            for case in vector["cases"]:
                sample = sample_expression_source_lane(project, case["lane"], case["tick"], 3)
                self.assertEqual(sample["value"], case["value"])
                self.assertEqual(sample["dimensionId"], vector["dimension"])
                self.assertEqual(sample["unit"], vector["unit"])
                self.assertEqual(sample["expressionSha256"], project.read_member(sample["path"]).identify().sha256)
                self.assertEqual(sample["target"]["refs"], [dict(domain="core", type="track", id="lite.melody")])
            for lane, budget, code in (("energy.main", 2, "SDK.RESOURCE_LIMIT"), ("absent", 3, "SDK.UNRESOLVED_RESOURCE")):
                with self.assertRaises(SdkError) as failure:
                    sample_expression_source_lane(project, lane, 0, budget)
                self.assertEqual(failure.exception.diagnostic.code, code)
            self.assertEqual(json.loads(project.score.original.copy_bytes())["tracks"][0]["clips"][0]["notes"][0]["velocity"], 80)
        for case in vector["refusals"]:
            doc = json.loads(fixed.read_member("expression.json").copy_bytes())
            parent = doc
            for key in case["path"][:-1]:
                parent = parent[key]
            parent[case["path"][-1]] = case["value"]
            project = self._rebind_test_companion(fixed, doc, limits)
            with self.subTest(case=case), self.assertRaises(SdkError) as failure:
                sample_expression_source_lane(project, "energy.main", 0, 3)
            self.assertEqual(failure.exception.diagnostic.code, case["code"])

    def _rebind_test_companion(self, fixed, doc, limits, role="expression", amend_manifest=None):
        member = ByteSequence.capture(json.dumps(doc).encode(), 100000)
        manifest = json.loads(fixed.read_member("manifest.json").copy_bytes())
        descriptor = next(row for row in manifest["documents"] if row["role"] == role)
        descriptor["sha256"] = member.identify().sha256
        if amend_manifest is not None:
            amend_manifest(manifest)
        companions = [(row["path"], member if row is descriptor else fixed.read_member(row["path"]))
                      for row in (*manifest["documents"], *manifest["assets"])]
        output = _write_stored_ostfp(fixed.score_path, fixed.read_member("mimetype"),
                                     ByteSequence.capture(json.dumps(manifest).encode(), 100000), fixed.score.original,
                                     companions, limits)
        return inspect_ostfp(output.copy_bytes(), limits)

    def test_interpret_expression_velocity(self):
        root = Path(__file__).resolve().parents[3]
        cases = json.loads((root / "sdk/fixtures/expression-velocity.json").read_bytes())
        source = (root / "reference/ostf-5.4.0/examples" / cases["basis"]).read_bytes()
        limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
        fixed = inspect_ostfp(source, limits)
        draft = migrate_ostfp_to_native_draft(source, limits)
        candidate = ostf_sdk.migrate_draft_ostfp_to_candidate(draft.output.copy_bytes(), limits)
        interpret = ostf_sdk.interpret_expression_velocity
        for project in (fixed, ostf_sdk.inspect_native_ostfp_candidate(candidate.output.copy_bytes(), limits)):
            def authorize(request):
                self.assertEqual(request, dict(archiveSha256=project.original.identify().sha256, trackId="lite.melody",
                                 clipId="lite.clip.1", noteId="lite.note.1.1", atTick=0, velocity=60))
                return True
            measured = interpret(project, "velocity.main", "measured", 3, authorize)
            self.assertEqual(measured["report"]["basis"], "implementation-report")
            self.assertEqual(measured["report"]["evaluations"], [dict(mappingId="velocity.note1", status="proposed",
                             contributingLaneIds=["energy.main"], reasonCodes=[], value=60)])
            denied = interpret(project, "velocity.main", "protected", 3, lambda _: False)
            self.assertEqual(denied["report"]["evaluations"][0]["reasonCodes"], ["protected-or-strict-constraint"])
            conflict = interpret(project, cases["interpretation"], "tied", 4, lambda _: self.fail("unresolved"))
            self.assertEqual(conflict["report"]["evaluations"], [dict(mappingId="velocity.conflict.note1", status="unresolved",
                             contributingLaneIds=["energy.main","energy.alternate"], reasonCodes=["priority-tie"])])
            with self.assertRaises(SdkError) as failure:
                interpret(project, cases["interpretation"], "short", 3, authorize)
            self.assertEqual(failure.exception.diagnostic.code, "SDK.RESOURCE_LIMIT")
            self.assertEqual(json.loads(project.score.original.copy_bytes())["tracks"][0]["clips"][0]["notes"][0]["velocity"], 80)
        for case in cases["cases"]:
            with self.subTest(case=case["id"]):
                doc = json.loads(fixed.read_member("expression.json").copy_bytes())
                for path, replacement in case["edits"]:
                    parent = doc
                    keys = [int(k) if k.isdigit() else k for k in path.split(".")]
                    for k in keys[:-1]:
                        parent = parent[k]
                    parent[keys[-1]] = replacement
                project = self._rebind_test_companion(fixed, doc, limits)
                report = interpret(project, cases["interpretation"], "measured", 4, lambda _: True)["report"]
                expected = dict(mappingId="velocity.conflict.note1", contributingLaneIds=case["lanes"],
                                status="unresolved" if "reason" in case else "proposed", reasonCodes=[case["reason"]] if "reason" in case else [])
                if "value" in case:
                    expected["value"] = case["value"]
                self.assertEqual(report["evaluations"], [expected])

    def test_serial_hard_clip_parameters(self):
        root = Path(__file__).resolve().parents[3]
        fixture = json.loads((root / "sdk/fixtures/serial-hard-clip.json").read_bytes())
        limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=8)
        project = inspect_ostfp((root / fixture["project"]).read_bytes(), limits)
        template = project.read_member("dsp.json").copy_bytes()
        for case in fixture["parameterCases"]:
            with self.subTest(name=case["name"]):
                doc = json.loads(template)
                graph = doc["graphs"][0]
                node = graph["nodes"][0]
                channels = case.get("channels", 2)
                graph["channels"] = graph["inputs"][0]["channels"] = node["channels"] = channels
                if case.get("withGainAndDelay"):
                    graph["nodes"].extend([dict(id="level", kind="gain", channels=channels, gain=2),
                                           dict(id="late", kind="delay", channels=channels, delayFrames=1)])
                    graph["connections"][0]["to"]["id"] = "level"
                    graph["connections"][1]["from"]["id"] = "late"
                    for source, target in (("level", node["id"]), (node["id"], "late")):
                        graph["connections"].append({"from": dict(kind="node", id=source),
                                                     "to": dict(kind="node", id=target, port="in")})
                node.update(case.get("set", {}))
                if "remove" in case:
                    del node[case["remove"]]
                modified = self._rebind_test_companion(project, doc, limits, "dsp")
                values = case.get("input", [0.75, -0.75])
                samples = struct.pack(f"<{len(values)}d", *(sys.float_info.max if v == "max-finite" else v for v in values))
                options = dict(channels=channels, sampleRateHz=48000, includeTail=False,
                               maxFrames=len(values) // channels, maxNodeSamples=len(values) * len(graph["nodes"]),
                               maxDelaySamples=channels if case.get("withGainAndDelay") else 0)
                if "error" in case:
                    with self.assertRaises(SdkError) as failure:
                        ostf_sdk.render_portable_dsp_serial(modified, fixture["graph"], samples, options)
                    self.assertEqual(failure.exception.diagnostic.code, case["error"])
                else:
                    result = ostf_sdk.render_portable_dsp_serial(modified, fixture["graph"], samples, options)
                    self.assertEqual(result["failure"], case.get("failure"))
                    self.assertEqual(result["output"].copy_bytes(), struct.pack(f"<{len(case['output'])}d", *case["output"]))

    def test_render_portable_dsp_serial(self):
        from ostf_sdk.rendering import render_portable_dsp_serial

        self.assertIs(render_portable_dsp_serial, ostf_sdk.render_portable_dsp_serial)
        root = Path(__file__).resolve().parents[3]
        source = (root / "examples/sdk/serial-delay.ostfp").read_bytes()
        limits = OstfpLimits(max_archive_bytes=1000000, max_expanded_bytes=1000000, max_members=25)
        fixed = inspect_ostfp(source, limits)
        draft = migrate_ostfp_to_native_draft(source, limits)
        candidate = ostf_sdk.migrate_draft_ostfp_to_candidate(draft.output.copy_bytes(), limits)
        options = dict(channels=2, sampleRateHz=48000, includeTail=True, maxFrames=5, maxNodeSamples=20, maxDelaySamples=4)
        samples = struct.pack("<6d", 1, -0.5, 0.25, -1, -0.0, float.fromhex("0x0.0000000000001p-1022"))
        expected = struct.pack("<10d", 0, 0, 0, 0, -2, 1, -0.5, 2, 0, 0)
        for project in (fixed, ostf_sdk.inspect_native_ostfp_candidate(candidate.output.copy_bytes(), limits)):
            def render(data, **changes):
                return render_portable_dsp_serial(project, "delayed-inversion", data, {**options, **changes})
            result = render(samples)
            self.assertEqual(result["status"], "complete")
            self.assertEqual(result["completedFrames"], 5)
            self.assertEqual(result["compensationFrames"], 1)
            self.assertEqual(result["archiveIdentity"], project.original.identify().as_dict())
            self.assertEqual(result["inputIdentity"], ByteSequence.capture(samples, len(samples)).identify().as_dict())
            self.assertEqual(result["output"].copy_bytes(), expected)
            self.assertEqual(render(samples, includeTail=False)["output"].copy_bytes(), expected[:48])
            for changes in (dict(maxNodeSamples=19), dict(maxDelaySamples=3), dict(maxFrames=4)):
                with self.assertRaises(SdkError) as failure:
                    render(samples, **changes)
                self.assertEqual(failure.exception.diagnostic.code, "SDK.RESOURCE_LIMIT")
            for changes, pointer in ((dict(sampleRateHz=44100), "/invocation/sampleRateHz"),
                                     (dict(channels=1, maxFrames=8), "/invocation/channels")):
                with self.assertRaises(SdkError) as failure:
                    render(samples, **changes)
                self.assertEqual(failure.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
                self.assertEqual(failure.exception.pointer, pointer)
            with self.assertRaises(SdkError) as failure:
                render_portable_dsp_serial(project, "missing", samples, options)
            self.assertEqual(failure.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
            self.assertEqual(failure.exception.pointer, "/graphId")
            for bad, node in ((float("inf"), None), (sys.float_info.max, "level")):
                partial = render(struct.pack("<4d", 1, 0, 0.25, bad))
                self.assertEqual(partial["status"], "partial")
                self.assertEqual(partial["failure"], dict(frame=1, channel=1, nodeId=node))
                self.assertEqual(partial["output"].copy_bytes(), struct.pack("<2d", 0, 0))
        other = inspect_ostfp((root / "reference/ostf-5.4.0/examples/04-portable-dsp.ostfp").read_bytes(), limits)
        with self.assertRaises(SdkError) as failure:
            ostf_sdk.render_portable_dsp_serial(other, "portable-chain", samples, options)
        self.assertEqual(failure.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")

    def test_record_equality_observation(self):
        from datetime import datetime
        import platform
        import sysconfig
        root = Path(__file__).resolve().parents[3]
        cases = json.loads((root / "sdk/fixtures/reproducibility-equality.json").read_bytes())
        source = (root / "reference/ostf-5.4.0/examples" / cases["project"]).read_bytes()
        project = inspect_ostfp(source, OstfpLimits(max_archive_bytes=100000, max_expanded_bytes=100000, max_members=25))
        actor = dict(observationId="test.observed", environmentId="test.environment", observer="OSTF conformance test",
                     operatingSystem=platform.system(),
                     architecture=platform.machine() or sysconfig.get_platform().removeprefix("win-"))
        record = ostf_sdk.record_packaged_equality_observation
        for case in cases["claims"]:
            result = record(project, case["id"], actor, case["bytes"])
            environment, observation = result["environment"], result["observation"]
            self.assertEqual(result["reportSha256"], project.read_member(result["path"]).identify().sha256)
            self.assertEqual(result["archiveIdentity"], project.original.identify().as_dict())
            self.assertEqual(observation["environmentId"], environment["id"])
            self.assertEqual(environment["platform"], {k:actor[k] for k in ("operatingSystem", "architecture")})
            self.assertEqual(observation["claimId"], case["id"])
            self.assertEqual(observation["basis"], "independent-evaluation")
            self.assertEqual(observation["status"], "met" if case["value"] else "unmet")
            self.assertIsNotNone(datetime.fromisoformat(observation["observedAt"]).tzinfo)
            self.assertEqual(observation["evidenceResourceIds"], case["resources"])
            self.assertEqual(observation["measurements"], [dict(metric=case["metric"], value=case["value"], unit="boolean")])
            with self.assertRaises(SdkError) as failure:
                record(project, case["id"], actor, case["bytes"] - 1)
            self.assertEqual(failure.exception.diagnostic.code, "SDK.RESOURCE_LIMIT")
        for override in (dict(observationId="expected-retention"), dict(environmentId="illustrative-environment")):
            with self.assertRaises(SdkError) as failure:
                record(project, "retain-a", {**actor, **override}, 25)
            self.assertEqual(failure.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        with self.assertRaises(SdkError) as failure:
            record(project, "retain-a", {**actor, "architecture": ""}, 25)
        self.assertEqual(failure.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
        original = json.loads(project.read_member("reproducibility.json").copy_bytes())
        self.assertTrue(all(o["status"] == "not-run" for o in original["observations"]))

    def test_author_efficient_proposal(self):
        from ostf_sdk import check_efficient_proposal_resources, inspect_efficient_proposal, make_efficient_proposal
        from base64 import b64decode
        root = Path(__file__).resolve().parents[3]
        fixture = json.loads((root / "reference/ostf-5.4.0/examples/08-efficient-exchange.json").read_bytes())
        members = {row["id"]: ByteSequence.capture(b64decode(row["dataBase64"]), 100000) for row in fixture["artifacts"]}
        limits = OstfpLimits(max_archive_bytes=100000, max_expanded_bytes=100000, max_members=10)
        bounds = dict(max_proposal_bytes=10000, max_inventory_bytes=10000, max_record_bytes=30000, max_message_bytes=30000)
        mime = ByteSequence.capture(b"application/vnd.ostf-project+zip", 100)
        def snapshot(name):
            return _write_stored_ostfp("score.ostf", mime, members[name + "-manifest"], members[name + "-score"], [], limits).copy_bytes()

        before, after = snapshot("base"), snapshot("result")
        intent = json.loads((root / "examples/sdk/score-proposal-intent.json").read_bytes())
        def make(plan, **overrides):
            return make_efficient_proposal(before, after, json.dumps(plan).encode(), limits, **(bounds | overrides))

        authored = make(intent)
        self.assertEqual(authored.proposal_identity.sha256, "349cdf46b53eeea51122260a04f05f19b9ab2174678b696e894b5b906a346ce1")
        self.assertEqual(authored.document_scopes, (("score.ostf", "checked"),))
        body = json.loads(authored.proposal_bytes.copy_bytes())
        self.assertEqual(body["documents"], json.loads(members["proposal"].copy_bytes())["documents"])
        self.assertEqual(body["recipes"], [])
        receiver = inspect_efficient_proposal(authored.original.copy_bytes(), 30000, 10000, 10000,
                                              [authored.base_inventory, authored.result_inventory])
        self.assertEqual(receiver.proposal_identity, authored.proposal_identity)
        self.assertTrue(receiver.member_changes_checked)
        blobs = {value.identify().sha256: value for value in (*members.values(), mime)}
        prepared = check_efficient_proposal_resources(authored.original.copy_bytes(), 30000, 10000, 10000,
                                                       [authored.base_inventory, authored.result_inventory], blobs, limits)
        self.assertEqual(prepared.state, "local-checks-passed")
        make(intent, max_message_bytes=authored.original.byte_length)
        with self.assertRaises(SdkError) as failure:
            make(intent, max_message_bytes=authored.original.byte_length - 1)
        self.assertEqual(failure.exception.diagnostic.code, "SDK.RESOURCE_LIMIT")
        for rows in ([], [dict(intent["documents"][0], allowedPointers=["/song/title"])],
                     [dict(intent["documents"][0], protectedPointers=["/song/title"])]):
            with self.subTest(rows=rows), self.assertRaises(SdkError) as failure:
                make(dict(intent, documents=rows))
            self.assertEqual(failure.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")

        path = "assets/lyrics.txt"
        content = ByteSequence.capture(b"Original lyrics\n", 100)
        asset = content.identify()
        manifest = json.loads(members["base-manifest"].copy_bytes())
        score = json.loads(members["base-score"].copy_bytes())
        score["resources"].append(dict(id="lyrics-text", kind="text", uri=path, sha256=asset.sha256))
        score_bytes = ByteSequence.capture(json.dumps(score).encode(), 10000)
        manifest["score"]["sha256"] = score_bytes.identify().sha256
        manifest["assets"].append(dict(id="attachment", path=path, purpose="scoreAttachment", mediaType="text/plain",
                                       sha256=asset.sha256, sizeBytes=asset.byte_length))
        manifest["bindings"].append(dict(documentPath="score.ostf", resourceId="lyrics-text",
                                         resourceKind="coreResource", assetId="attachment"))
        extended = _write_stored_ostfp("score.ostf", mime, ByteSequence.capture(json.dumps(manifest).encode(), 10000),
                                       score_bytes, [(path, content)], limits).copy_bytes()
        for left, right, operation in ((before, extended, "add"), (extended, before, "remove")):
            change = dict(intent, documents=[dict(path="score.ostf", operation="replace", allowedPointers=["/resources"],
                                                  protectedPointers=["/timeline"])], assets=[dict(path=path, operation=operation)])
            output = make_efficient_proposal(left, right, json.dumps(change).encode(), limits, **bounds)
            field = "resultSha256" if operation == "add" else "expectedSha256"
            self.assertEqual(json.loads(output.proposal_bytes.copy_bytes())["assets"],
                             [{"path": path, "operation": operation, field: asset.sha256}])
            with self.assertRaises(SdkError) as failure:
                make_efficient_proposal(left, right, json.dumps(dict(change, assets=[])).encode(), limits, **bounds)
            self.assertEqual(failure.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")

    def test_candidate_decimal_clocks(self):
        from ostf_sdk import compare_candidate_source_duration_limit, compare_draft_visit_duration_limit
        source = (Path(__file__).resolve().parents[3] / "examples/sdk/decimal-clocks.candidate.ostf").read_bytes()
        score = json.loads(source)

        def offer(limit):
            return ('{"maxDurationSeconds":' + limit + '}').encode()

        def compare(start, length, limit, data=source):
            return compare_candidate_source_duration_limit(data, offer(limit), 50000, start_tick=start, duration_ticks=length)

        def visit(limit):
            return compare_draft_visit_duration_limit(source, offer(limit), 50000, performance_plan_id="reversed",
                                                     visit_id="ba", start_tick=0, duration_ticks=480)

        self.assertEqual(compare(0, 480, "0.3"), "incompatible")
        self.assertEqual(visit("0.3"), "within-limit")
        self.assertEqual(visit("0.239999999999999999"), "incompatible")
        self.assertEqual(compare(480, 960, "7.2e-1"), "within-limit")
        self.assertEqual(compare(480, 960, "0.719999999999999999"), "incompatible")
        self.assertEqual(compare(960, 960, "0.48"), "within-limit")
        for start, length, code in ((961, 960, "SDK.UNRESOLVED_RESOURCE"), (0, 0, "SDK.INVALID_ARGUMENT")):
            with self.assertRaises(SdkError) as failure:
                compare(start, length, "1")
            self.assertEqual(failure.exception.diagnostic.code, code)
        with self.assertRaises(SdkError) as failure:
            compare(0, 1, "1", json.dumps(dict(score, version="5.4.0")).encode())
        self.assertEqual(failure.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        del score["timeline"]["duration"]
        with self.assertRaises(SdkError) as failure:
            compare(0, 1, "1", json.dumps(score).encode())
        self.assertEqual(failure.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        score["timeline"]["duration"] = 1920
        score["timeline"]["tempoChanges"] = [dict(at=at, bpm=125) for at in range(129)]
        dense = json.dumps(score).encode()
        self.assertEqual(compare(0, 128, "0.064", dense), "within-limit")
        with self.assertRaises(SdkError) as failure:
            compare(0, 129, "1", dense)
        self.assertEqual(failure.exception.diagnostic.code, "SDK.RESOURCE_LIMIT")

    def test_candidate_source_frame_clock(self):
        from ostf_sdk import compare_candidate_frame_duration_limit, migrate_draft_ostfp_to_candidate
        root = Path(__file__).resolve().parents[3]
        vector = json.loads((root / "sdk/fixtures/source-frame-limits.json").read_bytes())
        source = (root / "reference/ostf-5.4.0/examples" / vector["source"]).read_bytes()
        limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
        draft = migrate_ostfp_to_native_draft(source, limits)
        candidate = migrate_draft_ostfp_to_candidate(draft.output.copy_bytes(), limits).output.copy_bytes()
        for row in vector["cases"]:
            with self.subTest(row=row):
                offer = ('{"maxDurationSeconds":' + row["limit"] + '}').encode()
                selection = dict(asset_id=row.get("assetId", vector["assetId"]),
                                 start_frame=row["startFrame"], frame_count=row["frameCount"])
                if "error" in row:
                    with self.assertRaises(SdkError) as failure:
                        compare_candidate_frame_duration_limit(candidate, limits, offer, 1000, **selection)
                    self.assertEqual(failure.exception.diagnostic.code, row["error"])
                else:
                    self.assertEqual(compare_candidate_frame_duration_limit(candidate, limits, offer, 1000, **selection),
                                     row["result"])

    def test_candidate_midi_take_selection(self):
        from ostf_sdk import validation
        from ostf_sdk.validation import validate_candidate_core_take_groups

        for name in validation.__all__:
            self.assertIs(getattr(validation, name), getattr(ostf_sdk, name), name)
        source = (Path(__file__).resolve().parents[3] / "examples/sdk/midi-take-selection.candidate.ostf").read_bytes()
        clean = validate_candidate_core_take_groups(source, 10000, 1000)
        self.assertEqual(clean.diagnostics, ())
        self.assertEqual(clean.core.original.copy_bytes(), source)
        changed = json.loads(source)
        changed["takeGroups"][0]["activeCompId"] = "absent"
        report = validate_candidate_core_take_groups(json.dumps(changed).encode(), 10000, 1000)
        self.assertEqual([(d.code, d.pointer) for d in report.diagnostics],
                         [("unresolved-active-comp", "/takeGroups/0/activeCompId")])
        with self.assertRaises(SdkError) as failure:
            validate_candidate_core_take_groups(source, 10000, 0)
        self.assertEqual(failure.exception.diagnostic.code, "SDK.RESOURCE_LIMIT")
        changed["version"] = "5.4.0"
        with self.assertRaises(SdkError) as failure:
            validate_candidate_core_take_groups(json.dumps(changed).encode(), 10000, 1000)
        self.assertEqual(failure.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")

        changed["version"] = "6.0.0"
        limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=3)
        archive = ostf_sdk.package_score(
            json.dumps(changed).encode(), limits, "take-validation", "Take validation",
        ).original.copy_bytes()
        packaged = validation.validate_edition_ostfp(archive, limits)
        self.assertIsNone(packaged.error)
        self.assertEqual(packaged.project.original.copy_bytes(), archive)
        self.assertEqual([(d.member_path, d.pointer, d.keyword) for d in packaged.diagnostics], [
            ("score.ostf", "/takeGroups/0/activeCompId", "unresolved-active-comp"),
        ])
        unreadable = validation.validate_edition_ostfp(b"\x01\x02", limits)
        self.assertEqual(unreadable.error.code, "SDK.INVALID_PACKAGE_HEADER")
        self.assertIsNone(unreadable.project)
        self.assertIsNone(unreadable.error_member_path)
        self.assertEqual(unreadable.diagnostics, ())
        opening = validation.preflight_edition_ostfp(archive, limits)
        self.assertEqual(opening["documentVersions"], {"package": "2.0.0", "score": "6.0.0", "documents": []})
        self.assertEqual(opening["operations"]["read"]["status"], "ready")
        self.assertEqual(opening["operations"]["preserve"]["status"], "ready")
        self.assertEqual(opening["operations"]["preview"]["status"], "blocked")
        for action in ("edit", "offlineRender", "realTime"):
            self.assertEqual(opening["operations"][action]["status"], "requires-check")
        self.assertEqual(opening["findings"][0]["pointer"], "/takeGroups/0/activeCompId")
        unreadable_opening = validation.preflight_edition_ostfp(b"\x01\x02", limits)
        self.assertEqual(unreadable_opening["operations"]["read"]["status"], "blocked")
        self.assertEqual(unreadable_opening["operations"]["preserve"]["status"], "ready")
        self.assertEqual(unreadable_opening["originalIdentity"]["byteLength"], 2)
        overflow = validation.preflight_edition_ostfp(b"\x01\x02", OstfpLimits(1, 3, 65536))
        self.assertEqual(overflow["operations"]["preserve"]["status"], "blocked")
        self.assertEqual(overflow["findings"][0]["code"], "SDK.RESOURCE_LIMIT")
        class UnreadAssets(dict):
            def items(self):
                raise AssertionError("Unexpected asset access")

        expected = opening["originalIdentity"]["sha256"]
        stale = validation.preflight_edition_ostfp(
            b"\x01\x02", limits, external_assets=UnreadAssets(asset=b"test"),
            expected_archive_sha256=expected, include_score_overview=True,
        )
        self.assertEqual(stale["findings"], [{"code": "SDK.STALE_ARTIFACT", "targetId": "archive", "pointer": "/originalIdentity/sha256",
                                             "cause": "The archive changed since the previous assessment."}])
        self.assertEqual(stale["originalIdentity"], unreadable_opening["originalIdentity"])
        self.assertEqual(stale["operations"]["preserve"], {"status": "ready", "reason": "exact-original-bytes"})
        for action in ("read", "readScore", "edit", "preview", "offlineRender", "realTime"):
            self.assertEqual(stale["operations"][action], {"status": "blocked", "reason": "archive-review-required"})
        self.assertIsNone(stale["scoreOverview"])
        self.assertIsNone(stale["declaredVersions"])
        self.assertEqual(validation.preflight_edition_ostfp(archive, limits, expected_archive_sha256=expected), opening)
        with self.assertRaises(SdkError) as invalid_pin:
            validation.preflight_edition_ostfp(archive, limits, expected_archive_sha256=expected + "\n")
        self.assertEqual(invalid_pin.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        limited = validation.validate_edition_ostfp(
            archive, OstfpLimits(max_archive_bytes=len(archive) - 1, max_expanded_bytes=65536, max_members=3),
        )
        self.assertEqual(limited.error.code, "SDK.RESOURCE_LIMIT")
        self.assertIsNone(limited.project)

    def test_edition_preflight_locates_incompatible_archive_and_score_versions(self):
        examples = Path(__file__).resolve().parents[3] / "examples"
        limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=10)
        original = (examples / "6.0/a-path-into-the-chorus.ostfp").read_bytes()
        project = ostf_sdk.inspect_edition_ostfp(original, limits)
        score = project.score.original
        manifest = json.loads(project.read_member("manifest.json").copy_bytes())

        def package(descriptor, member):
            return _write_stored_ostfp(project.score_path, project.read_member("mimetype"),
                                      ByteSequence.capture(json.dumps(descriptor).encode(), 65536),
                                      member, [], limits).copy_bytes()

        incompatible_score = json.loads(score.copy_bytes())
        incompatible_score["version"] = "5.4.0"
        member = ByteSequence.capture(json.dumps(incompatible_score).encode(), 65536)
        bound_descriptor = {**manifest["score"], "sha256": member.identify().sha256}
        cases = [
            ((examples / "sdk/serial-delay.ostfp").read_bytes(), "manifest.json", "/packageVersion"),
            (package({**manifest, "packageFormat": "OSTF"}, score), "manifest.json", "/packageFormat"),
            (package({**manifest, "score": {**manifest["score"], "version": "5.4.0"}}, score),
             "manifest.json", "/score/version"),
            (package({**manifest, "score": {**manifest["score"], "format": "OSTF-Lite"}}, score),
             "manifest.json", "/score/format"),
            (package({**manifest, "score": bound_descriptor}, member), project.score_path, "/version"),
        ]
        for archive, path, pointer in cases:
            with self.subTest(path=path, pointer=pointer):
                report = ostf_sdk.preflight_edition_ostfp(archive, limits)
                self.assertEqual(report["originalIdentity"], ByteSequence.capture(archive, 65536).identify().as_dict())
                self.assertIsNone(report["documentVersions"])
                expected_declarations = {
                    "/packageVersion": {"package": "1.4.0", "score": "5.4.0"},
                    "/score/version": {"package": "2.0.0", "score": "5.4.0"},
                    "/version": {"package": "2.0.0", "score": "6.0.0"},
                }
                self.assertEqual(report["declaredVersions"], expected_declarations.get(pointer))
                self.assertEqual({key: row["status"] for key, row in report["operations"].items()}, {
                    "read": "blocked", "preserve": "ready", "edit": "blocked", "preview": "blocked",
                    "offlineRender": "blocked", "realTime": "blocked",
                })
                finding, = report["findings"]
                self.assertEqual((finding["code"], finding["memberPath"], finding["pointer"]),
                                 ("SDK.UNSUPPORTED_FORMAT", path, pointer))
                self.assertTrue(finding["cause"])
        self.assertEqual(ostf_sdk.preflight_edition_ostfp(original, limits)["operations"]["read"]["status"], "ready")

    def test_edition_preflight_locates_companion_profile_conflicts(self):
        limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=16)
        source = Path(__file__).resolve().parents[3] / "examples/sdk/portable-gain-linear.ostfp"
        original = source.read_bytes()
        project = ostf_sdk.inspect_edition_ostfp(original, limits)
        manifest = json.loads(project.read_member("manifest.json").copy_bytes())
        index = next(i for i, row in enumerate(manifest["documents"]) if row["role"] == "dsp")
        dsp_descriptor = manifest["documents"][index]
        dsp = json.loads(project.read_member(dsp_descriptor["path"]).copy_bytes())

        def pack(changed_descriptor=None, replacement=None, extra=None):
            documents = list(manifest["documents"])
            members = {row["path"]: project.read_member(row["path"]) for row in documents + manifest["assets"]}
            if changed_descriptor or replacement is not None:
                row = {**dsp_descriptor, **(changed_descriptor or {})}
                if replacement is not None:
                    member = ByteSequence.capture(json.dumps(replacement).encode(), 65536)
                    row["sha256"] = member.identify().sha256
                    members[row["path"]] = member
                documents[index] = row
            if extra is not None:
                descriptor, content = extra
                member = ByteSequence.capture(content, 65536)
                documents.append({**descriptor, "sha256": member.identify().sha256})
                members[descriptor["path"]] = member
            declaration = ByteSequence.capture(json.dumps({**manifest, "documents": documents}).encode(), 65536)
            return _write_stored_ostfp(project.score_path, project.read_member("mimetype"), declaration,
                                      project.score.original, list(members.items()), limits).copy_bytes()

        appendix = {"id": "extra", "role": "supplement", "path": "extra.json", "family": "OSTF-Lite", "version": "1.0.0"}
        prepared_session = {**appendix, "role": "distributedSession", "family": "OSTF-Prepared-Distributed-Session",
                            "version": "9.0.0"}
        cases = [
            (pack({"version": "9.0.0"}), "manifest.json", f"/documents/{index}/version", dsp_descriptor["id"]),
            (pack({"family": "Example-Other"}), "manifest.json", f"/documents/{index}/family", dsp_descriptor["id"]),
            (pack(replacement={**dsp, "profileVersion": "9.0.0"}), dsp_descriptor["path"], "/profileVersion", dsp_descriptor["id"]),
            (pack(replacement={**dsp, "profile": "Example-Other"}), dsp_descriptor["path"], "/profile", dsp_descriptor["id"]),
            (pack(replacement={**dsp, "score": {**dsp["score"], "formatVersion": "5.4.0"}}),
             dsp_descriptor["path"], "/score/formatVersion", dsp_descriptor["id"]),
            (pack(extra=(appendix, b'{"format":"OSTF-Lite","version":"9.0.0"}')), "extra.json", "/version", "extra"),
            (pack(extra=(prepared_session, b"{}")), "manifest.json", f"/documents/{len(manifest['documents'])}/version", "extra"),
        ]
        for archive, path, pointer, target in cases:
            with self.subTest(path=path, pointer=pointer):
                report = ostf_sdk.preflight_edition_ostfp(archive, limits)
                finding, = report["findings"]
                self.assertEqual((finding["code"], finding["memberPath"], finding["pointer"], finding["targetId"]),
                                 ("SDK.INVALID_MANIFEST", path, pointer, target))
                self.assertEqual(report["operations"]["read"]["status"], "blocked")
                self.assertEqual(report["operations"]["preserve"]["status"], "ready")
                self.assertEqual(report["originalIdentity"], ByteSequence.capture(archive, 65536).identify().as_dict())
        opaque = pack(extra=({**appendix, "family": "Example-Opaque"}, b"raw payload"))
        report = ostf_sdk.preflight_edition_ostfp(opaque, limits)
        self.assertEqual(report["operations"]["read"]["status"], "ready")
        opened = ostf_sdk.inspect_edition_ostfp(opaque, limits)
        self.assertEqual(opened.read_member("extra.json").copy_bytes(), b"raw payload")
        self.assertEqual(opened.original.copy_bytes(), opaque)

    def test_edition_preflight_locates_missing_external_assets(self):
        score = (Path(__file__).resolve().parents[3] / "examples/6.0/a-path-into-the-chorus.ostf").read_bytes()
        limits = OstfpLimits(65536, 3, 65536)
        project = ostf_sdk.package_score(score, limits, "external-assets", "External assets")
        manifest = json.loads(project.read_member("manifest.json").copy_bytes())
        optional = {"id": "optional-preset", "uri": "https://example.invalid/preset", "purpose": "pluginPreset",
                    "authorizationRequired": True, "onMissing": "warn"}
        payload = b"required external bytes"
        required = {**optional, "id": "required-audio", "purpose": "audioSource", "onMissing": "fail",
                    "sha256": ostf_sdk.identify_bytes(payload, 65536).sha256}
        for second in ({**required, "onMissing": "warn"}, required):
            with self.subTest(on_missing=second["onMissing"]):
                manifest["externalAssets"] = [optional, second]
                output = BytesIO()
                with ZipFile(output, "w", compression=ZIP_STORED) as archive:
                    for path in project.member_paths:
                        archive.writestr(path, json.dumps(manifest).encode() if path == "manifest.json"
                                         else project.read_member(path).copy_bytes())
                source = output.getvalue()
                report = ostf_sdk.preflight_edition_ostfp(source, limits)
                self.assertEqual(report["originalIdentity"], ostf_sdk.identify_bytes(source, 65536).as_dict())
                self.assertEqual(report["operations"]["preserve"]["status"], "ready")
                finding = report["findings"][-1]
                self.assertEqual((finding["memberPath"], finding["pointer"], finding["targetId"]),
                                 ("manifest.json", "/externalAssets/1", "required-audio"))
                if second["onMissing"] == "fail":
                    self.assertEqual(finding["code"], "SDK.UNRESOLVED_RESOURCE")
                    self.assertEqual(report["operations"]["read"]["status"], "blocked")
                    self.assertNotIn("scoreOverview", report)
                    partial = ostf_sdk.preflight_edition_ostfp(source, limits, include_score_overview=True)
                    self.assertEqual(partial["operations"]["read"]["status"], "blocked")
                    self.assertEqual(partial["operations"]["readScore"],
                                     {"status": "ready", "reason": "bounded-score-overview"})
                    self.assertEqual(partial["scoreOverview"], {
                        "memberPath": project.score_path, "version": project.score.version,
                        "title": project.score.title, "ppq": project.score.ppq, "identity": project.score.original.identify().as_dict(),
                    })
                    stale = {**manifest, "score": {**manifest["score"], "sha256": "0" * 64}}
                    stale_output = BytesIO()
                    with ZipFile(stale_output, "w", compression=ZIP_STORED) as archive:
                        for path in project.member_paths:
                            archive.writestr(path, json.dumps(stale).encode() if path == "manifest.json"
                                             else project.read_member(path).copy_bytes())
                    invalid_score = ostf_sdk.preflight_edition_ostfp(stale_output.getvalue(), limits,
                                                                     include_score_overview=True)
                    self.assertEqual(invalid_score["operations"]["readScore"]["status"], "blocked")
                    self.assertIsNone(invalid_score["scoreOverview"])
                    validation = ostf_sdk.validate_edition_ostfp(source, limits)
                    self.assertEqual((validation.error_member_path, validation.error_pointer),
                                     ("manifest.json", "/externalAssets/1"))
                    supplied = {"required-audio": payload}
                    opened = ostf_sdk.inspect_edition_ostfp(source, limits, external_assets=supplied)
                    self.assertEqual(opened.original.copy_bytes(), source)
                    self.assertEqual(opened.member_paths, project.member_paths)
                    self.assertEqual(opened.unresolved_external_asset_ids, ("optional-preset",))
                    self.assertIsNone(ostf_sdk.validate_edition_ostfp(source, limits, external_assets=supplied).error)
                    restored = ostf_sdk.preflight_edition_ostfp(source, limits, external_assets=supplied)
                    self.assertEqual(restored["operations"]["read"]["status"], "ready")
                    self.assertEqual(restored["operations"]["offlineRender"]["status"], "requires-check")
                    self.assertEqual(restored["originalIdentity"], report["originalIdentity"])
                    for values, target, pointer, code in [
                        ({"required-audio": b"bad"}, "required-audio", "/externalAssets/1/sha256", "SDK.STALE_ARTIFACT"),
                        ({**supplied, "optional-preset": payload}, "optional-preset", "/externalAssets/0/sha256", "SDK.UNRESOLVED_RESOURCE"),
                        ({**supplied, "unknown": payload}, "unknown", "/externalAssets", "SDK.UNRESOLVED_RESOURCE"),
                        ({"required-audio": bytes(65537)}, "required-audio", "/externalAssets", "SDK.RESOURCE_LIMIT"),
                    ]:
                        rejected = ostf_sdk.preflight_edition_ostfp(source, limits, external_assets=values)
                        finding = rejected["findings"][0]
                        self.assertEqual((finding["targetId"], finding["pointer"], finding["code"]), (target, pointer, code))
                        self.assertEqual(rejected["operations"]["read"]["status"], "blocked")
                        self.assertEqual(rejected["originalIdentity"], report["originalIdentity"])
                else:
                    self.assertEqual(finding["code"], "unresolved-external-asset")
                    self.assertEqual(report["operations"]["read"]["status"], "ready")
                    self.assertEqual(report["findings"][0]["pointer"], "/externalAssets/0")

    def test_edition_package_reproducibility_cycles(self):
        score = (Path(__file__).resolve().parents[3] / "examples/sdk/midi-take-selection.candidate.ostf").read_bytes()
        limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=5)
        project = ostf_sdk.package_score(score, limits, "validation", "Validation")
        manifest = json.loads(project.read_member("manifest.json").copy_bytes())
        path = "evidence/report.json"
        resources = [
            {"id": f"loop-{i}", "uri": f"evidence/{i}.json", "kind": "evidence", "mediaType": "application/json",
             "byteLength": 0, "sha256": "0" * 64, "dependencies": [f"loop-{i}"]}
            for i in range(33)
        ]
        report = ByteSequence.capture(json.dumps({
            "profile": "OSTF-Reproducibility", "profileVersion": "1.1.0", "id": "validation",
            "score": {"formatVersion": "6.0.0", "sha256": manifest["score"]["sha256"]}, "resources": resources,
        }).encode(), limits.max_expanded_bytes)
        manifest["documents"] = [{"id": "report", "role": "reproducibility", "family": "OSTF-Reproducibility",
                                  "version": "1.1.0", "path": path, "sha256": report.identify().sha256}]
        archive = _write_stored_ostfp(project.score_path, project.read_member("mimetype"),
                                     ByteSequence.capture(json.dumps(manifest).encode(), limits.max_expanded_bytes),
                                     project.score.original, [(path, report)], limits).copy_bytes()
        with self.assertRaises(SdkError) as failure:
            ostf_sdk.inspect_edition_ostfp(archive, limits)
        self.assertEqual(failure.exception.diagnostic.code, "SDK.INVALID_MANIFEST")
        checked = ostf_sdk.validate_edition_ostfp(archive, limits)
        self.assertEqual(checked.error.code, "SDK.INVALID_MANIFEST")
        self.assertEqual(checked.error_member_path, path)
        self.assertIsNone(checked.project)
        self.assertEqual([(d.member_path, d.pointer, d.keyword) for d in checked.diagnostics], [
            *((path, f"/resources/{i}/dependencies", "SDK.INVALID_STRUCTURE") for i in range(32, 0, -1)),
            (path, "", "SDK.RESOURCE_LIMIT"),
        ])
        manifest["documents"][0]["sha256"] = "0" * 64
        stale_archive = _write_stored_ostfp(
            project.score_path, project.read_member("mimetype"),
            ByteSequence.capture(json.dumps(manifest).encode(), limits.max_expanded_bytes),
            project.score.original, [(path, report)], limits,
        ).copy_bytes()
        stale = ostf_sdk.validate_edition_ostfp(stale_archive, limits)
        self.assertEqual(stale.error.code, "SDK.INVALID_MANIFEST")
        self.assertEqual(stale.error_member_path, path)
        self.assertIsNone(stale.error_pointer)
        self.assertIsNone(stale.project)
        self.assertEqual(stale.diagnostics, ())
        preflight = ostf_sdk.preflight_edition_ostfp(stale_archive, limits)
        self.assertEqual(preflight["findings"], [{
            "code": "SDK.INVALID_MANIFEST", "cause": "Member SHA-256 mismatch.", "memberPath": path,
            "manifestPointer": "/documents/0/sha256", "targetId": "report",
        }])
        self.assertEqual(preflight["operations"]["read"]["status"], "blocked")
        self.assertEqual(preflight["operations"]["preserve"]["status"], "ready")

    def test_midi_comp_migration_requires_resolvable_selection(self):
        from ostf_sdk import migrate_draft_core_to_candidate, plan_native_ostfp_migration, project_candidate_core_to_baseline
        candidate = (Path(__file__).resolve().parents[3] / "examples/sdk/midi-take-selection.candidate.ostf").read_bytes()
        maximum = 50000
        limits = OstfpLimits(max_archive_bytes=maximum, max_expanded_bytes=maximum, max_members=10)
        base = project_candidate_core_to_baseline(candidate, maximum).output
        draft = migrate_core_to_native_draft(base.copy_bytes(), maximum)
        self.assertEqual(migrate_draft_core_to_candidate(draft.output.copy_bytes(), maximum).output.copy_bytes(), candidate)
        member = "arrangement/melody.ostf"
        finding = ("unresolved-active-comp", "/takeGroups/0/activeCompId")
        for valid in (True, False):
            with self.subTest(valid=valid):
                fixed = json.loads(base.copy_bytes())
                if not valid:
                    fixed["takeGroups"][0]["activeCompId"] = "absent"
                score = ByteSequence.capture(json.dumps(fixed).encode(), maximum)
                inventory = inspect_core_migration_source(score.copy_bytes(), maximum)
                self.assertEqual([(row.code, row.pointer) for row in inventory.blockers
                                  if row.code != "target-format-not-finalized"], [] if valid else [finding])
                self.assertEqual(inventory.original.copy_bytes(), score.copy_bytes())
                manifest = {"packageFormat": "OSTFP", "packageVersion": "1.4.0", "projectId": "takes", "title": "MIDI takes",
                            "score": {"path": member, "format": "OSTF", "version": "5.4.0", "sha256": score.identify().sha256},
                            "documents": [], "assets": [], "bindings": []}
                archive = _write_stored_ostfp(member, ByteSequence.capture(b"application/vnd.ostf-project+zip", maximum),
                                              ByteSequence.capture(json.dumps(manifest).encode(), maximum), score, [], limits)
                plan = plan_native_ostfp_migration(inspect_ostfp_migration_source(archive.copy_bytes(), limits))
                self.assertEqual(plan.eligible, valid)
                self.assertEqual([(row.code, row.pointer, row.path) for row in plan.blockers],
                                 [] if valid else [(*finding, member)])
                self.assertEqual(plan.original.copy_bytes(), archive.copy_bytes())
                if valid:
                    migrated = migrate_ostfp_to_native_draft(archive.copy_bytes(), limits)
                    self.assertEqual(migrated.inspection.score_path, member)
                else:
                    changed = json.loads(candidate)
                    changed["takeGroups"][0]["activeCompId"] = "absent"
                    for operation, source, bound in (
                        (migrate_core_to_native_draft, score.copy_bytes(), maximum),
                        (migrate_ostfp_to_native_draft, archive.copy_bytes(), limits),
                        (project_candidate_core_to_baseline, json.dumps(changed).encode(), maximum),
                    ):
                        with self.assertRaises(SdkError) as failure:
                            operation(source, bound)
                        self.assertEqual(failure.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")

    def test_core_resource_structure_preserves_bytes_and_reports_pointers(self):
        fixture = Path(__file__).resolve().parents[2] / "fixtures" / "lite-collapse-cases.json"
        core = json.loads(fixture.read_text(encoding="utf-8"))["core"]
        valid = {"id": "audio:1", "kind": "audio", "uri": "local.wav", "name": "", "sha256": "a" * 64}
        invalid = {**valid, "id": "bad\n", "a/b~": True, "byteLength": 3, "mediaType": "audio/wav"}
        source = json.dumps({**core, "resources": [valid, invalid, {}]}).encode()
        result = validate_core_resource_structure(source, 100000)
        self.assertEqual(result.core.original.copy_bytes(), source)
        self.assertEqual([(item.pointer, item.keyword) for item in result.diagnostics], [
            ("/resources/1/a~1b~0", "additionalProperties"),
            ("/resources/1/byteLength", "additionalProperties"),
            ("/resources/1/mediaType", "additionalProperties"),
            ("/resources/1/id", "pattern"),
            *((f"/resources/2/{key}", "required") for key in ("id", "kind", "uri")),
        ])
        clean = json.dumps({**core, "resources": [valid]}).encode()
        self.assertEqual(validate_core_resource_structure(clean, 100000).diagnostics, ())

    def test_ostfp_resource_structure_locates_score_member_and_preserves_archive(self):
        fixture = Path(__file__).resolve().parents[2] / "fixtures" / "lite-collapse-cases.json"
        core = json.loads(fixture.read_text(encoding="utf-8"))["core"]
        limits = OstfpLimits(max_archive_bytes=100000, max_expanded_bytes=100000, max_members=10)
        score = ByteSequence.capture(json.dumps({**core, "resources": [
            {"id": "source", "kind": "other", "uri": "source.bin", "byteLength": 1},
        ]}).encode(), limits.max_expanded_bytes)
        path = "music/main.ostf"
        manifest = {"packageFormat": "OSTFP", "packageVersion": "1.4.0", "projectId": "resource-check",
                    "title": "Resource check", "score": {"path": path, "format": "OSTF", "version": "5.4.0",
                                                       "sha256": score.identify().sha256},
                    "assets": [], "documents": [], "bindings": []}
        manifest_bytes = ByteSequence.capture(json.dumps(manifest).encode(), limits.max_expanded_bytes)
        mime = ByteSequence.capture(b"application/vnd.ostf-project+zip", limits.max_expanded_bytes)
        source = _write_stored_ostfp(path, mime, manifest_bytes, score, [], limits).copy_bytes()
        report = validate_ostfp_core_resource_structure(source, limits)
        self.assertEqual(report.project.original.copy_bytes(), source)
        self.assertEqual(report.project.score.original.copy_bytes(), score.copy_bytes())
        self.assertEqual([(item.member_path, item.pointer, item.keyword) for item in report.diagnostics],
                         [(path, "/resources/0/byteLength", "additionalProperties")])
        self.assertEqual(validate_ostfp_manifest_asset_structure(source, limits).diagnostics, ())
        self.assertEqual(validate_ostfp_manifest_structure(source, limits).diagnostics, ())
        manifest.update(
            title="", metadata=[],
            documents=[{"id": "session", "role": "productionSession", "path": "production.json",
                        "family": "OSTF-Production-Session", "version": "0.6.0", "required": "yes"},
                       *({"id": name, "role": "generation", "path": f"{name}.json",
                          "family": "OSTF-Generative-Music", "version": "1.0.0", "sha256": "a" * 64}
                         for name in ("generation-a", "generation-b"))],
            assets=[{"id": "bad", "path": "a/../b", "purpose": "other", "sha256": "a" * 64,
                     "mediaType": "x", "sizeBytes": -1, "extra/key": True}],
            bindings=[{"documentPath": path, "resourceId": "source", "resourceKind": "foreign"},
                      {"documentPath": "dsp.json", "resourceId": "graph", "resourceKind": "dspResource", "assetId": "bad"}],
            externalAssets=[{"id": "external", "uri": "http://example.invalid", "purpose": "other",
                             "onMissing": "fail", "authorizationRequired": False}],
        )
        malformed = ByteSequence.capture(json.dumps(manifest).encode(), limits.max_expanded_bytes)
        invalid_archive = _write_stored_ostfp(path, mime, malformed, score, [], limits).copy_bytes()
        findings = validate_ostfp_manifest_asset_structure(invalid_archive, limits)
        self.assertEqual(findings.original.copy_bytes(), invalid_archive)
        self.assertEqual(findings.manifest.copy_bytes(), malformed.copy_bytes())
        self.assertEqual([(item.member_path, item.pointer, item.keyword) for item in findings.diagnostics], [
            ("manifest.json", pointer, keyword) for pointer, keyword in [
                ("/assets/0/extra~1key", "additionalProperties"), ("/assets/0/path", "pattern"),
                ("/assets/0/mediaType", "minLength"), ("/assets/0/sizeBytes", "minimum"),
                ("/bindings/0/assetId", "required"), ("/bindings/0/resourceKind", "enum"),
                ("/externalAssets/0/uri", "pattern"), ("/externalAssets/0/authorizationRequired", "const"),
            ]
        ])
        report_all = validate_ostfp_manifest_structure(invalid_archive, limits)
        self.assertEqual([(row.pointer, row.keyword) for row in report_all.diagnostics], [
            ("/metadata", "type"), ("/title", "minLength"), ("/documents/0/sha256", "required"),
            ("/documents/0/required", "type"), ("/documents/0/version", "const"),
            ("/documents/1/version", "const"), ("/documents/2/role", "maxContains"),
            ("/documents/2/version", "const"), ("/bindings/1/resourceKind", "contains"),
            *((row.pointer, row.keyword) for row in findings.diagnostics),
        ])
        manifest_stage = validate_ostfp(invalid_archive, limits)
        self.assertEqual(manifest_stage.stage, "manifest")
        self.assertIsNone(manifest_stage.project)
        self.assertEqual(manifest_stage.diagnostics, report_all.diagnostics)
        resources = validate_ostfp(source, limits)
        self.assertEqual(resources.stage, "resources")
        self.assertIsNone(resources.error)
        self.assertEqual(resources.diagnostics, report.diagnostics)
        changed = json.loads(manifest_bytes.copy_bytes())
        changed["score"]["sha256"] = "0" * 64
        changed_bytes = ByteSequence.capture(json.dumps(changed).encode(), limits.max_expanded_bytes)
        bad_digest = _write_stored_ostfp(path, mime, changed_bytes, score, [], limits).copy_bytes()
        members = validate_ostfp(bad_digest, limits)
        self.assertEqual(members.stage, "members")
        self.assertEqual(members.error.code, "SDK.INVALID_MANIFEST")
        self.assertEqual(members.original.copy_bytes(), bad_digest)
        archive = validate_ostfp(b"\x01\x02", limits)
        self.assertEqual(archive.stage, "zip")
        self.assertEqual(archive.error.code, "SDK.INVALID_PACKAGE_HEADER")
        take_score = ByteSequence.capture(json.dumps({**core, "takeGroups": [{
            "id": "group", "trackId": "missing-track", "startTick": 0, "durationTicks": 1,
            "activeCompId": None, "takes": [], "comps": [],
        }]}).encode(), limits.max_expanded_bytes)
        changed["score"]["sha256"] = take_score.identify().sha256
        changed_bytes = ByteSequence.capture(json.dumps(changed).encode(), limits.max_expanded_bytes)
        take_source = _write_stored_ostfp(path, mime, changed_bytes, take_score, [], limits).copy_bytes()
        takes = validate_ostfp(take_source, limits)
        self.assertEqual(takes.stage, "take-groups")
        self.assertIsNone(takes.error)
        self.assertTrue(any(item.member_path == path and item.pointer == "/takeGroups/0/trackId"
                            and item.keyword == "unresolved-track" for item in takes.diagnostics))
        asset = ByteSequence.capture(b"fixture source", limits.max_expanded_bytes)
        identity = asset.identify()
        value = {**core, "resources": [{"id": "source", "kind": "other", "uri": "source.xml", "sha256": identity.sha256}],
                 "interchange": {"profileVersion": "1.0.0", "id": "interchange", "sources": [{
                     "id": "import", "resourceId": "source", "format": "musicxml", "sha256": identity.sha256,
                     "mediaType": "application/xml", "importMethod": "attached", "originalPreserved": True,
                 }], "bindings": [], "fragments": [], "conversions": []}}
        interchange_score = ByteSequence.capture(json.dumps(value).encode(), limits.max_expanded_bytes)
        self.assertEqual(validate_core_interchange(interchange_score.copy_bytes(), limits.max_expanded_bytes)
                         .required_resource_ids, ("source",))
        changed["score"]["sha256"] = interchange_score.identify().sha256

        def make(members):
            descriptor = ByteSequence.capture(json.dumps(changed).encode(), limits.max_expanded_bytes)
            return _write_stored_ostfp(path, mime, descriptor, interchange_score, members, limits).copy_bytes()

        unbound = validate_ostfp(make([]), limits)
        self.assertEqual(unbound.stage, "interchange")
        self.assertEqual(unbound.error.code, "SDK.UNRESOLVED_RESOURCE")
        changed["assets"].append({"id": "original", "path": "source.xml", "purpose": "scoreAttachment",
                                  "sha256": identity.sha256, "sizeBytes": identity.byte_length, "mediaType": "application/xml"})
        changed["bindings"].append({"documentPath": path, "resourceId": "source", "resourceKind": "coreResource",
                                    "assetId": "original"})
        bound = validate_ostfp(make([("source.xml", asset)]), limits)
        self.assertEqual(bound.stage, "interchange")
        self.assertIsNone(bound.error)
        self.assertEqual(bound.project.resolve_resource(path, "coreResource", "source").copy_bytes(), asset.copy_bytes())
        extracted = extract_ostfp_interchange_original(bound.original.copy_bytes(), limits, "import")
        self.assertEqual(extracted.identity, identity)
        self.assertEqual(extracted.output.copy_bytes(), asset.copy_bytes())
        with TemporaryDirectory() as directory:
            source_path = Path(directory) / "source.ostfp"
            output_path = Path(directory) / "original.xml"
            source_path.write_bytes(bound.original.copy_bytes())
            args = ["extract-original", str(source_path), "import", str(output_path)]
            with redirect_stdout(StringIO()) as report:
                self.assertEqual(convert_main(args), 0)
            self.assertEqual(json.loads(report.getvalue())["identity"], identity.as_dict())
            self.assertEqual(output_path.read_bytes(), asset.copy_bytes())
            output_path.write_bytes(b"existing")
            with redirect_stderr(StringIO()) as error:
                self.assertEqual(convert_main(args), 1)
            self.assertIn("CLI.OUTPUT_EXISTS", error.getvalue())
            self.assertEqual(output_path.read_bytes(), b"existing")
        with self.assertRaises(SdkError) as unknown_original:
            extract_ostfp_interchange_original(bound.original.copy_bytes(), limits, "unknown")
        self.assertEqual(unknown_original.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        target = {"domain": "core", "type": "track", "id": core["tracks"][0]["id"]}
        link = {"id": "link", "sourceId": "import", "locator": {"kind": "byteRange", "value": "0:0"},
                "status": "mapped", "targets": [target]}
        value["interchange"]["bindings"].append(link)

        def check_interchange():
            return validate_core_interchange(json.dumps(value).encode(), limits.max_expanded_bytes)

        def check_packaged_locator():
            nonlocal interchange_score
            interchange_score = ByteSequence.capture(json.dumps(value).encode(), limits.max_expanded_bytes)
            changed["score"]["sha256"] = interchange_score.identify().sha256
            return validate_ostfp(make([("source.xml", asset)]), limits)

        with self.assertRaises(SdkError):
            check_interchange()
        link["locator"]["value"] = f"1:{identity.byte_length}"
        self.assertEqual(check_packaged_locator().error.code, "SDK.INVALID_STRUCTURE")
        link["status"] = "stale"
        self.assertIsNone(check_packaged_locator().error)
        link["status"] = "mapped"
        link["locator"]["value"] = f"1:{identity.byte_length - 1}"
        self.assertIsNone(check_packaged_locator().error)
        self.assertEqual(check_interchange().deferred_targets, ())
        target["ownerId"] = "wrong-owner"
        with self.assertRaises(SdkError) as wrong_owner:
            check_interchange()
        self.assertEqual(wrong_owner.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
        link["status"] = "stale"
        self.assertEqual(check_interchange().deferred_targets, ())
        link["status"] = "estimated"
        link["targets"] = [{"domain": "production", "type": "channel", "id": "unavailable"}]
        self.assertEqual(check_interchange().deferred_targets, ("/interchange/bindings/0/targets/0",))
        interchange_score = ByteSequence.capture(json.dumps(value).encode(), limits.max_expanded_bytes)
        changed["score"]["sha256"] = interchange_score.identify().sha256
        missing_target = validate_ostfp(make([("source.xml", asset)]), limits)
        self.assertEqual(missing_target.stage, "interchange")
        self.assertEqual(missing_target.error.code, "SDK.UNRESOLVED_RESOURCE")
        value["interchange"]["bindings"].clear()
        fragment = ByteSequence.capture(b"<opaque/>", limits.max_expanded_bytes)
        fragment_identity = fragment.identify()
        value["interchange"]["sources"][0]["originalPreserved"] = False
        value["resources"].append({"id": "fragment", "kind": "other", "uri": "fragment.xml",
                                   "sha256": fragment_identity.sha256})
        value["interchange"]["fragments"].append({
            "id": "extract", "sourceId": "import", "resourceId": "fragment", "sha256": fragment_identity.sha256,
            "mediaType": "application/xml", "reinsertion": "never", "status": "stale", "reason": "Preserve unparsed bytes",
        })
        interchange_score = ByteSequence.capture(json.dumps(value).encode(), limits.max_expanded_bytes)
        changed["score"]["sha256"] = interchange_score.identify().sha256
        self.assertEqual(validate_core_interchange(interchange_score.copy_bytes(), limits.max_expanded_bytes)
                         .required_resource_ids, ("fragment",))
        changed["assets"] = []
        changed["bindings"] = []
        missing_fragment = validate_ostfp(make([]), limits)
        self.assertIn("fragment in music/main.ostf", missing_fragment.error.message)
        changed["assets"].append({"id": "opaque", "path": "fragment.xml", "purpose": "scoreAttachment",
                                  "sha256": fragment_identity.sha256, "sizeBytes": fragment_identity.byte_length,
                                  "mediaType": "application/xml"})
        changed["bindings"].append({"documentPath": path, "resourceId": "fragment", "resourceKind": "coreResource",
                                    "assetId": "opaque"})
        fragments = [("fragment.xml", fragment)]
        retained = validate_ostfp(make(fragments), limits)
        self.assertIsNone(retained.error)
        self.assertEqual(retained.project.resolve_resource(path, "coreResource", "fragment").copy_bytes(),
                         fragment.copy_bytes())
        value["interchange"]["fragments"][0]["sha256"] = "0" * 64
        interchange_score = ByteSequence.capture(json.dumps(value).encode(), limits.max_expanded_bytes)
        changed["score"]["sha256"] = interchange_score.identify().sha256
        mismatch = validate_ostfp(make(fragments), limits)
        self.assertEqual(mismatch.stage, "interchange")
        self.assertEqual(mismatch.error.code, "SDK.STALE_ARTIFACT")
        value["interchange"]["fragments"][0]["sha256"] = fragment_identity.sha256
        decision = {"code": "mapped", "feature": "notes", "disposition": "mapped", "severity": "info",
                    "message": "Authored case"}
        conversion = {"id": "conversion", "direction": "export", "sourceIds": ["import"], "targetFormat": "musicxml",
                      "status": "complete", "fidelity": "semanticSubset", "implementation": "Manual fixture",
                      "outputResourceId": "source", "featureScope": ["notes"], "decisions": [decision]}
        value["interchange"]["conversions"].append(conversion)
        self.assertEqual(check_interchange().required_resource_ids, ("fragment", "source"))
        interchange_score = ByteSequence.capture(json.dumps(value).encode(), limits.max_expanded_bytes)
        changed["score"]["sha256"] = interchange_score.identify().sha256
        missing_output = validate_ostfp(make(fragments), limits)
        self.assertEqual(missing_output.error.code, "SDK.UNRESOLVED_RESOURCE")
        self.assertIn("binding for source", missing_output.error.message)
        conversion["featureScope"].append("lyrics")
        with self.assertRaises(SdkError) as lost_scope:
            check_interchange()
        self.assertEqual(lost_scope.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
        conversion["featureScope"].pop()
        decision["sourceId"] = "unknown-source"
        with self.assertRaises(SdkError) as missing_decision_source:
            check_interchange()
        self.assertEqual(missing_decision_source.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        del decision["sourceId"]
        decision["targets"] = [{"domain": "core", "type": "track", "id": "missing-track"}]
        with self.assertRaises(SdkError) as missing_loss_target:
            check_interchange()
        self.assertEqual(missing_loss_target.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        decision["disposition"] = "omitted"
        self.assertEqual(check_interchange().required_resource_ids, ("fragment", "source"))
        value["interchange"]["sources"][0]["originalPreserved"] = True
        conversion["fidelity"] = "byteIdentical"
        self.assertEqual(check_interchange().required_resource_ids, ("fragment", "source"))
        conversion["outputResourceId"] = "fragment"
        with self.assertRaises(SdkError) as stale_output:
            check_interchange()
        self.assertEqual(stale_output.exception.diagnostic.code, "SDK.STALE_ARTIFACT")

    def test_title_edit_rebinds_manifest_and_companions(self):
        root = Path(__file__).resolve().parents[3]
        fixed = (root / "reference" / "ostf-5.4.0" / "examples" / "04-portable-dsp.ostfp").read_bytes()
        limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
        title = "Rebound Score"
        self.assertEqual(preview_ostfp_score_title_edit(fixed, title, limits).review_paths, ("example.json",))
        baseline = inspect_ostfp(fixed, limits)
        manifest = json.loads(baseline.read_member("manifest.json").copy_bytes())
        manifest["documents"] = [item for item in manifest["documents"] if item["path"] != "example.json"]
        members = [(item["path"], baseline.read_member(item["path"]))
                   for item in manifest["documents"] + manifest["assets"]]
        manifest_bytes = ByteSequence.capture(json.dumps(manifest).encode(), limits.max_expanded_bytes)
        source = _write_stored_ostfp(baseline.score_path, baseline.read_member("mimetype"), manifest_bytes,
                                     baseline.score.original, members, limits).copy_bytes()
        preview = preview_ostfp_score_title_edit(source, title, limits)
        self.assertEqual(preview.review_paths, ())
        self.assertTrue(any(binding.kind == "production-digest" for binding in preview.affected_bindings))
        output = replace_ostfp_score_title(source, preview.package_identity, title, limits)
        self.assertEqual(output.byte_length, preview.stored_zip32_byte_length)
        project = inspect_ostfp(output.copy_bytes(), limits)
        for binding in preview.affected_bindings:
            value = json.loads(project.read_member(binding.document_path).copy_bytes())
            for key in binding.pointer[1:].split("/"):
                value = value[int(key)] if isinstance(value, list) else value[key]
            self.assertNotEqual(value, binding.current_sha256)
            self.assertEqual(value, binding.resulting_sha256)
            self.assertEqual(value, project.read_member(binding.target_path).identify().sha256)
        for asset in manifest["assets"]:
            path = asset["path"]
            self.assertEqual(project.read_member(path).copy_bytes(), baseline.read_member(path).copy_bytes())

    def test_ostfp_resource_structure_checks_portable_dsp(self):
        self._check_companion_resource_structure("dsp", "04-portable-dsp")

    def test_ostfp_resource_structure_checks_musical_expression(self):
        self._check_companion_resource_structure("expression", "03-musical-expression")

    def test_ostfp_resource_structure_checks_reproducibility(self):
        self._check_companion_resource_structure("reproducibility", "09-reproducibility")

    def test_ostfp_resource_structure_checks_generation(self):
        self._check_companion_resource_structure("generation", "10-generative-portable-project")

    def _check_companion_resource_structure(self, role, example):
        root = Path(__file__).resolve().parents[3]
        fixed = (root / "reference" / "ostf-5.4.0" / "examples" / f"{example}.ostfp").read_bytes()
        limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
        clean = validate_ostfp_resource_structure(fixed, limits)
        self.assertEqual(clean.diagnostics, ())
        project = clean.project

        def wrap(value):
            return ByteSequence.capture(json.dumps(value).encode(), limits.max_expanded_bytes)

        manifest = json.loads(project.read_member("manifest.json").copy_bytes())
        descriptor = next(item for item in manifest["documents"] if item["role"] == role)
        path = descriptor["path"]
        document = json.loads(project.read_member(path).copy_bytes())
        if role == "expression":
            document["resources"].append({"id": "mapping", "kind": "mapping", "sha256": "a" * 64,
                                          "uri": "mapping.json", "byteLength": 2, "mediaType": "application/json"})
        requires_description_text = role in ("reproducibility", "generation")
        document["resources"][0].update(name="undeclared", description="" if requires_description_text else False)
        nested = []
        if requires_description_text:
            document["resources"][0]["extensions"] = {
                "bad/key~": {"version": "", "data": []},
                "org.example": {"version": "1", "data": {"unknown": ["preserve"]}},
            }
            nested.extend([("extensions/bad~1key~0", "propertyNames"), ("extensions/bad~1key~0/version", "minLength"),
                           ("extensions/bad~1key~0/data", "type")])
        if role == "reproducibility":
            document["resources"][0]["decodedAudio"] = {
                "sampleRateHz": 768001, "audioChannels": True, "frameCount": 0, "decoderDescription": "test",
            }
            document["resources"][0]["dependencies"] = [None, None, "source"]
            document["resources"][1]["dependencies"] = ["source", "source"]
            nested.extend([("dependencies/0", "type"), ("dependencies/1", "type")])
            nested.extend([("decodedAudio/sampleConvention", "required"), ("decodedAudio/sampleRateHz", "maximum"),
                           ("decodedAudio/frameCount", "minimum"), ("decodedAudio/audioChannels", "enum")])
        member = wrap(document)
        descriptor["sha256"] = member.identify().sha256
        members = [(item["path"], member if item["path"] == path else project.read_member(item["path"]))
                   for item in manifest["documents"] + manifest["assets"]]
        source = _write_stored_ostfp(project.score_path, project.read_member("mimetype"), wrap(manifest),
                                    project.score.original, members, limits).copy_bytes()
        result = (validate_ostfp(source, limits) if role == "reproducibility"
                  else validate_ostfp_resource_structure(source, limits))
        if role == "reproducibility":
            self.assertEqual(result.stage, "resources")
        self.assertEqual(result.project.original.copy_bytes(), source)
        self.assertEqual([(row.member_path, row.pointer, row.keyword) for row in result.diagnostics], [
            (path, "/resources/0/name", "additionalProperties"),
            (path, "/resources/0/description", "minLength" if requires_description_text else "type"),
            *((path, f"/resources/0/{field}", keyword) for field, keyword in nested),
            *([(path, "/resources/1/dependencies", "uniqueItems")] if role == "reproducibility" else []),
        ])

    def test_staged_ostfp_rejects_stale_expression_and_dsp_dependencies(self):
        root = Path(__file__).resolve().parents[3]
        fixed = root / "reference" / "ostf-5.4.0" / "examples" / "10-generative-portable-project.ostfp"
        limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
        clean = validate_ostfp(fixed.read_bytes(), limits)
        self.assertEqual(clean.stage, "generation-context")
        self.assertEqual(clean.diagnostics, ())
        self.assertIsNone(clean.error)
        project = clean.project
        manifest = json.loads(project.read_member("manifest.json").copy_bytes())
        expression = next(row for row in manifest["documents"] if row["role"] == "expression")
        generation = next(row for row in manifest["documents"] if row["role"] == "generation")
        path = expression["path"]
        changed = ByteSequence.capture(project.read_member(path).copy_bytes() + b"\n", limits.max_expanded_bytes)
        expression["sha256"] = changed.identify().sha256
        members = [(row["path"], changed if row["path"] == path else project.read_member(row["path"]))
                   for row in manifest["documents"] + manifest["assets"]]
        manifest_bytes = ByteSequence.capture(json.dumps(manifest).encode(), limits.max_expanded_bytes)
        derivative = _write_stored_ostfp(project.score_path, project.read_member("mimetype"), manifest_bytes,
                                        project.score.original, members, limits).copy_bytes()
        report = validate_ostfp(derivative, limits)
        self.assertEqual(report.stage, "generation-context")
        self.assertEqual([(row.member_path, row.pointer, row.keyword) for row in report.diagnostics],
                         [(generation["path"], "/contexts/0/projectResourceId", "SDK.STALE_ARTIFACT")])
        self.assertEqual(report.original.copy_bytes(), derivative)

        dsp = next(row for row in manifest["documents"] if row["role"] == "dsp")
        asset = next(row for row in manifest["assets"] if row["id"] == "package-two-tap-coefficients")
        first, second = struct.unpack("<dd", project.read_member(asset["path"]).copy_bytes())
        edited_asset = ByteSequence.capture(struct.pack("<dd", first + 0.25, second), limits.max_expanded_bytes)
        asset["sha256"] = edited_asset.identify().sha256
        dsp_document = json.loads(project.read_member(dsp["path"]).copy_bytes())
        resource = next(row for row in dsp_document["resources"] if row["id"] == "two-tap-coefficients")
        resource["sha256"] = asset["sha256"]
        edited_dsp = ByteSequence.capture(json.dumps(dsp_document).encode(), limits.max_expanded_bytes)
        dsp["sha256"] = edited_dsp.identify().sha256
        expression["sha256"] = project.read_member(path).identify().sha256
        replacements = {asset["path"]: edited_asset, dsp["path"]: edited_dsp}
        dsp_members = [(row["path"], replacements.get(row["path"]) or project.read_member(row["path"]))
                       for row in manifest["documents"] + manifest["assets"]]
        manifest_bytes = ByteSequence.capture(json.dumps(manifest).encode(), limits.max_expanded_bytes)
        dsp_derivative = _write_stored_ostfp(project.score_path, project.read_member("mimetype"), manifest_bytes,
                                            project.score.original, dsp_members, limits).copy_bytes()
        dsp_report = validate_ostfp(dsp_derivative, limits)
        self.assertEqual(dsp_report.stage, "generation-context")
        self.assertEqual(dsp_report.diagnostics, report.diagnostics)
        self.assertEqual(dsp_report.original.copy_bytes(), dsp_derivative)
        current = dsp_report.project.resolve_resource(dsp["path"], "dspResource", "two-tap-coefficients")
        self.assertEqual(current.copy_bytes(), edited_asset.copy_bytes())
        snapshot = inspect_ostfp(project.read_member("contexts/base.ostfp").copy_bytes(), limits)
        previous = snapshot.resolve_resource(dsp["path"], "dspResource", "two-tap-coefficients")
        self.assertNotEqual(previous.copy_bytes(), edited_asset.copy_bytes())

        with_external = json.loads(project.read_member("manifest.json").copy_bytes())
        with_external["externalAssets"] = [{
            "id": "remote-history", "uri": "https://example.invalid/history.json",
            "purpose": "other", "onMissing": "warn", "authorizationRequired": True,
        }]

        def repack_parent():
            descriptors = with_external["documents"] + with_external["assets"]
            members = [(row["path"], project.read_member(row["path"])) for row in descriptors]
            manifest_bytes = ByteSequence.capture(json.dumps(with_external).encode(), limits.max_expanded_bytes)
            return _write_stored_ostfp(project.score_path, project.read_member("mimetype"), manifest_bytes,
                                       project.score.original, members, limits).copy_bytes()

        parent = validate_ostfp(repack_parent(), limits)
        self.assertEqual(parent.stage, "generation-context")
        self.assertIsNone(parent.error)
        self.assertEqual(parent.diagnostics, ())
        self.assertEqual(parent.project.unresolved_external_asset_ids, ("remote-history",))
        from ostf_sdk import inspect_ostfp_host_inventory
        inventory = inspect_ostfp_host_inventory(parent.project)
        self.assertEqual(inventory["externalAssets"], with_external["externalAssets"])
        self.assertEqual(inventory["unresolvedExternalAssetIds"], ["remote-history"])
        with_external["bindings"] = [row for row in with_external["bindings"]
                                     if row["resourceId"] != "two-tap-coefficients"]
        missing = validate_baseline_active_generation_context(repack_parent(), limits, limits)
        self.assertEqual(missing.diagnostics[0].code, "SDK.UNRESOLVED_RESOURCE")

        nested_manifest = json.loads(snapshot.read_member("manifest.json").copy_bytes())
        nested_manifest["externalAssets"] = with_external["externalAssets"]
        nested_members = [(row["path"], snapshot.read_member(row["path"]))
                          for row in nested_manifest["documents"] + nested_manifest["assets"]]
        nested_manifest_bytes = ByteSequence.capture(json.dumps(nested_manifest).encode(), limits.max_expanded_bytes)
        nested_bytes = _write_stored_ostfp(snapshot.score_path, snapshot.read_member("mimetype"), nested_manifest_bytes,
                                          snapshot.score.original, nested_members, limits)
        parent_manifest = json.loads(project.read_member("manifest.json").copy_bytes())
        snapshot_asset = next(row for row in parent_manifest["assets"] if row["path"] == "contexts/base.ostfp")
        gen_descriptor = next(row for row in parent_manifest["documents"] if row["role"] == "generation")
        gen_document = json.loads(project.read_member(gen_descriptor["path"]).copy_bytes())
        active = next(row for row in gen_document["contexts"] if row["id"] == gen_document["activeContextId"])
        resource = next(row for row in gen_document["resources"] if row["id"] == active["projectResourceId"])
        identity = nested_bytes.identify()
        snapshot_asset.update(sha256=identity.sha256, sizeBytes=identity.byte_length)
        resource.update(sha256=identity.sha256, byteLength=identity.byte_length)
        gen_member = ByteSequence.capture(json.dumps(gen_document).encode(), limits.max_expanded_bytes)
        gen_descriptor["sha256"] = gen_member.identify().sha256
        nested_replacements = {snapshot_asset["path"]: nested_bytes, gen_descriptor["path"]: gen_member}
        parent_members = [(row["path"], nested_replacements.get(row["path"]) or project.read_member(row["path"]))
                          for row in parent_manifest["documents"] + parent_manifest["assets"]]
        parent_manifest_bytes = ByteSequence.capture(json.dumps(parent_manifest).encode(), limits.max_expanded_bytes)
        derivative = _write_stored_ostfp(project.score_path, project.read_member("mimetype"), parent_manifest_bytes,
                                        project.score.original, parent_members, limits).copy_bytes()
        unresolved = validate_ostfp(derivative, limits)
        self.assertEqual(unresolved.stage, "generation-context")
        self.assertEqual([(row.member_path, row.pointer, row.keyword) for row in unresolved.diagnostics],
                         [(gen_descriptor["path"], "/contexts/0/projectResourceId", "SDK.UNRESOLVED_RESOURCE")])
        self.assertEqual(unresolved.original.copy_bytes(), derivative)

    def test_manifest_resolves_shared_bytes_with_document_scope(self):
        root = Path(__file__).resolve().parents[3]
        fixed = (root / "reference" / "ostf-5.4.0" / "examples" / "04-portable-dsp.ostfp").read_bytes()
        limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
        baseline = inspect_ostfp(fixed, limits)

        def wrap(value):
            return ByteSequence.capture(json.dumps(value).encode(), limits.max_expanded_bytes)

        manifest = json.loads(baseline.read_member("manifest.json").copy_bytes())
        dsp_binding = next(row for row in manifest["bindings"] if row["resourceKind"] == "dspResource")
        asset = next(row for row in manifest["assets"] if row["id"] == dsp_binding["assetId"])
        core_binding = {**dsp_binding, "resourceKind": "coreResource", "documentPath": baseline.score_path}
        core = json.loads(baseline.score.original.copy_bytes())
        core["resources"].append({"id": core_binding["resourceId"], "kind": "other", "uri": "alternate/location.bin",
                                  "sha256": asset["sha256"]})
        score = wrap(core)
        manifest["score"]["sha256"] = score.identify().sha256
        updated = {}
        production_sha256 = None
        for role in ("productionSession", "dsp"):
            descriptor = next(row for row in manifest["documents"] if row["role"] == role)
            path = descriptor["path"]
            document = json.loads(baseline.read_member(path).copy_bytes())
            document["score"]["sha256"] = manifest["score"]["sha256"]
            if role == "productionSession":
                document["assets"][0]["unknown/key"] = True
                document["assets"].append({"id": "retained-state", "purpose": "other", "uri": "state.bin",
                                           "sha256": "a" * 64, "audioChannels": 1})
            if "productionSha256" in document:
                document["productionSha256"] = production_sha256
            updated[path] = wrap(document)
            descriptor["sha256"] = updated[path].identify().sha256
            if role == "productionSession":
                production_sha256 = descriptor["sha256"]
        members = [(row["path"], updated.get(row["path"]) or baseline.read_member(row["path"]))
                   for row in manifest["documents"] + manifest["assets"]]

        def inspect(*bindings):
            manifest_bytes = wrap({**manifest, "bindings": [*manifest["bindings"], *bindings]})
            output = _write_stored_ostfp(baseline.score_path, baseline.read_member("mimetype"),
                                        manifest_bytes, score, members, limits)
            return inspect_ostfp(output.copy_bytes(), limits)

        project = inspect(core_binding)
        report = validate_ostfp_resource_structure(project.original.copy_bytes(), limits)
        self.assertEqual([(row.member_path, row.pointer, row.keyword) for row in report.diagnostics], [
            ("production.json", "/assets/0/unknown~1key", "additionalProperties"),
            ("production.json", "/assets/1/audioChannels", "not"),
        ])
        for binding in (core_binding, dsp_binding):
            data = project.resolve_resource(binding["documentPath"], binding["resourceKind"], binding["resourceId"])
            self.assertEqual(data.copy_bytes(), baseline.read_member(asset["path"]).copy_bytes())
        with self.assertRaises(SdkError) as duplicate:
            inspect(core_binding, core_binding)
        self.assertEqual(duplicate.exception.diagnostic.code, "SDK.INVALID_MANIFEST")
        self.assertEqual(duplicate.exception.pointer, f"/bindings/{len(manifest['bindings']) + 1}")
        self.assertEqual(duplicate.exception.diagnostic.message,
                         "Binding resource is declared more than once for this document and kind.")
        with self.assertRaisesRegex(SdkError, "disagrees with the packaged asset"):
            inspect({**core_binding, "assetId": "package-source-audio"})

    def test_edition_duplicate_binding_preserves_project_and_reports_target(self):
        limits = OstfpLimits(max_archive_bytes=120000, max_expanded_bytes=120000, max_members=16)
        source = Path(__file__).resolve().parents[3] / "examples/sdk/portable-gain-audio-region.ostfp"
        original = source.read_bytes()
        project = ostf_sdk.inspect_edition_ostfp(original, limits)
        manifest = json.loads(project.read_member("manifest.json").copy_bytes())
        binding = next(row for row in manifest["bindings"] if row["resourceId"] == "recording")
        other_asset = next(row["id"] for row in manifest["assets"] if row["id"] != binding["assetId"])
        members = [(row["path"], project.read_member(row["path"])) for row in manifest["documents"] + manifest["assets"]]
        pointer = f"/bindings/{len(manifest['bindings'])}"

        for asset in (binding["assetId"], other_asset):
            with self.subTest(asset=asset):
                data = json.dumps({**manifest, "bindings": [*manifest["bindings"], {**binding, "assetId": asset}]}).encode()
                archive = _write_stored_ostfp(project.score_path, project.read_member("mimetype"),
                    ByteSequence.capture(data, limits.max_expanded_bytes), project.score.original, members, limits)
                mutant = bytearray(archive.copy_bytes())
                checked = ostf_sdk.validate_edition_ostfp(mutant, limits)
                self.assertIsNone(checked.project)
                self.assertEqual((checked.error.code, checked.error_member_path, checked.error_pointer, checked.error_target_id),
                                 ("SDK.INVALID_MANIFEST", "manifest.json", pointer, "recording"))
                self.assertEqual(checked.error.message, "Binding resource is declared more than once for this document and kind.")
                opening = ostf_sdk.preflight_edition_ostfp(mutant, limits)
                self.assertEqual(opening["findings"], [{
                    "code": "SDK.INVALID_MANIFEST", "memberPath": "manifest.json", "pointer": pointer,
                    "targetId": "recording", "cause": checked.error.message,
                }])
                self.assertEqual(opening["operations"]["read"]["status"], "blocked")
                self.assertEqual(opening["operations"]["preserve"]["status"], "ready")
                self.assertEqual(opening["originalIdentity"], archive.identify().as_dict())
                self.assertEqual(mutant, archive.copy_bytes())
        self.assertIsNone(ostf_sdk.validate_edition_ostfp(original, limits).error_target_id)

    def test_shared_migration_baseline_projection_and_render_adoption(self):
        root = Path(__file__).resolve().parents[3]
        fixture = json.loads((root / "sdk" / "fixtures" / "draft-interop-cases.json").read_text(encoding="utf-8"))
        limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
        examples = root / "reference" / "ostf-5.4.0" / "examples"
        standalone = fixture["standaloneMigration"]
        core_bytes = (examples / (standalone["name"] + ".ostf")).read_bytes()
        draft_core = migrate_core_to_native_draft(core_bytes, limits.max_expanded_bytes)
        self.assertEqual(draft_core.original_identity.as_dict(), standalone["source"])
        self.assertEqual(draft_core.output_identity.as_dict(), standalone["output"])
        baseline_core = project_draft_core_to_baseline(draft_core.output.copy_bytes(), limits.max_expanded_bytes)
        self.assertEqual(baseline_core.output.copy_bytes(), core_bytes)
        for vector in fixture["blockedMigration"]:
            with self.subTest(case=vector["name"]):
                input_bytes = (examples / (vector["name"] + ".ostfp")).read_bytes()
                extraction = extract_ostfp_migration_evidence(input_bytes, limits)
                plan = extraction.plan
                self.assertFalse(plan.eligible)
                self.assertEqual(plan.history_identity.as_dict(), vector["source"])
                self.assertEqual(plan.original.copy_bytes(), input_bytes)
                self.assertEqual([(item.code, item.path) for item in plan.blockers],
                                 [("draft-evidence-reissue-required", vector["path"])])
                self.assertEqual(len(extraction.evidence), 1)
                evidence = extraction.evidence[0]
                project = inspect_ostfp(input_bytes, limits)
                member = project.read_member(vector["path"])
                self.assertEqual(evidence.path, vector["path"])
                self.assertEqual(evidence.identity, member.identify())
                self.assertEqual(evidence.original.copy_bytes(), member.copy_bytes())
                bound = [resource for resource in evidence.resources if resource.binding is not None]
                self.assertEqual(sorted(resource.resource_id for resource in bound), vector["boundResourceIds"])
                for resource in bound:
                    self.assertEqual(resource.identity, resource.binding.original.identify())
                    self.assertEqual(resource.binding.original.copy_bytes(),
                                     project.read_member(resource.binding.asset_path).copy_bytes())
                reissue = plan_ostfp_generation_reissue(input_bytes, limits, limits)
                if vector["name"] == "09-reproducibility":
                    fresh_subject = author_migrated_reproducibility_subject(
                        input_bytes, limits, document_path=vector["path"], claim_id="new-claim", max_document_bytes=4096)
                    subject = verify_draft_evidence(fresh_subject.migration.output.copy_bytes(), limits,
                                                     fresh_subject.evidence.copy_bytes(), 4096)
                    self.assertEqual(subject.binding["assertion"], "unknown")
                    self.assertEqual(subject.binding["id"], "new-claim")
                    self.assertEqual(fresh_subject.historical_document_identity, evidence.identity)
                    self.assertEqual(subject.binding["historicalSource"]["artifact"], vector["source"])
                    self.assertNotIn(vector["path"], subject.project.member_paths)
                    for item in bound:
                        self.assertNotIn(item.binding.asset_path, subject.project.member_paths)
                    history = next(row for row in subject.project.history.entries if row.id == "source")
                    self.assertEqual(subject.project.read_member(history.path).copy_bytes(), input_bytes)
                    restored = restore_draft_migration_source(fresh_subject.migration.output.copy_bytes(), limits, limits)
                    self.assertEqual(restored.output_identity.as_dict(), vector["source"])
                    self.assertEqual(restored.output.copy_bytes(), input_bytes)
                    with TemporaryDirectory() as directory:
                        draft_path = Path(directory) / "draft.ostfp"
                        restored_path = Path(directory) / "restored.ostfp"
                        input_path = Path(directory) / "input.ostfp"
                        input_path.write_bytes(input_bytes)
                        with redirect_stdout(StringIO()) as blocked_plan:
                            self.assertEqual(convert_main(["plan-migration", str(input_path)]), 1)
                        self.assertEqual(json.loads(blocked_plan.getvalue())["blockers"],
                                         [{"code": "draft-evidence-reissue-required", "path": vector["path"]}])
                        with redirect_stdout(StringIO()) as explicit_plan:
                            self.assertEqual(convert_main(["plan-migration", str(input_path), "--reissue-audio-renders",
                                                           "--archive-reproducibility", vector["path"]]), 0)
                        self.assertTrue(json.loads(explicit_plan.getvalue())["reissueAudioRenders"])
                        with redirect_stderr(StringIO()):
                            self.assertEqual(convert_main(["plan-migration", str(input_path),
                                                           "--reissue-audio-renders", "--reissue-audio-renders"]), 2)
                        with redirect_stdout(StringIO()) as staged:
                            self.assertEqual(convert_main(["migrate-draft", str(input_path), str(draft_path),
                                                           "--archive-reproducibility", vector["path"]]), 0)
                        self.assertEqual(json.loads(staged.getvalue())["identity"], fresh_subject.migration.output_identity.as_dict())
                        with redirect_stdout(StringIO()) as audit:
                            self.assertEqual(convert_main(["verify-render-migrations", str(draft_path)]), 1)
                        self.assertEqual(json.loads(audit.getvalue()), {"reportVersion": 1,
                                         "operation": "verify-render-migrations", "status": "absent",
                                         "verified": [], "diagnostics": []})
                        with redirect_stdout(StringIO()) as trace:
                            self.assertEqual(convert_main(["trace-render", str(draft_path), "missing-render", "--max-hops", "1"]), 1)
                        trace_report = json.loads(trace.getvalue())
                        self.assertEqual(trace_report["status"], "incomplete")
                        self.assertEqual(trace_report["diagnostic"]["code"], "SDK.UNRESOLVED_RESOURCE")
                        self.assertEqual(trace_report["hops"], [])
                        args = ["restore-source", str(draft_path), str(restored_path)]
                        with redirect_stdout(StringIO()) as report:
                            self.assertEqual(convert_main(args), 0)
                        self.assertEqual(json.loads(report.getvalue()), {
                            "reportVersion": 1, "operation": "restore-source", "historyId": "source",
                            "identity": vector["source"],
                        })
                        with redirect_stderr(StringIO()) as error:
                            self.assertEqual(convert_main(args), 1)
                        self.assertIn("CLI.OUTPUT_EXISTS", error.getvalue())
                        self.assertEqual(restored_path.read_bytes(), input_bytes)
                    small_history = OstfpLimits(max_archive_bytes=1, max_expanded_bytes=2000000, max_members=100)
                    with self.assertRaises(SdkError) as bounded:
                        restore_draft_migration_source(fresh_subject.migration.output.copy_bytes(), limits, small_history)
                    self.assertEqual(bounded.exception.diagnostic.code, "SDK.RESOURCE_LIMIT")
                    shared = bound[0]

                    def fixture_bytes(value):
                        return ByteSequence.capture(json.dumps(value, separators=(",", ":")).encode(), limits.max_expanded_bytes)

                    shared_score = json.loads(project.score.original.copy_bytes())
                    shared_score["resources"].append({"id": "shared-ref", "kind": "other", "uri": "shared.json",
                                                      "sha256": shared.identity.sha256})
                    score = fixture_bytes(shared_score)
                    manifest = json.loads(project.read_member("manifest.json").copy_bytes())
                    manifest["score"]["sha256"] = score.identify().sha256
                    manifest["bindings"].append({"documentPath": project.score_path, "resourceKind": "coreResource",
                                                 "resourceId": "shared-ref", "assetId": shared.binding.asset_id})
                    document = json.loads(member.copy_bytes())
                    document["score"]["sha256"] = manifest["score"]["sha256"]
                    updated_document = fixture_bytes(document)
                    descriptor = next(row for row in manifest["documents"] if row["path"] == vector["path"])
                    descriptor["sha256"] = updated_document.identify().sha256
                    fixed_paths = {"mimetype", "manifest.json", project.score_path}
                    members = [(path, updated_document if path == vector["path"] else project.read_member(path))
                               for path in project.member_paths if path not in fixed_paths]
                    shared_input = _write_stored_ostfp(project.score_path, project.read_member("mimetype"),
                                                       fixture_bytes(manifest), score, members, limits).copy_bytes()
                    archived = migrate_ostfp_to_native_draft(shared_input, limits, archive_reproducibility_path=vector["path"])
                    active = archived.inspection
                    self.assertEqual(active.resolve_resource(active.score_path, "coreResource", "shared-ref").copy_bytes(),
                                     shared.binding.original.copy_bytes())
                    self.assertNotIn(bound[1].binding.asset_path, active.member_paths)
                    self.assertEqual(restore_draft_migration_source(archived.output.copy_bytes(), limits, limits).output.copy_bytes(),
                                     shared_input)
                self.assertFalse(reissue.plan.eligible)
                self.assertEqual([row.project_resource_id for row in reissue.contexts],
                                 [identifier for identifier in vector["boundResourceIds"] if identifier.startswith("snapshot-")])
                for context in reissue.contexts:
                    self.assertIsNone(context.diagnostic)
                    self.assertEqual(context.snapshot_identity,
                                     next(item.identity for item in bound if item.resource_id == context.project_resource_id))
                if reissue.contexts:
                    small = OstfpLimits(max_archive_bytes=1, max_expanded_bytes=2000000, max_members=100)
                    limited = plan_ostfp_generation_reissue(input_bytes, limits, small)
                    self.assertTrue(all(row.diagnostic.code == "SDK.RESOURCE_LIMIT" for row in limited.contexts))
                    self.assertEqual(reissue.requests[0].request_id, "request-structured-transform")
                    self.assertEqual(reissue.requests[0].base.project_resource_id, "snapshot-current")
                    self.assertIsNone(reissue.requests[0].diagnostic)
                    self.assertEqual(limited.requests[0].diagnostic.code, "SDK.RESOURCE_LIMIT")
                if vector["name"] == "12-generation-candidate":
                    candidate, = reissue.candidates
                    self.assertEqual(candidate.candidate_id, "candidate-structured-transform")
                    self.assertEqual(candidate.request_id, reissue.requests[0].request_id)
                    self.assertIs(candidate.base, reissue.requests[0].base)
                    self.assertEqual(candidate.output.project_resource_id, "snapshot-output")
                    self.assertIsNone(candidate.diagnostic)
                    fresh = author_migrated_generation_context(
                        input_bytes, limits, limits, source_context_id=candidate.output.context_id,
                        context_id="fresh-output", max_document_bytes=4096)
                    self.assertEqual(fresh.migration.plan.history_identity, candidate.output.snapshot_identity)
                    verified = verify_draft_evidence(fresh.migration.output.copy_bytes(), limits,
                                                     fresh.context.copy_bytes(), 4096)
                    self.assertEqual(verified.binding["id"], "fresh-output")
                    self.assertEqual(verified.binding["historicalSource"]["artifact"], candidate.output.snapshot_identity.as_dict())
                    retained = next(item.binding.original for item in bound if item.resource_id == candidate.output.project_resource_id)
                    self.assertEqual(verified.project.read_member(verified.project.history.entries[0].path).copy_bytes(),
                                     retained.copy_bytes())
                    def inspect_lineage(role):
                        return inspect_migrated_generation_lineage(
                            input_bytes, limits, fresh.migration.output.copy_bytes(), limits, fresh.context.copy_bytes(),
                            4096, candidate_id=candidate.candidate_id, context_role=role, snapshot_limits=limits)

                    lineage = inspect_lineage("output")
                    self.assertEqual(lineage["historical"]["packageIdentity"], vector["source"])
                    self.assertEqual(lineage["historical"]["documentIdentity"], evidence.identity.as_dict())
                    self.assertEqual(lineage["historical"]["requestId"], candidate.request_id)
                    self.assertEqual(lineage["fresh"]["contextIdentity"], fresh.context_identity.as_dict())
                    with self.assertRaises(SdkError) as stale_lineage:
                        inspect_lineage("base")
                    self.assertEqual(stale_lineage.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
                    revised = json.loads(verified.project.score.original.copy_bytes())
                    track = revised["tracks"][0]
                    clip = track["clips"][0]
                    note = clip["notes"][0]

                    archive = migrate_ostfp_to_native_draft(input_bytes, limits, archive_generation_path=vector["path"])
                    restored = restore_draft_migration_source(archive.output.copy_bytes(), limits, limits)
                    self.assertEqual(restored.output.copy_bytes(), input_bytes)

                    def author_request(identifier):
                        return author_migrated_generation_request(
                            restored.output.copy_bytes(), limits, fresh.migration.output.copy_bytes(), limits,
                            fresh.context.copy_bytes(),
                            4096, candidate_id=candidate.candidate_id, context_role="output", snapshot_limits=limits,
                            identifier=identifier, track_id=track["id"], start_tick=clip["start"] + note["start"],
                            duration_ticks=note["duration"],
                            instruction="New instruction.")

                    fresh_request = author_request("fresh-request")
                    self.assertEqual(fresh_request.lineage, lineage)
                    request_check = verify_draft_generation_request(
                        fresh.migration.output.copy_bytes(), limits, fresh.context.copy_bytes(),
                        fresh_request.request.copy_bytes(), 4096)
                    self.assertEqual(request_check.binding["instruction"], "New instruction.")
                    self.assertEqual(request_check.binding["baseContext"]["artifact"], fresh.context_identity.as_dict())
                    base = DraftGenerationArtifacts(fresh.migration.output.copy_bytes(), fresh.context.copy_bytes())
                    note["pitch"] += 1
                    with TemporaryDirectory() as directory:
                        capacity = 2000000
                        storage = SqliteEfficientCheckpointStorage(Path(directory) / "checkpoint.sqlite", capacity)
                        try:
                            initialize_draft_adoption(storage, "migrated", base.project, limits, capacity)
                            with self.assertRaises(DraftCandidateReportReissueError) as report_review:
                                author_draft_generation_candidate(base, limits, fresh_request.request.copy_bytes(),
                                    json.dumps(revised).encode(), context_id="fresh-candidate",
                                    outcome_id="fresh-outcome", max_document_bytes=4096)
                            self.assertEqual(report_review.exception.document_path, "expression.json")
                            self.assertEqual(report_review.exception.fields, ("reports",))
                            retained = read_draft_adoption(storage, "migrated", capacity)
                            self.assertEqual(retained.project.copy_bytes(), base.project)
                            self.assertEqual(len(retained.receipts), 0)
                            authored = author_draft_generation_candidate(base, limits, fresh_request.request.copy_bytes(),
                                json.dumps(revised).encode(), context_id="fresh-candidate", outcome_id="fresh-outcome",
                                max_document_bytes=4096, archive_expression_reports=("expression.json",))
                            self.assertEqual(authored.verification["archived_expression_report_paths"], ("expression.json",))
                            self.assertEqual(len(authored.verification["changes"]), 1)
                            output = DraftGenerationArtifacts(authored.candidate.copy_bytes(), authored.context.copy_bytes())
                            accepted_project = inspect_native_ostfp_draft(output.project, limits)
                            history_entry = next(row for row in verified.project.history.entries if row.id == "source")
                            original_history = verified.project.read_member(history_entry.path)
                            self.assertEqual(accepted_project.read_member(history_entry.path).copy_bytes(),
                                             original_history.copy_bytes())
                            historical_project = inspect_ostfp(original_history.copy_bytes(), limits)

                            def read(member):
                                return json.loads(member.copy_bytes())

                            def encode(value):
                                return ByteSequence.capture(json.dumps(value, separators=(",", ":")).encode(),
                                                            limits.max_expanded_bytes)

                            def repack(project, manifest, replacement_path, replacement):
                                fixed = {"mimetype", "manifest.json", project.score_path}
                                members = [(path, replacement if path == replacement_path else project.read_member(path))
                                           for path in project.member_paths if path not in fixed]
                                return _write_stored_ostfp(project.score_path, project.read_member("mimetype"),
                                                            encode(manifest), project.score.original, members, limits)

                            for variant in ("missing", "changed"):
                                expression = read(historical_project.read_member("expression.json"))
                                if variant == "missing":
                                    del expression["reports"]
                                else:
                                    expression["reports"][0]["id"] = "different-report"
                                expression_bytes = encode(expression)
                                baseline_manifest = read(historical_project.read_member("manifest.json"))
                                descriptor = next(row for row in baseline_manifest["documents"] if row["path"] == "expression.json")
                                descriptor["sha256"] = expression_bytes.identify().sha256
                                wrong_history = repack(historical_project, baseline_manifest, "expression.json", expression_bytes)
                                draft_manifest = read(verified.project.read_member("manifest.json"))
                                entry = next(row for row in draft_manifest["history"] if row["id"] == history_entry.id)
                                entry.update(wrong_history.identify().as_dict())
                                wrong_base = repack(verified.project, draft_manifest, history_entry.path, wrong_history).copy_bytes()
                                wrong_context = encode(author_draft_evidence(wrong_base, limits, kind="generation-context",
                                                                            identifier="wrong-history")).copy_bytes()
                                wrong_request = encode(author_draft_generation_request(
                                    wrong_base, limits, wrong_context, 4096, identifier="fresh-request", track_id=track["id"],
                                    start_tick=clip["start"] + note["start"], duration_ticks=note["duration"],
                                    instruction="New instruction.")).copy_bytes()
                                with self.assertRaises(DraftCandidateReportReissueError) as invalid_history:
                                    author_draft_generation_candidate(
                                        DraftGenerationArtifacts(wrong_base, wrong_context), limits, wrong_request,
                                        encode(revised).copy_bytes(), context_id="fresh-candidate", outcome_id="fresh-outcome",
                                        max_document_bytes=4096, archive_expression_reports=("expression.json",))
                                self.assertEqual(invalid_history.exception.document_path, "expression.json", variant)
                            adopted = adopt_draft_generation_candidate(storage, "migrated", capacity, "accept",
                                base, output, limits, fresh_request.request.copy_bytes(), authored.outcome.copy_bytes(), 4096)
                            self.assertEqual(adopted["state"], "adopted")
                            self.assertEqual(read_draft_adoption(storage, "migrated", capacity).project.copy_bytes(), output.project)
                            followup = encode(author_draft_generation_request(
                                output.project, limits, output.context, 4096, identifier="followup-request", track_id=track["id"],
                                start_tick=clip["start"] + note["start"], duration_ticks=note["duration"],
                                instruction="New instruction."))
                            note["pitch"] += 1
                            second = author_draft_generation_candidate(
                                output, limits, followup.copy_bytes(), encode(revised).copy_bytes(), context_id="followup-context",
                                outcome_id="followup-outcome", max_document_bytes=4096)
                            self.assertEqual(second.verification["archived_expression_report_paths"], ())
                            second_project = inspect_native_ostfp_draft(second.candidate.copy_bytes(), limits)
                            self.assertEqual(second_project.read_member(history_entry.path).copy_bytes(),
                                             original_history.copy_bytes())
                        finally:
                            storage.close()
                    with self.assertRaises(SdkError) as duplicate_request:
                        author_request(candidate.request_id)
                    self.assertEqual(duplicate_request.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
                    with self.assertRaises(SdkError) as duplicate_context:
                        author_migrated_generation_context(
                            input_bytes, limits, limits, source_context_id=candidate.output.context_id,
                            context_id=candidate.output.context_id, max_document_bytes=4096)
                    self.assertEqual(duplicate_context.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
                else:
                    self.assertEqual(reissue.candidates, ())
                with self.assertRaises(SdkError) as blocked:
                    migrate_ostfp_to_native_draft(input_bytes, limits)
                self.assertEqual(blocked.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        for vector in fixture["migration"]:
            with self.subTest(case=vector["name"]):
                source = (root / "reference" / "ostf-5.4.0" / "examples" / (vector["name"] + ".ostfp")).read_bytes()
                result = migrate_ostfp_to_native_draft(source, limits)
                self.assertEqual(result.plan.history_identity.as_dict(), vector["source"])
                self.assertEqual(result.output_identity.as_dict(), vector["output"])
                entry = result.inspection.history.entries[0]
                self.assertEqual(result.inspection.read_member(entry.path).copy_bytes(), source)
                projection = project_draft_ostfp_to_baseline(result.output.copy_bytes(), limits)
                self.assertEqual(projection.output_identity.as_dict(), vector["projection"]["identity"])
                self.assertEqual(projection.omitted_history_ids, tuple(vector["projection"]["omittedHistoryIds"]))
                self.assertEqual(projection.original.copy_bytes(), result.output.copy_bytes())
                baseline = inspect_ostfp(source, limits)
                manifest = json.loads(baseline.read_member("manifest.json").copy_bytes())
                for asset in manifest["assets"]:
                    self.assertEqual(projection.inspection.read_member(asset["path"]).copy_bytes(),
                                     baseline.read_member(asset["path"]).copy_bytes())

        vector = fixture["replacement"]
        expected = vector["expected"]
        base, output = (DraftGenerationArtifacts(b64decode(vector[key]["project"], validate=True),
                                                b64decode(vector[key]["context"], validate=True))
                        for key in ("base", "output"))
        projection = project_draft_ostfp_to_baseline(output.project, limits)
        self.assertEqual(projection.output_identity.as_dict(), vector["projection"]["identity"])
        replay = verify_baseline_audio_render_projection(projection.output.copy_bytes(), limits,
            vector["projection"]["renderId"], output.project, limits)
        self.assertEqual(replay.source_render_id, vector["projection"]["sourceRenderId"])
        request = b64decode(vector["request"], validate=True)
        outcome = b64decode(vector["outcome"], validate=True)
        cap = 65536
        with TemporaryDirectory() as directory:
            storage = SqliteEfficientCheckpointStorage(Path(directory) / "interop.sqlite", cap)
            try:
                self.assertEqual(initialize_draft_adoption(storage, "interop", base.project, limits, cap).state, "saved")

                def adopt(identifier):
                    return adopt_draft_render_replacement_candidate(
                        storage, "interop", cap, identifier, base, output, limits, request, outcome, 4096,
                        expected["previousRenderId"], expected["replacementRenderId"],
                    )

                saved = adopt("interop.accept")
                self.assertEqual(saved["state"], "adopted")
                self.assertEqual(saved["receipt"], {"id": "interop.accept", "base": expected["base"],
                    "candidate": expected["candidate"], "outcome": expected["outcome"],
                    "renderReplacement": {key: expected[key] for key in ("previousRenderId", "replacementRenderId")}})
                self.assertTrue(adopt("interop.accept")["replayed"])
                self.assertEqual(adopt("interop.stale")["state"], "conflict")
                self.assertEqual(read_draft_adoption(storage, "interop", cap).project.copy_bytes(), output.project)
            finally:
                storage.close()

    def test_draft_generation_shared_scope_and_freshness(self):
        fixtures = Path(__file__).resolve().parents[2] / "fixtures"
        cases = json.loads((fixtures / "draft-generation-scope-cases.json").read_text(encoding="utf-8"))
        core = json.loads((fixtures / "lite-collapse-cases.json").read_text(encoding="utf-8"))["core"]
        core["version"] = "6.0.0-draft.1"
        limits = OstfpLimits(max_archive_bytes=65536, max_members=16, max_expanded_bytes=65536)

        def encode(value):
            return json.dumps(value, separators=(",", ":")).encode("utf-8")

        def capture(value):
            return ByteSequence.capture(value, limits.max_expanded_bytes)

        score = capture(encode(core))
        mime = capture(b"application/vnd.ostf-project+zip")

        def project(title, score_member=score, notes=None, asset_byte=None, external_assets=None):
            manifest = {"packageFormat": "OSTFP", "packageVersion": "2.0.0-draft.1", "projectId": "scope",
                        "title": title, "documents": [], "assets": [], "bindings": [],
                        "score": {"path": "score.json", "format": "OSTF", "version": "6.0.0-draft.1",
                                  "sha256": score_member.identify().sha256}}
            if external_assets is not None:
                manifest["externalAssets"] = external_assets
            trailing = []
            if notes is not None:
                data = capture(asset_byte.encode("ascii"))
                identity = data.identify()
                asset = {"id": "settings", "purpose": "other", "uri": "settings.bin",
                         "mediaType": "application/octet-stream", **identity.as_dict()}
                production = capture(encode({"profile": "OSTF-Production-Session", "profileVersion": "0.8.0-draft.1",
                    "score": {"formatVersion": "6.0.0-draft.1", "sha256": manifest["score"]["sha256"]},
                    "notes": notes, "assets": [asset],
                    "channels": [{"id": "master", "kind": "master", "audioChannels": 2, "gainDb": 0,
                                  "pan": 0, "mute": False, "solo": False, "soloSafe": False, "deviceIds": []}]}))
                manifest["documents"].append({"id": "mix", "path": "production.json", "role": "productionSession",
                    "family": "OSTF-Production-Session", "version": "0.8.0-draft.1", "sha256": production.identify().sha256})
                manifest["assets"].append({"id": "settings", "path": "settings.bin", "purpose": "other",
                    "mediaType": "application/octet-stream", "sha256": identity.sha256, "sizeBytes": identity.byte_length})
                manifest["bindings"].append({"documentPath": "production.json", "resourceKind": "productionAsset",
                    "resourceId": "settings", "assetId": "settings"})
                trailing.extend([("production.json", production), ("settings.bin", data)])
            return _write_stored_ostfp("score.json", mime, capture(encode(manifest)), score_member, trailing, limits).copy_bytes()

        base = project("Base")
        output = project("Result")
        context = encode(author_draft_evidence(base, limits, identifier="base", kind="generation-context"))
        output_context = encode(author_draft_evidence(output, limits, identifier="result", kind="generation-context"))

        def author(start, duration):
            return author_draft_generation_request(base, limits, context, 4096, identifier="request",
                                                   track_id=core["tracks"][0]["id"], start_tick=start,
                                                   duration_ticks=duration, instruction="Propose melody")

        for case in cases["author"]:
            with self.subTest(case=case["name"]):
                if case["code"] is None:
                    scope = author(case["startTick"], case["durationTicks"])["scope"]
                    self.assertEqual(scope["startTick"] + scope["durationTicks"], 9007199254740991)
                else:
                    with self.assertRaises(SdkError) as failure:
                        author(case["startTick"], case["durationTicks"])
                    self.assertEqual(failure.exception.diagnostic.code, case["code"])
        request = author(0, 480)
        request_bytes = encode(request)
        for case in cases["request"]:
            with self.subTest(case=case["name"]):
                malformed = encode({**request, "scope": {**request["scope"], "startTick": case["startTick"]}})
                with self.assertRaises(SdkError) as failure:
                    verify_draft_generation_request(base, limits, context, malformed, 4096)
                self.assertEqual(failure.exception.diagnostic.code, case["code"])
        before, after = DraftGenerationArtifacts(base, context), DraftGenerationArtifacts(output, output_context)
        open_project = project("Open", external_assets=[{
            "id": "remote", "uri": "https://example.invalid/asset", "purpose": "other",
            "onMissing": "warn", "authorizationRequired": True,
        }])
        open_context = encode(author_draft_evidence(open_project, limits, identifier="open", kind="generation-context"))
        verified_open = verify_draft_evidence(open_project, limits, open_context, 4096)
        self.assertEqual(verified_open.project.unresolved_external_asset_ids, ("remote",))
        with self.assertRaises(SdkError) as request_failure:
            author_draft_generation_request(open_project, limits, open_context, 4096, identifier="request",
                                            track_id=core["tracks"][0]["id"], start_tick=0,
                                            duration_ticks=480, instruction="Propose melody")
        self.assertEqual(request_failure.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        with self.assertRaises(SdkError) as outcome_failure:
            author_draft_generation_outcome(before, DraftGenerationArtifacts(open_project, open_context),
                                            limits, request_bytes, 4096, "outcome.open")
        self.assertEqual(outcome_failure.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        outcome = author_draft_generation_outcome(before, after, limits, request_bytes, 4096, "outcome")
        unresolved_output = DraftGenerationArtifacts(open_project, open_context)
        unresolved_outcome = encode({**outcome, "outputContext": {
            "id": "open", "artifact": ByteSequence.capture(open_context, 4096).identify().as_dict(),
        }})
        with TemporaryDirectory() as directory:
            checkpoint_limit = 131072
            storage = SqliteEfficientCheckpointStorage(Path(directory) / "closure.sqlite", checkpoint_limit)
            try:
                initialize_draft_adoption(storage, "current", base, limits, checkpoint_limit)
                original = read_draft_adoption(storage, "current", checkpoint_limit)
                with self.assertRaises(SdkError) as regular:
                    adopt_draft_generation_candidate(storage, "current", checkpoint_limit, "reject.unresolved",
                        before, unresolved_output, limits, request_bytes, unresolved_outcome, 4096)
                self.assertEqual(regular.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
                with self.assertRaises(SdkError) as render:
                    adopt_draft_render_replacement_candidate(storage, "current", checkpoint_limit, "reject.render",
                        before, unresolved_output, limits, request_bytes, unresolved_outcome, 4096, "render.old", "render.new")
                self.assertEqual(render.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
                stored = read_draft_adoption(storage, "current", checkpoint_limit)
                self.assertEqual(stored.revision, original.revision)
                self.assertEqual(stored.project.copy_bytes(), original.project.copy_bytes())
                self.assertEqual(stored.receipts, original.receipts)
            finally:
                storage.close()
        for case in cases["outcome"]:
            with self.subTest(case=case["name"]):
                supplied = request_bytes + case["requestSuffix"].encode("ascii")
                if case["code"] is None:
                    verified = verify_draft_generation_outcome(before, after, limits, supplied, encode(outcome), 4096)
                    self.assertEqual(verified.binding, outcome)
                else:
                    with self.assertRaises(SdkError) as failure:
                        verify_draft_generation_outcome(before, after, limits, supplied, encode(outcome), 4096)
                    self.assertEqual(failure.exception.diagnostic.code, case["code"])

        new_core = deepcopy(core)
        new_core["tracks"][0]["clips"][0]["notes"][0]["pitch"] = 62
        changed_score = capture(encode(new_core))
        scope_base = project("Scope", score, "Retained", "A")
        scope_context = encode(author_draft_evidence(scope_base, limits, identifier="scope.base", kind="generation-context"))
        original = DraftGenerationArtifacts(scope_base, scope_context)
        for case in cases["package"]:
            with self.subTest(case=case["name"]):
                result = project("Scope", changed_score, case["productionNotes"], case["assetByte"])
                result_context = encode(author_draft_evidence(result, limits, identifier="scope.result", kind="generation-context"))
                candidate = DraftGenerationArtifacts(result, result_context)
                request = encode(author_draft_generation_request(scope_base, limits, scope_context, 4096,
                    identifier="scope.request", track_id=core["tracks"][0]["id"], start_tick=case["startTick"],
                    duration_ticks=case["durationTicks"], instruction="Propose melody"))
                outcome = encode(author_draft_generation_outcome(original, candidate, limits, request, 4096, "scope.outcome"))
                if case["code"] is None:
                    accepted = verify_draft_generation_package_scope(original, candidate, limits, request, outcome, 4096)
                    self.assertEqual(accepted["rebound"], ("production.json",))
                    self.assertEqual(accepted["changes"][0]["action"], "update")
                    authored = author_draft_generation_candidate(original, limits, request, changed_score.copy_bytes(),
                        context_id="writer.result", outcome_id="writer.outcome", max_document_bytes=4096)
                    self.assertEqual(authored.verification["rebound"], ("production.json",))
                    self.assertEqual(authored.verification["changes"], accepted["changes"])
                    artifacts = DraftGenerationArtifacts(authored.candidate.copy_bytes(), authored.context.copy_bytes())
                    with TemporaryDirectory() as directory:
                        checkpoint_limit = 131072
                        storage = SqliteEfficientCheckpointStorage(Path(directory) / "draft.sqlite", checkpoint_limit)
                        try:
                            initialize_draft_adoption(storage, "current", scope_base, limits, checkpoint_limit)
                            def adopt(identifier):
                                return adopt_draft_generation_candidate(storage, "current", checkpoint_limit, identifier,
                                    original, artifacts, limits, request, authored.outcome.copy_bytes(), 4096)

                            self.assertFalse(adopt("adoption.1")["replayed"])
                            self.assertTrue(adopt("adoption.1")["replayed"])
                            self.assertEqual(adopt("adoption.stale")["state"], "conflict")
                            stored = read_draft_adoption(storage, "current", checkpoint_limit)
                            self.assertEqual(stored.project.copy_bytes(), authored.candidate.copy_bytes())
                            self.assertEqual(len(stored.receipts), 1)
                        finally:
                            storage.close()
                else:
                    with self.assertRaises(SdkError) as failure:
                        verify_draft_generation_package_scope(original, candidate, limits, request, outcome, 4096)
                    self.assertEqual(failure.exception.diagnostic.code, case["code"])

    def test_draft_migration_preserves_authored_expression_reports(self):
        fixture = Path(__file__).resolve().parents[3] / "reference" / "ostf-5.4.0" / "examples" / "03-musical-expression.ostfp"
        source = fixture.read_bytes()
        limits = OstfpLimits(max_archive_bytes=65536, max_members=16, max_expanded_bytes=65536)
        baseline = inspect_ostfp(source, limits)
        moved = migrate_ostfp_to_native_draft(source, limits).inspection
        before = json.loads(baseline.read_member("expression.json").copy_bytes())
        after = json.loads(moved.read_member("expression.json").copy_bytes())
        self.assertEqual(after["reports"], before["reports"])
        self.assertEqual(after["interpretations"], before["interpretations"])
        self.assertEqual(after["score"]["sha256"], moved.score.original.identify().sha256)

    def test_describe_sdk_capabilities(self):
        from ostf_sdk import SDK_VERSION, describe_capabilities

        original = describe_capabilities()
        profile = inspect_implementation_profile(original, 32768)
        self.assertEqual(profile["implementationVersion"], SDK_VERSION)
        claim = next(c for c in profile["claims"] if c["id"] == "standalone-lite-conversion")
        self.assertEqual(claim["featureIds"], ("lite.expand", "lite.collapse"))
        self.assertEqual(claim["moduleVersion"], "1.0.0")
        self.assertEqual(claim["basis"], "self-declared")
        for version, expected in [("5.4.0", "unknown"), ("6.0.0", "unsupported")]:
            requirement = {"module": "lite", "action": "convert", "family": "OSTF", "version": version}
            result = check_implementation_offer(original, 32768, "standalone-lite", {"requirements": [requirement]})
            self.assertEqual(result["status"], expected)
        self.assertEqual(original, describe_capabilities())
        expected = (
            ("core-song-metadata-to-lite", "lite", "convert", "OSTF", ("5.4.0",)),
            ("project-song-metadata-to-lite", "lite", "convert", "OSTFP", ("1.4.0",)),
            ("expression-source", "expression", "read", "OSTF-Musical-Expression", ("1.0.0", "1.1.0")),
            ("expression-velocity", "expression", "render", "OSTF-Musical-Expression", ("1.0.0", "1.1.0")),
            ("serial-dsp", "portable-dsp", "render", "OSTF-Portable-DSP", ("1.0.0", "1.1.0")),
            ("serial-dsp-hard-clip", "portable-dsp", "render", "OSTF-Portable-DSP", ("1.0.0", "1.1.0")),
            ("serial-dsp-tanh", "portable-dsp", "render", "OSTF-Portable-DSP", ("1.0.0", "1.1.0")),
            ("serial-dsp-biquad", "portable-dsp", "render", "OSTF-Portable-DSP", ("1.0.0", "1.1.0")),
            ("serial-dsp-inline-fir", "portable-dsp", "render", "OSTF-Portable-DSP", ("1.0.0", "1.1.0")),
            ("serial-dsp-resource-fir", "portable-dsp", "render", "OSTF-Portable-DSP", ("1.0.0", "1.1.0")),
            ("serial-dsp-pcm16-fir", "portable-dsp", "render", "OSTF-Portable-DSP", ("1.0.0", "1.1.0")),
            ("serial-dsp-pcm24-fir", "portable-dsp", "render", "OSTF-Portable-DSP", ("1.0.0", "1.1.0")),
            ("serial-dsp-pcm32-fir", "portable-dsp", "render", "OSTF-Portable-DSP", ("1.0.0", "1.1.0")),
            ("serial-dsp-float32-fir", "portable-dsp", "render", "OSTF-Portable-DSP", ("1.0.0", "1.1.0")),
            ("serial-dsp-pcm8-fir", "portable-dsp", "render", "OSTF-Portable-DSP", ("1.0.0", "1.1.0")),
            ("serial-dsp-zero-lookahead-limiter", "portable-dsp", "render", "OSTF-Portable-DSP", ("1.0.0", "1.1.0")),
            ("serial-dsp-lookahead-limiter", "portable-dsp", "render", "OSTF-Portable-DSP", ("1.0.0", "1.1.0")),
            ("serial-dsp-internal-detector-compressor", "portable-dsp", "render", "OSTF-Portable-DSP", ("1.0.0", "1.1.0")),
            ("wave-pcm-comparison", "reproducibility", "read", "OSTF-Reproducibility", ("1.0.0",)),
            ("observed-equality", "reproducibility", "write", "OSTF-Reproducibility", ("1.0.0",)),
        )
        for identifier, module, action, family, versions in expected:
            claim = next(c for c in profile["claims"] if c["id"] == identifier)
            self.assertEqual(claim["families"], (dict(family=family, versions=versions),))
            self.assertEqual(claim["actions"], (action,))
            self.assertEqual(claim["scope"], "bounded")
            self.assertTrue(claim["limitations"])
            requirement = dict(module=module, family=family, version=versions[-1], action=action)
            self.assertEqual(check_implementation_offer(original, 32768, identifier, dict(requirements=[requirement]))["status"], "unknown")
            self.assertEqual(check_implementation_offer(original, 32768, identifier, dict(requirements=[{**requirement, "action":"generate"}]))["status"], "unsupported")

    def test_selects_only_one_coherent_offer(self):
        from ostf_sdk import check_implementation_offer, select_offer

        source = (Path(__file__).resolve().parents[3] / "examples/sdk/implementation-offers.json").read_bytes()
        collapse = {"module": "lite", "family": "OSTF-Lite", "version": "1.0.0", "action": "convert",
                    "featureIds": ["lite.collapse"]}

        def select(*requirements):
            return select_offer(source, 16384, {"requirements": list(requirements)})

        result = select(collapse)
        self.assertEqual(result["selectedOfferId"], "local-converter")
        self.assertEqual([row["status"] for row in result["assessments"]], ["unknown", "unavailable", "declared-match"])
        self.assertEqual(result["assessments"][0]["findings"][-1], {
            "status": "unknown", "code": "feature-not-declared", "path": "/request/requirements/0/featureIds/0",
        })
        self.assertEqual(result["assessments"][1]["findings"][0], {
            "status": "unavailable", "code": "dependency-declared-unavailable", "path": "/dependencies/remote-engine",
            "targetId": "remote-engine", "profilePointer": "/dependencies/0/availability",
        })
        relocated = json.loads(source)
        remote = {**relocated["dependencies"][0], "availability": "unknown"}
        relocated["dependencies"] = [{**remote, "id": "unused-engine", "availability": "available"}, remote]
        remote_check = check_implementation_offer(json.dumps(relocated).encode(), 16384, "remote-converter",
                                                  {"requirements": [collapse]})
        self.assertEqual(remote_check["findings"][0], {
            "status": "unknown", "code": "dependency-availability-unknown", "path": "/dependencies/remote-engine",
            "targetId": "remote-engine", "profilePointer": "/dependencies/1/availability",
        })
        self.assertEqual(result["original"].copy_bytes(), source)
        read = {"module": "basic", "family": "OSTF", "version": "5.4.0", "action": "read"}
        self.assertEqual(select(read)["selectedOfferId"], "viewer")
        self.assertIsNone(select(read, collapse)["selectedOfferId"])
        different_module = select({**read, "moduleVersion": "2.0.0"})
        self.assertEqual(different_module["assessments"][-1]["findings"][0]["code"], "module-version-not-in-offer")
        private = select({**collapse, "featureIds": ["org.example.velocity"]})
        self.assertIsNone(private["selectedOfferId"])
        self.assertEqual(private["assessments"][2]["findings"][0]["code"], "feature-semantics-unchecked")
        with self.assertRaises(SdkError) as error:
            select({**collapse, "featureIds": ["x", "x"]})
        self.assertEqual(error.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")

    def test_implementation_profile_inspects_local_declarations(self):
        path = Path(__file__).resolve().parents[3] / "reference" / "ostf-5.4.0" / "examples" / "07-implementation-profile.json"
        original = path.read_bytes()
        parsed = inspect_implementation_profile(original, 16384)
        self.assertEqual(parsed["original"].copy_bytes(), original)
        self.assertEqual(parsed["claims"][0]["basis"], "authored-fixture")
        self.assertEqual(parsed["claims"][0]["actions"], ("read", "preserve"))
        self.assertEqual(parsed["offers"][0]["claimIds"], (parsed["claims"][0]["id"],))
        requirement = {"module": "basic", "family": "OSTF", "version": "5.4.0", "action": "read"}

        def check_offer(requirements, **limits):
            return check_implementation_offer(original, 16384, "basic-reader-offer",
                                              {"requirements": requirements, "limits": limits})

        self.assertEqual(check_offer([requirement], maxProjectBytes=100)["status"], "declared-match")
        self.assertEqual(check_offer([requirement, {**requirement, "action": "write"}])["status"], "unsupported")
        self.assertEqual(check_offer([{**requirement, "version": "5.3.0"}])["findings"][0]["code"], "claim-not-in-offer")
        self.assertEqual(check_offer([requirement], maxProjectBytes=10485761)["findings"][0]["code"], "limit-not-met")
        self.assertEqual(check_offer([requirement], sampleRatesHz=[48000])["status"], "unknown")
        value = json.loads(original)

        def inspect():
            return inspect_implementation_profile(json.dumps(value).encode(), 16384)

        offer, claim = value["offers"][0], value["claims"][0]
        offer["claimIds"] = ["missing"]
        with self.assertRaises(SdkError) as unresolved:
            inspect()
        self.assertEqual(unresolved.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        offer["claimIds"] = [claim["id"]]
        claim["families"][0]["versions"] = ["5.x"]
        with self.assertRaises(SdkError) as version_range:
            inspect()
        self.assertEqual(version_range.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
        claim["families"][0]["versions"] = ["5.4.0"]
        claim["scope"] = "bounded"
        with self.assertRaises(SdkError) as missing_limitation:
            inspect()
        self.assertEqual(missing_limitation.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
        claim["limitations"] = ["Only the selected Score family."]
        claim["basis"] = "reported-observation"
        claim["evidence"] = [{
            "document": {"sha256": "a" * 64, "byteLength": 1, "mediaType": "application/json"},
            "recordId": "observation", "recordType": "claim",
        }]
        with self.assertRaises(SdkError) as missing_observation:
            inspect()
        self.assertEqual(missing_observation.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
        claim["evidence"][0]["recordType"] = "observation"
        self.assertEqual(inspect()["claims"][0]["evidenceRecordTypes"], ("observation",))
        claim["limits"] = {"maxFrames": 100, "sampleRatesHz": [96000, 44100, 48000], "audioChannels": [1]}
        value["claims"].append({**claim, "id": "second", "limits": {
            "maxFrames": 80, "sampleRatesHz": [48000, 96000], "audioChannels": [2],
        }})
        offer["claimIds"].append("second")
        offer["limits"] = {"maxFrames": 90, "sampleRatesHz": [44100, 48000]}
        value["offers"].append({"id": "independent", "claimIds": ["second"], "dependencyIds": []})
        value["dependencies"] = [{"id": "engine", "kind": "engine", "identifier": "fixture-engine", "availability": "unavailable"}]
        claim["dependencyIds"] = ["engine"]
        offer["dependencyIds"] = ["engine"]
        combined, independent = inspect()["offers"]
        self.assertEqual(combined["effectiveLimits"], {"maxFrames": 80, "sampleRatesHz": (48000,), "audioChannels": ()})
        self.assertEqual(combined["emptyLimitIntersections"], ("audioChannels",))
        self.assertEqual(independent["effectiveLimits"], {"maxFrames": 80, "sampleRatesHz": (48000, 96000), "audioChannels": (2,)})
        self.assertEqual(independent["emptyLimitIntersections"], ())
        self.assertEqual([(row["id"], row["availability"]) for row in combined["requiredDependencies"]],
                         [("engine", "unavailable")])
        self.assertEqual(independent["requiredDependencies"], ())
        bounded = check_implementation_offer(json.dumps(value).encode(), 16384, "independent",
                                             {"requirements": [requirement], "limits": {"sampleRatesHz": [48000]}})
        self.assertEqual(bounded["findings"][0]["code"], "bounded-claim-scope")
        combined_result = check_implementation_offer(json.dumps(value).encode(), 16384, offer["id"],
                                                     {"requirements": [requirement]})
        self.assertEqual(combined_result["status"], "unsupported")
        self.assertIn("dependency-declared-unavailable", [item["code"] for item in combined_result["findings"]])
        claim["actions"] = [*claim["actions"], "write"]
        isolated = check_implementation_offer(json.dumps(value).encode(), 16384, "independent",
                                              {"requirements": [{**requirement, "action": "write"}]})
        self.assertEqual(isolated["findings"][0]["code"], "claim-not-in-offer")
        claim["limits"]["audioChannels"] = [2]
        blocked = check_implementation_offer(json.dumps(value).encode(), 16384, offer["id"], {"requirements": [requirement]})
        self.assertEqual(blocked["status"], "unavailable")
        value["claims"][1].update(module="generative", actions=["generate"])
        generation = check_implementation_offer(json.dumps(value).encode(), 16384, "independent",
            {"requirements": [{**requirement, "module": "generative", "action": "generate"}]})
        self.assertIn("generation-offer-unresolved", [item["code"] for item in generation["findings"]])
        for limits in ({"audioChannels": [2, 2]}, {"sampleRatesHz": [768001]}, {"maxFrames": 0},
                       {"maxFrames": True}, {"audioChannels": []}, {"undeclared": 1}):
            offer["limits"] = limits
            with self.assertRaises(SdkError) as invalid_limits:
                inspect()
            self.assertEqual(invalid_limits.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")

    def test_reproducibility_graph_independent_cycles(self):
        fixture_path = Path(__file__).resolve().parents[2] / "fixtures" / "reproducibility-cycles.json"
        fixture = json.loads(fixture_path.read_bytes())
        rows = fixture["dependencies"].items()
        for role in ("resources", "processes"):
            report = {"profile": "OSTF-Reproducibility", "profileVersion": "1.0.0", "resources": []}
            if role == "resources":
                report["resources"] = [dict(id=key, dependencies=deps) for key, deps in rows]
            else:
                report["environments"] = [{"id": "env", "software": [{"id": "tool"}]}]
                report["processes"] = [dict(id=key, dependsOnProcessIds=deps, environmentId="env",
                                            softwareId="tool", inputResourceIds=[], outputResourceIds=[])
                                       for key, deps in rows]
            encoded = json.dumps(report).encode()
            complete = validate_reproducibility_graph(encoded, 65536, 2)
            self.assertFalse(complete["truncated"])
            self.assertEqual(len(complete["findings"]), 2)
            for finding, component in zip(complete["findings"], fixture["components"]):
                ids = sorted(key for key in fixture["dependencies"] if json.dumps(key) in finding["message"])
                self.assertEqual(ids, component)
            limited = validate_reproducibility_graph(encoded, 65536, 1)
            self.assertEqual(limited["findings"], complete["findings"][:1])
            self.assertTrue(limited["truncated"])
        resources = [dict(id=f"row-{i}", dependencies=[f"row-{min(i + 1, 11999)}"]) for i in range(12000)]
        large = json.dumps({"profile": "OSTF-Reproducibility", "profileVersion": "1.0.0",
                            "resources": resources}).encode()
        result = validate_reproducibility_graph(large, 2000000, 1)
        self.assertEqual(len(result["findings"]), 1)
        self.assertIn('"row-11999"', result["findings"][0]["message"])
        self.assertFalse(result["truncated"])

    def test_implementation_profile_evidence_resolves_exact_report_records(self):
        root = Path(__file__).resolve().parents[3] / "reference" / "ostf-5.4.0" / "examples"
        profile = json.loads((root / "07-implementation-profile.json").read_bytes())
        project = inspect_ostfp((root / "09-reproducibility.ostfp").read_bytes(),
                               OstfpLimits(max_archive_bytes=262144, max_expanded_bytes=262144, max_members=30))
        report = project.read_member("reproducibility.json").copy_bytes()
        claim = profile["claims"][0]
        limits = OstfpLimits(max_archive_bytes=262144, max_expanded_bytes=262144, max_members=30)
        valid_graph = validate_ostfp(project.original.copy_bytes(), limits)
        self.assertIsNone(valid_graph.error)
        self.assertEqual(valid_graph.diagnostics, ())
        broken_graph = json.loads(report)
        broken_graph["observations"][0]["claimId"] = "missing-claim"
        broken_graph["observations"][0]["environmentId"] = "missing-environment"
        member = ByteSequence.capture(json.dumps(broken_graph).encode(), limits.max_expanded_bytes)
        manifest = json.loads(project.read_member("manifest.json").copy_bytes())
        descriptor = next(row for row in manifest["documents"] if row["role"] == "reproducibility")
        descriptor["sha256"] = member.identify().sha256
        members = [(row["path"], member if row["path"] == descriptor["path"] else project.read_member(row["path"]))
                   for row in manifest["documents"] + manifest["assets"]]
        broken_zip = _write_stored_ostfp(project.score_path, project.read_member("mimetype"),
                                       ByteSequence.capture(json.dumps(manifest).encode(), limits.max_expanded_bytes),
                                       project.score.original, members, limits).copy_bytes()
        rejected = validate_ostfp(broken_zip, limits)
        self.assertEqual(rejected.stage, "reproducibility-graph")
        self.assertEqual(rejected.diagnostics[0].member_path, descriptor["path"])
        self.assertEqual(tuple(item.pointer for item in rejected.diagnostics),
                         ("/observations/0/claimId", "/observations/0/environmentId"))
        capped = validate_reproducibility_graph(member.copy_bytes(), limits.max_expanded_bytes, 1)
        self.assertEqual(tuple(item["pointer"] for item in capped["findings"]), ("/observations/0/claimId",))
        self.assertTrue(capped["truncated"])
        self.assertFalse(validate_reproducibility_graph(member.copy_bytes(), limits.max_expanded_bytes, 2)["truncated"])
        self.assertEqual(rejected.error.code, "SDK.UNRESOLVED_RESOURCE")
        self.assertEqual(rejected.original.copy_bytes(), broken_zip)
        cyclic_graph = json.loads(report)
        for i in range(33):
            key = f"loop-{i}"
            cyclic_graph["resources"].append({**cyclic_graph["resources"][0], "id": key, "dependencies": [key]})
        cyclic_member = ByteSequence.capture(json.dumps(cyclic_graph).encode(), limits.max_expanded_bytes)
        descriptor["sha256"] = cyclic_member.identify().sha256
        cyclic_zip = _write_stored_ostfp(project.score_path, project.read_member("mimetype"),
            ByteSequence.capture(json.dumps(manifest).encode(), limits.max_expanded_bytes), project.score.original,
            [(path, cyclic_member if path == descriptor["path"] else member) for path, member in members], limits).copy_bytes()
        cyclic_result = validate_ostfp(cyclic_zip, limits)
        self.assertEqual(cyclic_result.stage, "reproducibility-graph")
        self.assertEqual(len(cyclic_result.diagnostics), 33)
        self.assertEqual(cyclic_result.diagnostics[-1].keyword, "SDK.RESOURCE_LIMIT")
        with self.assertRaises(SdkError) as strict_rejection:
            inspect_ostfp(cyclic_zip, limits)
        self.assertEqual(strict_rejection.exception.diagnostic.code, "SDK.INVALID_MANIFEST")
        external_graph = json.loads(report)
        for i in range(33):
            external_graph["resources"].append({**external_graph["resources"][0], "id": f"retained-{i}",
                                                "uri": f"evidence/retained-{i}.json"})
        external_member = ByteSequence.capture(json.dumps(external_graph).encode(), limits.max_expanded_bytes)
        descriptor["sha256"] = external_member.identify().sha256
        external_zip = _write_stored_ostfp(project.score_path, project.read_member("mimetype"),
            ByteSequence.capture(json.dumps(manifest).encode(), limits.max_expanded_bytes), project.score.original,
            [(path, external_member if path == descriptor["path"] else member) for path, member in members], limits).copy_bytes()
        external_result = validate_ostfp(external_zip, limits)
        self.assertIsNone(external_result.error)
        self.assertEqual(external_result.diagnostics, ())
        self.assertEqual(len(external_result.unbound_evidence), 32)
        self.assertTrue(external_result.unbound_evidence_truncated)
        self.assertEqual(external_result.unbound_evidence[0].resource_id, "retained-0")

        def reference(report_bytes, record_type, record_id):
            identity = ByteSequence.capture(report_bytes, 65536).identify()
            return {"document": {**identity.as_dict(), "mediaType": "application/json"},
                    "recordType": record_type, "recordId": record_id}

        def inspect(report_bytes, index=0):
            return inspect_implementation_profile_evidence(json.dumps(profile).encode(), 16384,
                                                           claim["id"], index, report_bytes, 65536)

        claim["basis"] = "reported-observation"
        claim["evidence"] = [reference(report, "observation", "expected-retention"), reference(report, "claim", "retain-a")]
        observation = inspect(report)
        self.assertEqual((observation["status"], observation["basis"], observation["observedStatus"], observation["linkedClaimId"]),
                         ("observation-reference", "authored-fixture", "not-run", "retain-a"))
        self.assertEqual(observation["report"].copy_bytes(), report)
        self.assertEqual(inspect(report, 1)["status"], "claim-reference")
        with self.assertRaises(SdkError) as stale:
            inspect(report + b"\n")
        self.assertEqual(stale.exception.diagnostic.code, "SDK.STALE_ARTIFACT")

        same_length = bytearray(report)
        same_length[0] ^= 1
        with self.assertRaises(SdkError) as stale_digest:
            inspect(same_length)
        self.assertEqual(stale_digest.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
        claim["evidence"][0]["recordId"] = "retain-a"
        with self.assertRaises(SdkError) as missing:
            inspect(report)
        self.assertEqual(missing.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        forged = json.loads(report)
        forged["observations"][0]["status"] = "met"
        forged_bytes = json.dumps(forged).encode()
        claim["evidence"][0] = reference(forged_bytes, "observation", "expected-retention")
        with self.assertRaises(SdkError) as forged_fixture:
            inspect(forged_bytes)
        self.assertEqual(forged_fixture.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
        opaque = b"external report"
        claim["evidence"][0] = reference(opaque, "external-report", "opaque-id")
        self.assertEqual(inspect(opaque)["status"], "artifact-only")
        supplied = {key: project.read_member(f"resources/{key}.json").copy_bytes() for key in ("reference-a", "reference-b")}

        def verify(report_bytes, resources=supplied, budget=65536):
            return verify_implementation_observation_bindings(json.dumps(profile).encode(), 16384, claim["id"], 0,
                                                               report_bytes, 65536, resources, 65536, budget)

        claim["evidence"][0] = reference(report, "observation", "expected-retention")
        with self.assertRaises(SdkError) as fixture_only:
            verify(report)
        self.assertEqual(fixture_only.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        executed = json.loads(report)
        record = executed["observations"][0]
        record.pop("expectedOutcome", None)
        record.update(basis="execution", status="met", observer="binding-test", observedAt="2026-11-28T00:00:00Z",
                      environmentId=executed["environments"][0]["id"], evidenceResourceIds=["reference-b"])
        executed["claims"][0]["reference"] = {"resourceId": "reference-b"}
        executed_bytes = json.dumps(executed).encode()
        claim["evidence"][0] = reference(executed_bytes, "observation", "expected-retention")
        bindings = verify(executed_bytes)
        scoped_graph = json.loads(executed_bytes)
        base_resource = next(row for row in scoped_graph["resources"] if row["id"] == "reference-a")
        base_resource["dependencies"] = ["needed-state"]
        scoped_graph["resources"].extend({**base_resource, "id": key, "dependencies": []}
                                         for key in ("needed-state", "unrelated"))
        scoped_member = ByteSequence.capture(json.dumps(scoped_graph).encode(), limits.max_expanded_bytes)
        descriptor["sha256"] = scoped_member.identify().sha256
        scoped_zip = _write_stored_ostfp(project.score_path, project.read_member("mimetype"),
            ByteSequence.capture(json.dumps(manifest).encode(), limits.max_expanded_bytes), project.score.original,
            [(path, scoped_member if path == descriptor["path"] else data) for path, data in members], limits)
        scoped_project = inspect_ostfp(scoped_zip.copy_bytes(), limits)
        claim["evidence"][0] = reference(scoped_member.copy_bytes(), "observation", "expected-retention")
        args = (json.dumps(profile).encode(), 16384, claim["id"], 0, scoped_project, descriptor["path"], 65536)
        availability = inspect_packaged_observation_availability(*args)
        self.assertEqual(availability["resources"], (
            {"resourceId": "reference-a", "status": "bound"}, {"resourceId": "reference-b", "status": "bound"},
            {"resourceId": "needed-state", "status": "unbound"},
        ))
        direct = inspect_packaged_observation_availability(*args, include_dependencies=False)
        self.assertEqual(direct["resources"], availability["resources"][:2])
        with self.assertRaises(SdkError) as missing_packaged:
            recompute_packaged_observation(*args, 65536, 65536)
        self.assertEqual(missing_packaged.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        with self.assertRaises(SdkError) as bounded_packaged:
            recompute_packaged_observation(*args, 65536, 25, include_dependencies=False)
        self.assertEqual(bounded_packaged.exception.diagnostic.code, "SDK.RESOURCE_LIMIT")
        packaged_comparison = recompute_packaged_observation(*args, 65536, 65536, include_dependencies=False)
        self.assertEqual(packaged_comparison["computedStatus"], "unmet")
        self.assertEqual([row["resourceId"] for row in packaged_comparison["bindings"]], ["reference-a", "reference-b"])
        state_bytes = supplied["reference-a"]
        combined_limit = len(state_bytes) * 2 + len(supplied["reference-b"])
        combined = recompute_packaged_observation(*args, 65536, combined_limit,
                                                   external_resources={"needed-state": state_bytes})
        self.assertEqual(combined["computedStatus"], packaged_comparison["computedStatus"])
        self.assertEqual(combined["externallySuppliedResourceIds"], ("needed-state",))
        for resource_map, budget, code in (
            ({"needed-state": state_bytes}, combined_limit - 1, "SDK.RESOURCE_LIMIT"),
            ({"needed-state": bytes(len(state_bytes))}, combined_limit, "SDK.STALE_ARTIFACT"),
            ({"reference-a": state_bytes}, combined_limit, "SDK.INVALID_ARGUMENT"),
            ({"unrelated": state_bytes}, combined_limit, "SDK.INVALID_ARGUMENT"),
        ):
            with self.assertRaises(SdkError) as rejected_external:
                recompute_packaged_observation(*args, 65536, budget, external_resources=resource_map)
            self.assertEqual(rejected_external.exception.diagnostic.code, code)
        claim["evidence"][0] = reference(executed_bytes, "observation", "expected-retention")
        self.assertEqual(bindings["observedStatus"], "met")
        self.assertEqual([row["resourceId"] for row in bindings["bindings"]], ["reference-a", "reference-b"])
        self.assertEqual(bindings["bindings"][1]["original"].copy_bytes(), supplied["reference-b"])
        for resources, budget, code in (
            ({"reference-a": supplied["reference-a"]}, 65536, "SDK.UNRESOLVED_RESOURCE"),
            ({**supplied, "reference-b": bytes(byte ^ 1 for byte in supplied["reference-b"])}, 65536, "SDK.STALE_ARTIFACT"),
            (supplied, 25, "SDK.RESOURCE_LIMIT"),
        ):
            with self.assertRaises(SdkError) as resource_failure:
                verify(executed_bytes, resources, budget)
            self.assertEqual(resource_failure.exception.diagnostic.code, code)

        def recompute(document, resources=supplied):
            encoded = json.dumps(document).encode()
            claim["evidence"][0] = reference(encoded, "observation", "expected-retention")
            return recompute_implementation_observation_equality(json.dumps(profile).encode(), 16384, claim["id"], 0,
                                                                encoded, 65536, resources, 65536, 65536)

        byte_comparison = recompute(executed)
        self.assertEqual((byte_comparison["observedStatus"], byte_comparison["computedStatus"]), ("met", "unmet"))
        self.assertFalse(byte_comparison["matchesReportedStatus"])
        self.assertEqual(byte_comparison["measurementConsistency"], {"status": "missing"})
        reported = {"metric": "bytes-equal", "unit": "boolean", "value": False}
        for measurements, expected in (
            ([reported], {"status": "match", "reportedValue": False}),
            ([{**reported, "value": True}], {"status": "mismatch", "reportedValue": True}),
            ([{**reported, "unit": "bytes"}], {"status": "invalid"}),
            ([{**reported, "value": 0}], {"status": "invalid"}),
            ([{**reported, "metric": "json-value-equal"}], {"status": "missing"}),
            ([reported, reported], {"status": "ambiguous"}),
            ([], {"status": "invalid"}),
        ):
            record["measurements"] = measurements
            comparison = recompute(executed)
            self.assertEqual(comparison["measurementConsistency"], expected)
            self.assertFalse(comparison["matchesReportedStatus"])
        del record["measurements"]
        target = executed["claims"][0]
        byte_selector = {"kind": "byte-range", "range": {"offset": 0, "length": 1}}
        target["subject"]["selector"] = target["reference"]["selector"] = byte_selector
        self.assertEqual(recompute(executed)["computedStatus"], "met")
        target["criterion"]["kind"] = "json-value-equal"
        del target["subject"]["selector"]
        del target["reference"]["selector"]
        self.assertEqual(recompute(executed)["computedStatus"], "met")
        target["subject"]["selector"] = {"kind": "json-pointer", "pointer": "/tempo"}
        target["reference"]["selector"] = {"kind": "json-pointer", "pointer": "/tempo"}
        self.assertTrue(recompute(executed)["matchesReportedStatus"])
        target["reference"]["selector"]["pointer"] = "/missing"
        with self.assertRaises(SdkError) as absent_value:
            recompute(executed)
        self.assertEqual(absent_value.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        local_resources = {"reference-a": b'{"records":[{"id":"row","value":120}]}',
                           "reference-b": b'{"records":[{"value":120.0,"id":"row"}]}'}
        for resource in executed["resources"]:
            resource.update(ByteSequence.capture(local_resources[resource["id"]], 65536).identify().as_dict())
        target["subject"]["selector"] = target["reference"]["selector"] = {
            "kind": "local-id", "collectionPointer": "/records", "id": "row",
        }
        self.assertEqual(recompute(executed, local_resources)["computedStatus"], "met")
        for raw, code in (
            (b'{"records":[{"id":"row"},{"id":"row"}]}', "SDK.UNRESOLVED_RESOURCE"),
            (b'{"records":[{"id":"row","value":120.000000000000000001}]}', "SDK.NUMBER_RANGE"),
            (b'{"records":[{"id":"row","value":"\\ud800"}]}', "SDK.INVALID_JSON"),
        ):
            local_resources["reference-b"] = raw
            descriptor = next(row for row in executed["resources"] if row["id"] == "reference-b")
            descriptor.update(ByteSequence.capture(raw, 65536).identify().as_dict())
            with self.assertRaises(SdkError) as rejected_operand:
                recompute(executed, local_resources)
            self.assertEqual(rejected_operand.exception.diagnostic.code, code)
        target["criterion"]["kind"] = "bytes-equal"
        del target["reference"]
        del target["subject"]["selector"]
        self.assertEqual(recompute(executed, local_resources)["computedStatus"], "met")

        fixture_path = Path(__file__).resolve().parents[2] / "fixtures" / "pcm-observation-comparison.json"
        pcm = json.loads(fixture_path.read_bytes())
        rate, channels = pcm["sampleRateHz"], pcm["audioChannels"]

        def wave(samples, rate=rate, channels=channels, bits=16):
            width = bits // 8
            data = b"".join(value.to_bytes(width, "little", signed=True) for value in samples)
            alignment = channels * width
            padding = bytes(len(data) % 2)
            header = struct.pack("<4sI4s4sIHHIIHH4sI", b"RIFF", 36 + len(data) + len(padding), b"WAVE", b"fmt ", 16, 1,
                                 channels, rate, rate * alignment, alignment, bits, b"data", len(data))
            return header + data + padding

        audio = {"reference-a": wave(pcm["subjectSamples"]), "reference-b": wave(pcm["referenceSamples"])}
        for resource in executed["resources"]:
            resource.update(ByteSequence.capture(audio[resource["id"]], 65536).identify().as_dict())
            resource.update(mediaType="audio/wav", decodedAudio={
                "sampleRateHz": rate, "audioChannels": channels, "frameCount": 2,
                "sampleConvention": "normalized-linear-amplitude", "decoderDescription": PCM_WAVE_S16LE_DECODER,
            })
        target["reference"] = {"resourceId": "reference-b"}
        target["criterion"] = {"kind": "pcm-max-absolute-error", "alignment": "none", "tolerance": 0.5}

        def compare_pcm(max_frames=2, document=executed, resources=audio):
            encoded = json.dumps(document).encode()
            claim["evidence"][0] = reference(encoded, "observation", "expected-retention")
            return recompute_implementation_observation_pcm(json.dumps(profile).encode(), 16384, claim["id"], 0,
                                                           encoded, 65536, resources, 65536, 65536, max_frames)

        depths = json.loads(fixture_path.with_name("pcm-depth-comparison.json").read_bytes())
        for case in depths["cases"]:
            document = json.loads(json.dumps(executed))
            resources = {}
            for role, resource_id in (("subject", "reference-a"), ("reference", "reference-b")):
                bits, samples = case[role + "Bits"], case[role]
                source = wave(samples, depths["sampleRateHz"], case["channels"], bits)
                resources[resource_id] = source
                descriptor = next(row for row in document["resources"] if row["id"] == resource_id)
                descriptor.update(ByteSequence.capture(source, 65536).identify().as_dict())
                declared_bits = case.get("declaredSubjectBits", bits) if role == "subject" else bits
                descriptor["decodedAudio"].update(audioChannels=case["channels"], frameCount=len(samples) // case["channels"],
                                                  decoderDescription=f"ostf-sdk-riff-wave-s{declared_bits}le-v1")
            for kind in ("pcm-max-absolute-error", "pcm-root-mean-square-error"):
                criterion = dict(kind=kind, alignment="none", tolerance=case.get("tolerance", 0))
                if "window" in case:
                    criterion["window"] = case["window"]
                document["claims"][0]["criterion"] = criterion
                frames = len(case["subject"]) // case["channels"]
                if "error" in case:
                    with self.assertRaises(SdkError, msg=case["name"]) as rejected_depth:
                        compare_pcm(frames, document, resources)
                    self.assertEqual(rejected_depth.exception.diagnostic.code, case["error"], case["name"])
                else:
                    result = compare_pcm(frames, document, resources)
                    steps = case["maxIn24BitSteps"] if kind == "pcm-max-absolute-error" else case["rmsIn24BitSteps"]
                    self.assertEqual(result["computedValue"], steps / 8388608, case["name"])
                    self.assertEqual(result["computedStatus"], "met" if steps / 8388608 <= criterion["tolerance"] else "unmet", case["name"])
                    self.assertEqual(result["comparedFrames"], case.get("window", {}).get("frameCount", frames))
        peak = compare_pcm()
        self.assertEqual((peak["computedValue"], peak["computedStatus"]), (pcm["expectedMaximum"], "met"))
        mixed = pcm["mixedPackage"]
        local_id, external_id = mixed["localResourceId"], mixed["externalResourceId"]
        pcm_manifest = json.loads(project.read_member("manifest.json").copy_bytes())
        pcm_report = ByteSequence.capture(json.dumps(executed).encode(), 65536)
        pcm_descriptor = next(row for row in pcm_manifest["documents"] if row["role"] == "reproducibility")
        pcm_descriptor["sha256"] = pcm_report.identify().sha256
        evidence_bindings = {row["resourceId"]: row for row in pcm_manifest["bindings"]
                             if row["resourceKind"] == "reproducibilityResource"}
        external_binding = evidence_bindings[external_id]
        pcm_manifest["bindings"].remove(external_binding)
        pcm_manifest["assets"] = [row for row in pcm_manifest["assets"] if row["id"] != external_binding["assetId"]]
        local_asset = next(row for row in pcm_manifest["assets"] if row["id"] == evidence_bindings[local_id]["assetId"])
        local_wave = ByteSequence.capture(audio[local_id], 65536)
        local_asset.update(sha256=local_wave.identify().sha256, sizeBytes=local_wave.byte_length, mediaType="audio/wav")
        replaced = {local_asset["path"]: local_wave, pcm_descriptor["path"]: pcm_report}
        pcm_members = [(row["path"], replaced[row["path"]] if row["path"] in replaced else project.read_member(row["path"]))
                       for row in pcm_manifest["documents"] + pcm_manifest["assets"]]
        mixed_zip = _write_stored_ostfp(project.score_path, project.read_member("mimetype"),
            ByteSequence.capture(json.dumps(pcm_manifest).encode(), limits.max_expanded_bytes), project.score.original,
            pcm_members, limits)
        mixed_project = inspect_ostfp(mixed_zip.copy_bytes(), limits)
        claim["evidence"][0] = reference(pcm_report.copy_bytes(), "observation", "expected-retention")
        mixed_args = (json.dumps(profile).encode(), 16384, claim["id"], 0, mixed_project, pcm_descriptor["path"], 65536, 65536)
        external_wave = audio[external_id]
        mixed_options = {external_id: external_wave}
        budget, frames = mixed["totalByteLength"], mixed["frameCount"]
        mixed_peak = recompute_packaged_observation(*mixed_args, budget, frames, external_resources=mixed_options)
        self.assertEqual((mixed_peak["computedValue"], mixed_peak["comparedFrames"]), (pcm["expectedMaximum"], frames))
        self.assertEqual(tuple(row["resourceId"] for row in mixed_peak["bindings"]), (local_id, external_id))
        self.assertEqual(mixed_peak["externallySuppliedResourceIds"], (external_id,))
        modified = external_wave[:-1] + bytes([external_wave[-1] ^ 1])
        for available, byte_limit, frame_limit, code in (
            ({}, budget, frames, "SDK.UNRESOLVED_RESOURCE"),
            (mixed_options, budget - 1, frames, "SDK.RESOURCE_LIMIT"),
            (mixed_options, budget, frames - 1, "SDK.RESOURCE_LIMIT"),
            ({external_id: modified}, budget, frames, "SDK.STALE_ARTIFACT"),
        ):
            with self.assertRaises(SdkError) as rejected_pcm:
                recompute_packaged_observation(*mixed_args, byte_limit, frame_limit, external_resources=available)
            self.assertEqual(rejected_pcm.exception.diagnostic.code, code)
        offset = mixed["offsetRms"]
        offset_wave = wave(offset["referenceSamples"])
        offset_report = json.loads(pcm_report.copy_bytes())
        offset_claim = offset_report["claims"][0]
        metric = "pcm-root-mean-square-error"
        offset_claim["criterion"] = dict(kind=metric, alignment="none", tolerance=offset["tolerance"])
        offset_claim["subject"]["selector"] = dict(kind="audio-frames", window=offset["subjectWindow"])
        offset_claim["reference"]["selector"] = dict(kind="audio-frames", window=offset["referenceWindow"])
        external_row = next(row for row in offset_report["resources"] if row["id"] == external_id)
        external_row.update(ByteSequence.capture(offset_wave, 65536).identify().as_dict())
        offset_report["observations"][0]["measurements"] = [
            dict(metric=metric, unit="normalized-linear-amplitude", value=offset["expectedRms"],
                 comparedFrames=offset["subjectWindow"]["frameCount"], comparedChannels=channels)
        ]
        offset_member = ByteSequence.capture(json.dumps(offset_report).encode(), 65536)
        pcm_descriptor["sha256"] = offset_member.identify().sha256
        offset_zip = _write_stored_ostfp(project.score_path, project.read_member("mimetype"),
            ByteSequence.capture(json.dumps(pcm_manifest).encode(), limits.max_expanded_bytes), project.score.original,
            [(path, offset_member if path == pcm_descriptor["path"] else data) for path, data in pcm_members], limits)
        offset_project = inspect_ostfp(offset_zip.copy_bytes(), limits)
        claim["evidence"][0] = reference(offset_member.copy_bytes(), "observation", "expected-retention")
        offset_args = (json.dumps(profile).encode(), 16384, claim["id"], 0, offset_project,
                       pcm_descriptor["path"], 65536, 65536)
        offset_result = recompute_packaged_observation(*offset_args, budget, 1, external_resources={external_id: offset_wave})
        self.assertEqual((offset_result["computedValue"], offset_result["computedStatus"], offset_result["comparedFrames"]),
                         (offset["expectedRms"], "met", 1))
        self.assertEqual(offset_result["measurementConsistency"]["status"], "match")
        with self.assertRaises(SdkError) as bounded_offset:
            recompute_packaged_observation(*offset_args, budget - 1, 1, external_resources={external_id: offset_wave})
        self.assertEqual(bounded_offset.exception.diagnostic.code, "SDK.RESOURCE_LIMIT")
        audit_project = None

        def recompute_variant(external_bytes, byte_limit=budget, **evidence):
            nonlocal audit_project
            rejected_member = ByteSequence.capture(json.dumps(offset_report).encode(), 65536)
            pcm_descriptor["sha256"] = rejected_member.identify().sha256
            rejected_zip = _write_stored_ostfp(project.score_path, project.read_member("mimetype"),
                ByteSequence.capture(json.dumps(pcm_manifest).encode(), limits.max_expanded_bytes), project.score.original,
                [(path, rejected_member if path == pcm_descriptor["path"] else data) for path, data in pcm_members], limits)
            rejected_project = inspect_ostfp(rejected_zip.copy_bytes(), limits)
            audit_project = rejected_project
            claim["evidence"][0] = reference(rejected_member.copy_bytes(), "observation", "expected-retention")
            options = {"external_resources": {external_id: external_bytes}, **evidence}
            return recompute_packaged_observation(json.dumps(profile).encode(), 16384, claim["id"], 0, rejected_project,
                pcm_descriptor["path"], 65536, 65536, byte_limit, 2, **options)

        for invalid_window in offset["invalidReferenceWindows"]:
            offset_claim["reference"]["selector"]["window"] = invalid_window["window"]
            with self.assertRaises(SdkError) as rejected_window:
                recompute_variant(offset_wave)
            self.assertEqual(rejected_window.exception.diagnostic.code, invalid_window["code"])
            self.assertEqual(rejected_window.exception.pointer, invalid_window.get("pointer"))
            self.assertEqual(isinstance(rejected_window.exception, PcmComparisonUnavailableError), "mismatch" in invalid_window)
            self.assertEqual(getattr(rejected_window.exception, "mismatch", None), invalid_window.get("mismatch"))
        offset_claim["reference"]["selector"]["window"] = offset["referenceWindow"]
        local_row = next(row for row in offset_report["resources"] if row["id"] == local_id)
        offset_report["resources"].append({**local_row, "id": "extra-audit-resource"})
        for incompatible in offset["incompatibleReferences"]:
            data = wave(incompatible["samples"], incompatible["sampleRateHz"], incompatible["audioChannels"])
            external_row.update(ByteSequence.capture(data, 65536).identify().as_dict())
            external_row["decodedAudio"].update(sampleRateHz=incompatible["sampleRateHz"],
                                                audioChannels=incompatible["audioChannels"])
            with self.assertRaises(PcmComparisonUnavailableError) as incompatible_format:
                recompute_variant(data)
            self.assertEqual(incompatible_format.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
            self.assertEqual(str(incompatible_format.exception), incompatible["message"])
            failure = incompatible_format.exception
            self.assertEqual(failure.mismatch, incompatible["mismatch"])
            self.assertEqual(failure.externally_supplied_resource_ids, (external_id,))
            self.assertEqual(failure.verified_evidence["bindings"][1]["original"].copy_bytes(), data)
            self.assertEqual(failure.verified_evidence["observedStatus"], "met")
            self.assertNotIn("computedStatus", failure.verified_evidence)
            audit = json.loads(json.dumps(failure.to_audit_record()))
            self.assertEqual((audit["kind"], audit["comparison"], audit["observationId"]),
                             ("ostf-sdk-pcm-comparison-audit", "unavailable", "expected-retention"))
            self.assertEqual(audit["reportIdentity"], failure.verified_evidence["reportIdentity"].as_dict())
            self.assertEqual(audit["verifiedResources"],
                             [dict(resourceId=row["resourceId"], identity=row["identity"].as_dict())
                              for row in failure.verified_evidence["bindings"]])
            self.assertEqual(audit["externallySuppliedResourceIds"], [external_id])
            self.assertEqual(audit["reportedStatus"], "met")
            self.assertNotIn("computedValue", audit)
            audit_report = failure.verified_evidence["report"].copy_bytes()
            audit_inputs = {local_id: audio[local_id], external_id: data}
            rechecked = verify_pcm_audit_record(audit, audit_report, 65536, audit_inputs, 65536, budget)
            self.assertEqual(rechecked["scope"], "pcm-audit-listed-identities")
            self.assertEqual([dict(resourceId=row["resourceId"], identity=row["identity"].as_dict())
                              for row in rechecked["verifiedResources"]], audit["verifiedResources"])
            def check_scope(entry, **options):
                return verify_pcm_audit_scope(entry, json.dumps(profile).encode(), 16384, claim["id"], 0,
                    audit_report, 65536, audit_inputs, 65536, 65536, **options)

            scoped_audit = check_scope(audit)
            self.assertEqual(scoped_audit["scope"], "pcm-audit-selected-identities")
            self.assertEqual(scoped_audit["evidenceScope"], dict(includeDependencies=True, includeProcessResources=False,
                                                               includeObservationEnvironmentResources=False))
            self.assertEqual(scoped_audit["evidenceScope"], audit["evidenceScope"])
            legacy_audit = {key: value for key, value in audit.items() if key != "evidenceScope"}
            self.assertEqual(check_scope(legacy_audit, include_dependencies=True)["scope"], scoped_audit["scope"])
            with self.assertRaises(SdkError) as conflicting_scope:
                check_scope(audit, include_dependencies=False)
            self.assertEqual(conflicting_scope.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
            with self.assertRaises(SdkError) as invalid_scope:
                check_scope({**audit, "evidenceScope": {**audit["evidenceScope"], "includeDependencies": 1}})
            self.assertEqual(invalid_scope.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
            incomplete = {**audit, "verifiedResources": audit["verifiedResources"][:1]}
            self.assertEqual(len(verify_pcm_audit_record(incomplete, audit_report, 65536, audit_inputs, 65536,
                                                        65536)["verifiedResources"]), 1)
            with self.assertRaises(SdkError) as incomplete_audit:
                check_scope(incomplete)
            self.assertEqual(incomplete_audit.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
            audit_inputs["extra-audit-resource"] = audio[local_id]
            extra = {**audit["verifiedResources"][0], "resourceId": "extra-audit-resource"}
            with self.assertRaises(SdkError) as extra_audit:
                check_scope({**audit, "verifiedResources": [*audit["verifiedResources"], extra]})
            self.assertEqual(extra_audit.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
            with self.assertRaises(SdkError) as stale_audit:
                verify_pcm_audit_record({**audit, "reportedStatus": "unmet"}, audit_report, 65536, audit_inputs, 65536, budget)
            self.assertEqual(stale_audit.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
            del audit_inputs[external_id]
            with self.assertRaises(SdkError) as missing_audit:
                verify_pcm_audit_record(audit, audit_report, 65536, audit_inputs, 65536, budget)
            self.assertEqual(missing_audit.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        audit_fixture = mixed["auditScope"]
        pcm_observation = offset_report["observations"][0]
        observed_environment = next(row for row in offset_report["environments"] if row["id"] == pcm_observation["environmentId"])
        observed_environment["configurationResourceIds"] = [audit_fixture["environmentResourceId"]]
        process_environment = {**observed_environment, "id": "audit-processing-env", "configurationResourceIds": []}
        offset_report["environments"].append(process_environment)
        offset_report["processes"] = [dict(id="audit-comparison-step", kind="comparison", recordKind="recipe", limitations=[],
            environmentId=process_environment["id"], softwareId=process_environment["software"][0]["id"],
            inputResourceIds=[local_id], outputResourceIds=[], parameterResourceId=audit_fixture["processResourceId"])]
        pcm_observation["processId"] = "audit-comparison-step"
        external_scope_bytes = {key: payload.encode() for key, payload in audit_fixture["payloads"].items()}
        for resource_id, data in external_scope_bytes.items():
            resource = {"id": resource_id, "kind": "state", "uri": f"evidence/{resource_id}.json",
                        "mediaType": "application/json", **ByteSequence.capture(data, 65536).identify().as_dict()}
            if resource_id == audit_fixture["processResourceId"]:
                resource["dependencies"] = [audit_fixture["dependencyResourceId"]]
            offset_report["resources"].append(resource)
        incompatible = offset["incompatibleReferences"][1]
        reference_wave = wave(incompatible["samples"], incompatible["sampleRateHz"], incompatible["audioChannels"])
        external_scope_bytes[external_id] = reference_wave
        with self.assertRaises(PcmComparisonUnavailableError) as scoped_failure:
            recompute_variant(reference_wave, 65536, include_dependencies=True, include_process_resources=True,
                              include_observation_environment_resources=True, external_resources=external_scope_bytes)
        persisted = json.loads(json.dumps(scoped_failure.exception.to_audit_record()))
        persisted_report = scoped_failure.exception.verified_evidence["report"].copy_bytes()
        audit_inputs = {**external_scope_bytes, local_id: audio[local_id]}

        def verify_persisted(audit):
            return verify_pcm_audit_scope(audit, json.dumps(profile).encode(), 16384, claim["id"], 0,
                                          persisted_report, 65536, audit_inputs, 65536, 65536)

        verified_scope = verify_persisted(persisted)
        self.assertEqual(verified_scope["evidenceScope"], dict(includeDependencies=True, includeProcessResources=True,
                                                              includeObservationEnvironmentResources=True))
        self.assertEqual({row["resourceId"] for row in verified_scope["verifiedResources"]}, set(audit_inputs))
        origins = verify_packaged_pcm_audit_origins(persisted, audit_project, pcm_descriptor["path"], 65536)
        self.assertEqual(origins["scope"], "pcm-audit-package-origins")
        self.assertEqual(origins["packageIdentity"], audit_project.original.identify())
        self.assertEqual(origins["packageIdentity"].as_dict(), persisted["packageIdentity"])

        def verify_from_package(audit, external, byte_limit=65536, package=audit_project):
            return verify_packaged_pcm_audit(audit, json.dumps(profile).encode(), 16384, claim["id"], 0, package,
                pcm_descriptor["path"], 65536, 65536, byte_limit, external_resources=external)

        unified = verify_from_package(persisted, external_scope_bytes)
        self.assertEqual(unified["scope"], "pcm-audit-package-evidence")
        self.assertEqual(unified["origins"], origins)
        self.assertEqual(unified["verifiedResources"], verified_scope["verifiedResources"])
        from ostf_sdk.validate_cli import main as validate_cli_main

        with TemporaryDirectory() as directory:
            root_path = Path(directory)
            audit_path, profile_path, package_path = (root_path / name for name in
                                                      ("audit.json", "profile.json", "evidence.ostfp"))
            audit_path.write_text(json.dumps(persisted), encoding="utf-8")
            profile_path.write_text(json.dumps(profile), encoding="utf-8")
            package_path.write_bytes(audit_project.original.copy_bytes())
            cli_args = ["--pcm-audit", str(audit_path), str(profile_path), claim["id"], "0",
                        str(package_path), pcm_descriptor["path"]]
            external_pairs = []
            for key, data in external_scope_bytes.items():
                path = root_path / f"{key}.bin"
                path.write_bytes(data)
                external_pairs.extend((key, str(path)))
            with redirect_stdout(StringIO()) as passed:
                self.assertEqual(validate_cli_main(cli_args + external_pairs), 0, passed.getvalue())
            self.assertEqual(json.loads(passed.getvalue())["auditVerification"],
                             json.loads(json.dumps(unified, default=lambda value: value.as_dict())))
            matrix_path = Path(__file__).resolve().parents[2] / "fixtures" / "pcm-audit-cli-cases.json"
            matrix = json.loads(matrix_path.read_bytes())
            max_file, oversized = root_path / "at-limit.bin", root_path / "over-limit.bin"
            for path, size in ((max_file, matrix["perFileBytes"]), (oversized, matrix["perFileBytes"] + 1)):
                with path.open("wb") as stream:
                    stream.truncate(size)
            modified = bytearray(external_scope_bytes[external_pairs[0]])
            modified[0] ^= 1
            changed = root_path / "modified.bin"
            changed.write_bytes(modified)
            over_total = []
            for i in range(matrix["aggregateBytes"] // matrix["perFileBytes"]):
                over_total.extend((f"limit-{i}", str(max_file)))
            variants = {
                "missing-evidence": external_pairs[2:],
                "modified-evidence": [external_pairs[0], str(changed), *external_pairs[2:]],
                "missing-file": [external_pairs[0], str(root_path / "missing.bin"), *external_pairs[2:]],
                "duplicate-id": [*external_pairs, *external_pairs[:2]],
                "per-file-limit": [external_pairs[0], str(oversized)],
                "aggregate-limit": [*over_total, *external_pairs[:2]],
            }
            for case in matrix["cases"]:
                with self.subTest(case=case["id"]), redirect_stdout(StringIO()) as cli_output:
                    self.assertEqual(validate_cli_main(cli_args + variants[case["id"]]), case["exitCode"])
                    diagnostic = json.loads(cli_output.getvalue())
                    self.assertEqual((diagnostic["stage"], diagnostic["error"]["code"]), (case["stage"], case["code"]))
                    self.assertNotIn("auditVerification", diagnostic)
            legacy_path = root_path / "legacy-audit.json"
            legacy_record = {key: value for key, value in persisted.items() if key != "evidenceScope"}
            legacy_path.write_text(json.dumps(legacy_record), encoding="utf-8")
            legacy_args = ["--pcm-audit", str(legacy_path), *cli_args[2:], *external_pairs]
            with redirect_stdout(StringIO()) as legacy_without_scope:
                self.assertEqual(validate_cli_main(legacy_args), 1)
            self.assertEqual(json.loads(legacy_without_scope.getvalue())["error"]["code"], "SDK.INVALID_STRUCTURE")
            with redirect_stdout(StringIO()) as legacy_scoped:
                cli_scoped = ["--pcm-audit", "--scope", "dependencies,process,environment", *legacy_args[1:]]
                self.assertEqual(validate_cli_main(cli_scoped), 0, legacy_scoped.getvalue())
            self.assertEqual(json.loads(legacy_scoped.getvalue())["auditVerification"],
                             json.loads(passed.getvalue())["auditVerification"])
            with redirect_stdout(StringIO()) as conflict:
                self.assertEqual(validate_cli_main(["--pcm-audit", "--scope", "direct", *cli_args[1:], *external_pairs]), 1)
            self.assertEqual(json.loads(conflict.getvalue())["error"]["code"], "SDK.INVALID_ARGUMENT")
            with redirect_stderr(StringIO()):
                self.assertEqual(validate_cli_main(["--pcm-audit", "--scope", "process,process", *cli_args[1:]]), 2)
        omitted = audit_fixture["dependencyResourceId"]
        incomplete_audit = {**persisted,
            "verifiedResources": [row for row in persisted["verifiedResources"] if row["resourceId"] != omitted],
            "externallySuppliedResourceIds": [key for key in persisted["externallySuppliedResourceIds"] if key != omitted]}
        verify_packaged_pcm_audit_origins(incomplete_audit, audit_project, pcm_descriptor["path"], 65536)
        for entry, external, byte_limit, code in (
            (persisted, {key: value for key, value in external_scope_bytes.items() if key != external_id},
             65536, "SDK.UNRESOLVED_RESOURCE"),
            (persisted, external_scope_bytes, 1, "SDK.RESOURCE_LIMIT"),
            (persisted, {**external_scope_bytes, external_id: bytes(len(reference_wave))}, 65536, "SDK.STALE_ARTIFACT"),
            (incomplete_audit, {key: value for key, value in external_scope_bytes.items() if key != omitted},
             65536, "SDK.UNRESOLVED_RESOURCE"),
        ):
            with self.assertRaises(SdkError) as invalid_packaged_audit:
                verify_from_package(entry, external, byte_limit)
            self.assertEqual(invalid_packaged_audit.exception.diagnostic.code, code)
        unpinned = scoped_failure.exception.to_audit_record(include_package_identity=False)
        self.assertNotIn("packageIdentity", unpinned)
        reformatted_manifest = ByteSequence.capture(audit_project.read_member("manifest.json").copy_bytes() + b"\n",
                                                    limits.max_expanded_bytes)
        repacked_audit = _write_stored_ostfp(audit_project.score_path, audit_project.read_member("mimetype"),
            reformatted_manifest, audit_project.score.original,
            [(path, audit_project.read_member(path)) for path in audit_project.member_paths
             if path not in ("mimetype", "manifest.json", audit_project.score_path)], limits)
        repacked_project = inspect_ostfp(repacked_audit.copy_bytes(), limits)
        repacked_origins = verify_packaged_pcm_audit_origins(unpinned, repacked_project, pcm_descriptor["path"], 65536)
        self.assertEqual(repacked_origins["resources"], origins["resources"])
        self.assertNotIn("packageIdentity", repacked_origins)
        repacked_evidence = verify_from_package(unpinned, external_scope_bytes, package=repacked_project)
        self.assertEqual(repacked_evidence["origins"], repacked_origins)
        self.assertEqual(repacked_evidence["verifiedResources"], unified["verifiedResources"])
        self.assertNotIn("computedValue", repacked_evidence)
        with self.assertRaises(SdkError) as stale_repack:
            verify_from_package(persisted, external_scope_bytes, package=repacked_project)
        self.assertEqual(stale_repack.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
        with self.assertRaises(SdkError) as changed_package:
            verify_packaged_pcm_audit_origins(persisted, repacked_project, pcm_descriptor["path"], 65536)
        self.assertEqual(changed_package.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
        self.assertEqual(str(changed_package.exception), "Package bytes differ from the audit identity.")
        self.assertEqual([row["resourceId"] for row in origins["resources"] if row["status"] == "bound"], [local_id])
        self.assertEqual([row["resourceId"] for row in origins["resources"] if row["status"] == "unbound"],
                         persisted["externallySuppliedResourceIds"])
        for modified, package in (
            ({**persisted, "externallySuppliedResourceIds": [local_id, *persisted["externallySuppliedResourceIds"]]}, audit_project),
            ({**persisted, "externallySuppliedResourceIds": []}, audit_project),
            (persisted, project),
        ):
            with self.assertRaises(SdkError) as rejected_origin:
                verify_packaged_pcm_audit_origins(modified, package, pcm_descriptor["path"], 65536)
            self.assertEqual(rejected_origin.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
        for omitted_id in audit_fixture["payloads"]:
            incomplete = {**persisted, "verifiedResources": [row for row in persisted["verifiedResources"]
                                                             if row["resourceId"] != omitted_id]}
            with self.assertRaises(SdkError) as missing_scoped:
                verify_persisted(incomplete)
            self.assertEqual(missing_scoped.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        with self.assertRaises(SdkError) as bounded:
            compare_pcm(1)
        self.assertEqual(bounded.exception.diagnostic.code, "SDK.RESOURCE_LIMIT")
        target["criterion"] = {"kind": "pcm-root-mean-square-error", "alignment": "none", "tolerance": 0.3}
        rms = compare_pcm()
        self.assertEqual((rms["computedValue"], rms["computedStatus"]), (pcm["expectedRms"], "unmet"))
        measured = dict(metric=target["criterion"]["kind"], unit="normalized-linear-amplitude",
                        value=pcm["expectedRms"], comparedFrames=2, comparedChannels=2)
        record["measurements"] = [measured]
        for frames, expected in ((2, "match"), (1, "mismatch"), (0, "invalid")):
            measured["comparedFrames"] = frames
            self.assertEqual(compare_pcm()["measurementConsistency"]["status"], expected)
        del record["measurements"]
        target["subject"]["selector"] = {"kind": "audio-frames", "window": {"startFrame": 1, "frameCount": 1}}
        target["reference"]["selector"] = {"kind": "audio-frames", "window": {"startFrame": 0, "frameCount": 1}}
        self.assertEqual(compare_pcm(1)["computedValue"], 0.5)
        executed["resources"][1]["decodedAudio"]["frameCount"] = 3
        with self.assertRaises(SdkError) as stale:
            compare_pcm()
        self.assertEqual(stale.exception.diagnostic.code, "SDK.STALE_ARTIFACT")

        method = b"Scoped evaluation method v1"
        executed["resources"].append({**executed["resources"][0], "id": "method",
                                      **ByteSequence.capture(method, 65536).identify().as_dict()})

        def verify_external(resources):
            encoded = json.dumps(executed).encode()
            claim["evidence"][0] = reference(encoded, "observation", "expected-retention")
            return verify(encoded, resources)

        target["criterion"] = dict(kind="identified-method", methodResourceId="method", resultUnit="points",
                                   comparison="greater-or-equal", threshold=3)
        external = {**audio, "method": method}
        for supplied_method, diagnostic in ((audio, "SDK.UNRESOLVED_RESOURCE"),
                                            ({**audio, "method": bytes(len(method))}, "SDK.STALE_ARTIFACT")):
            with self.assertRaises(SdkError) as failed_method:
                verify_external(supplied_method)
            self.assertEqual(failed_method.exception.diagnostic.code, diagnostic)
        evaluated = verify_external(external)
        self.assertEqual(evaluated["externalCriterion"]["threshold"], 3)
        self.assertEqual(evaluated["bindings"][-1]["original"].copy_bytes(), method)
        self.assertEqual(evaluated["reportedMethodMeasurement"]["status"], "missing")
        for value, unit, status in ((3, "points", "match"), (2, "points", "mismatch"), (3, "seconds", "invalid")):
            record["measurements"] = [dict(metric="identified-method", unit=unit, value=value)]
            self.assertEqual(verify_external(external)["reportedMethodMeasurement"]["status"], status)
        del record["measurements"]
        target["criterion"] = dict(kind="human-protocol", protocolResourceId="method", question="Was the cue audible?")
        with self.assertRaises(SdkError) as wrong_basis:
            verify_external(external)
        self.assertEqual(wrong_basis.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
        record["basis"] = "human-decision"
        del record["environmentId"]
        self.assertEqual(verify_external(external)["externalCriterion"]["question"], target["criterion"]["question"])
        subject, evidence, protocol = executed["resources"]
        protocol["dependencies"] = ["state"]
        subject["dependencies"] = ["state"]
        state = {**protocol, "id": "state", "dependencies": [evidence["id"]]}
        executed["resources"].append(state)
        complete = {**external, "state": method}

        def verify_closure(resources=complete, budget=65536):
            encoded = json.dumps(executed).encode()
            claim["evidence"][0] = reference(encoded, "observation", "expected-retention")
            return verify_implementation_observation_bindings(json.dumps(profile).encode(), 16384, claim["id"], 0,
                encoded, 65536, resources, 65536, budget, include_dependencies=True)

        self.assertEqual(len(verify_external(external)["bindings"]), 3)
        closure = verify_closure()
        self.assertEqual(closure["scope"], "implementation-observation-transitive-bindings")
        self.assertEqual(closure["directResourceIds"], ("reference-a", "reference-b", "method"))
        self.assertEqual(closure["bindings"][-1]["dependencies"], (evidence["id"],))
        self.assertEqual([row["resourceId"] for row in closure["bindings"]].count("state"), 1)
        total = sum(map(len, complete.values()))
        verify_closure(complete, total)
        for resources, budget, code in ((complete, total - 1, "SDK.RESOURCE_LIMIT"),
                                        (external, total, "SDK.UNRESOLVED_RESOURCE")):
            with self.assertRaises(SdkError) as failed:
                verify_closure(resources, budget)
            self.assertEqual(failed.exception.diagnostic.code, code)
        for target_id, code in ((protocol["id"], "SDK.INVALID_STRUCTURE"), ("absent", "SDK.UNRESOLVED_RESOURCE")):
            state["dependencies"] = [target_id]
            with self.assertRaises(SdkError) as failed:
                verify_closure()
            self.assertEqual(failed.exception.diagnostic.code, code)
        environment = executed["environments"][0]
        stage = dict(id="stage", environmentId=environment["id"], softwareId=environment["software"][0]["id"],
                     inputResourceIds=[subject["id"]], outputResourceIds=[evidence["id"]])
        comparison = {**stage, "id": "comparison", "dependsOnProcessIds": ["stage"]}
        executed["processes"] = [stage, comparison]
        record["processId"] = "comparison"
        checked = verify_external(external)["provenance"]
        self.assertEqual([row["processId"] for row in checked], ["comparison", "stage"])
        self.assertEqual(checked[1]["resourceIds"], (subject["id"], evidence["id"]))
        stage["dependsOnProcessIds"] = ["comparison"]
        with self.assertRaises(SdkError) as cycle:
            verify_external(external)
        self.assertEqual(cycle.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
        del stage["dependsOnProcessIds"]
        stage["softwareId"] = "wrong-software"
        with self.assertRaises(SdkError) as missing_software:
            verify_external(external)
        self.assertEqual(missing_software.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        stage["softwareId"] = environment["software"][0]["id"]
        stage["randomStreamIds"] = ["rng"]
        environment["randomStreams"] = [{"id": "rng", "seedResourceId": state["id"]}]
        self.assertIn(state["id"], verify_external(external)["provenance"][1]["resourceIds"])
        environment["randomStreams"][0]["seedResourceId"] = "missing-seed"
        with self.assertRaises(SdkError) as missing_seed:
            verify_external(external)
        self.assertEqual(missing_seed.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        environment["randomStreams"][0]["seedResourceId"] = state["id"]

        def verify_process_bytes(resources, budget=65536, follow_dependencies=False):
            encoded = json.dumps(executed).encode()
            claim["evidence"][0] = reference(encoded, "observation", "expected-retention")
            return verify_implementation_observation_bindings(json.dumps(profile).encode(), 16384, claim["id"], 0,
                encoded, 65536, resources, 65536, budget, include_dependencies=follow_dependencies,
                include_process_resources=True)

        pinned = verify_process_bytes(complete, total)
        self.assertEqual(pinned["processResourceIds"], (subject["id"], evidence["id"], state["id"]))
        self.assertEqual([row["resourceId"] for row in pinned["bindings"]].count(state["id"]), 1)
        corrupted = {**complete, state["id"]: bytes(len(method))}
        for resources, budget, follow, code in (
            (external, total, False, "SDK.UNRESOLVED_RESOURCE"),
            (complete, total - 1, False, "SDK.RESOURCE_LIMIT"),
            (corrupted, total, False, "SDK.STALE_ARTIFACT"),
            (complete, total, True, "SDK.UNRESOLVED_RESOURCE"),
        ):
            with self.assertRaises(SdkError) as rejected:
                verify_process_bytes(resources, budget, follow)
            self.assertEqual(rejected.exception.diagnostic.code, code)

        del subject["dependencies"]
        del protocol["dependencies"]
        state["dependencies"] = [evidence["id"]]
        combined = verify_process_bytes(complete, total, True)
        self.assertIn(state["id"], combined["directResourceIds"])
        self.assertEqual(combined["bindings"][-1]["dependencies"], (evidence["id"],))

        del record["processId"]

        def verify_environment(resources, budget=65536):
            encoded = json.dumps(executed).encode()
            claim["evidence"][0] = reference(encoded, "observation", "expected-retention")
            return verify_implementation_observation_bindings(json.dumps(profile).encode(), 16384, claim["id"], 0,
                encoded, 65536, resources, 65536, budget, include_dependencies=True,
                include_observation_environment_resources=True)

        self.assertEqual(verify_environment(external)["observationEnvironmentResourceIds"], ())
        record["environmentId"] = environment["id"]
        environment["configurationResourceIds"] = [state["id"]]
        environment["software"][0]["artifactResourceId"] = state["id"]
        result = verify_environment(complete, total)
        self.assertEqual(result["observationEnvironmentResourceIds"], (state["id"],))
        self.assertEqual(result["bindings"][-1]["dependencies"], (evidence["id"],))
        for resources, budget, code in ((external, total, "SDK.UNRESOLVED_RESOURCE"),
                                        (complete, total - 1, "SDK.RESOURCE_LIMIT")):
            with self.assertRaises(SdkError) as rejected:
                verify_environment(resources, budget)
            self.assertEqual(rejected.exception.diagnostic.code, code)
        environment["randomStreams"][0]["initialStateResourceId"] = "absent"
        with self.assertRaises(SdkError) as rejected_state:
            verify_environment(complete)
        self.assertEqual(rejected_state.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        del environment["randomStreams"][0]["initialStateResourceId"]
        del target["subject"]["selector"]
        del target["reference"]["selector"]
        executed["resources"][1]["decodedAudio"]["frameCount"] = 2

        def recompute_with_environment(comparison, resources, *limits):
            encoded = json.dumps(executed).encode()
            claim["evidence"][0] = reference(encoded, "observation", "expected-retention")
            return comparison(json.dumps(profile).encode(), 16384, claim["id"], 0, encoded, 65536,
                              resources, 65536, total, *limits, include_dependencies=True,
                              include_observation_environment_resources=True)

        target["criterion"] = {"kind": "bytes-equal"}
        result = recompute_with_environment(recompute_implementation_observation_equality, complete)
        self.assertEqual(result["observationEnvironmentResourceIds"], (state["id"],))
        target["criterion"] = dict(kind="pcm-max-absolute-error", alignment="none", tolerance=0.5)
        result = recompute_with_environment(recompute_implementation_observation_pcm, complete, 2)
        self.assertEqual(result["computedValue"], pcm["expectedMaximum"])
        with self.assertRaises(SdkError) as missing_environment:
            recompute_with_environment(recompute_implementation_observation_pcm, external, 2)
        self.assertEqual(missing_environment.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        fixed_graph = validate_reproducibility_graph(report, 65536)
        self.assertEqual(fixed_graph["original"].copy_bytes(), report)
        self.assertGreater(fixed_graph["observationCount"], 0)
        self.assertEqual(len(validate_reproducibility_graph(json.dumps(executed).encode(), 65536)["provenance"]), 2)
        stage["dependsOnProcessIds"] = ["comparison"]
        with self.assertRaises(SdkError) as cycle:
            validate_reproducibility_graph(json.dumps(executed).encode(), 65536)
        self.assertEqual(cycle.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
        del stage["dependsOnProcessIds"]
        record["claimId"] = "missing-claim"
        with self.assertRaises(SdkError) as missing_claim:
            validate_reproducibility_graph(json.dumps(executed).encode(), 65536)
        self.assertEqual(missing_claim.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        self.assertEqual(missing_claim.exception.pointer, "/observations/0/claimId")
        subject["dependencies"] = ["missing-resource"]
        stage["softwareId"] = "missing-software"
        comparison["dependsOnProcessIds"] = ["missing-process"]
        failures = validate_reproducibility_graph(json.dumps(executed).encode(), 65536, 8)
        self.assertEqual(tuple(item["pointer"] for item in failures["findings"]),
                         ("/resources/0/dependencies/0", "/processes/0/softwareId",
                          "/processes/1/dependsOnProcessIds/0", "/observations/0/claimId"))
        self.assertEqual(failures["provenance"], ())
        subject["dependencies"].extend([evidence["id"], evidence["id"]])
        evidence["dependencies"] = [evidence["id"]]
        with_cycle = validate_reproducibility_graph(json.dumps(executed).encode(), 65536, 8)["findings"]
        self.assertEqual(with_cycle[1]["pointer"], "/resources/0/dependencies/2")
        self.assertIn(json.dumps(evidence["id"]), with_cycle[2]["message"])
        self.assertNotIn(json.dumps(subject["id"]), with_cycle[2]["message"])

    def test_baseline_session_checkpoint_shared_vector_and_corruption(self):
        directory = Path(__file__).resolve().parents[2] / "fixtures"
        fixture = json.loads((directory / "baseline-session-checkpoint.json").read_bytes())
        score, snapshot, event = (fixture[key].encode() for key in ("scoreUtf8", "snapshotUtf8", "eventUtf8"))
        limits = OstfpLimits(max_archive_bytes=16384, max_expanded_bytes=16384, max_members=10)
        cap = 16384
        args = (limits, 4096, "host")

        class Storage:
            row = None
            writes = 0

            def read(self, _namespace):
                return self.row

            def replace(self, _namespace, revision, data):
                if revision != (self.row.revision if self.row else None):
                    return EfficientCheckpointWrite("conflict")
                self.writes += 1
                self.row = EfficientCheckpointRecord(str(self.writes), data)
                return EfficientCheckpointWrite("saved", self.row.revision)

        from ostf_sdk._efficient_checkpoint_storage import EfficientCheckpointRecord, EfficientCheckpointWrite

        storage = Storage()
        self.assertEqual(initialize_baseline_session_history(storage, "session", cap, score, snapshot, *args).state, "saved")
        self.assertEqual(storage.row.bytes.identify().as_dict(), fixture["prepared"])
        self.assertEqual(commit_baseline_session_state_event(storage, "session", cap, event, *args)["state"], "saved")
        self.assertEqual(storage.row.bytes.identify().as_dict(), fixture["accepted"])
        accepted = storage.row.bytes.copy_bytes()
        event_frame = accepted[fixture["prepared"]["byteLength"]:]
        for raw in (accepted[:-1], accepted[:8] + b"\xff" * 4 + accepted[12:],
                    accepted[:7] + b"\x02" + accepted[8:], accepted + bytes(4), accepted + event_frame):
            storage.row = EfficientCheckpointRecord("corrupt", ByteSequence.capture(raw, cap))
            with self.assertRaises(SdkError) as read_failure:
                read_baseline_session_history(storage, "session", cap, *args)
            self.assertEqual(read_failure.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
            with self.assertRaises(SdkError) as commit_failure:
                commit_baseline_session_state_event(storage, "session", cap, event, *args)
            self.assertEqual(commit_failure.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
        wrong_score = bytearray(accepted)
        title = json.loads(score)["song"]["title"].encode()
        title_offset = wrong_score.index(title, 12)
        wrong_score[title_offset + len(title) - 1] ^= 1
        storage.row = EfficientCheckpointRecord("wrong-score", ByteSequence.capture(wrong_score, cap))
        with self.assertRaises(SdkError) as stale_read:
            read_baseline_session_history(storage, "session", cap, *args)
        self.assertEqual(stale_read.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
        with self.assertRaises(SdkError) as stale_commit:
            commit_baseline_session_state_event(storage, "session", cap, event, *args)
        self.assertEqual(stale_commit.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
        self.assertEqual(storage.writes, 2)

    def test_sqlite_checkpoint_receipts_bind_a_committed_operation(self):
        data = ByteSequence.capture(b"same bytes", 64)
        other_data = ByteSequence.capture(b"other data", 64)
        with TemporaryDirectory() as directory:
            path = Path(directory) / "checkpoint.sqlite"
            storage = SqliteEfficientCheckpointStorage(path, 64)
            try:
                first = storage.replace("session", None, data, "save-1")
                next_save = storage.replace("session", first.revision, data, "save-2")
                self.assertNotEqual(next_save.revision, first.revision)
                self.assertEqual(storage.replace("session", first.revision, data, "conflict").state, "conflict")
            finally:
                storage.close()
            storage = SqliteEfficientCheckpointStorage(path, 64)
            try:
                self.assertEqual(storage.read_save_receipt("session", None, data, "save-1"), first)
                identity = data.identify()
                self.assertEqual(storage.read_save_receipt("session", None, identity, "save-1"), first)
                with self.assertRaises(SdkError) as bad_digest:
                    storage.read_save_receipt(
                        "session", None, ostf_sdk.ArtifactIdentity(identity.sha256.upper(), identity.byte_length), "save-1",
                    )
                self.assertEqual(bad_digest.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
                with self.assertRaises(SdkError) as wrong_length:
                    storage.read_save_receipt(
                        "session", None, ostf_sdk.ArtifactIdentity(identity.sha256, identity.byte_length + 1), "save-1",
                    )
                self.assertEqual(wrong_length.exception.diagnostic.code, "SDK.IDEMPOTENCY_CONFLICT")
                self.assertEqual(storage.replace("session", None, data, "save-1"), first)
                self.assertIsNone(storage.read_save_receipt("other", None, data, "save-1"))
                self.assertIsNone(storage.read_save_receipt("session", first.revision, data, "conflict"))
                with self.assertRaises(SdkError) as wrong_data:
                    storage.replace("session", None, other_data, "save-1")
                self.assertEqual(wrong_data.exception.diagnostic.code, "SDK.IDEMPOTENCY_CONFLICT")
                with self.assertRaises(SdkError) as wrong_base:
                    storage.read_save_receipt("session", first.revision, data, "save-1")
                self.assertEqual(wrong_base.exception.diagnostic.code, "SDK.IDEMPOTENCY_CONFLICT")
                failure = sqlite3.connect(path)
                try:
                    failure.execute("""CREATE TRIGGER fail_receipt BEFORE INSERT ON ostf_checkpoint_receipts
                        WHEN NEW.operation_id = 'broken' BEGIN SELECT RAISE(ABORT, 'receipt failure'); END""")
                    failure.execute("""CREATE TRIGGER skip_receipt BEFORE INSERT ON ostf_checkpoint_receipts
                        WHEN NEW.operation_id = 'skipped' BEGIN SELECT RAISE(IGNORE); END""")
                    failure.execute("""CREATE TRIGGER remove_receipt AFTER INSERT ON ostf_checkpoint_receipts
                        WHEN NEW.operation_id = 'removed' BEGIN DELETE FROM ostf_checkpoint_receipts
                        WHERE namespace = NEW.namespace AND operation_id = NEW.operation_id; END""")
                finally:
                    failure.close()
                with self.assertRaises(sqlite3.IntegrityError):
                    storage.replace("session", next_save.revision, other_data, "broken")
                self.assertIsNone(storage.read_save_receipt("session", next_save.revision, other_data, "broken"))
                for operation_id in ("skipped", "removed"):
                    with self.subTest(operation_id=operation_id):
                        with self.assertRaises(SdkError) as missing_receipt:
                            storage.replace("session", next_save.revision, other_data, operation_id)
                        self.assertEqual(missing_receipt.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
                        self.assertIsNone(storage.read_save_receipt("session", next_save.revision, other_data, operation_id))
                self.assertEqual(storage.read("session").revision, next_save.revision)
                self.assertEqual(storage.read("session").bytes.copy_bytes(), data.copy_bytes())
                superseded = storage.replace("session", next_save.revision, other_data, "save-3")
                self.assertEqual(storage.read_save_receipt("session", None, identity, "save-1"), first)
                self.assertEqual(storage.read("session").revision, superseded.revision)
            finally:
                storage.close()

    def test_draft_session_replays_exact_events_after_stop(self):
        directory = Path(__file__).resolve().parents[2] / "fixtures"
        core = json.loads((directory / "lite-collapse-cases.json").read_bytes())["core"]
        core.update(version="6.0.0-draft.1", document={"id": "song", "revisionId": "revision.1"},
                    performancePlans=[{"id": "play", "mode": "orderedFinite",
                                       "visits": [{"id": "second", "ordinal": 1, "sourceRange": {"start": 480, "duration": 960}},
                                                  {"id": "first", "ordinal": 0, "sourceRange": {"start": 0, "duration": 960}},
                                                  {"id": "third", "ordinal": 2, "sourceRange": {"start": 0, "duration": 480}}]}])
        limits = OstfpLimits(max_archive_bytes=262144, max_expanded_bytes=262144, max_members=10)
        score = ByteSequence.capture(json.dumps(core).encode(), limits.max_expanded_bytes)
        manifest = {"packageFormat": "OSTFP", "packageVersion": "2.0.0-draft.1", "projectId": "session",
                    "title": "Session", "score": {"path": "score.ostf", "format": "OSTF", "version": core["version"],
                    "sha256": score.identify().sha256}, "documents": [], "assets": [], "bindings": []}
        mime = ByteSequence.capture(b"application/vnd.ostf-project+zip", limits.max_expanded_bytes)
        manifest_bytes = ByteSequence.capture(json.dumps(manifest).encode(), limits.max_expanded_bytes)
        project = _write_stored_ostfp("score.ostf", mime, manifest_bytes, score, [], limits).copy_bytes()
        for extra in (0, 1):
            boundary = deepcopy(core)
            boundary["timeline"]["duration"] = 3840
            boundary["performancePlans"][0]["visits"][0]["sourceRange"] = {"start": 3839, "duration": 1 + extra}
            boundary_score = ByteSequence.capture(json.dumps(boundary).encode(), limits.max_expanded_bytes)
            boundary_manifest = {**manifest, "score": {**manifest["score"], "sha256": boundary_score.identify().sha256}}
            encoded = ByteSequence.capture(json.dumps(boundary_manifest).encode(), limits.max_expanded_bytes)
            boundary_project = _write_stored_ostfp("score.ostf", mime, encoded, boundary_score, [], limits).copy_bytes()
            options = {"session_id": "session", "authority_participant_id": "host",
                       "performance_plan_id": "play", "visit_id": "first"}
            if extra == 0:
                author_draft_session_snapshot(boundary_project, limits, 4096, **options)
            else:
                with self.assertRaisesRegex(SdkError, "exceeds the Timeline duration") as error:
                    author_draft_session_snapshot(boundary_project, limits, 4096, **options)
                self.assertEqual(error.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
        for ordinal in (None, 0, 3):
            invalid = deepcopy(core)
            visit = invalid["performancePlans"][0]["visits"][0]
            if ordinal is None:
                del visit["ordinal"]
            else:
                visit["ordinal"] = ordinal
            invalid_score = ByteSequence.capture(json.dumps(invalid).encode(), limits.max_expanded_bytes)
            invalid_manifest = {**manifest, "score": {**manifest["score"], "sha256": invalid_score.identify().sha256}}
            encoded_manifest = ByteSequence.capture(json.dumps(invalid_manifest).encode(), limits.max_expanded_bytes)
            invalid_project = _write_stored_ostfp("score.ostf", mime, encoded_manifest, invalid_score, [], limits)
            with self.assertRaisesRegex(SdkError, "Visit ordinals") as error:
                author_draft_session_snapshot(invalid_project.copy_bytes(), limits, 4096, session_id="session",
                                              authority_participant_id="host", performance_plan_id="play", visit_id="first")
            self.assertEqual(error.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
        authored = author_draft_session_snapshot(project, limits, 4096, session_id="session", authority_participant_id="host",
                                                 performance_plan_id="play", visit_id="first")
        snapshot = json.dumps(authored).encode()
        checked = verify_draft_session_snapshot(project, limits, snapshot, 4096)
        event = {"profile": authored["profile"], "profileVersion": authored["profileVersion"], "recordType": "event",
                 "sessionId": "session", "issuerParticipantId": "host"}
        start = {**event, "eventId": "start", "kind": "sessionStarted", "prior": checked.original.identify().as_dict(),
                 "baseStateRevision": 0, "resultStateRevision": 1,
                 "position": {**checked.anchor, "clockId": "clock", "utcEpochMs": 120000}}
        start_bytes = json.dumps(start).encode()
        stop_bytes = json.dumps({**event, "eventId": "stop", "kind": "sessionStopped",
                                 "prior": ByteSequence.capture(start_bytes, 4096).identify().as_dict(),
                                 "baseStateRevision": 1, "resultStateRevision": 2}).encode()
        events = [start_bytes, start_bytes, stop_bytes, start_bytes, stop_bytes]
        result = verify_draft_session_lifecycle(project, limits, snapshot, events, 4096, "host")
        self.assertEqual((result["stateRevision"], result["sessionStatus"]), (2, "stopped"))
        self.assertEqual([entry.copy_bytes() for entry in result["events"]], [start_bytes, stop_bytes])
        roster = [{"participantId": "host", "kind": "human", "assignedTrackIds": []},
                  {"participantId": "guest", "kind": "human", "assignedTrackIds": []}]
        roster_snapshot = json.dumps(author_draft_session_snapshot(project, limits, 4096, session_id="session",
            authority_participant_id="host", performance_plan_id="play", visit_id="first", participants=roster)).encode()
        assignment = {**event, "eventId": "assign", "kind": "assignmentChanged", "participantId": "guest",
                      "assignedTrackIds": [core["tracks"][0]["id"]],
                      "prior": ByteSequence.capture(roster_snapshot, 4096).identify().as_dict(),
                      "baseStateRevision": 0, "resultStateRevision": 1}
        assigned = verify_draft_session_lifecycle(project, limits, roster_snapshot, [json.dumps(assignment).encode()], 4096, "host")
        self.assertEqual((assigned["stateRevision"], assigned["sessionStatus"], assigned["visitId"]), (1, "prepared", "first"))
        self.assertEqual(assigned["participants"][1]["assignedTrackIds"], assignment["assignedTrackIds"])
        assignment_bytes = json.dumps(assignment).encode()
        roster_start = json.dumps({**start, "prior": ByteSequence.capture(assignment_bytes, 4096).identify().as_dict(),
                                   "baseStateRevision": 1, "resultStateRevision": 2}).encode()
        cleared = json.dumps({**assignment, "eventId": "clear", "assignedTrackIds": [],
                              "prior": ByteSequence.capture(roster_start, 4096).identify().as_dict(),
                              "baseStateRevision": 2, "resultStateRevision": 3}).encode()
        switch = {**event, "eventId": "switch-after-clear", "kind": "visitChanged", "targetVisitId": "third",
                  "prior": ByteSequence.capture(cleared, 4096).identify().as_dict(),
                  "baseStateRevision": 3, "resultStateRevision": 4,
                  "position": {"visitId": "third", "sourceTick": 0, "performanceTick": 1920,
                               "clockId": "clock", "utcEpochMs": 120001}}
        switch_bytes = json.dumps(switch).encode()
        sequence = [assignment_bytes, roster_start, cleared, cleared]
        advanced = verify_draft_session_lifecycle(project, limits, roster_snapshot, [*sequence, switch_bytes], 4096, "host")
        self.assertEqual((advanced["stateRevision"], advanced["sessionStatus"], advanced["visitId"]), (4, "playing", "third"))
        self.assertEqual(advanced["participants"][1]["assignedTrackIds"], [])
        self.assertEqual([row.copy_bytes() for row in advanced["events"]], [assignment_bytes, roster_start, cleared, switch_bytes])
        baseline_score = score.copy_bytes().replace(b'"6.0.0-draft.1"', b'"5.4.0"', 1)
        evidence = [{"eventId": "assign", "effectivePerformanceTick": 0}, {"eventId": "start", "uncertaintyMs": 2},
                    {"eventId": "clear", "effectivePerformanceTick": 0}, {"eventId": "switch-after-clear", "uncertaintyMs": 3}]
        projected = project_draft_session_lifecycle_to_baseline(project, limits, roster_snapshot, [*sequence, switch_bytes],
                                                               baseline_score, 4096, "host", "baseline-reissued", evidence)
        self.assertEqual(json.loads(projected["output"].copy_bytes())["sessionId"], "baseline-reissued")
        baseline_events = [json.loads(row["output"].copy_bytes()) for row in projected["events"]]
        self.assertEqual([row["resultStateRevision"] for row in baseline_events], [1, 2, 3, 4])
        self.assertEqual(baseline_events[1]["payload"]["position"]["epochUtc"], "1970-01-01T00:02:00.000Z")
        self.assertEqual(baseline_events[1]["payload"]["position"]["uncertaintyMs"], 2)
        self.assertEqual(baseline_events[2]["payload"]["assignedTrackIds"], [])
        self.assertEqual(baseline_events[3]["effectivePerformanceTick"], 1920)
        baseline_snapshot = projected["output"].copy_bytes()
        for revision, row in enumerate(projected["events"]):
            original = row["output"].copy_bytes()
            inspected = inspect_baseline_session_state_event(baseline_score, baseline_snapshot, original,
                limits.max_expanded_bytes, 4096, "host", revision)
            self.assertEqual(inspected["resultStateRevision"], revision + 1)
            self.assertEqual(inspected["original"].copy_bytes(), original)
            self.assertEqual(inspected["changeKind"], baseline_events[revision]["payload"]["changeKind"])
        first_baseline_event = projected["events"][0]["output"].copy_bytes()
        for supplied_score, supplied_event, authority, revision, code in (
            (baseline_score, first_baseline_event, "guest", 0, "SDK.INVALID_ARGUMENT"),
            (baseline_score, first_baseline_event, "host", 1, "SDK.STALE_ARTIFACT"),
            (baseline_score + b"\n", first_baseline_event, "host", 0, "SDK.STALE_ARTIFACT"),
            (baseline_score, json.dumps({**baseline_events[0], "issuerParticipantId": "guest"}).encode(),
             "host", 0, "SDK.STALE_ARTIFACT"),
        ):
            with self.assertRaises(SdkError) as rejected_envelope:
                inspect_baseline_session_state_event(supplied_score, baseline_snapshot, supplied_event,
                    limits.max_expanded_bytes, 4096, authority, revision)
            self.assertEqual(rejected_envelope.exception.diagnostic.code, code)
        retried = json.dumps(dict(reversed(list(baseline_events[0].items()))), indent=2).encode()
        replay = inspect_baseline_session_state_event(baseline_score, baseline_snapshot, retried,
            limits.max_expanded_bytes, 4096, "host", 4, first_baseline_event)
        self.assertTrue(replay["replayed"])
        self.assertEqual(replay["resultStateRevision"], 4)
        self.assertEqual(replay["acceptedOriginal"].copy_bytes(), first_baseline_event)
        self.assertEqual(replay["original"].copy_bytes(), retried)
        received_history = [row["output"].copy_bytes() for row in projected["events"]]
        history = verify_baseline_session_state_history(baseline_score, baseline_snapshot, [*received_history, retried],
                                                       limits, 4096, "host")
        self.assertEqual((history["sessionStatus"], history["stateRevision"], history["position"]["visitId"]),
                         ("playing", 4, "third"))
        self.assertEqual(history["participants"][1]["assignedTrackIds"], [])
        self.assertEqual([row.copy_bytes() for row in history["events"]], received_history)
        with TemporaryDirectory() as directory:
            database = Path(directory) / "session.sqlite"
            storage = SqliteEfficientCheckpointStorage(database, 131072)
            try:
                args = ("history", 131072)
                tail = (limits, 4096, "host")
                initialized = initialize_baseline_session_history(storage, *args, baseline_score, baseline_snapshot, *tail)
                self.assertEqual(initialized.state, "saved")
                competing_event = json.dumps({**baseline_events[0], "eventId": "other-assignment"}).encode()

                class CompetingWriter:
                    def read(self, name):
                        return storage.read(name)

                    def replace(self, name, revision, data):
                        winner = commit_baseline_session_state_event(storage, *args, first_baseline_event, *tail)
                        self_test.assertEqual(winner["stateRevision"], 1)
                        return storage.replace(name, revision, data)

                self_test = self
                lost = commit_baseline_session_state_event(CompetingWriter(), *args, competing_event, *tail)
                self.assertEqual(lost["state"], "conflict")
                stored_session = read_baseline_session_history(storage, *args, *tail)
                self.assertEqual([row.copy_bytes() for row in stored_session["history"]["events"]], [first_baseline_event])
                replayed_session = commit_baseline_session_state_event(storage, *args, retried, *tail)
                self.assertEqual((replayed_session["state"], replayed_session["revision"]), ("replayed", stored_session["revision"]))
                with self.assertRaises(SdkError) as stale_update:
                    commit_baseline_session_state_event(storage, *args, competing_event, *tail)
                self.assertEqual(stale_update.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
            finally:
                storage.close()
        wrong_clock = {**baseline_events[3], "payload": {**baseline_events[3]["payload"], "position": {
            **baseline_events[3]["payload"]["position"], "clockDomainId": "other-clock",
        }}}
        with self.assertRaises(SdkError) as rejected_clock:
            verify_baseline_session_state_history(baseline_score, baseline_snapshot,
                [*received_history[:3], json.dumps(wrong_clock).encode()], limits, 4096, "host")
        self.assertEqual(rejected_clock.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
        for received, authority, accepted, code in (
            (retried, "guest", first_baseline_event, "SDK.INVALID_ARGUMENT"),
            (retried, "host", None, "SDK.STALE_ARTIFACT"),
            (json.dumps({**baseline_events[0], "effectivePerformanceTick": 1}).encode(), "host",
             first_baseline_event, "SDK.IDEMPOTENCY_CONFLICT"),
        ):
            with self.assertRaises(SdkError) as rejected_replay:
                inspect_baseline_session_state_event(baseline_score, baseline_snapshot, received,
                    limits.max_expanded_bytes, 4096, authority, 4, accepted)
            self.assertEqual(rejected_replay.exception.diagnostic.code, code)
        assignment_event, visit_event = baseline_events[0], baseline_events[3]
        invalid_events = [
            ({**assignment_event, "payload": {**assignment_event["payload"], "assignedTrackIds": ["absent"]}},
             "SDK.UNRESOLVED_RESOURCE"),
        ]
        for fields, code in (({"sourceTick": 1}, "SDK.STALE_ARTIFACT"),
                             ({"tempoBpm": 999}, "SDK.STALE_ARTIFACT"),
                             ({"epochUtc": "2026-02-30T00:00:00Z"}, "SDK.INVALID_STRUCTURE")):
            invalid_events.append(({**visit_event, "payload": {
                **visit_event["payload"], "position": {**visit_event["payload"]["position"], **fields},
            }}, code))
        for invalid_event, code in invalid_events:
            with self.assertRaises(SdkError) as rejected_payload:
                inspect_baseline_session_state_event(baseline_score, baseline_snapshot, json.dumps(invalid_event).encode(),
                    limits.max_expanded_bytes, 4096, "host", invalid_event["baseStateRevision"])
            self.assertEqual(rejected_payload.exception.diagnostic.code, code)
        with self.assertRaises(SdkError) as missing_evidence:
            project_draft_session_lifecycle_to_baseline(project, limits, roster_snapshot, [*sequence, switch_bytes],
                                                       baseline_score, 4096, "host", "baseline-reissued", evidence[1:])
        self.assertEqual(missing_evidence.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        for invalid_evidence in ([*evidence, evidence[0]], [*evidence, {"eventId": "unused", "uncertaintyMs": 0}],
                                 [{**row, "uncertaintyMs": float("inf")} if row["eventId"] == "start" else row for row in evidence],
                                 [{**row, "effectivePerformanceTick": 0} if row["eventId"] == "start" else row for row in evidence]):
            with self.assertRaises(SdkError) as rejected_evidence:
                project_draft_session_lifecycle_to_baseline(project, limits, roster_snapshot, [*sequence, switch_bytes],
                    baseline_score, 4096, "host", "baseline-reissued", invalid_evidence)
            self.assertEqual(rejected_evidence.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        switch["position"]["utcEpochMs"] = 120000
        with self.assertRaises(SdkError) as stale_clock:
            verify_draft_session_lifecycle(project, limits, roster_snapshot, [*sequence, json.dumps(switch).encode()],
                                          4096, "host")
        self.assertEqual(stale_clock.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
        for change, code in (({"participantId": "absent"}, "SDK.UNRESOLVED_RESOURCE"),
                             ({"assignedTrackIds": ["absent"]}, "SDK.UNRESOLVED_RESOURCE"),
                             ({"position": start["position"]}, "SDK.STALE_ARTIFACT"),
                             ({"issuerParticipantId": "guest"}, "SDK.STALE_ARTIFACT")):
            with self.assertRaises(SdkError) as rejected:
                verify_draft_session_lifecycle(project, limits, roster_snapshot,
                    [json.dumps({**assignment, **change}).encode()], 4096, "host")
            self.assertEqual(rejected.exception.diagnostic.code, code)
        skip = {**event, "eventId": "skip", "kind": "visitChanged", "targetVisitId": "third",
                "prior": ByteSequence.capture(start_bytes, 4096).identify().as_dict(),
                "baseStateRevision": 1, "resultStateRevision": 2,
                "position": {"visitId": "third", "sourceTick": 0, "performanceTick": 1920,
                             "clockId": "clock", "utcEpochMs": 121000}}
        skip_bytes = json.dumps(skip).encode()
        skipped = verify_draft_session_lifecycle(project, limits, snapshot, [start_bytes, skip_bytes], 4096, "host")
        self.assertEqual((skipped["stateRevision"], skipped["visitId"]), (2, "third"))
        back = {**skip, "eventId": "back", "targetVisitId": "second",
                "prior": ByteSequence.capture(skip_bytes, 4096).identify().as_dict(),
                "baseStateRevision": 2, "resultStateRevision": 3,
                "position": {"visitId": "second", "sourceTick": 480, "performanceTick": 960,
                             "clockId": "clock", "utcEpochMs": 122000}}
        with self.assertRaises(SdkError) as backwards:
            verify_draft_session_lifecycle(project, limits, snapshot, [start_bytes, skip_bytes, json.dumps(back).encode()],
                                          4096, "host")
        self.assertEqual(backwards.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
        for extra, code in ((json.dumps(start, indent=2).encode(), "SDK.IDEMPOTENCY_CONFLICT"),
                            (json.dumps({**start, "eventId": "stale-new"}).encode(), "SDK.STALE_ARTIFACT")):
            with self.assertRaises(SdkError) as rejected:
                verify_draft_session_lifecycle(project, limits, snapshot, [*events, extra], 4096, "host")
            self.assertEqual(rejected.exception.diagnostic.code, code)

    def test_special_tracks_resolves_scoped_targets(self):
        directory = Path(__file__).resolve().parents[2] / "fixtures"
        core = json.loads((directory / "lite-collapse-cases.json").read_bytes())["core"]
        track = core["tracks"][0]
        clip = track["clips"][0]
        clip["vocalPerformances"] = [{"id": "phrase-performance", "voiceId": "voice", "noteIds": [clip["notes"][0]["id"]]}]
        core["lyrics"].update(documents=[{"id": "words"}, {"id": "other"}],
                              voices=[{"id": "voice", "documentId": "words", "trackId": track["id"]}])
        from ostf_sdk import validate_core_vocal_references

        for version in ("5.4.0", "6.0.0-draft.1", "6.0.0"):
            source = json.dumps({**core, "version": version}).encode()
            vocal = validate_core_vocal_references(source, 262144)
            self.assertEqual(vocal.document_ids, ("words", "other"))
            self.assertEqual(vocal.voice_ids, ("voice",))
            self.assertEqual(vocal.core.original.copy_bytes(), source)
            broken = json.loads(source)
            broken["tracks"][0]["clips"][0]["vocalPerformances"][0]["voiceId"] = "absent"
            with self.assertRaises(SdkError) as rejected:
                validate_core_vocal_references(json.dumps(broken).encode(), 262144)
            self.assertEqual(rejected.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        from ostf_sdk import inspect_native_core_candidate

        with self.assertRaises(SdkError) as candidate_voice:
            inspect_native_core_candidate(json.dumps(broken).encode(), 262144)
        self.assertEqual(candidate_voice.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        tracks = [{"id": "group", "name": "", "kind": "chorus", "memberTrackIds": ["vocal"]},
                  {"id": "text", "name": "", "kind": "lyrics", "documentId": "words", "voiceIds": ["voice"]},
                  {"id": "vocal", "name": "", "kind": "vocal", "voiceId": "voice"}]
        core["specialTracks"] = {"profileVersion": "1.0.0", "id": "parts", "tracks": tracks}
        recording = ByteSequence.capture(bytes.fromhex("524946462800000057415645666d7420100000000100010080bb00000077010002001000646174610400000000c00040"), 262144)
        identity = recording.identify()
        core["resources"] = [{"id": "recording", "kind": "audio", "uri": "recording.wav",
                              "sha256": identity.sha256}]
        original = json.dumps(core).encode()
        report = validate_core_special_track_references(original, 262144)
        self.assertEqual(report.core.original.copy_bytes(), original)
        limits = OstfpLimits(max_archive_bytes=262144, max_expanded_bytes=262144, max_members=10)
        score = ByteSequence.capture(original, limits.max_expanded_bytes)
        unrelated = ByteSequence.capture(b"Independent attachment", limits.max_expanded_bytes)
        manifest = {"packageFormat": "OSTFP", "packageVersion": "1.4.0", "projectId": "special-tracks",
                    "title": "Special Tracks", "score": {"path": "score.ostf", "format": "OSTF", "version": "5.4.0",
                    "sha256": score.identify().sha256}, "documents": [],
                    "bindings": [{"documentPath": "score.ostf", "resourceKind": "coreResource",
                                  "resourceId": "recording", "assetId": "audio"}],
                    "assets": [{"id": "attachment", "path": "voice.txt", "purpose": "other", "mediaType": "text/plain",
                                "sha256": unrelated.identify().sha256, "sizeBytes": len(unrelated.copy_bytes())},
                               {"id": "audio", "path": "recording.wav", "purpose": "audioSource", "mediaType": "audio/wav",
                                "sha256": identity.sha256, "sizeBytes": identity.byte_length}]}
        mime = ByteSequence.capture(b"application/vnd.ostf-project+zip", limits.max_expanded_bytes)
        manifest_bytes = ByteSequence.capture(json.dumps(manifest).encode(), limits.max_expanded_bytes)
        from ostf_sdk import inspect_native_ostfp_candidate, migrate_draft_ostfp_to_candidate, replace_candidate_score_title

        dangling_score = ByteSequence.capture(json.dumps(broken).encode(), limits.max_expanded_bytes)
        dangling_manifest = {"packageFormat": "OSTFP", "packageVersion": "2.0.0", "projectId": "dangling-voice",
                             "title": "Dangling voice", "score": {"path": "score.ostf", "format": "OSTF",
                             "version": "6.0.0", "sha256": dangling_score.identify().sha256},
                             "documents": [], "assets": [], "bindings": []}
        dangling_archive = _write_stored_ostfp("score.ostf", mime,
            ByteSequence.capture(json.dumps(dangling_manifest).encode(), limits.max_expanded_bytes),
            dangling_score, [], limits)
        with self.assertRaises(SdkError) as package_voice:
            inspect_native_ostfp_candidate(dangling_archive.copy_bytes(), limits)
        self.assertEqual(package_voice.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        legacy_dangling = ByteSequence.capture(json.dumps({**broken, "version": "5.4.0"}).encode(),
                                               limits.max_expanded_bytes)
        legacy_manifest = {**dangling_manifest, "packageVersion": "1.4.0",
                           "score": {**dangling_manifest["score"], "version": "5.4.0",
                                     "sha256": legacy_dangling.identify().sha256}}
        legacy_archive = _write_stored_ostfp("score.ostf", mime,
            ByteSequence.capture(json.dumps(legacy_manifest).encode(), limits.max_expanded_bytes),
            legacy_dangling, [], limits)
        legacy_vocal = validate_ostfp(legacy_archive.copy_bytes(), limits)
        self.assertEqual(legacy_vocal.stage, "core-vocal-references")
        self.assertEqual(legacy_vocal.error.code, "SDK.UNRESOLVED_RESOURCE")
        self.assertEqual(legacy_vocal.original.copy_bytes(), legacy_archive.copy_bytes())
        core_preflight = inspect_core_migration_source(legacy_dangling.copy_bytes(), limits.max_expanded_bytes)
        self.assertTrue(any(item.code == "vocal-references-unverified" for item in core_preflight.blockers))
        package_preflight = inspect_ostfp_migration_source(legacy_archive.copy_bytes(), limits)
        from ostf_sdk import plan_native_ostfp_migration

        vocal_blocker = next(item for item in plan_native_ostfp_migration(package_preflight).blockers
                             if item.code == "vocal-references-unverified")
        self.assertEqual(vocal_blocker.path, "score.ostf")
        self.assertEqual(vocal_blocker.pointer, "/tracks/0/clips/0/vocalPerformances/0/voiceId")
        from ostf_sdk import extract_ostfp_migration_review_companions

        review = extract_ostfp_migration_review_companions(legacy_archive.copy_bytes(), limits,
                                                          legacy_dangling.byte_length)
        self.assertEqual(len(review.entries), 1)
        self.assertEqual(review.entries[0].blocker.path, "score.ostf")
        self.assertEqual(review.entries[0].bytes.copy_bytes(), legacy_dangling.copy_bytes())
        with self.assertRaises(SdkError) as review_limit:
            extract_ostfp_migration_review_companions(legacy_archive.copy_bytes(), limits, legacy_dangling.byte_length - 1)
        self.assertEqual(review_limit.exception.diagnostic.code, "SDK.RESOURCE_LIMIT")
        self.assertEqual(vocal_blocker.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        with self.assertRaises(SdkError) as blocked_vocal:
            migrate_ostfp_to_native_draft(legacy_archive.copy_bytes(), limits)
        self.assertEqual(blocked_vocal.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        from ostf_sdk import restore_candidate_migration_source

        corrected = json.loads(review.entries[0].bytes.copy_bytes())
        corrected["tracks"][0]["clips"][0]["vocalPerformances"][0]["voiceId"] = "voice"
        corrected_score = ByteSequence.capture(json.dumps(corrected).encode(), limits.max_expanded_bytes)
        corrected_manifest = {**legacy_manifest, "score": {**legacy_manifest["score"],
                              "sha256": corrected_score.identify().sha256}}
        corrected_archive = _write_stored_ostfp("score.ostf", mime,
            ByteSequence.capture(json.dumps(corrected_manifest).encode(), limits.max_expanded_bytes),
            corrected_score, [], limits)
        corrected_plan = plan_native_ostfp_migration(inspect_ostfp_migration_source(corrected_archive.copy_bytes(), limits))
        self.assertTrue(corrected_plan.eligible)
        corrected_draft = migrate_ostfp_to_native_draft(corrected_archive.copy_bytes(), limits)
        corrected_candidate = migrate_draft_ostfp_to_candidate(corrected_draft.output.copy_bytes(), limits)
        migrated_vocal = validate_core_vocal_references(corrected_candidate.inspection.score.original.copy_bytes(),
                                                          limits.max_expanded_bytes)
        self.assertEqual(migrated_vocal.voice_ids, ("voice",))
        recovered_correction = restore_candidate_migration_source(corrected_candidate.output.copy_bytes(), limits, limits)
        self.assertEqual(recovered_correction.output.copy_bytes(), corrected_archive.copy_bytes())
        self.assertEqual(legacy_vocal.original.copy_bytes(), legacy_archive.copy_bytes())
        packaged = _write_stored_ostfp("score.ostf", mime, manifest_bytes, score, [("voice.txt", unrelated), ("recording.wav", recording)], limits)
        opened = inspect_ostfp(packaged.copy_bytes(), limits)
        self.assertEqual(validate_ostfp(packaged.copy_bytes(), limits).stage, "interchange")
        extracted = validate_core_special_track_references(opened.score.original.copy_bytes(), limits.max_expanded_bytes)
        self.assertEqual(extracted.core.original.copy_bytes(), original)
        migrated = migrate_ostfp_to_native_draft(packaged.copy_bytes(), limits)


        candidate = migrate_draft_ostfp_to_candidate(migrated.output.copy_bytes(), limits)
        edited = replace_candidate_score_title(candidate.output.copy_bytes(), limits, "Updated vocal score")
        reopened = inspect_native_ostfp_candidate(edited["output"].copy_bytes(), limits)
        vocal = validate_core_vocal_references(reopened.score.original.copy_bytes(), limits.max_expanded_bytes)
        self.assertEqual(vocal.document_ids, ("words", "other"))
        self.assertEqual(vocal.voice_ids, ("voice",))
        updated_core = json.loads(vocal.core.original.copy_bytes())
        self.assertEqual(updated_core["song"]["title"], "Updated vocal score")
        self.assertEqual(updated_core["lyrics"], core["lyrics"])
        self.assertEqual(reopened.read_member("voice.txt").copy_bytes(), unrelated.copy_bytes())
        resolved = reopened.resolve_resource("score.ostf", "coreResource", "recording")
        self.assertEqual(resolved.copy_bytes(), recording.copy_bytes())
        projected = project_draft_ostfp_to_baseline(migrated.output.copy_bytes(), limits)
        projected_core = validate_core_special_track_references(projected.inspection.score.original.copy_bytes(),
                                                                limits.max_expanded_bytes)
        self.assertEqual(projected_core.core.original.copy_bytes(), original)
        restored = restore_draft_migration_source(migrated.output.copy_bytes(), limits, limits)
        self.assertEqual(restored.output.copy_bytes(), packaged.copy_bytes())
        tracks[1]["documentId"] = "other"
        with self.assertRaises(SdkError) as voice:
            validate_core_special_track_references(json.dumps(core).encode(), 262144)
        self.assertEqual(voice.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        tracks[1]["documentId"] = "words"
        tracks[0]["memberTrackIds"] = ["text"]
        with self.assertRaises(SdkError) as member:
            validate_core_special_track_references(json.dumps(core).encode(), 262144)
        self.assertEqual(member.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        tracks[0]["memberTrackIds"] = ["vocal"]
        core["specialTracks"]["id"] = clip["notes"][0]["id"]
        with self.assertRaises(SdkError) as collision:
            validate_core_special_track_references(json.dumps(core).encode(), 262144)
        self.assertEqual(collision.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
        core["specialTracks"]["id"] = "parts"
        core["song"]["alternateTitles"] = [{"id": "parts", "title": "A title"}]
        collision_score = ByteSequence.capture(json.dumps(core).encode(), limits.max_expanded_bytes)
        manifest["score"]["sha256"] = collision_score.identify().sha256
        manifest_bytes = ByteSequence.capture(json.dumps(manifest).encode(), limits.max_expanded_bytes)
        collision_archive = _write_stored_ostfp("score.ostf", mime, manifest_bytes, collision_score, [("voice.txt", unrelated), ("recording.wav", recording)], limits).copy_bytes()
        staged = validate_ostfp(collision_archive, limits)
        self.assertEqual(staged.stage, "special-tracks")
        self.assertEqual(staged.error.code, "SDK.INVALID_STRUCTURE")
        self.assertEqual(staged.original.copy_bytes(), collision_archive)
        preflight = inspect_ostfp_migration_source(collision_archive, limits)
        self.assertEqual(preflight.special_track_diagnostic, staged.error)
        standalone = inspect_core_migration_source(collision_score.copy_bytes(), limits.max_expanded_bytes)
        self.assertEqual(standalone.special_track_diagnostic, staged.error)
        with TemporaryDirectory() as directory:
            source_path = Path(directory) / "collision.ostfp"
            output_path = Path(directory) / "draft.ostfp"
            source_path.write_bytes(collision_archive)
            for args in (["plan-migration", str(source_path)], ["migrate-draft", str(source_path), str(output_path)]):
                with redirect_stdout(StringIO()) as stdout:
                    self.assertEqual(convert_main(args), 1)
                report = json.loads(stdout.getvalue())
                self.assertFalse(report["eligible"])
                self.assertEqual(report["sourceIdentity"], preflight.archive_identity.as_dict())
                self.assertEqual(report["blockers"], [{
                    "code": "special-track-references-unverified", "path": "score.ostf", "pointer": "/specialTracks",
                    "diagnostic": {"code": staged.error.code, "message": staged.error.message},
                }])
            self.assertEqual(source_path.read_bytes(), collision_archive)
            self.assertFalse(output_path.exists())
        with self.assertRaises(SdkError) as migration:
            migrate_ostfp_to_native_draft(collision_archive, limits)
        self.assertEqual(migration.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
        draft_project = migrated.inspection
        draft_score = ByteSequence.capture(json.dumps({**core, "version": "6.0.0-draft.1"}).encode(),
                                           limits.max_expanded_bytes)
        draft_manifest = json.loads(draft_project.read_member("manifest.json").copy_bytes())
        draft_manifest["score"]["sha256"] = draft_score.identify().sha256
        draft_manifest_bytes = ByteSequence.capture(json.dumps(draft_manifest).encode(), limits.max_expanded_bytes)
        reserved = {"mimetype", "manifest.json", draft_project.score_path}
        members = [(path, draft_project.read_member(path)) for path in draft_project.member_paths if path not in reserved]
        draft_collision = _write_stored_ostfp(draft_project.score_path, draft_project.read_member("mimetype"),
                                             draft_manifest_bytes, draft_score, members, limits)
        with self.assertRaises(SdkError) as projection:
            project_draft_ostfp_to_baseline(draft_collision.copy_bytes(), limits)
        self.assertEqual(projection.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
        del core["song"]["alternateTitles"]
        core["phraseLibrary"] = {"templates": [{"id": "template", "notes": [{"id": "parts"}]}], "instances": []}
        core["presentation"] = {"roleDefinitions": [], "appearance": {"objectColors": [
            {"target": {"type": "track", "id": "parts"}},
        ]}}
        core["document"] = {"id": "parts"}
        validate_core_special_track_references(json.dumps(core).encode(), 262144)
        core["phraseLibrary"]["templates"][0]["id"] = "parts"
        with self.assertRaisesRegex(SdkError, "/phraseLibrary/templates/0/id"):
            validate_core_special_track_references(json.dumps(core).encode(), 262144)
        core["phraseLibrary"]["templates"][0]["id"] = "template"
        core["presentation"]["roleDefinitions"] = [{"id": "parts"}]
        with self.assertRaisesRegex(SdkError, "/presentation/roleDefinitions/0/id"):
            validate_core_special_track_references(json.dumps(core).encode(), 262144)
        core["presentation"]["roleDefinitions"] = []
        core["clipChoices"] = {"groups": [{"id": "choices", "candidates": [{"id": "parts"}]}]}
        with self.assertRaisesRegex(SdkError, "/clipChoices/groups/0/candidates/0/id"):
            validate_core_special_track_references(json.dumps(core).encode(), 262144)
        del core["clipChoices"]
        clip["vocalPerformances"][0]["noteIds"] = ["absent-note"]
        with self.assertRaises(SdkError) as note:
            validate_core_special_track_references(json.dumps(core).encode(), 262144)
        self.assertEqual(note.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")

    def test_migration_preflight_preserves_legacy_and_missing_dependency(self):
        directory = Path(__file__).resolve().parents[2] / "fixtures"
        core = json.loads((directory / "lite-collapse-cases.json").read_text(encoding="utf-8"))["core"]
        maximum = 16384
        limits = OstfpLimits(max_archive_bytes=maximum, max_members=8, max_expanded_bytes=maximum)

        def capture(value):
            return ByteSequence.capture(json.dumps(value).encode("utf-8"), maximum)

        legacy = capture({"format": "OSTF", "version": "5.3.0", "unknown": {"payload": 1}})
        standalone = inspect_core_migration_source(legacy.copy_bytes(), maximum)
        self.assertEqual(standalone.inventory_status, "declared-only")
        self.assertEqual(standalone.original.copy_bytes(), legacy.copy_bytes())
        current = capture({
            **core, "song": {**core["song"], "primaryMelodyTrackId": "missing"},
            "resources": [{"id": "media", "kind": "audio", "uri": "urn:media"}],
        })
        inspected = inspect_core_migration_source(current.copy_bytes(), maximum)
        self.assertEqual(inspected.song_reference_diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        self.assertIn("standalone-resource-unverified", [item.code for item in inspected.blockers])

        def make_package(score, package_version, version, external_assets=None):
            manifest = {
                "packageFormat": "OSTFP", "packageVersion": package_version, "projectId": "migration", "title": "Migration",
                "score": {"format": "OSTF", "version": version, "path": "score.json", "sha256": score.identify().sha256},
                "documents": [], "assets": [], "bindings": [],
            }
            if external_assets is not None:
                manifest["externalAssets"] = external_assets
            mime = ByteSequence.capture(b"application/vnd.ostf-project+zip", maximum)
            return _write_stored_ostfp("score.json", mime, capture(manifest), score, [], limits)

        old_zip = make_package(legacy, "1.3.0", "5.3.0")
        old_package = inspect_ostfp_migration_source(old_zip.copy_bytes(), limits)
        self.assertEqual(old_package.inventory_status, "declared-only")
        self.assertEqual(old_package.original.copy_bytes(), old_zip.copy_bytes())
        missing = make_package(capture(core), "1.4.0", "5.4.0", [{
            "id": "absent", "uri": "https://example.invalid/asset", "purpose": "audioSource",
            "onMissing": "fail", "authorizationRequired": True,
        }])
        blocked = inspect_ostfp_migration_source(missing.copy_bytes(), limits)
        self.assertEqual(blocked.package_diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        self.assertEqual(blocked.original.copy_bytes(), missing.copy_bytes())
        original_score = capture({**core, "extensions": {"opaque": "保持"}})
        standalone_draft = migrate_core_to_native_draft(original_score.copy_bytes(), maximum)
        self.assertEqual(standalone_draft.original.copy_bytes(), original_score.copy_bytes())
        self.assertEqual(standalone_draft.output.copy_bytes(),
                         original_score.copy_bytes().replace(b'"5.4.0"', b'"6.0.0-draft.1"', 1))
        self.assertEqual(inspect_native_core_draft(standalone_draft.output.copy_bytes(), maximum).version, "6.0.0-draft.1")
        self.assert_code("SDK.UNSUPPORTED_FORMAT", migrate_core_to_native_draft, current.copy_bytes(), maximum)
        editable = make_package(original_score, "1.4.0", "5.4.0")
        migrated = migrate_ostfp_to_native_draft(editable.copy_bytes(), limits)
        history, = migrated.inspection.history.entries
        self.assertEqual(migrated.inspection.read_member(history.path).copy_bytes(), editable.copy_bytes())
        self.assertEqual(migrated.inspection.score.original.copy_bytes(),
                         original_score.copy_bytes().replace(b'"5.4.0"', b'"6.0.0-draft.1"', 1))
        self.assertEqual(migrated.output.identify(), migrated.output_identity)
        self.assert_code("SDK.UNSUPPORTED_FORMAT", migrate_ostfp_to_native_draft, missing.copy_bytes(), limits)

    def assert_code(self, code, callable_, *args):
        with self.assertRaises(SdkError) as caught:
            callable_(*args)
        self.assertEqual(caught.exception.diagnostic.code, code)

    def test_shared_independent_vectors(self):
        for item in VECTORS["cases"]:
            with self.subTest(case=item["id"]):
                raw = bytes.fromhex(item["hex"])
                self.assertEqual(identify_bytes(raw, len(raw)).as_dict(), {
                    "sha256": item["sha256"], "byteLength": item["byteLength"]
                })

    def test_mutable_inputs_cannot_retarget_snapshot(self):
        source = bytearray(b"abc")
        sequence = ByteSequence.capture(source, 3)
        source[0] = 120
        exported = bytearray(sequence.copy_bytes())
        exported[1] = 121
        self.assertEqual(sequence.copy_bytes(), b"abc")
        self.assertEqual(sequence.identify().sha256, VECTORS["cases"][1]["sha256"])

    def test_byte_identity_does_not_canonicalize_json(self):
        a, b = b'{"tempo":120}', b'{ "tempo": 120.0 }\n'
        self.assertEqual(json.loads(a), json.loads(b))
        self.assertNotEqual(identify_bytes(a, 100).sha256, identify_bytes(b, 100).sha256)

    def test_limits_and_invalid_counts(self):
        self.assert_code("SDK.RESOURCE_LIMIT", ByteSequence.capture, b"abc", 2)
        for value in (-1, 1.5, float("nan"), float("inf"), 1 << 53, True):
            with self.subTest(value=repr(value)):
                self.assert_code("SDK.INVALID_ARGUMENT", ByteSequence.capture, b"abc", value)
        self.assert_code("SDK.INVALID_ARGUMENT", ByteSequence.capture, "abc", 10)
        self.assert_code("SDK.INVALID_ARGUMENT", ByteSequence.capture, memoryview(b"abc"), 10)

    def test_ranges_never_silently_clamp(self):
        sequence = ByteSequence.capture(b"abc", 3)
        self.assertEqual(sequence.copy_range(1, 2, 2), b"bc")
        self.assertEqual(sequence.copy_range(3, 0, 0), b"")
        self.assert_code("SDK.OUT_OF_BOUNDS", sequence.copy_range, 2, 2, 2)
        self.assert_code("SDK.OUT_OF_BOUNDS", sequence.copy_range, 4, 0, 0)
        self.assert_code("SDK.RESOURCE_LIMIT", sequence.copy_range, 0, 3, 2)

    def test_serial_tanh(self):
        root = Path(__file__).resolve().parents[3]
        fixture = json.loads((root / "sdk/fixtures/serial-tanh.json").read_bytes())
        limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=8)
        source = inspect_ostfp((root / fixture["project"]).read_bytes(), limits)
        template = source.read_member("dsp.json").copy_bytes()
        self.assertEqual(template, (root / "examples/sdk/serial-tanh.dsp.json").read_bytes())
        special = {"-0": -0.0, "min-normal": sys.float_info.min, "-min-normal": -sys.float_info.min,
                   "max-finite": sys.float_info.max, "-max-finite": -sys.float_info.max, "infinity": float("inf")}
        for case in fixture["cases"]:
            with self.subTest(case=case["name"]):
                doc = json.loads(template)
                graph = doc["graphs"][0]
                node = graph["nodes"][0]
                channels = case.get("channels", 2)
                graph["channels"] = graph["inputs"][0]["channels"] = node["channels"] = channels
                node.update(case.get("set", {}))
                fixed = self._rebind_test_companion(source, doc, limits, "dsp")
                draft = migrate_ostfp_to_native_draft(fixed.original.copy_bytes(), limits)
                candidate = ostf_sdk.migrate_draft_ostfp_to_candidate(draft.output.copy_bytes(), limits)
                current = ostf_sdk.inspect_native_ostfp_candidate(candidate.output.copy_bytes(), limits)
                values = [special[v] if isinstance(v, str) else v for v in case["input"]]
                samples = struct.pack(f"<{len(values)}d", *values)
                options = dict(sampleRateHz=48000, channels=channels, includeTail=False,
                               maxFrames=len(values) // channels, maxNodeSamples=len(values), maxDelaySamples=0)
                for project in (fixed, current):
                    result = ostf_sdk.render_portable_dsp_serial(project, fixture["graph"], samples, options)
                    self.assertEqual(result["status"], "partial" if case["failure"] else "complete")
                    self.assertEqual(result["failure"], case["failure"])
                    self.assertEqual(result["completedFrames"], len(case["output"]) // channels)
                    output = struct.unpack(f"<{len(case['output'])}d", result["output"].copy_bytes())
                    for actual, expected in zip(output, case["output"]):
                        if abs(expected) <= sys.float_info.min or node["mix"] == 0:
                            self.assertEqual(struct.pack("<d", actual), struct.pack("<d", expected))
                        else:
                            self.assertLessEqual(abs(actual - expected), 2**-48 * node["ceiling"] * node["mix"])

    def test_serial_biquad(self):
        root = Path(__file__).resolve().parents[3]
        fixture = json.loads((root / "sdk/fixtures/serial-biquad.json").read_bytes())
        limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=8)
        project = inspect_ostfp((root / fixture["project"]).read_bytes(), limits)
        template = project.read_member("dsp.json").copy_bytes()
        self.assertEqual(template, (root / "examples/sdk/serial-biquad.dsp.json").read_bytes())
        for case in fixture["cases"]:
            with self.subTest(name=case["name"]):
                doc = json.loads(template)
                graph = doc["graphs"][0]
                channels = case["channels"]
                graph["channels"] = graph["inputs"][0]["channels"] = channels
                graph["nodes"][0] = dict(id=graph["nodes"][0]["id"], kind="biquad", channels=channels, **case["set"])
                graph["tailFrames"] = case.get("tailFrames", 0)
                if case.get("withGainAndDelay"):
                    graph["nodes"].insert(0, dict(id="late", kind="delay", channels=channels, delayFrames=1))
                    graph["nodes"].append(dict(id="level", kind="gain", channels=channels, gain=0.5))
                    graph["connections"][0]["to"]["id"] = "level"
                    graph["connections"][1]["from"]["id"] = "late"
                    for source, target in (("level", "shape"), ("shape", "late")):
                        graph["connections"].append({"from": dict(kind="node", id=source),
                                                     "to": dict(kind="node", id=target, port="in")})
                modified = project if case is fixture["cases"][0] else self._rebind_test_companion(project, doc, limits, "dsp")
                values = case["input"]
                samples = struct.pack(f"<{len(values)}d", *(sys.float_info.max if v == "max-finite" else v for v in values))
                frames = len(values) // channels + graph["tailFrames"]
                options = dict(channels=channels, sampleRateHz=48000, includeTail=graph["tailFrames"] > 0,
                               maxFrames=frames, maxNodeSamples=frames * channels * len(graph["nodes"]),
                               maxDelaySamples=channels if case.get("withGainAndDelay") else 0)
                if "error" in case:
                    with self.assertRaises(SdkError) as failure:
                        ostf_sdk.render_portable_dsp_serial(modified, fixture["graph"], samples, options)
                    self.assertEqual(failure.exception.diagnostic.code, case["error"])
                    continue
                expected = struct.pack(f"<{len(case['output'])}d", *case["output"])
                draft = migrate_ostfp_to_native_draft(modified.original.copy_bytes(), limits)
                candidate = ostf_sdk.migrate_draft_ostfp_to_candidate(draft.output.copy_bytes(), limits)
                current = ostf_sdk.inspect_native_ostfp_candidate(candidate.output.copy_bytes(), limits)
                if case.get("withGainAndDelay"):
                    for key in ("maxFrames", "maxNodeSamples", "maxDelaySamples"):
                        with self.assertRaises(SdkError) as failure:
                            ostf_sdk.render_portable_dsp_serial(current, fixture["graph"], samples,
                                                               {**options, key: options[key] - 1})
                        self.assertEqual(failure.exception.diagnostic.code, "SDK.RESOURCE_LIMIT", key)
                for source in (modified, modified, current):
                    result = ostf_sdk.render_portable_dsp_serial(source, fixture["graph"], samples, options)
                    self.assertEqual(result["status"], "partial" if "failure" in case else "complete")
                    self.assertEqual(result["completedFrames"], len(case["output"]) // channels)
                    self.assertEqual(result["failure"], case.get("failure"))
                    self.assertEqual(result["output"].copy_bytes(), expected)


    def test_serial_inline_fir(self):
        root = Path(__file__).resolve().parents[3]
        fixture = json.loads((root / "sdk/fixtures/serial-inline-fir.json").read_bytes())
        limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=8)
        published = inspect_ostfp((root / fixture["project"]).read_bytes(), limits)
        template = published.read_member("dsp.json").copy_bytes()
        self.assertEqual(template, (root / "examples/sdk/serial-inline-fir.dsp.json").read_bytes())
        for case in fixture["cases"]:
            with self.subTest(name=case["name"]):
                doc = json.loads(template)
                graph = doc["graphs"][0]
                channels, coefficients = case["channels"], case["kernel"]
                graph["channels"] = graph["inputs"][0]["channels"] = graph["nodes"][0]["channels"] = channels
                graph["nodes"][0]["kernel"]["coefficients"] = coefficients
                tail = graph["tailFrames"] = case.get("tailFrames", 0)
                fixed = published if case is fixture["cases"][0] else self._rebind_test_companion(published, doc, limits, "dsp")
                values = case["input"]
                frames = len(values) // channels + tail
                samples = struct.pack(f"<{len(values)}d", *(sys.float_info.max if v == "max-finite" else v for v in values))
                options = dict(channels=channels, sampleRateHz=48000, includeTail=bool(tail),
                               maxFrames=frames, maxNodeSamples=frames * channels * len(coefficients),
                               maxDelaySamples=channels * len(coefficients))
                if "error" in case:
                    with self.assertRaises(SdkError) as failure:
                        ostf_sdk.render_portable_dsp_serial(fixed, fixture["graph"], samples, options)
                    self.assertEqual(failure.exception.diagnostic.code, case["error"])
                    continue
                draft = migrate_ostfp_to_native_draft(fixed.original.copy_bytes(), limits)
                candidate = ostf_sdk.migrate_draft_ostfp_to_candidate(draft.output.copy_bytes(), limits)
                current = ostf_sdk.inspect_native_ostfp_candidate(candidate.output.copy_bytes(), limits)
                for key in ("maxFrames", "maxNodeSamples", "maxDelaySamples"):
                    with self.assertRaises(SdkError) as failure:
                        ostf_sdk.render_portable_dsp_serial(current, fixture["graph"], samples,
                                                           {**options, key: options[key] - 1})
                    self.assertEqual(failure.exception.diagnostic.code, "SDK.RESOURCE_LIMIT", key)
                for edition in (fixed, current, current):
                    result = ostf_sdk.render_portable_dsp_serial(edition, fixture["graph"], samples, options)
                    self.assertEqual(result["status"], "partial" if "failure" in case else "complete")
                    self.assertEqual(result["failure"], case.get("failure"))
                    self.assertEqual(result["completedFrames"], len(case["output"]) // channels)
                    self.assertEqual(result["output"].copy_bytes(), struct.pack(f"<{len(case['output'])}d", *case["output"]))


    def test_serial_wav_fir(self):
        root = Path(__file__).resolve().parents[3]
        fixture = json.loads((root / "sdk/fixtures/serial-wav-fir.json").read_bytes())
        limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=10)
        fixed = inspect_ostfp((root / fixture["project"]).read_bytes(), limits)
        template = fixed.read_member("dsp.json").copy_bytes()
        self.assertEqual(template, (root / "examples/sdk/serial-wav-fir.dsp.json").read_bytes())
        options = dict(channels=2, sampleRateHz=48000, includeTail=True, maxFrames=2, maxNodeSamples=8, maxDelaySamples=4)
        samples = struct.pack("<2d", *fixture["input"])
        draft = migrate_ostfp_to_native_draft(fixed.original.copy_bytes(), limits)
        candidate = ostf_sdk.migrate_draft_ostfp_to_candidate(draft.output.copy_bytes(), limits)
        current = ostf_sdk.inspect_native_ostfp_candidate(candidate.output.copy_bytes(), limits)
        for project in (fixed, current):
            for graph, values in fixture["outputs"].items():
                result = ostf_sdk.render_portable_dsp_serial(project, graph, samples, options)
                self.assertEqual(result["status"], "complete")
                self.assertEqual(result["output"].copy_bytes(), struct.pack("<4d", *values))
                for key in ("maxDelaySamples", "maxNodeSamples"):
                    with self.assertRaises(SdkError) as failure:
                        ostf_sdk.render_portable_dsp_serial(project, graph, samples, {**options, key: options[key] - 1})
                    self.assertEqual(failure.exception.diagnostic.code, "SDK.RESOURCE_LIMIT", key)

        def remove_binding(manifest):
            manifest["bindings"] = [row for row in manifest["bindings"] if row["resourceId"] != "stereo-ir"]

        for variant in fixture["errors"]:
            with self.subTest(name=variant["name"]):
                doc = json.loads(template)
                graph = next(row for row in doc["graphs"] if row["id"] == "parallel")
                graph["nodes"][0]["kernel"].update(variant.get("kernel", {}))
                rate = graph["sampleRateHz"] = variant.get("rate", options["sampleRateHz"])
                if variant.get("removePin"):
                    del doc["productionSha256"]
                project = self._rebind_test_companion(fixed, doc, limits, "dsp",
                                                      remove_binding if variant.get("removeBinding") else None)
                with self.assertRaises(SdkError) as failure:
                    ostf_sdk.render_portable_dsp_serial(project, graph["id"], samples, {**options, "sampleRateHz": rate})
                self.assertEqual(failure.exception.diagnostic.code, variant["code"])

    def test_serial_pcm24_fir(self):
        self._check_serial_wide_pcm_fir(24)

    def test_serial_pcm32_fir(self):
        self._check_serial_wide_pcm_fir(32)

    def _check_serial_wide_pcm_fir(self, bits):
        root = Path(__file__).resolve().parents[3]
        fixture = json.loads((root / f"sdk/fixtures/serial-wav{bits}-fir.json").read_bytes())
        limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=24)
        fixed = inspect_ostfp((root / fixture["project"]).read_bytes(), limits)
        template = fixed.read_member("dsp.json").copy_bytes()
        self.assertEqual(template, (root / f"examples/sdk/serial-wav{bits}-fir.dsp.json").read_bytes())
        options = dict(channels=2, sampleRateHz=48000, includeTail=True, maxFrames=2, maxNodeSamples=8, maxDelaySamples=4)
        samples = struct.pack("<2d", *fixture["input"])
        draft = migrate_ostfp_to_native_draft(fixed.original.copy_bytes(), limits)
        candidate = ostf_sdk.migrate_draft_ostfp_to_candidate(draft.output.copy_bytes(), limits)
        current = ostf_sdk.inspect_native_ostfp_candidate(candidate.output.copy_bytes(), limits)
        for project in (fixed, current):
            for graph_id in (*fixture["equivalentGraphs"], fixture["extremaGraph"]):
                values = fixture["extremaOutput"] if graph_id == fixture["extremaGraph"] else fixture["equivalentOutput"]
                result = ostf_sdk.render_portable_dsp_serial(project, graph_id, samples, options)
                self.assertEqual(result["status"], "complete", graph_id)
                self.assertEqual(result["output"].copy_bytes(), struct.pack("<4d", *values), graph_id)
        for asset in fixture["unsupportedAssets"]:
            with self.subTest(asset=asset):
                doc = json.loads(template)
                graph = next(row for row in doc["graphs"] if row["id"] == fixture["extremaGraph"])
                graph["nodes"][0]["kernel"]["assetId"] = asset
                project = self._rebind_test_companion(fixed, doc, limits, "dsp")
                with self.assertRaises(SdkError) as failure:
                    ostf_sdk.render_portable_dsp_serial(project, graph["id"], samples, options)
                self.assertEqual(failure.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")

    def test_serial_float32_fir(self):
        from ostf_sdk._generation_exchange import _inspect_pcm_wave

        root = Path(__file__).resolve().parents[3]
        fixture = json.loads((root / "sdk/fixtures/serial-wav-float-fir.json").read_bytes())
        limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=26)
        fixed = inspect_ostfp((root / fixture["project"]).read_bytes(), limits)
        template = fixed.read_member("dsp.json").copy_bytes()
        self.assertEqual(template, (root / "examples/sdk/serial-wav-float-fir.dsp.json").read_bytes())
        for asset in ("classic-f32", "extensible-f32"):
            self.assertIsNone(_inspect_pcm_wave(fixed.resolve_resource("production.json", "productionAsset", asset)))
        options = dict(channels=2, sampleRateHz=48000, includeTail=True, maxFrames=2, maxNodeSamples=8, maxDelaySamples=4)
        samples = struct.pack("<2d", *fixture["input"])
        draft = migrate_ostfp_to_native_draft(fixed.original.copy_bytes(), limits)
        candidate = ostf_sdk.migrate_draft_ostfp_to_candidate(draft.output.copy_bytes(), limits)
        current = ostf_sdk.inspect_native_ostfp_candidate(candidate.output.copy_bytes(), limits)
        for project in (fixed, current):
            for graph, values in fixture["outputs"].items():
                result = ostf_sdk.render_portable_dsp_serial(project, graph, samples, options)
                self.assertEqual(result["status"], "complete", graph)
                self.assertEqual(result["output"].copy_bytes(), struct.pack("<4d", *values), graph)
        for start_frame in fixture["nonFiniteStartFrames"]:
            with self.subTest(start_frame=start_frame):
                doc = json.loads(template)
                graph = next(row for row in doc["graphs"] if row["id"] == "parallel-f32")
                graph["nodes"][0]["kernel"]["startFrame"] = start_frame
                modified = self._rebind_test_companion(fixed, doc, limits, "dsp")
                with self.assertRaises(SdkError) as failure:
                    ostf_sdk.render_portable_dsp_serial(modified, graph["id"], samples, options)
                self.assertEqual(failure.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")

    def test_serial_pcm8_fir(self):
        from ostf_sdk._generation_exchange import _inspect_wave_samples

        root = Path(__file__).resolve().parents[3]
        fixture = json.loads((root / "sdk/fixtures/serial-wav8-fir.json").read_bytes())
        limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=16)
        fixed = inspect_ostfp((root / fixture["project"]).read_bytes(), limits)
        self.assertEqual(fixed.read_member("dsp.json").copy_bytes(),
                         (root / "examples/sdk/serial-wav8-fir.dsp.json").read_bytes())
        asset = fixed.read_member(fixture["wavMember"])
        frames, channels, rate, bits, offset, floating = _inspect_wave_samples(asset, allow_float=True)
        self.assertEqual((frames, channels, rate, bits, floating), (len(fixture["sampleBytes"]), 1, 48000, 8, False))
        self.assertEqual(list(asset.copy_range(offset, frames, frames)), fixture["sampleBytes"])
        without_pad = bytearray(asset.copy_range(0, asset.byte_length - 1, asset.byte_length))
        struct.pack_into("<I", without_pad, 4, len(without_pad) - 8)
        self.assertIsNone(_inspect_wave_samples(ByteSequence.capture(bytes(without_pad), len(without_pad)), allow_float=True))
        draft = migrate_ostfp_to_native_draft(fixed.original.copy_bytes(), limits)
        candidate = ostf_sdk.migrate_draft_ostfp_to_candidate(draft.output.copy_bytes(), limits)
        current = ostf_sdk.inspect_native_ostfp_candidate(candidate.output.copy_bytes(), limits)
        samples = struct.pack("<2d", *fixture["input"])
        options = dict(channels=2, sampleRateHz=48000, includeTail=True, maxFrames=3, maxNodeSamples=18, maxDelaySamples=6)
        for project in (fixed, current):
            result = ostf_sdk.render_portable_dsp_serial(project, fixture["graph"], samples, options)
            self.assertEqual(result["status"], "complete")
            self.assertEqual(result["output"].copy_bytes(), struct.pack("<6d", *fixture["output"]))

    def test_serial_limiter(self):
        root = Path(__file__).resolve().parents[3]
        fixture = json.loads((root / "sdk/fixtures/serial-limiter.json").read_bytes())
        limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=8)
        fixed = inspect_ostfp((root / fixture["project"]).read_bytes(), limits)
        template = fixed.read_member("dsp.json").copy_bytes()
        self.assertEqual(template, (root / "examples/sdk/serial-limiter.dsp.json").read_bytes())
        for variant in fixture["cases"]:
            with self.subTest(name=variant["name"]):
                doc = json.loads(template)
                graph = doc["graphs"][0]
                channels = variant["channels"]
                graph["channels"] = graph["inputs"][0]["channels"] = channels
                graph["nodes"][0] = dict(id="shape", kind="limiter", channels=channels, **variant["set"])
                tail = graph["tailFrames"] = variant.get("tailFrames", 0)
                graph["compensationFrames"] = variant.get("compensationFrames", 0)
                if variant.get("withGainAndDelay"):
                    graph["nodes"].extend((dict(id="level", kind="gain", channels=channels, gain=2),
                                           dict(id="late", kind="delay", channels=channels, delayFrames=1)))
                    graph["connections"][0]["to"]["id"] = "level"
                    graph["connections"][1]["from"]["id"] = "late"
                    for source, target in (("level", "shape"), ("shape", "late")):
                        graph["connections"].append({"from": dict(kind="node", id=source),
                                                     "to": dict(kind="node", id=target, port="in")})
                graph_id = variant.get("exampleGraph", fixture["graph"])
                if "exampleGraph" in variant:
                    bundled = next(candidate for candidate in doc["graphs"] if candidate["id"] == graph_id)
                    for field in ("nodes", "compensationFrames", "tailFrames"):
                        self.assertEqual(bundled[field], graph[field])
                project = (fixed if variant is fixture["cases"][0] or "exampleGraph" in variant
                           else self._rebind_test_companion(fixed, doc, limits, "dsp"))
                values = variant["input"]
                samples = struct.pack(f"<{len(values)}d", *values)
                frames = len(values) // channels + tail
                options = dict(channels=channels, sampleRateHz=48000, includeTail=bool(tail), maxFrames=frames,
                               maxNodeSamples=frames * channels * len(graph["nodes"]),
                               maxDelaySamples=variant.get("maxDelaySamples", channels if variant.get("withGainAndDelay") else 0))
                if "error" in variant:
                    with self.assertRaises(SdkError) as failure:
                        ostf_sdk.render_portable_dsp_serial(project, graph_id, samples, options)
                    self.assertEqual(failure.exception.diagnostic.code, variant["error"])
                    continue
                draft = migrate_ostfp_to_native_draft(project.original.copy_bytes(), limits)
                candidate = ostf_sdk.migrate_draft_ostfp_to_candidate(draft.output.copy_bytes(), limits)
                current = ostf_sdk.inspect_native_ostfp_candidate(candidate.output.copy_bytes(), limits)
                for edition in (project, current, current):
                    result = ostf_sdk.render_portable_dsp_serial(edition, graph_id, samples, options)
                    self.assertEqual(result["status"], "partial" if "failure" in variant else "complete")
                    self.assertEqual(result["completedFrames"], len(variant["output"]) // channels)
                    self.assertEqual(result["compensationFrames"], graph["compensationFrames"])
                    self.assertEqual(result["failure"], variant.get("failure"))
                    pcm = struct.unpack(f"<{len(variant['output'])}d", result["output"].copy_bytes())
                    for actual, expected in zip(pcm, variant["output"]):
                        if variant.get("tolerance") and expected != 0:
                            self.assertLessEqual(abs(actual - expected), variant["tolerance"])
                        else:
                            self.assertEqual(struct.pack("<d", actual), struct.pack("<d", expected))

    def test_serial_compressor(self):
        root = Path(__file__).resolve().parents[3]
        fixture = json.loads((root / "sdk/fixtures/serial-compressor.json").read_bytes())
        limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=8)
        fixed = inspect_ostfp((root / fixture["project"]).read_bytes(), limits)
        template = fixed.read_member("dsp.json").copy_bytes()
        self.assertEqual(template, (root / "examples/sdk/serial-compressor.dsp.json").read_bytes())
        keyed = json.loads(template)
        graph = keyed["graphs"][0]
        graph["inputs"].append(dict(id="key", binding="sidechain", required=True, channels=graph["channels"]))
        graph["connections"].append({"from": dict(kind="input", id="key"),
                                     "to": dict(kind="node", id=graph["nodes"][0]["id"], port="detector")})
        keyed_project = self._rebind_test_companion(fixed, keyed, limits, "dsp")
        signal = bytes(graph["channels"] * 8)
        invocation = dict(channels=graph["channels"], sampleRateHz=48000, includeTail=False,
                          maxFrames=1, maxNodeSamples=16, maxDelaySamples=0)
        for supplied, code, pointer in (({}, "SDK.UNRESOLVED_RESOURCE", "/invocation/sidechain"),
                                         (dict(sidechain=dict(portId="other", inputF64le=signal)),
                                          "SDK.INVALID_ARGUMENT", "/invocation/sidechain/portId")):
            with self.assertRaises(SdkError) as failure:
                ostf_sdk.render_portable_dsp_serial(keyed_project, fixture["graph"], signal, {**invocation, **supplied})
            self.assertEqual((failure.exception.diagnostic.code, failure.exception.pointer), (code, pointer))
        for variant in fixture["cases"]:
            with self.subTest(name=variant["name"]):
                doc = json.loads(template)
                graph = doc["graphs"][0]
                channels = variant["channels"]
                graph["channels"] = graph["inputs"][0]["channels"] = channels
                graph["nodes"][0] = dict(id="shape", kind="compressor", channels=channels, **variant["set"])
                if variant.get("externalDetector"):
                    graph["connections"].append({"from": dict(kind="input", id="main"),
                                                 "to": dict(kind="node", id="shape", port="detector")})
                project = fixed if variant is fixture["cases"][0] else self._rebind_test_companion(fixed, doc, limits, "dsp")
                values = variant["input"]
                samples = struct.pack(f"<{len(values)}d", *values)
                options = dict(channels=channels, sampleRateHz=48000, includeTail=False,
                               maxFrames=len(values) // channels, maxNodeSamples=len(values), maxDelaySamples=0)
                if "error" in variant:
                    with self.assertRaises(SdkError) as failure:
                        ostf_sdk.render_portable_dsp_serial(project, fixture["graph"], samples, options)
                    self.assertEqual(failure.exception.diagnostic.code, variant["error"])
                    continue
                draft = migrate_ostfp_to_native_draft(project.original.copy_bytes(), limits)
                candidate = ostf_sdk.migrate_draft_ostfp_to_candidate(draft.output.copy_bytes(), limits)
                current = ostf_sdk.inspect_native_ostfp_candidate(candidate.output.copy_bytes(), limits)
                for edition in (project, current, current):
                    result = ostf_sdk.render_portable_dsp_serial(edition, fixture["graph"], samples, options)
                    self.assertEqual(result["status"], "partial" if "failure" in variant else "complete")
                    self.assertEqual(result["failure"], variant.get("failure"))
                    self.assertEqual(result["completedFrames"], len(variant["output"]) // channels)
                    pcm = struct.unpack(f"<{len(variant['output'])}d", result["output"].copy_bytes())
                    for actual, expected in zip(pcm, variant["output"]):
                        if expected == 0:
                            self.assertEqual(struct.pack("<d", actual), bytes(8))
                        else:
                            self.assertLessEqual(abs(actual - expected), variant["tolerance"] * max(1, abs(expected)))

    def test_serial_resource_fir(self):
        root = Path(__file__).resolve().parents[3]
        fixture = json.loads((root / "sdk/fixtures/serial-resource-fir.json").read_bytes())
        limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=8)
        fixed = inspect_ostfp((root / fixture["project"]).read_bytes(), limits)
        template = fixed.read_member("dsp.json").copy_bytes()
        self.assertEqual(template, (root / "examples/sdk/serial-resource-fir.dsp.json").read_bytes())
        source = fixed.read_member(fixture["resourceMember"])
        self.assertEqual(source.copy_bytes(), struct.pack("<3d", *fixture["coefficients"]))
        options = dict(channels=1, sampleRateHz=48000, includeTail=True, maxFrames=3, maxNodeSamples=9, maxDelaySamples=3)
        samples = struct.pack("<d", fixture["input"][0])
        draft = migrate_ostfp_to_native_draft(fixed.original.copy_bytes(), limits)
        candidate = ostf_sdk.migrate_draft_ostfp_to_candidate(draft.output.copy_bytes(), limits)
        current = ostf_sdk.inspect_native_ostfp_candidate(candidate.output.copy_bytes(), limits)
        for edition in (fixed, current):
            result = ostf_sdk.render_portable_dsp_serial(edition, fixture["graph"], samples, options)
            self.assertEqual(result["status"], "complete")
            self.assertEqual(result["output"].copy_bytes(), struct.pack("<3d", *fixture["output"]))
            for key in ("maxNodeSamples", "maxDelaySamples"):
                with self.assertRaises(SdkError) as failure:
                    ostf_sdk.render_portable_dsp_serial(edition, fixture["graph"], samples,
                                                       {**options, key: options[key] - 1})
                self.assertEqual(failure.exception.diagnostic.code, "SDK.RESOURCE_LIMIT")
        for mode, code in fixture["errors"].items():
            with self.subTest(mode=mode):
                manifest = json.loads(fixed.read_member("manifest.json").copy_bytes())
                doc = json.loads(template)
                resource = source
                if mode == "unbound":
                    manifest["bindings"] = []
                if mode == "wrong-kind":
                    doc["resources"][0]["kind"] = "other"
                if mode == "wrong-count":
                    doc["graphs"][0]["nodes"][0]["kernel"]["coefficientCount"] = fixture["coefficientCount"] - 1
                if mode == "non-finite":
                    altered = struct.pack("<d", float("nan")) + source.copy_bytes()[8:]
                    resource = ByteSequence.capture(altered, len(altered))
                    doc["resources"][0]["sha256"] = manifest["assets"][0]["sha256"] = resource.identify().sha256
                dsp = ByteSequence.capture(json.dumps(doc).encode(), 65536)
                manifest["documents"][0]["sha256"] = dsp.identify().sha256
                archive = _write_stored_ostfp(fixed.score_path, fixed.read_member("mimetype"),
                                              ByteSequence.capture(json.dumps(manifest).encode(), 65536), fixed.score.original,
                                              [("dsp.json", dsp), (fixture["resourceMember"], resource)], limits)
                variant = inspect_ostfp(archive.copy_bytes(), limits)
                with self.assertRaises(SdkError) as failure:
                    ostf_sdk.render_portable_dsp_serial(variant, fixture["graph"], samples, options)
                self.assertEqual(failure.exception.diagnostic.code, code)


class LiteConversionTests(unittest.TestCase):
    def test_practice_chart_cli_round_trip(self):
        from ostf_sdk.lite_cli import main

        source = Path(__file__).resolve().parents[3] / "examples" / "sdk" / "practice.ostfl"
        with TemporaryDirectory() as work:
            core_file = Path(work) / "practice.ostf"
            restored = Path(work) / "restored.ostfl"
            report_file = Path(work) / "expand-report.json"
            self.assertEqual(main(["expand", str(source), str(core_file), "--report", str(report_file)]), 0)
            self.assertEqual(main(["collapse", str(core_file), str(restored)]), 0)
            core = json.loads(core_file.read_bytes())
            note = core["tracks"][0]["clips"][0]["notes"][0]
            self.assertEqual((core["ppq"], core["timeline"]["duration"], note["start"], note["duration"]),
                             (960, 5760, 320, 240))
            self.assertNotIn("velocity", note)
            self.assertEqual([chord["id"] for chord in core["harmony"]["chords"]], ["lite.chord.1.1"])
            self.assertEqual([phrase["text"] for phrase in core["lyrics"]["phrases"]], [""])
            report = json.loads(report_file.read_bytes())
            for field, path in [("source", source), ("output", core_file)]:
                data = path.read_bytes()
                self.assertEqual(report[field], {"uri": path.as_uri(), **identify_bytes(data, len(data)).as_dict(),
                                                 "mediaType": "application/json"})
            self.assertEqual(json.loads(restored.read_bytes()), {**json.loads(source.read_bytes()), "melodyName": "Melody"})

    def test_unicode_15_zip_path_combining_and_casefold(self):
        from ostf_sdk._zip_path import decode_zip_path, zip_path_key

        canonical = "\u00c0\U00011f41/\u1100\u1161\u11a8"
        nfc = "\u00c0\U00011f41/\uac01"
        self.assertEqual(decode_zip_path(nfc.encode(), 0x800), nfc)
        self.assertEqual(zip_path_key(canonical), "\u00e0\U00011f41/\uac01")
        with self.assertRaises(SdkError):
            decode_zip_path("a\u0300\U00011f41".encode(), 0x800)

    def test_shared_numeric_unicode_and_byte_boundary_expectations(self):
        cases = json.loads(
            (Path(__file__).resolve().parents[2] / "fixtures" / "lite-cases.json").read_text(encoding="utf-8")
        )["cases"]
        for item in cases:
            with self.subTest(case=item["id"]):
                raw = item["sourceJson"].encode("utf-8")
                if "errorCode" in item:
                    with self.assertRaises(SdkError) as rejected:
                        convert_lite_to_core(raw, len(raw), 4096, 16)
                    self.assertEqual(rejected.exception.diagnostic.code, item["errorCode"])
                    continue
                result = convert_lite_to_core(raw, len(raw), 4096, 16)
                output = result.output.copy_bytes()
                text = output.decode("utf-8")
                self.assertIn(item["title"], text)
                core = json.loads(text)
                self.assertEqual(core["song"]["title"], item["title"])
                self.assertEqual(core["timeline"]["tempoChanges"][0]["bpm"], item["tempo"])
                note = core["tracks"][0]["clips"][0]["notes"][0]
                self.assertEqual(note["start"], item["noteStart"])
                self.assertEqual(note["duration"], item["noteDuration"])
                self.assertEqual(result.original.copy_bytes(), raw)
                self.assertEqual(result.output_identity.byte_length, len(output))
                self.assertEqual(convert_lite_to_core(raw, len(raw), len(output), 16).output.copy_bytes(), output)
                with self.assertRaises(SdkError) as rejected:
                    convert_lite_to_core(raw, len(raw), len(output) - 1, 16)
                self.assertEqual(rejected.exception.diagnostic.code, "SDK.RESOURCE_LIMIT")


def strict_score_loss_cases(vectors):
    core = vectors["core"]
    written = deepcopy(core)
    written["tracks"][0]["clips"][0]["midiEvents"] = vectors["writtenPerformance"]["midiEvents"]
    written["notation"] = vectors["writtenPerformance"]["notation"]
    return (
        ({**core, "tracks": [*core["tracks"], vectors["additionalTrack"]]}, [("/tracks", "multiple-tracks")]),
        ({**core, "song": {**core["song"], "primaryLyricDocumentId": "lite.lyrics"}, "lyrics": vectors["parallelLyrics"]},
         [("/lyrics/documents", "lyrics-structure"), ("/lyrics/phrases", "lyrics-structure")]),
        (written, [("/tracks/0/clips/0/midiEvents", "midi-expression"), ("/notation", "notation-data")]),
    )


class LiteCollapseReportTests(unittest.TestCase):
    def test_strict_report_and_bounded_refusals(self):
        vectors = json.loads(
            (Path(__file__).resolve().parents[2] / "fixtures" / "lite-collapse-cases.json").read_text(encoding="utf-8")
        )
        locations = LiteConversionLocations(vectors["sourceUri"], vectors["outputUri"])

        def artifact(uri, data):
            return {"uri": uri, **identify_bytes(data, len(data)).as_dict(), "mediaType": "application/json"}

        def convert(raw):
            return convert_core_to_lite(raw, len(raw), 4096, 128, locations=locations)

        raw = json.dumps(vectors["core"], ensure_ascii=False).encode("utf-8")
        result = convert(raw)
        output = result.output.copy_bytes()
        self.assertEqual(json.loads(output), vectors["canonicalLite"])
        self.assertEqual(result.report["status"], "completed")
        self.assertEqual(result.report["direction"], "collapse")
        self.assertEqual(result.report["policy"], "strict")
        self.assertEqual(result.report["losses"], [])
        self.assertEqual(result.report["source"], artifact(locations.source_uri, raw))
        self.assertEqual(result.report["output"], artifact(locations.output_uri, output))

        for case in vectors["barPatterns"]:
            bars = case["bars"]
            with self.subTest(bars=bars):
                song = {"format": "OSTF-Lite", "version": "1.0.0", "title": "Cadence",
                        "sections": [{"name": "A", "bars": len(bars), "chords": bars}]}
                raw_lite = json.dumps(song).encode("utf-8")
                expanded = convert_lite_to_core(raw_lite, len(raw_lite), 4096, 128)
                collapsed = convert(expanded.output.copy_bytes())
                section = json.loads(collapsed.output.copy_bytes())["sections"][0]
                if case["canonical"] is None:
                    self.assertNotIn("chords", section)
                else:
                    self.assertEqual(section["chords"], case["canonical"])
                replay = convert_lite_to_core(collapsed.output.copy_bytes(), 4096, 4096, 128)
                self.assertEqual(replay.output.copy_bytes(), expanded.output.copy_bytes())

        for score, expected in strict_score_loss_cases(vectors):
            source = json.dumps(score, ensure_ascii=False).encode("utf-8")
            with self.assertRaises(LiteCollapseError) as refused:
                convert(source)
            report = refused.exception.report
            self.assertEqual(report["source"], artifact(locations.source_uri, source))
            self.assertNotIn("output", report)
            self.assertEqual([(row["pointer"], row["code"]) for row in report["losses"]], expected)
        for item in vectors["refusals"]:
            with self.subTest(case=item["id"]):
                core = deepcopy(vectors["core"])
                clip = core["tracks"][0]["clips"][0]
                note = clip["notes"][0]
                clip["notes"] = [
                    {**note, "id": f"authored.note.{i + 1}"} for i in range(item["replacementNotes"])
                ]
                raw = json.dumps(core, ensure_ascii=False).encode("utf-8")
                with self.assertRaises(LiteCollapseError) as refused:
                    convert(raw)
                error = refused.exception
                self.assertEqual(error.truncated, item["truncated"])
                report = error.report
                self.assertEqual(report["status"], "rejected")
                self.assertNotIn("output", report)
                self.assertEqual(report["source"], artifact(locations.source_uri, raw))
                self.assertEqual(
                    [(loss["code"], loss["pointer"], loss["documentPath"]) for loss in report["losses"]],
                    [("identity-change", f"/tracks/0/clips/0/notes/{i}/id", locations.source_uri)
                     for i in range(item["recordedLosses"])],
                )


class LiteWrapperAndProjectionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.vectors = json.loads(
            (Path(__file__).resolve().parents[2] / "fixtures" / "lite-collapse-cases.json").read_text(encoding="utf-8")
        )
        cls.locations = LiteConversionLocations(cls.vectors["sourceUri"], cls.vectors["outputUri"])

    def test_core_to_lite_result_preserves_sdk_errors(self):
        from ostf_sdk import convert_core_to_lite_result

        source = json.dumps(self.vectors["core"]).encode()
        cases = (
            (source, 4096, [], "SDK.INVALID_ARGUMENT"),
            (source, 0, None, "SDK.RESOURCE_LIMIT"),
            (b"{", 4096, None, "SDK.INVALID_JSON"),
        )
        for data, output_limit, omissions, code in cases:
            with self.subTest(code=code), self.assertRaises(SdkError) as error:
                convert_core_to_lite_result(data, 65536, output_limit, 16, self.locations, omit_song_fields=omissions)
            self.assertEqual(error.exception.diagnostic.code, code)

    def test_conversion_and_validation_edition_and_precision_boundaries(self):
        from ostf_sdk import package_score
        from ostf_sdk.conversion import convert_ostfp_to_lite_result
        from ostf_sdk.validation import validate_edition_ostfp, validate_ostfp

        core = self.vectors["core"]
        limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=3)
        locations = LiteConversionLocations("rehearsal.ostfp", "chart.ostfl")

        def pack(source, title):
            return package_score(source, limits, "rehearsal", title).original.copy_bytes()

        def convert(source):
            return convert_ostfp_to_lite_result(source, limits, "rehearsal", 4096, 16, locations)

        core_bytes = json.dumps(core, separators=(",", ":")).encode("utf-8")
        baseline = pack(core_bytes, core["song"]["title"])
        candidate_score = (Path(__file__).resolve().parents[3] /
                           "examples/sdk/decimal-clocks.candidate.ostf").read_bytes()
        candidate = pack(candidate_score, json.loads(candidate_score)["song"]["title"])
        for report, raw in ((validate_ostfp(baseline, limits), baseline),
                            (validate_edition_ostfp(candidate, limits), candidate)):
            self.assertIsNone(report.error)
            self.assertFalse(report.diagnostics)
            self.assertEqual(report.project.original.copy_bytes(), raw)
        self.assertEqual(validate_ostfp(candidate, limits).error.code, "SDK.UNSUPPORTED_FORMAT")
        self.assertEqual(validate_edition_ostfp(baseline, limits).error.code, "SDK.UNSUPPORTED_FORMAT")

        complete = convert(baseline)
        self.assertEqual(complete.status, "complete")
        self.assertFalse(complete.report["losses"])
        self.assertEqual(json.loads(complete.candidate.copy_bytes()), self.vectors["canonicalLite"])
        with self.assertRaises(SdkError) as unsupported:
            convert(candidate)
        self.assertEqual(unsupported.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")

        precise = pack(core_bytes.replace(b'"bpm":120', b'"bpm":120.50000000000000001'), core["song"]["title"])
        self.assertIsNone(validate_ostfp(precise, limits).error)
        with self.assertRaises(SdkError) as precision:
            convert(precise)
        self.assertEqual(precision.exception.diagnostic.code, "SDK.NUMBER_RANGE")

    def test_wrapper_reports_archive_identity_and_separate_document_findings(self):
        from ostf_sdk import convert_ostfp_to_lite_result

        core, wrapper = self.vectors["core"], self.vectors["wrapper"]
        limits = OstfpLimits(262144, 80, 262144)
        mime = "application/vnd.ostf-project+zip"

        def package_bytes(score, title, score_path=wrapper["scorePath"], supplement_count=0):
            score_bytes = json.dumps(score, ensure_ascii=False).encode("utf-8")
            supplement = b"{}"
            sha256 = identify_bytes(supplement, len(supplement)).sha256
            documents = [{"id": f"extra.{i}", "path": f"extra/{i}.json", "role": "supplement",
                          "family": "Example-Supplement", "version": "1.0.0", "sha256": sha256}
                         for i in range(supplement_count)]
            manifest = {
                "packageFormat": "OSTFP", "packageVersion": "1.4.0", "projectId": wrapper["projectId"], "title": title,
                "score": {"path": score_path, "format": "OSTF", "version": "5.4.0",
                          "sha256": identify_bytes(score_bytes, len(score_bytes)).sha256},
                "documents": documents, "assets": [], "bindings": [],
            }
            stream = BytesIO()
            with ZipFile(stream, "w", compression=ZIP_STORED) as archive:
                archive.writestr("mimetype", mime)
                archive.writestr("manifest.json", json.dumps(manifest, ensure_ascii=False))
                archive.writestr(score_path, score_bytes)
                for doc in documents:
                    archive.writestr(doc["path"], supplement)
            return stream.getvalue()

        def convert(raw):
            return convert_ostfp_to_lite(raw, limits, wrapper["projectId"], 4096, 16, locations=self.locations)

        raw = package_bytes(core, core["song"]["title"])
        result = convert(raw)
        self.assertEqual(json.loads(result.output.copy_bytes()), self.vectors["canonicalLite"])
        self.assertEqual(result.original.copy_bytes(), raw)
        self.assertEqual(result.source_identity, identify_bytes(raw, len(raw)))
        self.assertEqual(result.report["source"]["mediaType"], mime)
        outcome = convert_ostfp_to_lite_result(raw, limits, wrapper["projectId"], 4096, 16, self.locations)
        self.assertEqual(outcome.status, "complete")
        self.assertEqual(outcome.report, result.report)
        self.assertEqual(outcome.candidate.copy_bytes(), result.output.copy_bytes())
        with self.assertRaises(LiteCollapseError) as retained:
            convert_ostfp_to_lite(raw, limits, None, 4096, 16, locations=self.locations)
        self.assertEqual([(loss["documentPath"], loss["pointer"], loss["code"]) for loss in retained.exception.report["losses"]],
                         [("manifest.json", "/projectId", "identity-change")])

        annotated = deepcopy(core)
        annotated["song"].update(subtitle="Rehearsal", languages=["ja"])
        nested = "music/rehearsal.ostf"
        raw = package_bytes(annotated, annotated["song"]["title"], nested)
        fields = ["subtitle", "languages"]

        def project(source, omissions, project_id=wrapper["projectId"]):
            return project_ostfp_to_lite(source, limits, project_id, 4096, 16, omissions, self.locations)

        projected = project(raw, fields)
        self.assertEqual(json.loads(projected.output.copy_bytes()), self.vectors["canonicalLite"])
        self.assertEqual(projected.original.copy_bytes(), raw)
        self.assertEqual(projected.report["source"], {"uri": self.locations.source_uri,
                         **identify_bytes(raw, len(raw)).as_dict(), "mediaType": mime})
        self.assertEqual([(l["documentPath"], l["pointer"], l["severity"]) for l in projected.report["losses"]],
                         [(nested, "/song/" + key, "information-loss") for key in fields])
        companion = package_bytes(annotated, annotated["song"]["title"], nested, 1)
        for source, omissions, project_id, expected in [
            (raw, ["subtitle"], wrapper["projectId"], [(nested, "/song/languages")]),
            (raw, fields, "other", [("manifest.json", "/projectId")]),
            (companion, fields, wrapper["projectId"], [("manifest.json", "/documents"), ("extra/0.json", "")]),
        ]:
            with self.assertRaises(LiteCollapseError) as caught:
                project(source, omissions, project_id)
            report = caught.exception.report
            self.assertEqual((report["policy"], report["status"]), ("allow-loss", "rejected"))
            self.assertNotIn("output", report)
            self.assertEqual([(loss["documentPath"], loss["pointer"]) for loss in report["losses"]], expected)
        for omissions, project_id in [([], wrapper["projectId"]), (fields, None)]:
            with self.assertRaises(SdkError) as caught:
                project(raw, omissions, project_id)
            self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        with self.assertRaises(SdkError) as caught:
            convert_ostfp_to_lite_result(raw, limits, None, 4096, 16, self.locations, omit_song_fields=fields)
        self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")

        changed = deepcopy(core)
        changed["tracks"][0]["clips"][0]["notes"][0]["id"] = wrapper["differentNoteId"]
        with self.assertRaises(LiteCollapseError) as rejected:
            convert(package_bytes(changed, wrapper["differentTitle"]))
        report = rejected.exception.report
        self.assertEqual([[loss["documentPath"], loss["pointer"]] for loss in report["losses"]],
                         wrapper["expectedRefusals"])
        self.assertNotIn("output", report)
        score_path = "arrangement/melody.ostf"
        for score, score_losses in strict_score_loss_cases(self.vectors):
            source = package_bytes(score, wrapper["differentTitle"], score_path)
            with self.assertRaises(LiteCollapseError) as rejected:
                convert(source)
            report = rejected.exception.report
            self.assertEqual(report["source"]["sha256"], identify_bytes(source, len(source)).sha256)
            self.assertEqual(report["source"]["byteLength"], len(source))
            self.assertEqual(report["source"]["mediaType"], mime)
            self.assertNotIn("output", report)
            self.assertEqual([(item["documentPath"], item["pointer"], item["code"]) for item in report["losses"]],
                             [("manifest.json", "/title", "unsupported-field"),
                              *((score_path, ptr, code) for ptr, code in score_losses)])

        for count in (63, 64):
            with self.subTest(supplement_count=count), self.assertRaises(LiteCollapseError) as rejected:
                convert(package_bytes(core, core["song"]["title"], supplement_count=count))
            self.assertEqual(rejected.exception.truncated, count == 64)
            losses = rejected.exception.report["losses"]
            self.assertEqual(len(losses), 64)
            self.assertEqual(losses[-1]["documentPath"], "extra/62.json")
        examples = Path(__file__).resolve().parents[3] / "reference" / "ostf-5.4.0" / "examples"
        for case in self.vectors["fixedPackageCompanions"]:
            with self.subTest(archive=case["archive"]):
                source = (examples / case["archive"]).read_bytes()
                with self.assertRaises(LiteCollapseError) as rejected:
                    convert_ostfp_to_lite(source, limits, case["projectId"], 4096, 10000, locations=self.locations)
                self.assertFalse(rejected.exception.truncated)
                report = rejected.exception.report
                self.assertEqual(report["source"], {"uri": self.locations.source_uri, "mediaType": mime,
                                                    **identify_bytes(source, len(source)).as_dict()})
                self.assertNotIn("output", report)
                omitted = [loss for loss in report["losses"] if loss["code"] == "unsupported-companion"]
                self.assertEqual([(loss["documentPath"], loss["pointer"]) for loss in omitted],
                                 [("manifest.json", "/documents"), *((path, "") for path in case["paths"])])

    def test_explicit_metadata_projection_reports_each_loss_and_preserves_source(self):
        changed = deepcopy(self.vectors["core"])
        case = self.vectors["metadataProjection"]
        changed["song"].update(subtitle=case["subtitle"], languages=case["languages"])
        raw = json.dumps(changed, ensure_ascii=False).encode("utf-8")

        def convert(fields):
            return project_core_to_lite(raw, len(raw), 4096, 16, fields, self.locations)

        result = convert(case["omit"])
        self.assertEqual(json.loads(result.output.copy_bytes()), self.vectors["canonicalLite"])
        self.assertEqual(result.original.copy_bytes(), raw)
        self.assertEqual(result.report["policy"], "allow-loss")
        self.assertEqual([loss["pointer"] for loss in result.report["losses"]], case["expectedPointers"])
        with self.assertRaises(LiteCollapseError) as rejected:
            convert(["subtitle"])
        self.assertEqual(rejected.exception.pointer, "/song/languages")
        report = rejected.exception.report
        self.assertEqual((report["policy"], report["status"]), ("allow-loss", "rejected"))
        self.assertEqual(report["source"], {"uri": self.locations.source_uri,
                         **identify_bytes(raw, len(raw)).as_dict(), "mediaType": "application/json"})
        self.assertNotIn("output", report)
        self.assertEqual([(row["documentPath"], row["pointer"], row["severity"]) for row in report["losses"]],
                         [(self.locations.source_uri, "/song/languages", "not-representable")])
        self.assertIn("Requested Song omissions: subtitle.", report["details"])


class EfficientInventoryResponseTests(unittest.TestCase):
    def test_envelope_inventory_and_local_binding_evidence(self):
        directory = Path(__file__).resolve().parents[2] / "fixtures"
        fixture = json.loads((directory / "efficient-inventory-cases.json").read_text(encoding="utf-8"))
        core = json.loads((directory / "lite-collapse-cases.json").read_text(encoding="utf-8"))["core"]
        score_path, asset_path = fixture["scorePath"], fixture["assetPath"]

        def encode(value):
            return json.dumps(value, ensure_ascii=False).encode("utf-8")

        def identity(raw):
            return identify_bytes(raw, len(raw)).as_dict()

        asset = fixture["assetText"].encode("utf-8")
        asset_identity = identity(asset)
        media_type = fixture["mediaType"]
        core["resources"] = [{"id": fixture["resourceId"], "kind": "audio", "uri": asset_path,
                              "mediaType": media_type, **asset_identity}]
        score = encode(core)
        score_identity = identity(score)
        manifest = {
            "packageFormat": "OSTFP", "packageVersion": "1.4.0", "projectId": fixture["projectId"],
            "title": core["song"]["title"], "documents": [],
            "score": {"path": score_path, "format": "OSTF", "version": "5.4.0", "sha256": score_identity["sha256"]},
            "assets": [{"id": fixture["assetId"], "path": asset_path, "purpose": "audioSource",
                        "sha256": asset_identity["sha256"], "mediaType": media_type, "sizeBytes": len(asset)}],
            "bindings": [{"documentPath": score_path, "resourceKind": "coreResource",
                          "resourceId": fixture["resourceId"], "assetId": fixture["assetId"]}],
        }
        manifest_bytes = encode(manifest)
        value = {
            "format": "OSTF-Transfer-Inventory", "version": "1.0.0", "projectId": fixture["projectId"],
            "kind": "full-project", "closure": "closed", "manifestPath": "manifest.json", "manifest": manifest,
            "members": [
                {"path": "manifest.json", "mediaType": "application/json", "blob": identity(manifest_bytes)},
                {"path": score_path, "mediaType": "application/json", "blob": score_identity},
                {"path": asset_path, "mediaType": media_type, "blob": asset_identity},
            ],
        }
        inventory = (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
        record = {**identity(inventory), "dataBase64": b64encode(inventory).decode("ascii"), "value": value}
        message = {"protocol": "OSTF-Efficient-Exchange", "protocolVersion": "1.0.0",
                   "messageId": fixture["messageId"], "inReplyTo": fixture["inReplyTo"],
                   "operation": "inventory", "payload": {"record": record}}
        raw = encode(message)
        local = {"manifest.json": ByteSequence.capture(manifest_bytes, 4096),
                 score_path: ByteSequence.capture(score, 4096)}
        result = inspect_efficient_inventory_response(raw, 65536, 16384, local)
        self.assertEqual(result.message_id, fixture["messageId"])
        self.assertEqual(result.in_reply_to, fixture["inReplyTo"])
        self.assertEqual(result.original.copy_bytes(), raw)
        self.assertEqual(result.inventory_bytes.copy_bytes(), inventory)
        self.assertEqual([[entry.path, entry.status] for entry in result.availability], fixture["expectedMemberStates"])
        self.assertEqual([entry.status for entry in result.binding_evidence], [fixture["expectedBindingStatus"]])
        fragment = inspect_efficient_fragment_request(encode({
            "protocol": message["protocol"], "protocolVersion": message["protocolVersion"],
            "operation": "fragmentRequest", "messageId": "fragment.1",
            "payload": {"inventory": result.inventory_identity.as_dict(), "maxBytes": 4096,
                        "includeDeclaredDependencies": True, "selectors": [
                            {"id": "title", "documentPath": score_path, "pointer": "/song/title", "purpose": "context"},
                            {"id": "missing", "documentPath": score_path, "pointer": "/tracks/01", "purpose": "context"},
                        ]},
        }), 4096, 8)
        payload = json.loads(resolve_efficient_fragment(fragment, result, local, 4096).copy_bytes())
        self.assertEqual(payload["entries"][0]["value"], manifest["title"])
        self.assertEqual(payload["entries"][0]["documentSha256"], score_identity["sha256"])
        self.assertEqual(payload["omissions"][0]["reason"], "not-found")
        self.assertFalse(payload["selectionComplete"])
        self.assertEqual(payload["dependencyClosure"], "incomplete")
        response = {"protocol": message["protocol"], "protocolVersion": message["protocolVersion"],
                    "messageId": "fragment.reply", "inReplyTo": fragment.message_id,
                    "operation": "fragment", "payload": payload}
        inspected = inspect_efficient_fragment_response(encode(response), 4096, fragment, result)
        self.assertEqual((inspected.entry_count, inspected.omission_count), (1, 1))
        duplicate = {**payload, "entries": payload["entries"] * 2}
        with self.assertRaises(SdkError):
            inspect_efficient_fragment_response(encode({**response, "payload": duplicate}), 4096, fragment, result)
        with self.assertRaises(SdkError) as limit:
            resolve_efficient_fragment(fragment, result, local, 1)
        self.assertEqual(limit.exception.diagnostic.code, "SDK.RESOURCE_LIMIT")
        record["value"] = {**value, "kind": "musical-snapshot"}
        with self.assertRaises(SdkError) as rejected:
            inspect_efficient_inventory_response(encode(message), 65536, 16384)
        self.assertEqual(rejected.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")


class EfficientBlobTests(unittest.TestCase):
    def test_musical_snapshot_projection(self):
        from ostf_sdk import make_musical_snapshot_inventory, project_ostfp_musical_snapshot
        limits = OstfpLimits(max_archive_bytes=2000000, max_members=100, max_expanded_bytes=2000000)
        root = Path(__file__).resolve().parents[3]
        examples = root / "reference/ostf-5.4.0/examples"
        vectors = json.loads((root / "sdk/fixtures/musical-snapshot-projection.json").read_text())
        for vector in vectors:
            source = (examples / (vector["source"] + ".ostfp")).read_bytes()
            parent = inspect_ostfp(source, limits)
            result = project_ostfp_musical_snapshot(source, limits)
            snapshot = result.snapshot
            self.assertEqual(result.original.copy_bytes(), source)
            self.assertEqual(result.omitted_member_paths, tuple(vector["omitted"]))
            self.assertEqual(snapshot.original.identify().sha256, vector["outputSha256"])
            self.assertEqual(set(snapshot.member_paths), set(parent.member_paths) - set(vector["omitted"]))
            for path in set(snapshot.member_paths) - {"manifest.json"}:
                self.assertEqual(snapshot.read_member(path).copy_bytes(), parent.read_member(path).copy_bytes())
            self.assertEqual(make_musical_snapshot_inventory(snapshot.original.copy_bytes(), limits, 100000, 300000).inventory.kind,
                             "musical-snapshot")
            if vector["source"] != "10-generative-portable-project":
                continue
            manifest = json.loads(parent.read_member("manifest.json").copy_bytes())
            history = next(doc for doc in manifest["documents"] if doc["role"] == "generation")
            doc = json.loads(parent.read_member(history["path"]).copy_bytes())
            asset = next(row for row in manifest["assets"] if row["path"] == "resources/two-tap.f64le")
            doc["resources"].append(dict(id="history-coefficients", kind="other", uri=asset["path"],
                                         sha256=asset["sha256"], byteLength=asset["sizeBytes"], mediaType=asset["mediaType"]))
            changed = ByteSequence.capture(json.dumps(doc).encode(), limits.max_expanded_bytes)
            history["sha256"] = changed.identify().sha256
            manifest["bindings"].append(dict(documentPath=history["path"], resourceId="history-coefficients",
                                             resourceKind="generationResource", assetId=asset["id"]))
            transfer_path = "exchange/request.json"
            message = dict(protocol="OSTF-Efficient-Exchange", protocolVersion="1.0.0", operation="inventoryRequest",
                           messageId="request-inventory", payload=dict(projectId=manifest["projectId"]))
            transfer = ByteSequence.capture(json.dumps(message).encode(), limits.max_expanded_bytes)
            manifest["documents"].append(dict(id="transfer", role="supplement", path=transfer_path,
                                              family="OSTF-Efficient-Exchange", version="1.0.0", required=False,
                                              sha256=transfer.identify().sha256))
            replacements = {history["path"]: changed, transfer_path: transfer}

            def repack():
                members = [(row["path"], replacements[row["path"]] if row["path"] in replacements else parent.read_member(row["path"]))
                           for row in manifest["documents"] + manifest["assets"]]
                return _write_stored_ostfp(parent.score_path, parent.read_member("mimetype"),
                                           ByteSequence.capture(json.dumps(manifest).encode(), limits.max_expanded_bytes),
                                           parent.score.original, members, limits).copy_bytes()

            projection = project_ostfp_musical_snapshot(repack(), limits)
            self.assertIn(transfer_path, projection.omitted_member_paths)
            shared = projection.snapshot
            self.assertEqual(shared.resolve_resource("dsp.json", "dspResource", "two-tap-coefficients").copy_bytes(),
                             parent.read_member(asset["path"]).copy_bytes())
            bindings = json.loads(shared.read_member("manifest.json").copy_bytes())["bindings"]
            self.assertEqual(sum(b["assetId"] == asset["id"] for b in bindings), 1)
            manifest["extensions"] = {"org.example.history": {"assetId": "request-bytes"}}
            with self.assertRaises(SdkError) as failure:
                project_ostfp_musical_snapshot(repack(), limits)
            self.assertEqual(failure.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        with self.assertRaises(SdkError) as failure:
            project_ostfp_musical_snapshot((examples / "04-portable-dsp.ostfp").read_bytes(), limits)
        self.assertEqual(failure.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")

    def test_musical_snapshot_inventory(self):
        from ostf_sdk import EfficientCommitHost, inspect_bound_inventory, make_full_project_inventory, make_musical_snapshot_inventory
        limits = OstfpLimits(max_archive_bytes=2000000, max_members=100, max_expanded_bytes=2000000)
        source = (Path(__file__).resolve().parents[3] / "reference/ostf-5.4.0/examples/10-generative-portable-project.ostfp").read_bytes()
        full = make_full_project_inventory(source, limits, 100000, 300000)
        with self.assertRaises(SdkError) as failure:
            make_musical_snapshot_inventory(source, limits, 100000, 300000)
        self.assertEqual(failure.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        with self.assertRaises(SdkError) as failure:
            EfficientCommitHost(full.inventory, 1)
        self.assertEqual(failure.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        relabeled = json.loads(full.inventory.inventory_bytes.copy_bytes())
        relabeled["kind"] = "musical-snapshot"
        value = json.dumps(relabeled).encode()
        identity = identify_bytes(value, len(value)).as_dict()
        record = json.dumps(dict(identity, dataBase64=b64encode(value).decode(), value=relabeled)).encode()
        with self.assertRaises(SdkError) as failure:
            inspect_bound_inventory(record, 300000, 100000)
        self.assertEqual(failure.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
        original = full.project.read_member("contexts/base.ostfp").copy_bytes()
        result = make_musical_snapshot_inventory(original, limits, 100000, 300000)
        project, inventory = result.project, result.inventory
        self.assertEqual(project.original.copy_bytes(), original)
        self.assertEqual(inventory.kind, "musical-snapshot")
        self.assertEqual(inventory.inventory_identity.sha256, "ae80ab651c94894799b2bcaaea0c03da45dc8655262d2b5548bd15cb3d409b3e")
        self.assertIs(EfficientCommitHost(inventory, 1).current(), inventory)
        manifest = json.loads(project.read_member("manifest.json").copy_bytes())
        self.assertCountEqual([doc["role"] for doc in manifest["documents"]], ["dsp", "expression", "productionSession"])
        data = project.read_member(manifest["assets"][0]["path"])
        extra = dict(manifest["assets"][0], id="unowned", path="assets/unowned.bin")
        manifest["assets"].append(extra)
        members = [(row["path"], data if row["id"] == "unowned" else project.read_member(row["path"]))
                   for row in manifest["documents"] + manifest["assets"]]
        archive = _write_stored_ostfp(project.score_path, project.read_member("mimetype"),
                                      ByteSequence.capture(json.dumps(manifest).encode(), 100000),
                                      project.score.original, members, limits)
        with self.assertRaises(SdkError) as failure:
            make_musical_snapshot_inventory(archive.copy_bytes(), limits, 100000, 300000)
        self.assertEqual(failure.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")

    def test_full_project_inventory(self):
        from ostf_sdk import make_full_project_inventory
        limits = OstfpLimits(max_archive_bytes=2000000, max_members=100, max_expanded_bytes=2000000)
        examples = Path(__file__).resolve().parents[3] / "reference/ostf-5.4.0/examples"
        for path in sorted(examples.glob("*.ostfp")):
            with self.subTest(example=path.name):
                source = path.read_bytes()
                result = make_full_project_inventory(source, limits, 100000, 300000)
                project, inventory = result.project, result.inventory
                record = json.loads(inventory.original.copy_bytes())
                self.assertEqual(project.original.copy_bytes(), source)
                self.assertEqual(inventory.kind, "full-project")
                self.assertEqual(b64decode(record["dataBase64"], validate=True), inventory.inventory_bytes.copy_bytes())
                self.assertEqual(record["value"]["manifest"], json.loads(project.read_member("manifest.json").copy_bytes()))
                self.assertCountEqual([row.path for row in inventory.members], project.member_paths)
                self.assertTrue(all(row.status == "verified" for row in inventory.availability))
                self.assertTrue(all(row.status == "matched-declaration" for row in inventory.binding_evidence))
                for row in inventory.members:
                    self.assertEqual(project.read_member(row.path).identify().as_dict(),
                                     {"sha256": row.sha256, "byteLength": row.byte_length})
        source = (examples / "04-portable-dsp.ostfp").read_bytes()
        result = make_full_project_inventory(source, limits, 100000, 300000)
        project, inventory = result.project, result.inventory
        self.assertEqual(inventory.inventory_identity.sha256, "45a9d567c3ce771e40b074c7ca61d53d1a1520ef46fd4c2545c582ca8aad36c0")
        inner, outer = inventory.inventory_bytes.byte_length, inventory.original.byte_length
        exact = make_full_project_inventory(source, limits, inner, outer)
        self.assertEqual(exact.inventory.original.copy_bytes(), inventory.original.copy_bytes())
        for cap, record_cap in ((inner - 1, outer), (inner, outer - 1)):
            with self.assertRaises(SdkError) as failure:
                make_full_project_inventory(source, limits, cap, record_cap)
            self.assertEqual(failure.exception.diagnostic.code, "SDK.RESOURCE_LIMIT")
        manifest = json.loads(project.read_member("manifest.json").copy_bytes())
        opaque = ByteSequence.capture(bytes([0xf0, 0, 0x43]), 3)
        path = "extras/opaque.bin"
        descriptor = {"id": "extra", "path": path, "family": "example.opaque", "version": "1.0.0", "role": "supplement",
                      "required": False, "sha256": opaque.identify().sha256}
        manifest["documents"].append(descriptor)

        def repack():
            members = [(row["path"], opaque if row["path"] == path else project.read_member(row["path"]))
                       for row in manifest["documents"] + manifest["assets"]]
            return _write_stored_ostfp(project.score_path, project.read_member("mimetype"),
                                       ByteSequence.capture(json.dumps(manifest).encode(), 100000),
                                       project.score.original, members, limits).copy_bytes()

        extra = make_full_project_inventory(repack(), limits, 100000, 300000)
        self.assertEqual(next(row.media_type for row in extra.inventory.members if row.path == path), "application/octet-stream")
        self.assertEqual(extra.project.read_member(path).copy_bytes(), opaque.copy_bytes())
        descriptor["required"] = True
        with self.assertRaises(SdkError) as failure:
            make_full_project_inventory(repack(), limits, 100000, 300000)
        self.assertEqual(failure.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        descriptor["required"] = False
        manifest["externalAssets"] = [{"id": "remote", "uri": "https://example.invalid/media", "purpose": "other",
                                      "onMissing": "warn", "authorizationRequired": True}]
        with self.assertRaises(SdkError) as failure:
            make_full_project_inventory(repack(), limits, 100000, 300000)
        self.assertEqual(failure.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")

    def test_authorized_blob_range(self):
        from ostf_sdk import read_blob_range
        fixture = json.loads((Path(__file__).resolve().parents[3] / "reference/ostf-5.4.0/examples/08-efficient-exchange.json").read_bytes())
        messages = {row["messageId"]: row for scenario in fixture["scenarios"] for row in scenario["messages"]}
        limits = dict(max_blob_bytes=1024, max_chunk_bytes=400, max_message_bytes=2048)
        for reply_id in ("ex-004", "ex-010"):
            expected = messages[reply_id]
            request = messages[expected["inReplyTo"]]
            payload = request["payload"]
            encoded = json.dumps(request, separators=(",", ":")).encode()
            blob = next(row for row in fixture["artifacts"] if row["sha256"] == payload["blob"]["sha256"])
            original = ByteSequence.capture(b64decode(blob["dataBase64"]), limits["max_blob_bytes"])
            calls = []

            def authorize(inspected):
                calls.append(inspected)
                self.assertEqual(inspected.blob.as_dict(), payload["blob"])
                self.assertEqual((inspected.offset, inspected.byte_length), (payload["offset"], payload["byteLength"]))
                return original

            reply = read_blob_range(encoded, reply_id, authorize, **limits)
            self.assertEqual(json.loads(reply.copy_bytes()), expected)
            exact = read_blob_range(encoded, reply_id, authorize, **(limits | {"max_message_bytes": reply.byte_length}))
            self.assertEqual(exact.copy_bytes(), reply.copy_bytes())
            for smaller in ({"max_message_bytes": reply.byte_length - 1}, {"max_chunk_bytes": payload["byteLength"] - 1},
                            {"max_blob_bytes": original.byte_length - 1}):
                with self.assertRaises(SdkError) as failure:
                    read_blob_range(encoded, reply_id, authorize, **(limits | smaller))
                self.assertEqual(failure.exception.diagnostic.code, "SDK.RESOURCE_LIMIT")
            self.assertEqual(len(calls), 2)
            altered = bytearray(original.copy_bytes())
            altered[-1] ^= 1
            for result, code in ((None, "SDK.UNRESOLVED_RESOURCE"),
                                 (ByteSequence.capture(altered, len(altered)), "SDK.INVALID_STRUCTURE")):
                with self.assertRaises(SdkError) as failure:
                    read_blob_range(encoded, reply_id, lambda _: result, **limits)
                self.assertEqual(failure.exception.diagnostic.code, code)
        empty = ByteSequence.capture(b"", 0)
        request = json.dumps({"protocol": "OSTF-Efficient-Exchange", "protocolVersion": "1.0.0", "operation": "blobRequest",
                              "messageId": "empty", "payload": {"blob": empty.identify().as_dict(), "offset": 0, "byteLength": 0}}).encode()
        reply = read_blob_range(request, "empty-reply", lambda _: empty, max_blob_bytes=0, max_chunk_bytes=0, max_message_bytes=2048)
        self.assertEqual(restore_efficient_blob_chunk(request, reply.copy_bytes(), 2048, 0).chunk.byte_length, 0)

    def test_shared_blob_assembly_vectors(self):
        cases = json.loads(
            (Path(__file__).resolve().parents[2] / "fixtures" / "efficient-blob-cases.json").read_text(encoding="utf-8")
        )["cases"]
        protocol = {"protocol": "OSTF-Efficient-Exchange", "protocolVersion": "1.0.0"}

        def encode(value):
            return json.dumps(value).encode("utf-8")

        for item in cases:
            with self.subTest(case=item["id"]):
                whole = item["whole"].encode("utf-8")
                identity = identify_bytes(whole, len(whole))
                chunks = []
                requests = []
                for i, (offset, content) in enumerate(item["pieces"]):
                    data = content.encode("utf-8")
                    interval = {"blob": identity.as_dict(), "offset": offset, "byteLength": len(data)}
                    message_id = f"request.{i}"
                    request = inspect_efficient_blob_request(encode({
                        **protocol, "messageId": message_id, "operation": "blobRequest", "payload": interval,
                    }), 4096, 32)
                    requests.append(request.original.copy_bytes())
                    chunks.append(inspect_efficient_blob_chunk(encode({
                        **protocol, "messageId": f"reply.{i}", "inReplyTo": message_id, "operation": "blobChunk",
                        "payload": {**interval, "chunkSha256": identify_bytes(data, len(data)).sha256,
                                    "dataBase64": b64encode(data).decode("ascii")},
                    }), 4096, request))
                if "incompletePrefix" in item:
                    with self.assertRaises(SdkError) as incomplete:
                        assemble_efficient_blob(identity, chunks[:item["incompletePrefix"]], 32, 8)
                    self.assertEqual(incomplete.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
                    self.assertIn("incomplete", str(incomplete.exception))
                    with self.assertRaises(SdkError) as mismatched:
                        restore_efficient_blob_chunk(requests[1], chunks[0].original.copy_bytes(), 4096, 32)
                    self.assertEqual(mismatched.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
                    self.assertIn("/inReplyTo", str(mismatched.exception))
                    for i in range(item["incompletePrefix"]):
                        chunks[i] = restore_efficient_blob_chunk(
                            requests[i], chunks[i].original.copy_bytes(), 4096, 32,
                        )
                if "error" not in item:
                    self.assertEqual(assemble_efficient_blob(identity, chunks, 32, 8).copy_bytes().decode("utf-8"),
                                     item["expected"])
                else:
                    descriptions = {"overlap": "overlapping", "coverage": "incomplete", "whole-digest": "/blob/sha256"}
                    with self.assertRaises(SdkError) as rejected:
                        assemble_efficient_blob(identity, chunks, 32, 8)
                    self.assertEqual(rejected.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
                    self.assertIn(descriptions[item["error"]], str(rejected.exception))


class EfficientBlobRecipeTests(unittest.TestCase):
    def test_copy_literal_and_final_digest(self):
        source = ByteSequence.capture(b"abcdef", 6)
        identity = source.identify()
        recipe = {
            "output": identify_bytes(b"bc!", 3).as_dict(),
            "segments": [
                {"kind": "copy", "source": identity.as_dict(), "offset": 1, "byteLength": 2},
                {"kind": "literal", **identify_bytes(b"!", 1).as_dict(), "dataBase64": "IQ=="},
            ],
        }
        inputs = {identity.sha256: source}

        def reconstruct(value, blobs=inputs, limit=3):
            return reconstruct_efficient_blob_recipe(json.dumps(value).encode("utf-8"), 4096, limit, 2, blobs)

        self.assertEqual(reconstruct(recipe).copy_bytes(), b"bc!")
        wrong_literal = deepcopy(recipe)
        wrong_literal["segments"][1]["dataBase64"] = "Ig=="
        wrong_result = deepcopy(recipe)
        wrong_result["output"]["sha256"] = "0" * 64
        wrong_source = {identity.sha256: ByteSequence.capture(b"xbcdef", 6)}
        for args, code in (
            ((recipe, {}), "SDK.UNRESOLVED_RESOURCE"),
            ((recipe, inputs, 2), "SDK.RESOURCE_LIMIT"),
            ((recipe, wrong_source), "SDK.INVALID_STRUCTURE"),
            ((wrong_literal,), "SDK.INVALID_STRUCTURE"),
            ((wrong_result,), "SDK.INVALID_STRUCTURE"),
        ):
            with self.assertRaises(SdkError) as rejected:
                reconstruct(*args)
            self.assertEqual(rejected.exception.diagnostic.code, code)


class LiteFilenameTests(unittest.TestCase):
    def test_filenames_preserve_identity_and_content_selects_format(self):
        chart = (Path(__file__).resolve().parents[3] / "examples/sdk/practice.ostfl").read_bytes()

        def expand(data, name):
            return convert_lite_to_core(data, 65536, 65536, 64, locations=LiteConversionLocations(name, "song.ostf"))

        canonical = expand(chart, "song.ostfl")
        for name in ("song.ostfl.json", "song.ostf.json"):
            with self.subTest(name=name):
                legacy = expand(chart, name)
                self.assertEqual(legacy.output.copy_bytes(), canonical.output.copy_bytes())
                self.assertEqual(legacy.report["source"], {**canonical.report["source"], "uri": name})
        for name in ("song.ostfl", "song.ostf.json"):
            with self.subTest(name=name):
                with self.assertRaises(SdkError) as caught:
                    expand(canonical.output.copy_bytes(), name)
                self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")

        unsupported = json.dumps({**json.loads(chart), "version": "6.0.0"}).encode()
        with self.assertRaises(SdkError) as caught:
            expand(unsupported, "song.ostfl")
        self.assertEqual(caught.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")


class MixerRoutingTests(unittest.TestCase):
    def test_send_ids_identify_a_send_across_the_entire_mixer(self):
        root = Path(__file__).resolve().parents[3]
        source = (root / "examples/sdk/mixer-sends/two-sends.ostfp").read_bytes()
        limits = OstfpLimits(200000, 8, 200000)
        original = ostf_sdk.open_project(source, limits)
        report = original.production_routing
        self.assertEqual(report.issues, ())
        self.assertEqual(report.cycle_status, "not-detected")
        self.assertEqual([(edge.source_channel_id, edge.target_channel_id, edge.enabled)
                          for edge in report.edges if edge.kind == "send"],
                         [("melody", "parallel", True), ("source", "parallel", False)])

        doc = json.loads(original.read_member("production.json").copy_bytes())
        doc["channels"][1]["sends"][0]["id"] = doc["channels"][0]["sends"][0]["id"]
        member = ByteSequence.capture(json.dumps(doc).encode(), limits.max_expanded_bytes)
        manifest = json.loads(original.read_member("manifest.json").copy_bytes())
        manifest["documents"][0]["sha256"] = member.identify().sha256
        edited = _write_stored_ostfp(original.score_path, original.read_member("mimetype"),
                                     ByteSequence.capture(json.dumps(manifest).encode(), limits.max_expanded_bytes),
                                     original.score.original, [("production.json", member),
                                     ("assets/phrase.wav", original.read_member("assets/phrase.wav"))], limits)
        inspected = ostf_sdk.open_project(edited.copy_bytes(), limits)
        self.assertEqual([(x.path, x.code) for x in inspected.production_routing.issues],
                         [("/channels/1/sends/0", "duplicate-send-id")])
        self.assertEqual(inspected.production_routing.cycle_status, "indeterminate")
        self.assertEqual(inspected.original.copy_bytes(), edited.copy_bytes())


class CandidateMetadataPrecisionTests(unittest.TestCase):
    def test_candidate_score_metadata_edits_retain_exact_opaque_manifest_decimals(self):
        limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=3)
        core = (Path(__file__).resolve().parents[3] / "examples/sdk/empty-score.ostf").read_bytes()
        source = ostf_sdk.package_score(core, limits, "metadata-edit", "Manifest title")
        manifest = source.read_member("manifest.json").copy_bytes()
        exact = manifest[:-1] + b',"metadata":{"amount":0.50000000000000000001,"ready":true}}'
        buffer = BytesIO()
        with ZipFile(buffer, "w", compression=ZIP_STORED) as archive:
            archive.writestr("mimetype", source.read_member("mimetype").copy_bytes())
            archive.writestr("manifest.json", exact)
            archive.writestr(source.score_path, source.score.original.copy_bytes())
        project = ostf_sdk.inspect_native_ostfp_candidate(buffer.getvalue(), limits)
        for edit, value in (
            (ostf_sdk.replace_candidate_score_title, "Edited title"),
            (ostf_sdk.set_candidate_score_subtitle, "Edited subtitle"),
            (ostf_sdk.set_candidate_score_subtitle, None),
        ):
            edited = edit(project.original.copy_bytes(), limits, value)
            self.assertEqual(edited["original"], project.original)
            updated = ostf_sdk.inspect_native_ostfp_candidate(edited["output"].copy_bytes(), limits)
            old_pin = project.score.original.identify().sha256.encode("ascii")
            new_pin = updated.score.original.identify().sha256.encode("ascii")
            self.assertNotEqual(new_pin, old_pin)
            self.assertEqual(updated.read_member("manifest.json").copy_bytes(),
                             project.read_member("manifest.json").copy_bytes().replace(old_pin, new_pin, 1))
            self.assertEqual(updated.read_member("mimetype"), project.read_member("mimetype"))
            project = updated
        self.assertEqual(project.score.title, "Edited title")
        self.assertNotIn("subtitle", json.loads(project.score.original.copy_bytes())["song"])


class HostInventoryPrecisionTests(unittest.TestCase):
    def test_host_inventory_and_supplied_assets_tolerate_exact_opaque_manifest_decimals(self):
        limits = OstfpLimits(max_archive_bytes=100_000, max_expanded_bytes=100_000, max_members=3)
        supplied = b"verified external media"
        external = {"id": "remote-media", "uri": "https://example.invalid/media.wav", "purpose": "audioSource",
                    "onMissing": "warn", "authorizationRequired": True, "sha256": identify_bytes(supplied, 100).sha256}
        unpinned = {key: value for key, value in external.items() if key != "sha256"} | {"id": "unpinned"}
        root = Path(__file__).resolve().parents[3]
        for path, version in (("reference/ostf-5.4.0/examples/02-expanded-song.ostf", "1.4.0"),
                              ("examples/sdk/empty-score.ostf", "2.0.0")):
            with self.subTest(package_version=version):
                packed = ostf_sdk.package_score((root / path).read_bytes(), limits, "host-inventory", "Host inventory")
                raw = packed.read_member("manifest.json").copy_bytes()
                manifest = (raw[:-1] + b',"metadata":{"confidence":0.50000000000000000001},"externalAssets":' +
                            json.dumps([unpinned, external]).encode("utf-8") + b"}")
                stream = BytesIO()
                with ZipFile(stream, "w", compression=ZIP_STORED) as archive:
                    archive.writestr("mimetype", packed.read_member("mimetype").copy_bytes())
                    archive.writestr("manifest.json", manifest)
                    archive.writestr(packed.score_path, packed.score.original.copy_bytes())
                project = ostf_sdk.open_project(stream.getvalue(), limits)
                inventory = ostf_sdk.inspect_ostfp_host_inventory(project)
                self.assertEqual(inventory["packageVersion"], version)
                self.assertEqual(inventory["externalAssets"], [unpinned, external])
                self.assertEqual(inventory["unresolvedExternalAssetIds"], [unpinned["id"], external["id"]])
                self.assertEqual(inventory["identity"], identify_bytes(stream.getvalue(), limits.max_archive_bytes).as_dict())
                check = ostf_sdk.inspect_supplied_ostfp_external_asset
                checked = check(project, external["id"], supplied, 100)
                self.assertEqual(checked["archiveIdentity"], inventory["identity"])
                self.assertEqual(checked["identity"]["sha256"], external["sha256"])
                self.assertEqual(checked["bytes"].copy_bytes(), supplied)
                self.assertIsNone(check(project, unpinned["id"], supplied, 100)["declaredSha256"])
                for asset_id, content, code, pointer in (
                    (external["id"], b"wrong", "SDK.STALE_ARTIFACT", "/externalAssets/1/sha256"),
                    ("undeclared", supplied, "SDK.UNRESOLVED_RESOURCE", "/externalAssets"),
                ):
                    with self.assertRaises(SdkError) as error:
                        check(project, asset_id, content, 100)
                    self.assertEqual(error.exception.diagnostic.code, code)
                    self.assertEqual(error.exception.pointer, pointer)
                self.assertEqual(project.read_member("manifest.json").copy_bytes(), manifest)


class NotationMelodyTests(unittest.TestCase):
    def test_notation_melody_additive_groups(self):
        notes = [ostf_sdk.CoreNotePlacement(f"p{i}", i * 240, (i + 1) * 240, 60) for i in range(12)]

        def stage(meters):
            base = ostf_sdk.stage_notation_melody(2, notes, meters=meters)
            return json.loads(ostf_sdk.stage_notation_beams(base.copy_bytes()).copy_bytes())

        plain = stage([(0, 5, 8), (1, 7, 8)])
        custom = stage([(0, 5, 8, [2, 3]), (1, 7, 8, [2, 3, 2])])
        self.assertEqual(plain["tracks"], custom["tracks"])
        self.assertEqual(plain["timeline"], custom["timeline"])
        self.assertEqual([len(s["eventIds"]) for s in plain["notation"]["spans"]], [3, 2, 2, 2, 3])
        self.assertEqual([len(s["eventIds"]) for s in custom["notation"]["spans"]], [2, 3, 2, 3, 2])
        self.assertEqual(custom["notation"]["attributeChanges"][0]["attributes"]["meter"]["groups"][0]["beats"], [2, 3, 2])

    def test_notation_melody_grace_accidentals(self):
        def note(identity, start):
            return ostf_sdk.CoreNotePlacement(identity, start, start + 480, 65)

        def signs(data):
            return {e["id"]: e.get("accidental", {}).get("code", "-")
                    for e in json.loads(data)["notation"]["events"] if "writtenPitch" in e}

        base = ostf_sdk.stage_notation_melody(2, [note("a", 0), note("b", 480), note("c", 1920)]).copy_bytes()
        rows = [("first", "b", "before", 66, "16th", True), ("tail", "a", "after", 66, "16th", False),
                ("high", "b", "before", 78, "16th", True), ("again", "c", "before", 66, "eighth", False)]
        grace = ostf_sdk.stage_notation_grace_notes
        file = grace(base, rows).copy_bytes()
        self.assertEqual(signs(file), {
            "event:a:0": "-", "event:b:0": "natural", "event:c:0": "natural",
            "grace:first": "-", "grace:tail": "sharp", "grace:high": "sharp", "grace:again": "sharp"})
        keyed = ostf_sdk.stage_notation_spelling(file, [(0, 1)], []).copy_bytes()
        self.assertEqual(signs(keyed), {**signs(file), "event:a:0": "natural", "grace:high": "-", "grace:again": "-"})
        self.assertEqual(grace(file, []).copy_bytes(), base)
        bad = json.loads(file)
        bad["notation"]["events"][-1]["accidental"]["code"] = "flat"
        with self.assertRaises(ostf_sdk.SdkError) as caught:
            grace(json.dumps(bad, separators=(",", ":")).encode(), [])
        self.assertEqual(caught.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")

    def test_notation_melody_multi_measure_rests(self):
        file = (Path(__file__).resolve().parents[3] / "examples/sdk/notation-melody/multi-rests.ostf").read_bytes()
        apply = ostf_sdk.stage_notation_multi_measure_rests
        read = ostf_sdk.read_notation_multi_measure_rests
        base = apply(file, []).copy_bytes()
        self.assertEqual(read(base), ())
        self.assertEqual(read(file), ((1, 5),))
        grouped = json.loads(file)
        ext = grouped["notation"].pop("extensions")["io.github.yoh-nak.ostf.multimeasure-rests"]
        self.assertEqual(ext["data"]["groups"], [["bar:1", "bar:2", "bar:3", "bar:4"]])
        self.assertEqual(grouped, json.loads(base))
        native = (Path(__file__).resolve().parents[3] / "examples/sdk/notation-melody/native-multi-rests.ostf").read_bytes()
        self.assertEqual(apply(base, [(1, 5)]).copy_bytes(), native)
        self.assertEqual(apply(file, read(file)).copy_bytes(), file)
        convert = ostf_sdk.export_notation_multi_measure_rests
        self.assertEqual(convert(file, "d6-113")[0].copy_bytes(), native)
        for score in (file, native):
            warning = ("OSTF.MULTI_MEASURE_REST_DISPLAY_LOSS",)
            self.assertEqual(convert(score, "ostf-6.0.0"), (None, warning))
            flat, diagnostics = convert(score, "ostf-6.0.0", True)
            self.assertEqual(diagnostics, warning)
            self.assertEqual(flat.copy_bytes(), base)
        self.assertEqual(convert(base, "ostf-6.0.0")[1], ())
        with self.assertRaises(ostf_sdk.SdkError):
            convert(file, "unknown")
        with self.assertRaises(ostf_sdk.SdkError):
            convert(file, "ostf-6.0.0", 1)
        self.assertEqual(read(native), ((1, 5),))
        self.assertEqual(apply(native, []).copy_bytes(), base)
        updated = json.loads(native)
        self.assertNotIn("extensions", updated["notation"])
        self.assertEqual(updated["notation"]["spans"], [{
            "id": "multi-rest:1", "kind": "other", "code": "ostf:multi-measure-rest",
            "start": {"measureId": "bar:1", "offsetQuarter": {"numerator": 0, "denominator": 1}},
            "end": {"measureId": "bar:4", "offsetQuarter": {"numerator": 4, "denominator": 1}}}])
        for mutate in [lambda n: n.update(extensions=json.loads(file)["notation"]["extensions"]),
                       lambda n: n["spans"][0]["end"]["offsetQuarter"].update(numerator=3),
                       lambda n: n["spans"][0]["start"].update(measureId="bar:0"),
                       lambda n: n["spans"][0].update(code="unknown:rest"),
                       lambda n: n["spans"].append(n["spans"][0])]:
            copy = json.loads(native)
            mutate(copy["notation"])
            with self.assertRaises(ostf_sdk.SdkError) as caught:
                read(json.dumps(copy, separators=(",", ":")).encode())
            self.assertEqual(caught.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        updated["notation"]["spans"] = []
        self.assertEqual(updated, json.loads(base))
        marked = ostf_sdk.stage_notation_marks(file, [("return", "p")], []).copy_bytes()
        self.assertEqual(read(marked), ((1, 5),))
        for rows in [[(0, 2)], [(4, 6)], [(1, 2)], [(1, 4), (3, 5)], [(3, 5), (1, 3)], [(1, 3.5)], [(1, 7)]]:
            with self.assertRaises(ostf_sdk.SdkError) as caught:
                apply(base, rows)
            self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        for bad in [file.replace(b'"bar:2","bar:3"', b'"bar:4","bar:3"'),
                    file.replace(b'"version":"1.0.0","data"', b'"version":"2.0.0","data"')]:
            with self.assertRaises(ostf_sdk.SdkError) as caught:
                read(bad)
            self.assertEqual(caught.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")

    def test_notation_melody_multi_measure_suggestions(self):
        read = ostf_sdk.read_notation_multi_measure_rests
        apply = ostf_sdk.stage_notation_multi_measure_rests
        low = ostf_sdk.CoreNotePlacement("low", 3840, 4320, 48)
        piano = ostf_sdk.stage_piano_score(10, [], [low], []).copy_bytes()
        manual = ostf_sdk.stage_notation_rests(piano, [("lower", 5, 0, 480)]).copy_bytes()
        saved = apply(manual, [(6, 8)]).copy_bytes()
        expected = ((0, 2), (3, 5), (6, 8), (8, 10))
        self.assertEqual(read(saved, True), expected)
        self.assertEqual(read(saved), ((6, 8),))
        accepted = apply(saved, read(saved, True)).copy_bytes()
        self.assertEqual(read(accepted, True), expected)
        self.assertEqual(apply(accepted, [(6, 8)]).copy_bytes(), saved)
        blank = ostf_sdk.stage_notation_melody(8, []).copy_bytes()
        split = ostf_sdk.stage_notation_spelling(blank, [(0, 0), (3, 1)], []).copy_bytes()
        repeated = ostf_sdk.stage_notation_repeats(split, [(1, 6, 2)]).copy_bytes()
        self.assertEqual(read(repeated, True), ((1, 3), (3, 6), (6, 8)))
        bars = ostf_sdk.stage_notation_melody(6, [], meters=[(0, 4, 4), (3, 3, 4)], pickup_ticks=480).copy_bytes()
        self.assertEqual(read(ostf_sdk.stage_notation_ending(bars, 480).copy_bytes(), True), ((1, 3), (3, 5)))
        legacy = (Path(__file__).resolve().parents[3] / "examples/sdk/notation-melody/multi-rests.ostf").read_bytes()
        self.assertEqual(apply(legacy, read(legacy, True)).copy_bytes(), legacy)
        with self.assertRaises(ostf_sdk.SdkError):
            read(blank, 1)

    def test_notation_melody_multi_measure_boundaries(self):
        apply = ostf_sdk.stage_notation_multi_measure_rests
        read = ostf_sdk.read_notation_multi_measure_rests
        piano = ostf_sdk.stage_piano_score(4, [], [], []).copy_bytes()
        part = apply(piano, [(0, 4)]).copy_bytes()
        low = ostf_sdk.CoreNotePlacement("low", 1920, 2400, 48)
        bars = ostf_sdk.stage_notation_melody(5, [], meters=[(0, 4, 4), (3, 3, 4)], pickup_ticks=480).copy_bytes()
        for action in [lambda: ostf_sdk.stage_piano_score(4, [], [low], [], part),
                       lambda: ostf_sdk.stage_notation_rests(part, [("lower", 2, 0, 480)]),
                       lambda: ostf_sdk.stage_notation_spelling(part, [(0, 0), (2, 1)], []),
                       lambda: ostf_sdk.stage_notation_repeats(part, [(1, 3, 2)]),
                       lambda: ostf_sdk.stage_notation_ending(part, 480),
                       lambda: apply(bars, [(0, 3)]), lambda: apply(bars, [(1, 5)])]:
            with self.assertRaises(ostf_sdk.SdkError) as caught:
                action()
            self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        self.assertEqual(read(ostf_sdk.stage_notation_repeats(part, [(0, 4, 2)]).copy_bytes()), ((0, 4),))
        self.assertEqual(read(apply(bars, [(1, 3), (3, 5)]).copy_bytes()), ((1, 3), (3, 5)))

    def test_notation_melody_rests(self):
        file = (Path(__file__).resolve().parents[3] / "examples/sdk/notation-melody/rests.ostf").read_bytes()
        rests = ostf_sdk.stage_notation_rests

        def lower(data):
            return [e for e in json.loads(data)["notation"]["events"] if e["voiceId"] == "lower-voice"]

        base = rests(file, []).copy_bytes()
        self.assertEqual(len(lower(base)), 1)
        self.assertTrue(lower(base)[0]["fullMeasureRest"])
        self.assertEqual([e["value"] for e in lower(file)], [dict(type="quarter", dots=1)] * 2)
        divided = rests(file, [("lower", 0, 720, 720), ("lower", 0, 0, 480), ("lower", 0, 480, 240)]).copy_bytes()
        self.assertEqual([e["value"]["type"] for e in lower(divided)], ["quarter", "eighth", "quarter"])
        self.assertEqual(rests(divided, [("lower", 0, 0, 720), ("lower", 0, 720, 720)]).copy_bytes(), file)
        split = ostf_sdk.stage_notation_splits(file, [("lead", 120)]).copy_bytes()
        self.assertEqual(lower(split), lower(file))
        self.assertEqual(ostf_sdk.stage_notation_splits(split, []).copy_bytes(), file)
        for rows in [[("melody", 0, 0, 240)], [("lower", 0, 480, 480)], [("lower", 0, 1200, 480)],
                     [("lower", 0, 0, 480), ("lower", 0, 240, 240)], [("lower", 0, 0, 600)],
                     [("lower", 0, 1, 120)], [("lower", 1, 0, 120)]]:
            with self.assertRaises(ostf_sdk.SdkError) as caught:
                rests(file, rows)
            self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")

    def test_notation_melody_rest_positions(self):
        rests = ostf_sdk.stage_notation_rests
        base = ostf_sdk.stage_notation_melody(2, [], tuplets=[("melody", 480, 3)], pickup_ticks=480).copy_bytes()
        part = rests(base, [("melody", 0, 120, 360), ("melody", 1, 480, 960)]).copy_bytes()
        self.assertEqual(rests(part, []).copy_bytes(), base)
        for bad in [("melody", 0, 0, 720), ("melody", 1, 0, 240), ("lower", 0, 0, 240), ("melody", 0, 0, True)]:
            with self.assertRaises(ostf_sdk.SdkError) as caught:
                rests(base, [bad])
            self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        with self.assertRaises(ostf_sdk.SdkError) as caught:
            ostf_sdk.stage_notation_melody(2, [ostf_sdk.CoreNotePlacement("new", 0, 240, 60)], part)
        self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        with self.assertRaises(ostf_sdk.SdkError) as caught:
            rests(part.replace(b"rest-group:120", b"rest-group:121"), [])
        self.assertEqual(caught.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")

    def test_notation_melody_grouped_tuplets(self):
        sdk = ostf_sdk
        meters = [(0, 4, 4), (1, 5, 8, [3, 2]), (2, 7, 8, [2, 3, 2])]
        for n in (3, 5):
            step = 480 // n
            beats = [("melody", 1200, n), ("lower", 2880, n)]
            raw = sdk.stage_piano_score(3, [sdk.CoreNotePlacement("a", 480, 1680, 60)],
                                        [sdk.CoreNotePlacement("b", 1680, 3360, 48)], ["a"],
                                        dotted=True, tuplets=beats, meters=meters, pickup_ticks=480).copy_bytes()
            source = sdk.stage_notation_beams(raw, ["event:a:2", "event:b:3"]).copy_bytes()
            cuts = [("a", 240), ("b", 240), ("a", 720 + step), ("b", 1200 + step)]
            changed = sdk.stage_notation_splits(source, cuts).copy_bytes()
            self.assertEqual(changed, sdk.stage_notation_beams(changed, ["event:a:4", "event:b:4"]).copy_bytes())
            self.assertEqual(json.loads(changed)["tracks"], json.loads(source)["tracks"])
            self.assertEqual(sdk.stage_notation_splits(changed, []).copy_bytes(), source)
            # An onset is measured from the group start, not a multiple of 480 from the barline.
            sdk.stage_piano_score(1, [sdk.CoreNotePlacement("n", 720 + step, 1200, 60)], [], [],
                                  meters=[(0, 5, 8)], tuplets=[("melody", 720, n)])
            with self.assertRaises(sdk.SdkError):
                sdk.stage_notation_splits(source, [("a", 840)])
        for tick in (0, 480, 960):
            with self.assertRaises(sdk.SdkError):
                sdk.stage_piano_score(1, [], [], [], meters=[(0, 5, 8)], tuplets=[("melody", tick, 3)])
        with self.assertRaises(sdk.SdkError):
            sdk.stage_piano_score(2, [], [], [], meters=[(0, 5, 8)], pickup_ticks=480, tuplets=[("lower", 0, 5)])

    def test_notation_melody_split_beam_positions(self):
        sdk = ostf_sdk
        for upper in (True, False):
            chord = [sdk.CoreNotePlacement("held:a", 0, 360, 60), sdk.CoreNotePlacement("held:b", 0, 360, 64),
                     sdk.CoreNotePlacement("tail", 360, 480, 62)]
            other = [sdk.CoreNotePlacement("one", 0, 240, 48), sdk.CoreNotePlacement("two", 240, 480, 50)]
            hands = (chord, other) if upper else (other, chord)
            raw = sdk.stage_piano_score(1, *hands, ["held:a"], dotted=True).copy_bytes()
            graces = [("pre", "held:a", "before", 59, "16th", True),
                      ("post", "held:a", "after", 61, "eighth", False)]
            ornate = sdk.stage_notation_grace_notes(raw, graces).copy_bytes()
            split = lambda data, offsets: sdk.stage_notation_splits(data, [("held:a", t) for t in offsets]).copy_bytes()
            beam = lambda data, cuts: sdk.stage_notation_beams(data, cuts).copy_bytes()
            cuts = ["event:tail:0", "event:two:0"]
            source = beam(ornate, cuts)
            first = split(source, [120])
            self.assertEqual(first, beam(first, cuts))
            self.assertEqual(split(first, []), source)
            protected = beam(split(source, [240]), cuts + ["event:held:b:1"])
            changed = split(protected, [120, 240])
            self.assertEqual(changed, beam(changed, cuts + ["event:held:b:2"]))
            self.assertEqual(json.loads(changed)["tracks"], json.loads(source)["tracks"])
            self.assertEqual([e["grace"]["anchorEventId"] for e in json.loads(changed)["notation"]["events"]
                              if "grace" in e], ["event:held:a:0", "event:held:a:2"])
            self.assertEqual(split(changed, [240]), protected)
            with self.assertRaises(sdk.SdkError) as error:
                split(protected, [])
            self.assertEqual(error.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
            self.assertEqual(error.exception.pointer, "/notation/spans")

    def test_notation_melody_splits(self):
        def chord(start, source=None):
            notes = [ostf_sdk.CoreNotePlacement(f"n:{pitch}", start, start + 960, pitch) for pitch in (60, 64)]
            return ostf_sdk.stage_notation_melody(2, notes, source, allow_chords=True).copy_bytes()

        def notes(data):
            return [e for e in json.loads(data)["notation"]["events"] if e["kind"] == "note"]

        base, split = chord(0), ostf_sdk.stage_notation_splits
        part = split(base, [("n:60", 120), ("n:64", 480)]).copy_bytes()
        self.assertEqual(json.loads(part)["tracks"], json.loads(base)["tracks"])
        self.assertEqual([e["writtenPitch"]["step"] for e in notes(part)], ["C", "E"] * 4)
        self.assertEqual(sum(s["kind"] == "tie" for s in json.loads(part)["notation"]["spans"]), 6)
        moved = chord(1920, part)
        self.assertEqual(notes(moved)[2]["measureId"], "bar:1")
        self.assertEqual(notes(moved)[2]["offsetQuarter"], dict(numerator=1, denominator=4))
        self.assertEqual(chord(0, moved), part)
        self.assertEqual(split(part, []).copy_bytes(), base)
        for rows in [[("n:60", 120)] * 2, [("x", 480)]] + [[("n:60", x)] for x in (0, -1, 119, 120.5, 960, True)]:
            with self.assertRaises(ostf_sdk.SdkError) as caught:
                split(base, rows)
            self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")

    def test_notation_melody_split_dependencies(self):
        split, sign = ostf_sdk.stage_notation_splits, ostf_sdk.stage_notation_courtesy_accidentals
        note = ostf_sdk.CoreNotePlacement("a", 0, 720, 61)
        base = ostf_sdk.stage_notation_melody(1, [note], dotted=True).copy_bytes()
        part = split(base, [("a", 480)]).copy_bytes()
        marked = sign(part, [("tie", "a", "parentheses", 0, 480)]).copy_bytes()
        with self.assertRaises(ostf_sdk.SdkError) as caught:
            split(marked, [])
        self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        self.assertEqual(split(sign(marked, []).copy_bytes(), []).copy_bytes(), base)
        with self.assertRaises(ostf_sdk.SdkError) as caught:
            ostf_sdk.stage_notation_melody(1, [ostf_sdk.CoreNotePlacement("a", 0, 480, 61)], part)
        self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        triplet = ostf_sdk.stage_notation_melody(1, [note], dotted=True, tuplets=[("melody", 0, 3)]).copy_bytes()
        with self.assertRaises(ostf_sdk.SdkError) as caught:
            split(triplet, [("a", 120)])
        self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        self.assertEqual(split(split(triplet, [("a", 160)]).copy_bytes(), []).copy_bytes(), triplet)
        with self.assertRaises(ostf_sdk.SdkError) as caught:
            split(part.replace(b"splitd:480:", b"splitd:240:"), [])
        self.assertEqual(caught.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")

    def test_notation_melody_within_bar_courtesy(self):
        file = (Path(__file__).resolve().parents[3] / "examples/sdk/notation-melody/within-bar-courtesy.ostf").read_bytes()
        apply = ostf_sdk.stage_notation_courtesy_accidentals

        def signs(data):
            return [e for e in json.loads(data)["notation"]["events"] if e.get("accidental", {}).get("cautionary")]

        self.assertEqual([(e["offsetQuarter"], e["accidental"]) for e in signs(file)], [
            (dict(numerator=1, denominator=3), dict(code="sharp", cautionary=True, parentheses=True)),
            (dict(numerator=2, denominator=3), dict(code="sharp", cautionary=True, bracket=True))])
        flat = ostf_sdk.stage_notation_spelling(file, [(0, -1)], [("held:0", "G")]).copy_bytes()
        self.assertEqual([e["accidental"]["code"] for e in signs(flat)], ["flat", "flat"])

        def melody(start, source=None, dotted=False):
            notes = [ostf_sdk.CoreNotePlacement("a:0", start, 2640, 62)]
            return ostf_sdk.stage_notation_melody(2, notes, source, dotted=dotted).copy_bytes()

        base = melody(240)
        bar = ("tie", "a:0", "plain", 1)
        inside = (*bar, 480)
        part = apply(base, [bar, inside]).copy_bytes()
        changed = melody(1680, part)
        self.assertNotEqual(signs(part)[1]["id"], signs(changed)[1]["id"])
        self.assertEqual([(e["measureId"], e["offsetQuarter"]["numerator"]) for e in signs(changed)],
                         [("bar:1", 0), ("bar:1", 1)])
        self.assertEqual(melody(240, changed), part)
        self.assertEqual(apply(base, [(*bar, 0), inside]).copy_bytes(), part)
        with self.assertRaises(ostf_sdk.SdkError) as caught:
            melody(240, part, True)
        self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        for rows in [[bar, (*bar, 0)], [inside, inside]] + [[(*bar, x)] for x in (-1, 0.5, 1, 481, True, "480", None)]:
            with self.assertRaises(ostf_sdk.SdkError) as caught:
                apply(base, rows)
            self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")

    def test_notation_melody_barline_courtesy(self):
        file = (Path(__file__).resolve().parents[3] / "examples/sdk/notation-melody/tied-courtesy.ostf").read_bytes()
        apply = ostf_sdk.stage_notation_courtesy_accidentals
        melody = ostf_sdk.stage_notation_melody

        def note(start, end=4320):
            return ostf_sdk.CoreNotePlacement("held:0", start, end, 66)

        def signs(data):
            return [e for e in json.loads(data)["notation"]["events"] if e.get("accidental", {}).get("cautionary")]

        base = melody(3, [note(1680)]).copy_bytes()
        self.assertEqual(apply(file, []).copy_bytes(), base)
        changed = melody(3, [note(240)], file).copy_bytes()
        self.assertNotEqual(signs(changed)[0]["id"], signs(file)[0]["id"])
        self.assertEqual([(e["measureId"], e["offsetQuarter"]["numerator"], e["accidental"]) for e in signs(changed)], [
            ("bar:1", 0, dict(code="sharp", cautionary=True, parentheses=True)),
            ("bar:2", 0, dict(code="sharp", cautionary=True, bracket=True))])
        self.assertEqual(melody(3, [note(1680)], changed).copy_bytes(), file)
        flat = ostf_sdk.stage_notation_spelling(file, [(0, -1)], [("held:0", "G")]).copy_bytes()
        self.assertEqual([e["accidental"]["code"] for e in signs(flat)], ["flat", "flat"])
        row = ("tie", "held:0", "plain", 1)
        for rows in [[row, row], [row[:3]], [("note", "held:0", "plain", 1)]] + [
                [("tie", "held:0", "plain", m)] for m in (0, 3, True, 1.5, "1")]:
            with self.assertRaises(ostf_sdk.SdkError) as caught:
                apply(base, rows)
            self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        for end, meters in [(3840, None), (4320, [(0, 3, 4)])]:
            with self.assertRaises(ostf_sdk.SdkError) as caught:
                melody(3, [note(1680, end)], file, meters=meters)
            self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")

    def test_notation_melody_courtesy(self):
        root = Path(__file__).resolve().parents[3] / "examples/sdk/notation-melody"
        file = (root / "courtesy.ostf").read_bytes()
        base = (root / "grace-accidentals.ostf").read_bytes()
        apply = ostf_sdk.stage_notation_courtesy_accidentals

        def sign(data, identity):
            return next(e["accidental"] for e in json.loads(data)["notation"]["events"] if e["id"] == identity)

        self.assertEqual(apply(file, []).copy_bytes(), base)
        self.assertEqual(sign(file, "grace:run2"), dict(code="sharp", cautionary=True, parentheses=True))
        respelled = ostf_sdk.stage_notation_spelling(file, [(0, 0)], [("n0", "B")]).copy_bytes()
        self.assertEqual(sign(respelled, "event:n0:0"), dict(code="sharp", cautionary=True))
        phrase = ostf_sdk.stage_notation_phrasing(file, [], []).copy_bytes()
        self.assertEqual(sign(phrase, "event:n4:0"), dict(code="natural", cautionary=True, bracket=True))
        row = ("note", "n2", "parentheses")
        single = apply(file, [row]).copy_bytes()
        self.assertEqual(sign(single, "grace:run2"), {"code": "sharp"})
        transpose = ostf_sdk.stage_notation_transposition
        shifted = transpose(single, -1, -2).copy_bytes()
        self.assertEqual(sign(shifted, "event:n2:0"), dict(code="sharp", cautionary=True, parentheses=True))
        self.assertEqual(transpose(shifted, 0, 0).copy_bytes(), single)
        for rows in [[row, row], [("grace", "n2", "plain")], [("note", "n0", "bad")], [("rest", "n0", "plain")], [()]]:
            with self.assertRaises(ostf_sdk.SdkError) as caught:
                apply(base, rows)
            self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        with self.assertRaises(ostf_sdk.SdkError) as caught:
            ostf_sdk.stage_notation_grace_notes(file, [])
        self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        bad = json.loads(file)
        bad["notation"]["events"][-2]["accidental"]["code"] = "natural"
        with self.assertRaises(ostf_sdk.SdkError) as caught:
            apply(json.dumps(bad, separators=(",", ":")).encode(), [])
        self.assertEqual(caught.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")

    def test_notation_melody_grace(self):
        root = Path(__file__).resolve().parents[3] / "examples/sdk/notation-melody"
        file = (root / "grace.ostf").read_bytes()
        base = (root / "phrasing.ostf").read_bytes()
        grace = ostf_sdk.stage_notation_grace_notes
        self.assertEqual(grace(file, []).copy_bytes(), base)
        score = json.loads(file)
        events = score["notation"]["events"][-4:]
        self.assertEqual([e["grace"]["order"] for e in events], [0, 0, 1, 0])
        for event in events:
            self.assertEqual(event["durationQuarter"], {"numerator": 0, "denominator": 1})
        keyed = ostf_sdk.stage_notation_spelling(file, [(0, 1)], []).copy_bytes()
        transpose = ostf_sdk.stage_notation_transposition
        part = transpose(keyed, -1, -2).copy_bytes()
        self.assertEqual(json.loads(part)["notation"]["events"][-1]["soundingPitch"]["step"], "B")
        self.assertEqual(transpose(part, 0, 0).copy_bytes(), keyed)
        events[2]["grace"]["order"] = 0
        with self.assertRaises(ostf_sdk.SdkError) as caught:
            grace(json.dumps(score, separators=(",", ":")).encode(), [])
        self.assertEqual(caught.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        row = ["id", "n0", "before", 60, "quarter", False]
        bad = ["", "missing", "bad", 128, "64th", 1]
        for rows in [[row, row]] + [[row[:i] + [v] + row[i+1:]] for i, v in enumerate(bad)]:
            with self.assertRaises(ostf_sdk.SdkError) as caught:
                grace(base, rows)
            self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")

    def test_notation_melody_grace_release(self):
        note = ostf_sdk.CoreNotePlacement

        def piano(end, source=None):
            return ostf_sdk.stage_piano_score(2, [note("held:x", 1680, end, 60)],
                [note("low", 0, 480, 48)], ["held:x"], source).copy_bytes()

        part = ostf_sdk.stage_notation_grace_notes(piano(2400), [("g:0", "held:x", "after", 61, "16th", True)]).copy_bytes()
        last = json.loads(part)["notation"]["events"][-1]
        self.assertEqual(last["grace"]["anchorEventId"], "event:held:x:1")
        self.assertEqual(last["staffId"], "bass")
        shorter = piano(1920, part)
        self.assertEqual(json.loads(shorter)["notation"]["events"][-1]["grace"]["anchorEventId"], "event:held:x:0")
        self.assertEqual(piano(2400, shorter), part)

    def test_notation_melody_phrasing(self):
        root = Path(__file__).resolve().parents[3] / "examples/sdk/notation-melody"
        file = (root / "phrasing.ostf").read_bytes()
        base = (root / "marks.ostf").read_bytes()
        phrase = ostf_sdk.stage_notation_phrasing
        self.assertEqual(phrase(file, [], []).copy_bytes(), base)
        score = json.loads(ostf_sdk.stage_notation_marks(file, [], []).copy_bytes())
        self.assertEqual([m["kind"] for m in score["notation"]["marks"]], ["ornament", "breath", "ornament", "fermata"])
        self.assertEqual([s["id"] for s in score["notation"]["spans"]], ["slur:rise", "slur:fall"])
        self.assertEqual(score["tracks"], json.loads(base)["tracks"])
        jump = ostf_sdk.stage_notation_jump
        self.assertEqual(jump(jump(file, 2, 1).copy_bytes(), 0).copy_bytes(), file)
        score["notation"]["spans"][0]["end"]["edge"] = "start"
        with self.assertRaises(ostf_sdk.SdkError) as caught:
            phrase(json.dumps(score, separators=(",", ":")).encode(), [], [])
        self.assertEqual(caught.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")

    def test_notation_melody_slurs(self):
        note = ostf_sdk.CoreNotePlacement
        upper = [note("a", 0, 480, 60), note("b", 480, 960, 60), note("held:x", 1680, 2400, 60)]
        lower = [note("low", 480, 960, 60)]

        def piano(notes, source=None):
            return ostf_sdk.stage_piano_score(2, notes, lower, ["held:x"], source).copy_bytes()

        base, phrase = piano(upper), ostf_sdk.stage_notation_phrasing
        slur = ("outer", "a", "held:x", "above")
        part = phrase(base, [("held:x", "fermata"), ("held:x", "trill")],
                      [slur, ("inner", "b", "held:x", "below")]).copy_bytes()
        n = json.loads(part)["notation"]
        self.assertEqual([s["kind"] for s in n["spans"]], ["tie", "slur", "slur"])
        self.assertEqual(n["spans"][1]["end"], {"eventId": "event:held:x:1", "edge": "end"})
        self.assertEqual(n["marks"][0]["anchor"], n["spans"][1]["end"])
        self.assertEqual(n["marks"][0]["staffId"], "bass")
        self.assertEqual(n["marks"][1]["anchor"]["eventId"], "event:held:x:0")
        shorter = piano([*upper[:2], note("held:x", 1680, 1920, 60)], part)
        self.assertEqual(json.loads(shorter)["notation"]["spans"][0]["end"]["eventId"], "event:held:x:0")
        self.assertEqual(piano(upper, shorter), part)
        for rows in [[("x", "a", "low", "auto")], [("x", "b", "a", "auto")], [("x", "a", "b", "bad")],
                     [slur, ("outer", "b", "held:x", "auto")], [slur, ("other", "a", "held:x", "below")]]:
            with self.assertRaises(ostf_sdk.SdkError):
                phrase(base, [], rows)
        for rows in [[("a", "trill")] * 2, [("missing", "turn")], [("a", "f")]]:
            with self.assertRaises(ostf_sdk.SdkError):
                phrase(base, rows, [])
        with self.assertRaises(ostf_sdk.SdkError):
            piano(upper[1:], part)

    def test_notation_melody_marks(self):
        mark = ostf_sdk.stage_notation_marks
        file = (Path(__file__).resolve().parents[3] / "examples/sdk/notation-melody/marks.ostf").read_bytes()
        n = json.loads(file)["notation"]
        self.assertEqual([m["code"] for m in n["marks"]],
                         ["ostf:p", "ostf:staccato", "ostf:f", "ostf:accent", "ostf:mp", "ostf:tenuto"])
        self.assertEqual([s["hairpinType"] for s in n["spans"]], ["crescendo", "diminuendo"])
        self.assertEqual(n["spans"][0]["end"], n["spans"][1]["start"])
        repeat, jump = ostf_sdk.stage_notation_repeats, ostf_sdk.stage_notation_jump
        part = jump(repeat(file, [(0, 2, 2)]).copy_bytes(), 2, 1).copy_bytes()
        self.assertEqual(repeat(jump(part, 0).copy_bytes(), []).copy_bytes(), file)
        self.assertEqual(json.loads(mark(file, [], []).copy_bytes())["tracks"], json.loads(file)["tracks"])
        bad = json.loads(file)
        bad["notation"]["marks"][0]["anchor"]["edge"] = "end"
        with self.assertRaises(ostf_sdk.SdkError) as caught:
            mark(json.dumps(bad, separators=(",", ":")).encode(), [], [])
        self.assertEqual(caught.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        for points in [[("n0", "f"), ("n0", "p")], [("n0", "accent")] * 2, [("missing", "f")], [("n0", "loud")]]:
            with self.assertRaises(ostf_sdk.SdkError):
                mark(file, points, [])
        for spans in [[("n1", "n0", "crescendo")], [("n0", "n2", "crescendo"), ("n1", "n3", "diminuendo")],
                      [("n0", "n1", "bad")]]:
            with self.assertRaises(ostf_sdk.SdkError):
                mark(file, [], spans)

    def test_notation_melody_marks_ties(self):
        note, piano, mark = ostf_sdk.CoreNotePlacement, ostf_sdk.stage_piano_score, ostf_sdk.stage_notation_marks
        a, b = note("a:x", 1680, 2400, 60), note("b", 1680, 2400, 64)
        lower = [note("l", 1680, 2400, 48)]
        base = piano(2, [a, b], lower, []).copy_bytes()
        part = mark(base, [("a:x", "mp"), ("l", "f")], [("a:x", "a:x", "crescendo"), ("l", "l", "diminuendo")]).copy_bytes()
        moved = piano(2, [note("a:x", 1680, 1920, 60)], lower, ["a:x"], part).copy_bytes()

        def pin(data):
            return next(s for s in json.loads(data)["notation"]["spans"] if s["id"] == "hairpin:a:x")

        self.assertEqual(pin(part)["end"], {"eventId": "event:a:x:1", "edge": "end"})
        self.assertEqual(pin(moved)["end"], {"eventId": "event:a:x:0", "edge": "end"})
        self.assertEqual(json.loads(moved)["notation"]["marks"][0]["staffId"], "bass")
        with self.assertRaises(ostf_sdk.SdkError):
            mark(base, [("a:x", "p"), ("b", "f")], [])
        with self.assertRaises(ostf_sdk.SdkError):
            mark(base, [], [("a:x", "l", "crescendo")])
        with self.assertRaises(ostf_sdk.SdkError):
            piano(2, [b], lower, [], part)

    def test_notation_melody_jump(self):
        jump = ostf_sdk.stage_notation_jump
        file = (Path(__file__).resolve().parents[3] / "examples/sdk/notation-melody/jump.ostf").read_bytes()
        base = jump(file, 0).copy_bytes()
        self.assertEqual(jump(base, 5, 3, 1, 5).copy_bytes(), file)

        def order(data):
            gates = ostf_sdk.read_core_visit_note_window(data, "notation-repeat", 0, 50000, 200000, 10000)
            return [int(g.note.id[1:]) for g in gates]

        self.assertEqual(order(file), [0, 1, 2, 3, 4, 1, 2, 5])
        self.assertEqual(order(jump(file, 6, 2).copy_bytes()), [0, 1, 2, 3, 4, 5, 0, 1])
        self.assertEqual(order(jump(file, 4, 0, 2).copy_bytes()), [0, 1, 2, 3, 2, 3, 4, 5])
        score = json.loads(file)
        marks = score["notation"]["navigation"]
        self.assertEqual(marks[1]["targetId"], marks[0]["id"])
        self.assertEqual(marks[2]["targetId"], marks[3]["id"])
        marks[2]["targetId"] = marks[0]["id"]
        with self.assertRaises(ostf_sdk.SdkError) as caught:
            jump(json.dumps(score, separators=(",", ":")).encode(), 0)
        self.assertEqual(caught.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        for args in [(0, 1), (7,), (False,), (5, 5), (5, 2, 2), (5, 1, -1), (5, 0, None, 5), (5, 2, None, 4), (5, 2, 1, 6)]:
            with self.assertRaises(ostf_sdk.SdkError) as caught:
                jump(file, *args)
            self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")

    def test_notation_melody_jump_with_endings(self):
        jump, repeat = ostf_sdk.stage_notation_jump, ostf_sdk.stage_notation_repeats
        file = (Path(__file__).resolve().parents[3] / "examples/sdk/notation-melody/repeats.ostf").read_bytes()
        part = jump(file, 5).copy_bytes()
        gates = ostf_sdk.read_core_visit_note_window(part, "notation-repeat", 0, 40000, 200000, 10000)
        self.assertEqual([g.note.id for g in gates], ["n0", "n1", "n2", "n1", "n3", "n4", "n0", "n1", "n3", "n4"])
        self.assertEqual(jump(part, 0).copy_bytes(), file)
        self.assertEqual(repeat(part, []).copy_bytes(), jump(repeat(file, []).copy_bytes(), 5).copy_bytes())
        end = ostf_sdk.stage_notation_ending
        self.assertEqual(end(end(part, 960).copy_bytes(), 0, "regular").copy_bytes(), part)
        for args in [(3,), (5, 0, 2), (5, 3)]:
            with self.assertRaises(ostf_sdk.SdkError):
                jump(file, *args)

    def test_notation_melody_repeats(self):
        repeat = ostf_sdk.stage_notation_repeats
        file = (Path(__file__).resolve().parents[3] / "examples/sdk/notation-melody/repeats.ostf").read_bytes()
        original = repeat(file, []).copy_bytes()
        self.assertEqual(repeat(original, [(1, 3, 2, 2, 4)]).copy_bytes(), file)
        gates = ostf_sdk.read_core_visit_note_window(file, "notation-repeat", 0, 11520, 200000, 10000)
        self.assertEqual([g.note.id for g in gates], ["n0", "n1", "n2", "n1", "n3", "n4"])
        score = json.loads(file)
        nav = score["notation"]["navigation"]
        self.assertEqual([m["passes"] for m in nav[2:]], [[1], [2]])
        self.assertEqual(nav[1]["targetId"], nav[0]["id"])
        score["performancePlans"][0]["visits"][0]["sourceRange"]["duration"] -= 1
        with self.assertRaises(ostf_sdk.SdkError) as caught:
            repeat(json.dumps(score, separators=(",", ":")).encode(), [])
        self.assertEqual(caught.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        for rows in [[(0, 2, 1)], [(0, 2, 9)], [(0, 6, 2)], [(0, 3, 2), (2, 4, 2)],
                     [(0, 3, 2, 0, 4)], [(0, 3, 3, 1, 4)], [(0, 3, 2, 2, 3)], [(0, 3, 2, 2, 5), (4, 5, 2)]]:
            with self.assertRaises(ostf_sdk.SdkError) as caught:
                repeat(file, rows)
            self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")

    def test_notation_melody_repeat_gates(self):
        held = [ostf_sdk.CoreNotePlacement("held", 1680, 4080, 60)]
        piano = ostf_sdk.stage_piano_score
        base = piano(4, held, [], []).copy_bytes()
        part = ostf_sdk.stage_notation_repeats(base, [(0, 2, 3), (2, 4, 2)]).copy_bytes()
        gates = ostf_sdk.read_core_visit_note_window(part, "notation-repeat", 0, 19200, 200000, 10000)
        self.assertEqual([(g.performance_start_tick, g.performance_end_tick) for g in gates],
                         [(1680, 3840), (5520, 7680), (9360, 11760)])
        self.assertEqual(piano(4, held, [], [], part).copy_bytes(), part)
        end = ostf_sdk.stage_notation_ending
        short = end(part, 960).copy_bytes()
        score = json.loads(short)
        self.assertEqual(score["performancePlans"][0]["visits"][-1]["sourceRange"]["duration"], 2880)
        self.assertEqual(score["notation"]["navigation"][-1]["anchor"]["offsetQuarter"]["numerator"], 2)
        self.assertEqual(end(short, 0, "regular").copy_bytes(), part)
        with self.assertRaises(ostf_sdk.SdkError):
            piano(3, held, [], [], part)

    def test_notation_melody_ending(self):
        notes = [ostf_sdk.CoreNotePlacement("held", 1680, 2640, 61)]
        piano = ostf_sdk.stage_piano_score
        original = piano(2, notes, [], []).copy_bytes()
        end = ostf_sdk.stage_notation_ending
        closed = end(original, 720, "light-light").copy_bytes()
        score = json.loads(closed)
        self.assertEqual(score["timeline"]["duration"], 2640)
        self.assertEqual([t["clips"][0]["duration"] for t in score["tracks"]], [2640, 2640])
        self.assertEqual(score["notation"]["measures"][1]["durationQuarter"], {"numerator": 3, "denominator": 2})
        self.assertEqual(score["notation"]["measures"][1]["rightBarline"], "light-light")
        self.assertEqual(score["notation"]["spans"][0]["end"]["eventId"], "event:held:1")
        self.assertTrue(score["notation"]["events"][-1]["fullMeasureRest"])
        self.assertEqual(piano(2, notes, [], [], closed).copy_bytes(), closed)
        keyed = ostf_sdk.stage_notation_spelling(closed, [(0, 1)], []).copy_bytes()
        transpose = ostf_sdk.stage_notation_transposition
        self.assertEqual(transpose(transpose(keyed, -1, -2).copy_bytes(), 0, 0).copy_bytes(), keyed)
        self.assertEqual(end(closed, 0, "regular").copy_bytes(), original)
        for ticks in (-240, 120, 480, 1920, 2160, False):
            with self.assertRaises(ostf_sdk.SdkError) as caught:
                end(original, ticks)
            self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        with self.assertRaises(ostf_sdk.SdkError):
            end(original, 720, "bad")

    def test_notation_melody_closing_tuplets(self):
        end = ostf_sdk.stage_notation_ending
        file = (Path(__file__).resolve().parents[3] / "examples/sdk/notation-melody/ending.ostf").read_bytes()
        self.assertEqual(end(end(file, 0, "regular").copy_bytes(), 720).copy_bytes(), file)
        self.assertEqual(ostf_sdk.stage_notation_beams(file).copy_bytes(), file)
        triplet = ostf_sdk.stage_notation_melody(1, [], tuplets=[("melody", 480, 3)]).copy_bytes()
        with self.assertRaises(ostf_sdk.SdkError):
            end(triplet, 720)
        self.assertEqual(end(end(triplet, 960).copy_bytes(), 0, "regular").copy_bytes(), triplet)
        pickup = ostf_sdk.stage_notation_melody(1, [], pickup_ticks=480).copy_bytes()
        with self.assertRaises(ostf_sdk.SdkError):
            end(pickup, 240)

    def test_notation_melody_pickup(self):
        notes = [ostf_sdk.CoreNotePlacement("held", 0, 720, 60)]
        piano = ostf_sdk.stage_piano_score

        def stage(pickup, source=None, meters=((0, 5, 8, (3, 2)),), tuplets=None):
            return piano(2, notes, [], [], source, meters=meters, pickup_ticks=pickup, tuplets=tuplets).copy_bytes()

        part = stage(480)
        score = json.loads(part)
        self.assertEqual(score["timeline"]["barOrigin"], 480)
        self.assertEqual(score["timeline"]["duration"], 1680)
        self.assertTrue(score["notation"]["measures"][0]["implicit"])
        self.assertEqual([m["label"] for m in score["notation"]["measures"]], ["0", "1"])
        self.assertEqual(score["notation"]["spans"][0]["end"]["eventId"], "event:held:1")
        self.assertEqual(piano(2, notes, [], [], part).copy_bytes(), part)
        self.assertEqual(stage(0, part), stage(0))
        for pickup in (-240, 120, 1200, 1440, False):
            with self.assertRaises(ostf_sdk.SdkError):
                stage(pickup)
        for row in [(0, 5, 8, [2, 2]), (0, 5, 8, [1, 4]), (0, 4, 4, [2, 2]), (0, 7, 8, [])]:
            with self.assertRaises(ostf_sdk.SdkError):
                stage(0, meters=[row])
        with self.assertRaises(ostf_sdk.SdkError):
            stage(480, meters=[(0, 4, 4)], tuplets=[("melody", 0, 3)])

    def test_notation_melody_mixed_meters(self):
        meters = [(0, 9, 8), (1, 3, 4), (2, 6, 8)]
        note = ostf_sdk.CoreNotePlacement
        notes = [note("held", 1920, 2320, 61), note("next", 2320, 2640, 63)]
        piano = ostf_sdk.stage_piano_score
        base = piano(3, notes, [], [], tuplets=[("melody", 2160, 3)], meters=meters).copy_bytes()
        keyed = ostf_sdk.stage_notation_spelling(base, [(0, 0), (1, -2)], []).copy_bytes()
        transpose = ostf_sdk.stage_notation_transposition
        part = transpose(keyed, -1, -2).copy_bytes()
        score = json.loads(part)
        self.assertEqual([m["at"] for m in score["timeline"]["meterChanges"]], [0, 2160, 3600])
        self.assertEqual(score["notation"]["measures"][0]["durationQuarter"], {"numerator": 9, "denominator": 2})
        self.assertEqual(sum(bool(e.get("fullMeasureRest")) for e in score["notation"]["events"]), 4)
        self.assertEqual([s["end"]["eventId"] for s in score["notation"]["spans"] if s["kind"] == "tie"],
                         ["event:held:1", "event:next:1"])
        self.assertEqual(piano(3, notes, [], [], part).copy_bytes(), part)
        self.assertEqual(transpose(part, 0, 0).copy_bytes(), keyed)

    def test_notation_melody_meter_replacement(self):
        stage = ostf_sdk.stage_notation_melody
        old = stage(2, []).copy_bytes()
        self.assertEqual(stage(2, [], meters=[(0, 4, 4)]).copy_bytes(), old)
        changed = stage(2, [], old, meters=[(0, 6, 8), (1, 9, 8)]).copy_bytes()
        self.assertEqual(stage(2, [], changed, meters=[(0, 4, 4)]).copy_bytes(), old)
        for meters in ([], [(1, 3, 4)], [(0, 5, 4)], [(0, 4, 4), (0, 6, 8)], [(0, 9, 8), (2, 3, 4)]):
            with self.assertRaises(ostf_sdk.SdkError) as caught:
                stage(2, [], meters=meters)
            self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        with self.assertRaises(ostf_sdk.SdkError):
            stage(2, [], old, meters=[(0, 6, 8)], tuplets=[("melody", 0, 3)])
        late = [ostf_sdk.CoreNotePlacement("late", 3360, 3840, 60)]
        with self.assertRaises(ostf_sdk.SdkError):
            stage(2, late, stage(2, late).copy_bytes(), meters=[(0, 3, 4)])

    def test_notation_melody_beams(self):
        beam = ostf_sdk.stage_notation_beams
        file = (Path(__file__).resolve().parents[3] / "examples/sdk/notation-melody/beams.ostf").read_bytes()
        auto = beam(file).copy_bytes()
        self.assertEqual(beam(auto, ["event:n2:0"]).copy_bytes(), file)
        changed = json.loads(file)
        self.assertEqual(changed["notation"]["spans"][5]["beamHook"], "backward")
        changed["notation"]["spans"][5]["beamHook"] = "forward"
        with self.assertRaises(ostf_sdk.SdkError) as caught:
            beam(json.dumps(changed, separators=(",", ":")).encode())
        self.assertEqual(caught.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        for ids in (["bad"], ["event:n0:0"], ["event:n2:0"] * 2):
            with self.assertRaises(ostf_sdk.SdkError) as caught:
                beam(file, ids)
            self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        transpose = ostf_sdk.stage_notation_transposition
        self.assertEqual(transpose(transpose(file, -1, -2).copy_bytes(), 0, 0).copy_bytes(), file)

    def test_notation_melody_beam_voices(self):
        note = ostf_sdk.CoreNotePlacement
        upper = [note("a", 0, 240, 60), note("b", 0, 240, 64), note("c", 240, 480, 60),
                 note("d", 480, 600, 60), note("e", 720, 960, 60)]
        lower = [note(f"l{i}", i * 96, (i + 1) * 96, 60) for i in range(5)]
        piano = ostf_sdk.stage_piano_score
        base = piano(1, upper, lower, cross_staff_note_ids=["b"], dotted=True, tuplets=[("lower", 0, 5)])
        result = ostf_sdk.stage_notation_beams(base.copy_bytes()).copy_bytes()
        spans = json.loads(result)["notation"]["spans"]
        self.assertEqual([len(s["eventIds"]) for s in spans if "beamLevel" in s], [3, 5, 5])
        self.assertEqual(piano(1, upper, lower, ["b"], result).copy_bytes(), result)

    def test_notation_melody_transposition(self):
        transpose = ostf_sdk.stage_notation_transposition
        file = (Path(__file__).resolve().parents[3] / "examples/sdk/notation-melody/transpose.ostf").read_bytes()
        concert = transpose(file, 0, 0).copy_bytes()
        self.assertEqual(transpose(concert, -1, -2).copy_bytes(), file)
        for d, c, o in [(-1, -2, -1), (-5, -9, 0), (-4, -7, 0), (2, 3, 0), (0, 0, 1)]:
            part = transpose(file, d, c, o).copy_bytes()
            self.assertEqual(json.loads(part)["tracks"], json.loads(file)["tracks"])
            self.assertEqual(transpose(part, -1, -2).copy_bytes(), file)
            events = json.loads(part)["notation"]["events"]
            self.assertEqual(events[3]["writtenPitch"], events[4]["writtenPitch"])
            self.assertEqual(events[3]["soundingPitch"], events[4]["soundingPitch"])
        for bad in [(True, 2), (0, 1.5), (1, 0), (7, 12), (-1, -2, -3)]:
            with self.assertRaises(ostf_sdk.SdkError) as caught:
                transpose(file, *bad)
            self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        with self.assertRaises(ostf_sdk.SdkError):
            transpose(file.replace(b'"diatonic":-1', b'"diatonic":0'), 0, 0)

    def test_notation_melody_transposed_range(self):
        notes = [ostf_sdk.CoreNotePlacement(f"p{p}", p * 240, (p + 1) * 240, p) for p in range(128)]
        source = ostf_sdk.stage_notation_melody(16, notes).copy_bytes()
        natural = dict(zip("CDEFGAB", [0, 2, 4, 5, 7, 9, 11]))

        def number(p):
            return 12 * (p["octave"] + 1) + natural[p["step"]] + p["alter"]["numerator"]

        for d, c, o in [(-1, -2, 0), (-1, -2, -1), (-5, -9, 0), (-4, -7, 0), (2, 3, 0), (0, 0, 1)]:
            part = ostf_sdk.stage_notation_transposition(source, d, c, o).copy_bytes()
            self.assertEqual(ostf_sdk.stage_notation_melody(16, notes, part).copy_bytes(), part)
            self.assertEqual(ostf_sdk.stage_notation_transposition(part, 0, 0).copy_bytes(), source)
            for midi, event in enumerate(json.loads(part)["notation"]["events"]):
                self.assertEqual(number(event["writtenPitch"]) + c + 12 * o, midi)
                self.assertEqual(number(event["soundingPitch"]), midi)
        for letter, code in [("C", "double-sharp"), ("E", "flat-flat")]:
            data = ostf_sdk.stage_notation_spelling(source, [(0, 0)], [("p62", letter)]).copy_bytes()
            self.assertEqual(json.loads(data)["notation"]["events"][62]["accidental"]["code"], code)


    def test_notation_melody_spelling(self):
        spell = ostf_sdk.stage_notation_spelling
        file = (Path(__file__).resolve().parents[3] / "examples/sdk/notation-melody/spelling.ostf").read_bytes()
        keys = [(0, 1), (1, -1)]
        plain = spell(file, [], []).copy_bytes()
        self.assertEqual(spell(plain, keys, [("held", "D")]).copy_bytes(), file)
        score = json.loads(file)
        self.assertEqual(json.loads(plain)["tracks"], score["tracks"])
        self.assertEqual([e.get("accidental", {}).get("code") for e in score["notation"]["events"][:8]],
                         [None, "natural", None, "flat", None, "flat", None, "natural"])
        for k, names in [([(0, True)], []), ([(0, -8)], []), ([(1, 0)], []), ([(0, 0), (0, 1)], []),
                         (keys, [("held", "C"), ("held", "D")]), (keys, [("held", "G")]), (keys, [("x", "A")])]:
            with self.assertRaises(ostf_sdk.SdkError) as caught:
                spell(file, k, names)
            self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        with self.assertRaises(ostf_sdk.SdkError) as caught:
            spell(file.replace(b'"code":"natural"', b'"code":"sharp"'), keys, [])
        self.assertEqual(caught.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")

    def test_notation_melody_pitch_range(self):
        notes = [ostf_sdk.CoreNotePlacement(f"n{p}", 240 * p, 240 * (p + 1), p) for p in range(128)]
        data = ostf_sdk.stage_notation_melody(16, notes).copy_bytes()
        for fifths in range(-7, 8):
            marked = ostf_sdk.stage_notation_spelling(data, [(0, fifths)], []).copy_bytes()
            self.assertEqual(ostf_sdk.stage_notation_melody(16, notes, marked).copy_bytes(), marked)
            for midi, event in enumerate(json.loads(marked)["notation"]["events"]):
                pitch = event["writtenPitch"]
                natural = dict(zip("CDEFGAB", [0, 2, 4, 5, 7, 9, 11]))[pitch["step"]]
                self.assertEqual(12 * (pitch["octave"] + 1) + natural + pitch["alter"]["numerator"], midi)
        changed = ostf_sdk.stage_notation_spelling(data, [(0, 0)], [("n60", "B"), ("n59", "C")]).copy_bytes()
        events = json.loads(changed)["notation"]["events"]
        self.assertEqual([(e["writtenPitch"]["step"], e["writtenPitch"]["octave"]) for e in events[59:61]],
                         [("C", 4), ("B", 3)])


    def test_notation_melody_tuplets(self):
        from fractions import Fraction

        stage = ostf_sdk.stage_notation_melody
        place = ostf_sdk.CoreNotePlacement
        for actual in (3, 5):
            step = 480 // actual
            for beat in (0, 480, 960, 1440):
                groups = [("melody", beat, actual)]
                for start in range(actual):
                    for end in range(start + 1, actual + 1):
                        note = place("n", beat + step * start, beat + step * end, 60)
                        data = stage(1, [note], tuplets=groups).copy_bytes()
                        self.assertEqual(stage(1, [note], data).copy_bytes(), data)
                        notation = json.loads(data)["notation"]
                        span, = [s for s in notation["spans"] if s["kind"] == "tuplet"]
                        members = [e for e in notation["events"] if e["id"] in span["eventIds"]]
                        self.assertEqual(len(members), actual)
                        for i, event in enumerate(members):
                            self.assertEqual(event["kind"], "note" if start <= i < end else "rest")
                            self.assertEqual(Fraction(**event["offsetQuarter"]), Fraction(beat, 480) + Fraction(i, actual))
                            self.assertEqual(Fraction(**event["durationQuarter"]), Fraction(1, actual))
                            self.assertEqual(event["value"]["timeModification"], {"actual": actual, "normal": actual - 1})
                        self.assertEqual(len(notation["spans"]), end - start)
        for bad in [[("lower", 0, 3)], [("melody", 0, 7)], [("melody", 0, 3)] * 2, [("melody", True, 3)]]:
            with self.assertRaises(ostf_sdk.SdkError) as caught:
                stage(1, [], tuplets=bad)
            self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        with self.assertRaises(ostf_sdk.SdkError):
            stage(1, [place("n", 0, 240, 60)], tuplets=[("melody", 0, 3)])
        empty = stage(1, [], tuplets=[("melody", 0, 5)]).copy_bytes()
        with self.assertRaises(ostf_sdk.SdkError):
            stage(1, [place("n", 480, 600, 60)], empty)
        self.assertEqual(stage(1, [], empty, tuplets=[]).copy_bytes(), stage(1, []).copy_bytes())


    def test_notation_melody_dotted(self):
        from fractions import Fraction

        def stage(end, dotted=None, source=None, start=0):
            note = ostf_sdk.CoreNotePlacement("n", start, end, 60)
            return ostf_sdk.stage_notation_melody(2, [note], source, dotted=dotted).copy_bytes()

        base = {"whole": 1920, "half": 960, "quarter": 480, "eighth": 240, "16th": 120}
        for start in range(0, 1920, 120):
            for end in range(start + 120, 1921, 120):
                notation = json.loads(stage(end, True, start=start))["notation"]
                cursor = 0
                for event in notation["events"]:
                    value = event["value"]
                    length = base[value["type"]] * [Fraction(1), Fraction(3, 2), Fraction(7, 4)][value["dots"]]
                    self.assertEqual(Fraction(**event["offsetQuarter"]) * 480, cursor % 1920)
                    self.assertEqual(Fraction(**event["durationQuarter"]) * 480, length)
                    self.assertEqual(event["kind"], "note" if start <= cursor < end else "rest")
                    self.assertLessEqual(cursor % 1920 + length, 1920)
                    cursor += length
                self.assertEqual(cursor, 3840)
        for ticks, name, dots in [(360, "eighth", 1), (720, "quarter", 1), (840, "quarter", 2),
                                  (1440, "half", 1), (1680, "half", 2)]:
            data = stage(ticks, True)
            self.assertEqual(json.loads(data)["notation"]["events"][0]["value"], {"type": name, "dots": dots})
            self.assertEqual(stage(ticks, source=data), data)
        original = stage(1440)
        edited = stage(1440, True, original)
        self.assertEqual(json.loads(original)["tracks"], json.loads(edited)["tracks"])
        self.assertEqual(stage(1440, False, edited), original)
        for end, option in [(120, False), (60, True), (720, 1)]:
            with self.assertRaises(ostf_sdk.SdkError):
                stage(end, option)
        with self.assertRaises(ostf_sdk.SdkError):
            stage(1440, True, edited.replace(b'"dots":1', b'"dots":2'))


    def test_notation_melody_grand_staff(self):
        stage = ostf_sdk.stage_piano_score
        place = ostf_sdk.CoreNotePlacement
        right = [place("top", 0, 480, 64)]
        left = [place("low", 960, 2880, 43), place("inner:0", 960, 2880, 60)]
        single = ostf_sdk.stage_notation_melody(2, right).copy_bytes()
        original = stage(2, right, left, [], single).copy_bytes()
        crossed = stage(2, right, left, ["inner:0"], original).copy_bytes()
        self.assertEqual(stage(2, right, left, [], crossed).copy_bytes(), original)
        score = json.loads(crossed)
        self.assertEqual(json.loads(original)["tracks"], score["tracks"])
        notation = score["notation"]
        self.assertEqual([s["initialAttributes"]["clef"] for s in notation["staves"]],
                         [{"sign": "G", "line": 2}, {"sign": "F", "line": 4}])
        self.assertEqual([e["staffId"] for e in notation["events"] if e["id"].startswith("event:inner:0:")],
                         ["staff", "staff"])
        self.assertTrue(all(e["staffId"] == "bass" for e in notation["events"]
                            if e["kind"] == "rest" and e["voiceId"] == "lower-voice"))
        for ids in [["missing"], ["inner:0", "inner:0"], ["clip"], [None], "top"]:
            with self.assertRaises(ostf_sdk.SdkError) as caught:
                stage(2, right, left, ids, crossed)
            self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        changed = crossed.replace(b'"line":4', b'"line":3')
        with self.assertRaises(ostf_sdk.SdkError) as caught:
            stage(2, right, left, [], changed)
        self.assertEqual(caught.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")


    def test_notation_melody_two_voices(self):
        place = ostf_sdk.CoreNotePlacement
        upper = [place(chr(97 + i), i * 480, (i + 1) * 480 if i < 6 else 3840, pitch)
                 for i, pitch in enumerate([72, 74, 76, 77, 76, 74, 72])]
        lower = [place("pedal", 960, 2880, 55), place("close", 2880, 3840, 60)]
        data = (Path(__file__).resolve().parents[3] / "examples/sdk/notation-melody/voices.ostf").read_bytes()
        stage = ostf_sdk.stage_notation_melody
        self.assertEqual(stage(2, upper, lower_voice=lower).copy_bytes(), data)
        self.assertEqual(stage(2, upper, data, lower_voice=lower).copy_bytes(), data)
        original = json.loads(data)
        muted = json.loads(stage(2, upper, data, lower_voice=[]).copy_bytes())
        self.assertEqual(muted["tracks"][0], original["tracks"][0])
        self.assertEqual(muted["notation"]["spans"], [])
        for score in [original, muted]:
            for voice in ["voice", "lower-voice"]:
                for measure in ["bar:0", "bar:1"]:
                    cursor = 0
                    for event in score["notation"]["events"]:
                        if event["voiceId"] == voice and event["measureId"] == measure:
                            offset = event["offsetQuarter"]
                            self.assertEqual(offset["numerator"], cursor * offset["denominator"])
                            duration = event["durationQuarter"]
                            cursor += duration["numerator"] / duration["denominator"]
                    self.assertEqual(cursor, 4)
        with self.assertRaises(ostf_sdk.SdkError) as caught:
            stage(2, upper, data)
        self.assertEqual(caught.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        for bad in [[upper[0]], lower + [place("clash", 1440, 1920, 65)], [place("lower", 0, 240, 50)]]:
            with self.assertRaises(ostf_sdk.SdkError) as caught:
                stage(2, upper, data, lower_voice=bad)
            self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")


    def test_notation_melody_chords(self):
        place = ostf_sdk.CoreNotePlacement
        triad = [place(name, 1440, 2400, pitch) for name, pitch in
                 [("root", 60), ("third", 64), ("fifth", 67)]]
        expected = (Path(__file__).resolve().parents[3] / "examples/sdk/notation-melody/triad.ostf").read_bytes()

        def stage(notes, source=None):
            return ostf_sdk.stage_notation_melody(2, notes, source, allow_chords=True).copy_bytes()

        self.assertEqual(stage(triad[::-1]), expected)
        limits = ostf_sdk.OstfpLimits(max_archive_bytes=200000, max_expanded_bytes=200000, max_members=3)
        project = ostf_sdk.package_score(expected, limits, "study", "Triad")
        saved = ostf_sdk.open_project(project.original.copy_bytes(), limits).score.original.copy_bytes()
        self.assertEqual(stage(triad, saved), expected)
        self.assertEqual(stage(triad[:1], saved), ostf_sdk.stage_notation_melody(2, triad[:1]).copy_bytes())
        self.assertEqual([(n.pitch, n.start_tick, n.end_tick)
                          for n in ostf_sdk.read_core_note_window(saved, 0, 3840, 200000, 100000)],
                         [(60, 1440, 2400), (64, 1440, 2400), (67, 1440, 2400)])
        eight = [place(f"n{i}", 0, 1920, 60 + i) for i in range(8)]
        self.assertEqual(len(json.loads(stage(eight))["notation"]["events"]), 9)
        for bad in [eight + [place("n8", 0, 1920, 68)], [triad[0], place("dup", 1440, 2400, 60)],
                    [triad[0], place("partial", 1680, 2400, 62)], [triad[0], place("short", 1440, 2160, 62)]]:
            with self.assertRaises(ostf_sdk.SdkError) as caught:
                stage(bad, saved)
            self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        with self.assertRaises(ostf_sdk.SdkError):
            ostf_sdk.stage_notation_melody(2, triad)
        with self.assertRaises(ostf_sdk.SdkError):
            ostf_sdk.stage_notation_melody(2, [], saved)


    def test_notation_melody_package(self):
        expected = (Path(__file__).resolve().parents[3] / "examples/sdk/notation-melody/tied.ostf").read_bytes()
        note = ostf_sdk.CoreNotePlacement("held", 1440, 2400, 61)
        data = ostf_sdk.stage_notation_melody(2, [note]).copy_bytes()
        self.assertEqual(data, expected)
        limits = ostf_sdk.OstfpLimits(max_archive_bytes=200000, max_expanded_bytes=200000, max_members=3)
        project = ostf_sdk.package_score(data, limits, "study", "Melody")
        saved = ostf_sdk.open_project(project.original.copy_bytes(), limits).score.original.copy_bytes()
        self.assertEqual(saved, data)
        notation = json.loads(saved)["notation"]
        self.assertEqual([(s["kind"], s["start"]["eventId"], s["end"]["eventId"]) for s in notation["spans"]],
                         [("tie", "event:held:0", "event:held:1")])
        self.assertEqual(len(ostf_sdk.read_core_note_window(saved, 0, 3840, 200000, 100000)), 1)
        cleared = ostf_sdk.stage_notation_melody(2, [], saved).copy_bytes()
        self.assertEqual(json.loads(cleared)["notation"]["spans"], [])


if __name__ == "__main__":
    unittest.main()
