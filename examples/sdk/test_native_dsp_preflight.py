# SPDX-License-Identifier: MIT
"""Check mapping of a selected graph to the same prepared host configuration."""

from copy import deepcopy
from hashlib import sha256
from importlib import import_module
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from native_dsp_preflight import canonical_graph, check_graph, reference_graph
from ostf_sdk import OstfpLimits, package_score


opening_example = import_module("read-ostfp-preflight")


class PreparedPathGraphTests(unittest.TestCase):
    def test_rate_requirement_distinguishes_converted_equal_and_unknown_rates(self):
        assess = opening_example.rate_preservation
        self.assertEqual(assess({"status": "not-supplied"}, "gain-filter-delay")["status"], "requires-check")
        self.assertEqual(assess({"rateBinding": {"clientSampleRateHz": 48000}}, "gain-filter-delay")["status"],
                         "requires-check")
        self.assertEqual(assess({"rateBinding": {"sharedModeConversion": False}}, "gain-filter-delay")["status"],
                         "observed-on-reference-endpoint")
        blocked = assess({"rateBinding": {"sharedModeConversion": True}}, "gain-filter-delay")
        self.assertEqual(blocked["status"], "blocked")
        self.assertEqual(blocked["finding"]["code"], "endpoint-rate-conversion-observed")
        self.assertEqual(blocked["finding"]["pointer"], "/referenceEndpoint/rateBinding/mixSampleRateHz")

    def test_callback_policy_requires_verified_timing_heap_and_io_for_one_path(self):
        assess = opening_example.callback_requirement
        processor = "gain-filter-delay"
        good = {"status": "reference-observation", "timing": "within-observed-block-durations",
                "heapActivity": "none-observed", "ioActivity": "none-observed"}
        self.assertEqual(assess(good, processor),
                         {"status": "observed-on-reference-endpoint", "findings": []})
        rejected = assess({**good, "status": "refused", "finding": {"code": "endpoint-evidence-mismatch"}}, processor)
        self.assertEqual(rejected["status"], "requires-check")
        self.assertEqual(rejected["findings"][0]["code"], "endpoint-evidence-mismatch")
        self.assertEqual(len(rejected["findings"]), 4)
        partial = assess({"status": good["status"], "timing": good["timing"], "ioActivity": good["ioActivity"]},
                         processor)
        self.assertEqual(partial["status"], "requires-check")
        self.assertEqual(partial["findings"][0]["code"], "reference-heap-evidence-unavailable")
        refused = assess({**good, "timing": "block-duration-exceeded", "heapActivity": "observed",
                          "ioActivity": "observed"}, processor)
        self.assertEqual(refused["status"], "blocked")
        self.assertEqual({item["targetId"] for item in refused["findings"]}, {processor})
        self.assertEqual({item["pointer"] for item in refused["findings"]},
                         {"/referenceEndpoint/timing", "/referenceEndpoint/heapActivity", "/referenceEndpoint/ioActivity"})

    def test_opening_report_keeps_reference_evidence_separate_from_host_qualification(self):
        args = SimpleNamespace(library=None, processor="gain-filter-delay", graph_id="selected",
                               client_rate=48000, channels=2, endpoint_probe=None, endpoint_report=None,
                               require_rate_preserving_endpoint=False, require_reference_callback=True,
                               host_playback_report=None, clap_callback_evidence=[("timeline", "retained")],
                               require_clap_callback_case=["timeline"])
        opening = {"operations": {"read": {"status": "supported"}, "offlineRender": {"status": "requires-check"}}}
        reference = {"status": "reference-observation", "timing": "within-observed-block-durations",
                     "heapActivity": "none-observed", "ioActivity": "none-observed"}
        runtime = SimpleNamespace(check_runtime=lambda *_: {"status": "available"},
                                  check_endpoint=lambda *_, **__: reference)
        with (
            patch.dict(sys.modules, {"portable_dsp_runtime_inventory": runtime}),
            patch("native_dsp_preflight.check_graph", return_value={"status": "matched-configuration"}),
            patch.object(opening_example, "check_clap_callback_replay",
                         return_value={"status": "replayed-retained-capture"}),
        ):
            result = opening_example.with_runtime(b"", None, opening, args)
        self.assertEqual(result["referenceCallbackRequirement"]["status"], "observed-on-reference-endpoint")
        self.assertEqual(result["operations"]["realTime"],
                         {"status": "requires-check", "reason": "requested-host-callback-unverified"})
        self.assertEqual(result["operations"]["offlineRender"], opening["operations"]["offlineRender"])
        self.assertEqual(result["clapCallbackReplayRequirement"]["status"], "replayed-retained-captures")

    def test_clap_evidence_binds_rate_and_preserves_source_scope(self):
        binding = {"status": "matched-configuration", "targetId": "selected", "documentSha256": "a" * 64}
        evidence = {"observation": {
            "sampleRateHz": 48000, "scope": "clap-plugin-callback-and-pre-routing-pcm",
            "trace": {"sha256": "b" * 64}, "pcmComparison": {}, "callbackTiming": {},
        }, "sourceIdentities": {"host": {"sha256": "c" * 64}},
            "identityScope": "recorded-source-identities-not-reopened"}
        verifier = import_module("replay-basic-graph-callback")
        check = opening_example.check_clap_callback_replay
        with patch.object(verifier, "replay", return_value=(evidence, ())):
            matched = check(binding, "gain-filter-delay", 48000, 2, "timeline", None)
            self.assertEqual(matched["selectedGraphDocumentSha256"], "a" * 64)
            self.assertEqual(matched["graphBindingScope"], "matched-reference-configuration")
            self.assertEqual(matched["identityScope"], "recorded-source-identities-not-reopened")
            mismatch = check(binding, "gain-filter-delay", 44100, 2, "timeline", None)
        finding, = mismatch["findings"]
        self.assertEqual(finding["targetId"], "selected")
        self.assertEqual(finding["pointer"], "/clapCallbackReplay/timeline")
        self.assertIn("sample rate", finding["cause"])
        policy = opening_example.clap_callback_replay_requirement
        self.assertEqual(policy({"timeline": mismatch}, ["timeline"], "selected")["status"], "blocked")
        self.assertEqual(policy({"timeline": matched}, ["timeline", "loop"], "selected")["status"], "requires-check")
        self.assertEqual(check({"status": "blocked"}, "gain-filter-delay", 48000, 2, "timeline", None)["status"],
                         "not-checked")

    def test_sustained_sidechain_checks_source_and_keeps_resource_refusal_separate(self):
        source = b"project-archive"
        opening = {"operations": {"read": {"status": "supported"}, "offlineRender": {"status": "requires-check"}}}
        fixture = {"sourceArchive": {"sha256": sha256(source).hexdigest(), "byteLength": len(source)},
                   "playback": {"sampleRateHz": 48000, "frames": 96000, "matches": True},
                   "fixtureRepeatCount": 32, "callbackPeriodBudget": {"status": "met"},
                   "wholeCallbackActivity": {"status": "none-observed"}}
        observed = {
            "scope": "sidechain-daw-callback-evidence", "hostIdentityScope": "recorded-identities",
            "hosts": {"primary": {"name": "First"}, "peer": {"name": "Second"}},
            "comparison": {"runs": [fixture, {**fixture, "wholeCallbackActivity": {
                "status": "activity-observed",
                "activeSpans": [{"projectFrame": 5200, "frames": 480, "counts": {"otherOperations": 1}}],
            }}]},
            "strictCallbackActivity": {"status": "refused", "hosts": {"primary": "met", "peer": "unmet"}},
        }
        verifier = import_module("replay-sidechain-daw-captures")
        assess = opening_example.with_sustained_sidechain
        with patch.object(verifier, "replay", return_value=(observed, {})):
            replayed = assess(source, opening, ("capture", "oracle"), "replay")
            self.assertEqual(replayed["sustainedSidechainRequirement"]["status"], "replayed-retained-captures")
            self.assertEqual(replayed["operations"]["realTime"]["reason"], "requested-host-callback-unverified")
            strict = assess(source, opening, ("capture", "oracle"), "zero-callback-activity")
            self.assertEqual(strict["sustainedSidechainRequirement"]["status"], "blocked")
            self.assertEqual(strict["operations"]["realTime"]["reason"], "sustained-sidechain-callback-activity-observed")
            finding, = strict["sustainedSidechainRequirement"]["findings"]
            self.assertEqual(finding["detailPointer"], "/sustainedSidechainReplay/hosts/peer/callbackActivity/activeSpans/0")
            self.assertEqual(finding["firstCallback"]["projectFrame"], 5200)
            self.assertEqual(strict["operations"]["offlineRender"], opening["operations"]["offlineRender"])
            self.assertTrue(strict["sustainedSidechainReplay"]["hosts"]["peer"]["pcm"]["matches"])
            foreign = assess(b"other-archive", opening, ("capture", "oracle"), "replay")
            self.assertEqual(foreign["sustainedSidechainReplay"]["status"], "refused")
            foreign_rate = opening | {"preparedPath": {"id": "mono-sidechain-compressor", "sampleRateHz": 44100,
                                                        "channels": 2}}
            mismatch = assess(source, foreign_rate, ("capture", "oracle"), "replay")
            self.assertEqual(mismatch["operations"]["realTime"]["reason"], "sustained-sidechain-evidence-mismatch")
        capture = Path("capture")
        graph = {"scope": "saved-compressor-with-measured-effective-detector"}
        with patch.object(verifier, "replay", return_value=(observed, {})), \
                patch.object(verifier, "compare_saved_graph", return_value=graph) as compared:
            selected = assess(b"graph-bearing-project", opening, (capture, "oracle"), "replay",
                              saved_graph_id="custom-compressor")
            compared.assert_called_once_with(observed, {}, capture / "source", b"graph-bearing-project",
                                             "custom-compressor")
            self.assertEqual(selected["sustainedSidechainReplay"]["savedGraph"], graph)
            self.assertEqual(selected["sustainedSidechainReplay"]["projectBindingScope"],
                             "saved-graph-and-projected-inputs")
            compared.side_effect = opening_example.SdkError("HANDOFF.GRAPH_STATE_MISMATCH", "Changed ratio.",
                                                            pointer="/graphs/0/nodes/0/ratio")
            refused = assess(b"graph-bearing-project", opening, (capture, "oracle"), "replay",
                             saved_graph_id="custom-compressor")
            finding, = refused["sustainedSidechainRequirement"]["findings"]
            self.assertEqual(finding["targetId"], "custom-compressor")
            self.assertEqual(finding["detailPointer"], "/graphs/0/nodes/0/ratio")
            self.assertEqual(refused["operations"]["offlineRender"], opening["operations"]["offlineRender"])
        missing = assess(source, opening, None, "zero-callback-activity")
        self.assertEqual(missing["operations"]["realTime"]["status"], "requires-check")

    def test_unreadable_edition_does_not_replay_supplied_sidechain_evidence(self):
        source = b"archive"
        opening = {"operations": {"read": {"status": "blocked", "reason": "edition-unreadable"},
                                  "preserve": {"status": "ready", "reason": "exact-original-bytes"},
                                  "realTime": {"status": "blocked", "reason": "edition-unreadable"}}}
        with patch.object(opening_example, "check_sustained_sidechain") as replay:
            for requirement in (None, "replay", "zero-callback-activity"):
                with self.subTest(requirement=requirement):
                    result = opening_example.with_sustained_sidechain(
                        source, opening, (Path("capture"), Path("native-report.json")), requirement,
                        saved_graph_id="selected-compressor")
                    self.assertEqual(result["sustainedSidechainReplay"],
                                     {"status": "not-checked", "reason": "edition-unreadable"})
                    self.assertEqual(result["operations"], opening["operations"])
                    if requirement:
                        policy = result["sustainedSidechainRequirement"]
                        self.assertEqual(policy["status"], "blocked")
                        self.assertEqual(policy["findings"][0]["targetId"], "selected-compressor")
                    else:
                        self.assertNotIn("sustainedSidechainRequirement", result)
            replay.assert_not_called()

    @unittest.skipUnless(os.environ.get("OSTF_TEST_INSTALLED_NPM"), "requires the installed Node.js SDK")
    def test_javascript_unreadable_edition_does_not_launch_evidence_replay(self):
        script = Path(__file__).with_name("read-ostfp-preflight.mjs")
        with TemporaryDirectory() as root:
            directory = Path(root)
            project = directory / "unreadable.ostfp"
            source = b"not a ZIP"
            project.write_bytes(source)
            args = ["node", str(script), str(project), "--expected-archive-sha256", sha256(source).hexdigest()]
            original = json.loads(subprocess.check_output(args, timeout=20))
            result = json.loads(subprocess.check_output([
                *args, "--sustained-sidechain-capture", str(directory / "capture"),
                "--sustained-sidechain-native-report", str(directory / "native-report.json"),
                "--sustained-sidechain-graph", "selected-compressor",
                "--python", str(directory / "must-not-launch"),
                "--require-sustained-sidechain", "replay",
            ], timeout=20))
            self.assertEqual(result["sustainedSidechainReplay"],
                             {"status": "not-checked", "reason": "edition-unreadable"})
            for key in ("operations", "findings", "originalIdentity"):
                self.assertEqual(result[key], original[key])
            policy = result["sustainedSidechainRequirement"]
            self.assertEqual(policy["status"], "blocked")
            self.assertEqual(policy["findings"][0]["targetId"], "selected-compressor")
            self.assertEqual(project.read_bytes(), source)

    @unittest.skipUnless(os.environ.get("OSTF_TEST_INSTALLED_NPM"), "requires the installed Node.js SDK")
    def test_failed_local_recovery_keeps_the_archive_assessment_in_both_hosts(self):
        here = Path(__file__).resolve().parent
        with patch.object(sys, "path", [str(here / "tools-editing"), *sys.path]):
            write_required_preset_package = import_module("companion_edit_fixtures").write_required_preset_package
        preset_bytes = b"Reviewed preset bytes"
        with TemporaryDirectory() as directory:
            root = Path(directory)
            project = root / "needs-preset.ostfp"
            write_required_preset_package(project, preset_bytes)
            source = project.read_bytes()
            pin = sha256(source).hexdigest()
            args = [str(project), "--score-overview", "--expected-archive-sha256", pin]
            local = root / "relocated-preset.bin"
            large = root / "oversized-preset.bin"
            with large.open("wb") as file:
                file.truncate(2_000_001)
            commands = ([sys.executable, "-B", str(here / "read-ostfp-preflight.py")],
                        ["node", str(here / "read-ostfp-preflight.mjs")])
            for command in commands:
                with self.subTest(command=command[0]):
                    initial = json.loads(subprocess.check_output([*command, *args], timeout=20))
                    self.assertEqual(initial["operations"]["preserve"]["status"], "ready")
                    self.assertEqual(initial["operations"]["read"]["status"], "blocked")
                    self.assertEqual(initial["originalIdentity"]["sha256"], pin)
                    self.assertEqual(initial["scoreOverview"]["version"], "6.0.0")
                    for file, code in ((local, "SDK.UNRESOLVED_RESOURCE"), (large, "SDK.RESOURCE_LIMIT")):
                        result = subprocess.run([*command, *args, "--asset", f"required-preset={file}"],
                                                capture_output=True, timeout=20, check=False)
                        self.assertEqual(result.returncode, 1, result.stderr)
                        refusal = json.loads(result.stdout)
                        self.assertEqual(refusal["status"], "host-input-refused")
                        finding, = refusal["findings"]
                        self.assertEqual((finding["code"], finding["targetId"], finding["pointer"]),
                                         (code, "required-preset", "/suppliedAssets/0"))
                        self.assertEqual(refusal["assessmentWithoutSuppliedAssets"], initial)
            local.write_bytes(preset_bytes)
            for command in commands:
                recovered = json.loads(subprocess.check_output(
                    [*command, *args, "--asset", f"required-preset={local}"], timeout=20))
                self.assertEqual(recovered["operations"]["read"]["status"], "ready")
                self.assertEqual(recovered["originalIdentity"]["sha256"], pin)
                self.assertEqual(recovered["verifiedExternalAssets"][0]["id"], "required-preset")
            self.assertEqual(project.read_bytes(), source)

    def test_identifier_names_and_list_order_do_not_change_the_configuration(self):
        graph = reference_graph("gain-filter-delay", 44100, 2)
        renamed = deepcopy(graph)
        for collection in ("nodes", "inputs"):
            for item in renamed[collection]:
                item["id"] = f"local-{item['id']}"
            renamed[collection].reverse()
        for edge in renamed["connections"]:
            for side in ("from", "to"):
                if "id" in edge[side]:
                    edge[side]["id"] = f"local-{edge[side]['id']}"
        renamed["connections"].reverse()
        self.assertEqual(canonical_graph(graph), canonical_graph(renamed))

    def test_detector_width_and_routing_differences_are_located(self):
        graph = reference_graph("mono-sidechain-compressor", 44100, 2)
        graph["inputs"][1]["channels"] = 2
        graph["connections"][0]["from"]["id"] = "main"
        member = {"role": "dsp", "version": "1.1.0", "path": "music/dsp.json", "sha256": "0" * 64}
        project = SimpleNamespace(read_member=lambda _: SimpleNamespace(
            copy_bytes=lambda: json.dumps({"graphs": [graph]}).encode()))
        with patch("native_dsp_preflight.inspect_edition_ostfp", return_value=project), \
                patch("native_dsp_preflight.inspect_ostfp_host_inventory", return_value={"documents": [member]}):
            result = check_graph(b"", None, graph["id"], graph["id"], 44100, 2)
        self.assertEqual(result["status"], "blocked")
        self.assertEqual(result["memberPath"], "music/dsp.json")
        self.assertEqual({item["pointer"] for item in result["findings"]},
                         {"/graphs/0/connections", "/graphs/0/inputs"})
        self.assertEqual({item["detailPointer"] for item in result["findings"]},
                         {"/graphs/0/connections/0/from/id", "/graphs/0/inputs/1/channels"})

    def test_saved_graph_rejects_boolean_coefficients_without_starting_the_endpoint(self):
        vectors = import_module("check-dsp-parameter-contract")
        limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=16)
        score = (vectors.HERE / "stacked-notes.ostf").read_bytes()
        project = package_score(score, limits, "preflight-test", "Preflight test")
        members = {name: project.read_member(name).copy_bytes() for name in project.member_paths}
        manifest = json.loads(members["manifest.json"])
        entry = {"id": "dsp", "role": "dsp", "path": "dsp.json", "family": "OSTF-Portable-DSP",
                 "version": "1.1.0", "required": False}
        manifest["documents"].append(entry)
        processor = "mono-sidechain-compressor"
        graph = reference_graph(processor, 48000, 2)
        graph["nodes"].reverse()
        dsp = {"profile": "OSTF-Portable-DSP", "profileVersion": "1.1.0", "id": "dsp",
               "score": {"formatVersion": "6.0.0", "sha256": manifest["score"]["sha256"]}, "resources": [],
               "graphs": [reference_graph("gain-filter-delay", 48000, 2), graph]}
        valid = vectors.encode_project(members, manifest, entry, dsp)
        self.assertEqual(check_graph(valid, limits, processor, processor, 48000, 2)["status"],
                         "matched-configuration")
        graph["nodes"][0]["coefficients"][0][0] = True
        bad = vectors.encode_project(members, manifest, entry, dsp)
        args = SimpleNamespace(library=None, processor=processor, graph_id=processor, client_rate=48000,
                               channels=2, endpoint_probe=None, endpoint_report=None,
                               require_rate_preserving_endpoint=False, require_reference_callback=False,
                               host_playback_report=None, clap_callback_evidence=[], require_clap_callback_case=[])
        runtime = SimpleNamespace(check_runtime=lambda *_: self.fail("The invalid graph loaded the native library."),
                                  check_endpoint=lambda *_: self.fail("The invalid graph started the endpoint."))
        with patch.dict(sys.modules, {"portable_dsp_runtime_inventory": runtime}):
            result = opening_example.with_runtime(bad, limits, {"operations": {"read": {"status": "supported"}}}, args)
            unreadable = opening_example.with_runtime(b"", limits, {"operations": {"read": {"status": "blocked"}}}, args)
        binding = result["graphBinding"]
        self.assertEqual(binding["status"], "blocked")
        finding, = binding["findings"]
        self.assertEqual(finding["pointer"], "/graphs/1/nodes")
        self.assertEqual(finding["detailPointer"], "/graphs/1/nodes/0/coefficients/0/0")
        self.assertEqual(result["nativeRuntime"]["status"], "not-checked")
        self.assertEqual(result["referenceEndpoint"]["status"], "not-checked")
        self.assertEqual(result["operations"]["realTime"]["reason"], "prepared-path-graph-unmatched")
        self.assertEqual(unreadable["nativeRuntime"], {"status": "not-checked", "reason": "edition-unreadable"})

    def test_duplicate_edges_and_unknown_behavior_fields_are_distinct(self):
        graph = reference_graph("gain-filter-delay", 44100, 2)
        changed = deepcopy(graph)
        changed["connections"].append(changed["connections"][0])
        changed["extensions"] = {"org.vendor": {"mode": "opaque"}}
        self.assertNotEqual(canonical_graph(graph), canonical_graph(changed))


if __name__ == "__main__":
    unittest.main()
