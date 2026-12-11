from copy import deepcopy
import json
import os
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, os.environ.get("OSTF_TEST_INSTALLED_PYTHON") or str(ROOT / "python" / "src"))

from ostf_sdk.tools import parse_draft_global_mix_inventory, preview_draft_global_mix_batch, select_draft_global_mix_parameters


FIXTURE = json.loads((ROOT / "fixtures" / "tool-global-inventory.json").read_bytes())["inventory"]
BATCH = json.loads((ROOT / "fixtures" / "tool-global-batch-preview.json").read_bytes())


def proposal(inventory):
    selected = select_draft_global_mix_parameters(inventory, {"semanticId": "gain.level", "writableOnly": True})
    changes = [{**target, **values} for target, values in zip(selected["targets"], BATCH["values"], strict=True)]
    return {"revision": 1, "operation": "set-global-mix-parameters", "target": "global-mix",
            "input": {"projectId": selected["projectId"], "projectRevision": selected["projectRevision"],
                      "reason": BATCH["reason"], "evidence": BATCH["evidence"], "changes": changes}}


class GlobalBatchTest(unittest.TestCase):
    def setUp(self):
        source = deepcopy(FIXTURE)
        source["tracks"][0]["plugins"][0]["catalog"]["parameters"][0]["access"]["write"] = True
        self.inventory = parse_draft_global_mix_inventory(json.dumps(source).encode())

    def test_shared_target_decisions_and_values(self):
        before = deepcopy(self.inventory)
        for case in BATCH["targetCases"]:
            with self.subTest(case=case["name"]):
                request = proposal(self.inventory)
                changes = request["input"]["changes"]
                for change, patch in zip(changes, case["patches"]):
                    change.update(patch)
                expected = []
                for index, (change, status) in enumerate(zip(changes, case["targets"], strict=True)):
                    row = {key: change[key] for key in ("trackId", "instanceId", "parameterId")}
                    row.update(index=index, status=status)
                    if status in ("checked", "unchanged"):
                        row.update({key: change[key] for key in ("before", "after", "unit")})
                    expected.append(row)
                self.assertEqual(preview_draft_global_mix_batch(self.inventory, request),
                                 {"status": case["status"], "projectRevision": 2, "targets": expected})
        self.assertEqual(self.inventory, before)

    def test_shared_invalid_envelopes(self):
        for case in BATCH["envelopeCases"]:
            with self.subTest(case=case["name"]):
                request = proposal(self.inventory)
                request.update(case.get("request", {}))
                request["input"].update(case.get("input", {}))
                if "repeatFirst" in case:
                    request["input"]["changes"] = request["input"]["changes"][:1] * case["repeatFirst"]
                self.assertEqual(preview_draft_global_mix_batch(self.inventory, request), {"status": case["status"]})
