# SPDX-License-Identifier: MIT
"""Replay the stable diagnostic contract against the SDK on PYTHONPATH."""
from dataclasses import asdict, replace
import json
from pathlib import Path
from types import SimpleNamespace
import unittest

import ostf_sdk as sdk

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1] / "5.4"
LIMIT = 100_000
LIMITS = sdk.OstfpLimits(max_archive_bytes=1_000_000, max_expanded_bytes=1_000_000, max_members=100)


def fixture():
    def read(name):
        return (ROOT / name).read_bytes()

    submit = sdk.inspect_generation_submit_binding(
        read("11-generation-submit.json"), LIMIT, LIMIT, read("10-generative-portable-project.ostfp"),
        LIMITS, "resources/request.json")
    messages = json.loads(read("13-generation-exchange.json"))["scenarios"][0]["messages"]

    def message(op):
        return next(m for m in messages if m["operation"] == op)

    job = sdk.inspect_generation_submission(json.dumps(message("submission")).encode(), LIMIT, submit).job

    def inspect(publication):
        return sdk.inspect_generation_candidate_binding(
            json.dumps(publication).encode(), LIMIT, submit, job.job_id, read("12-generation-candidate.ostfp"), LIMITS)

    return inspect, message("candidate")


def inject(binding, p):
    # Inject inspection findings only. Never modify the published project or message.
    first, output = binding.output_selections
    resource, other = binding.resource_bindings
    return replace(binding, missing_required_output_ids=tuple(p.get("missing", ())),
                   base_context_status=p.get("base", "match"), active_context_status=p.get("active", "match"),
                   resource_bindings=(resource, replace(other, status=p.get("resource", "bound"))),
                   output_selections=(first, replace(
                       output, required=p.get("required", True), complete_required=p.get("complete", True),
                       status=p.get("status", "resolved"), coverage_status=p.get("coverage", "corroborated"),
                       audio_dependencies=tuple(SimpleNamespace(status=s) for s in p.get("audio", [])),
                       score_dependencies=tuple(SimpleNamespace(target=SimpleNamespace(status=s))
                                                for s in p.get("score", [])))))


class Contract(unittest.TestCase):
    def test_candidate(self):
        inspect, publication = fixture()
        binding = inspect(publication)
        original = binding.original.copy_bytes()
        self.assertEqual(sdk.validate_generation_candidate(binding), ())
        cases = json.loads((HERE / "cases.json").read_bytes())
        self.assertEqual(len(cases), 16)
        for case in cases:
            with self.subTest(case=case["name"]):
                sample = inject(binding, case["patch"])
                before = inject(binding, case["patch"])
                findings = sdk.validate_generation_candidate(sample)
                self.assertIsInstance(findings, tuple)
                self.assertEqual(findings, sdk.validate_generation_candidate(sample))
                self.assertEqual(sample, before)
                actual = [{k.split("_")[0] + "".join(w.title() for w in k.split("_")[1:]): v
                           for k, v in asdict(d).items() if v is not None} for d in findings]
                self.assertEqual(actual, case["expected"])
        self.assertEqual(binding.original.copy_bytes(), original)
        for key, value, code in (("publishedAtSequence", 0, "SDK.INVALID_STRUCTURE"),
                                 ("jobId", "another-job", "SDK.STALE_ARTIFACT"),
                                 ("requestSha256", "0"*64, "SDK.STALE_ARTIFACT")):
            altered = dict(publication, payload={**publication["payload"], key: value})
            with self.assertRaises(sdk.SdkError) as error:
                inspect(altered)
            self.assertEqual(error.exception.diagnostic.code, code)
        publication["payload"]["candidate"]["outputs"].pop()
        with self.assertRaises(sdk.SdkError) as error:
            inspect(publication)
        self.assertEqual(error.exception.diagnostic.code, "SDK.STALE_ARTIFACT")


if __name__ == "__main__":
    unittest.main()
