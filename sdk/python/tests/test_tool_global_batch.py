from copy import deepcopy
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "python" / "src"))

from ostf_sdk import parse_draft_global_mix_inventory, preview_draft_global_mix_batch, select_draft_global_mix_parameters


FIXTURE = json.loads((ROOT / "fixtures" / "tool-global-inventory.json").read_bytes())["inventory"]


def proposal(inventory, after=(3, 65)):
    selected = select_draft_global_mix_parameters(inventory, {"semanticId": "gain.level", "writableOnly": True})
    first, second = selected["targets"]
    changes = [
        {**first, "before": 0, "after": after[0], "unit": "dB"},
        {**second, "before": 40, "after": after[1], "unit": "percent"},
    ]
    return {"revision": 1, "operation": "set-global-mix-parameters", "target": "global-mix",
            "input": {"projectId": selected["projectId"], "projectRevision": selected["projectRevision"],
                      "reason": "Balance the two EQs", "evidence": ["Compare current parameter values"], "changes": changes}}


class GlobalBatchTest(unittest.TestCase):
    def setUp(self):
        source = deepcopy(FIXTURE)
        source["tracks"][0]["plugins"][0]["catalog"]["parameters"][0]["access"]["write"] = True
        self.inventory = parse_draft_global_mix_inventory(json.dumps(source).encode())

    def test_preview_keeps_distinct_catalog_revisions_units_and_targets(self):
        before = deepcopy(self.inventory)
        result = preview_draft_global_mix_batch(self.inventory, proposal(self.inventory))
        self.assertEqual((result["status"], result["projectRevision"]), ("checked", 2))
        self.assertEqual([(row["instanceId"], row["status"], row["before"], row["after"], row["unit"])
                          for row in result["targets"]],
                         [("voice-eq", "checked", 0, 3, "dB"), ("master-eq", "checked", 40, 65, "percent")])
        unchanged = preview_draft_global_mix_batch(self.inventory, proposal(self.inventory, (0, 40)))
        self.assertEqual(unchanged["status"], "unchanged")
        self.assertEqual(self.inventory, before)

    def test_target_diagnostics_keep_denied_and_checked_rows_separate(self):
        for change, expected in (
            ({"catalogRevision": 8}, "catalog-changed"), ({"before": 41}, "stale"),
            ({"unit": "dB"}, "invalid-value"), ({"trackId": "vocal"}, "wrong-target"),
            ({"instanceId": "missing"}, "denied"), ({"parameterId": "amount-hidden"}, "denied"),
            ({"after": 101}, "invalid-value"),
        ):
            with self.subTest(expected=expected):
                request = proposal(self.inventory)
                request["input"]["changes"][1].update(change)
                result = preview_draft_global_mix_batch(self.inventory, request)
                self.assertEqual(result["status"], "rejected")
                self.assertEqual([row["status"] for row in result["targets"]], ["checked", expected])
                self.assertNotIn("before", result["targets"][1])
                self.assertNotIn("after", result["targets"][1])

    def test_rejects_wrong_project_stale_revision_and_invalid_envelopes(self):
        for changes, expected in (
            ({"projectId": "other"}, "wrong-target"), ({"projectRevision": 1}, "stale"),
            ({"reason": " "}, "invalid-proposal"), ({"evidence": ["ok", {}]}, "invalid-proposal"),
            ({"changes": []}, "invalid-proposal"),
        ):
            with self.subTest(expected=expected):
                request = proposal(self.inventory)
                request["input"].update(changes)
                self.assertEqual(preview_draft_global_mix_batch(self.inventory, request), {"status": expected})
        for repeat in (2, 257):
            request = proposal(self.inventory)
            request["input"]["changes"] = request["input"]["changes"][:1] * repeat
            self.assertEqual(preview_draft_global_mix_batch(self.inventory, request), {"status": "invalid-proposal"})
