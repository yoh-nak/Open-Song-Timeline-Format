from copy import deepcopy
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "python" / "src"))

from ostf_sdk import SdkError, parse_draft_global_mix_inventory, parse_draft_tool_parameter_catalog, select_draft_global_mix_parameters

FIXTURE = json.loads((ROOT / "fixtures" / "tool-global-inventory.json").read_bytes())


def parse(value):
    return parse_draft_global_mix_inventory(json.dumps(value).encode())


class ToolGlobalInventoryTest(unittest.TestCase):
    def test_selects_parameter_identities_without_changing_the_inventory(self):
        fields = ("trackId", "instanceId", "format", "pluginId", "catalogRevision", "parameterId")
        inventory = parse(FIXTURE["inventory"])
        for case in FIXTURE["selectionCases"]:
            with self.subTest(case=case["name"]):
                targets = [dict(zip(fields, values, strict=True)) for values in case["targets"]]
                self.assertEqual(select_draft_global_mix_parameters(inventory, case["query"]),
                                 {"projectId": "mix", "projectRevision": 2, "targets": targets})
        self.assertEqual(inventory, FIXTURE["inventory"])
        for query in FIXTURE["invalidQueries"]:
            with self.subTest(query=query), self.assertRaises(SdkError) as error:
                select_draft_global_mix_parameters(inventory, query)
            self.assertEqual(error.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")

    def test_complete_and_empty_views(self):
        self.assertEqual(parse(FIXTURE["inventory"]), FIXTURE["inventory"])
        empty = {**FIXTURE["inventory"], "tracks": [], "routingGraph": {"connections": []}}
        self.assertEqual(parse(empty), empty)
        result = parse(FIXTURE["inventory"])
        self.assertIs(type(result["projectRevision"]), int)
        self.assertIs(type(result["tracks"][0]["ports"][0]["channelCount"]), int)
        self.assertIs(type(result["tracks"][0]["plugins"][0]["catalog"]["catalogRevision"]), int)

    def test_shared_rejections(self):
        for entry in FIXTURE["cases"]:
            with self.subTest(case=entry["name"]):
                value = deepcopy(FIXTURE["inventory"])
                parent = value
                for key in entry["path"][:-1]:
                    parent = parent[key]
                parent[entry["path"][-1]] = entry["set"]
                with self.assertRaises(SdkError) as error:
                    parse(value)
                self.assertEqual(error.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
                self.assertEqual(error.exception.pointer, entry["pointer"])

    def test_outer_budget_bounds_embedded_catalogs(self):
        value = deepcopy(FIXTURE["inventory"])
        catalog = value["tracks"][0]["plugins"][0]["catalog"]
        catalog["parameters"][0]["description"] = "a" * 66_000
        self.assertEqual(parse(value), value)
        with self.assertRaises(SdkError) as error:
            parse_draft_tool_parameter_catalog(json.dumps(catalog).encode())
        self.assertEqual(error.exception.diagnostic.code, "SDK.RESOURCE_LIMIT")

    def test_wire_limits(self):
        for source, expected in ((b" " * 131_073, "SDK.RESOURCE_LIMIT"),
                                 (b'{"revision":1,"revision":1}', "SDK.DUPLICATE_KEY")):
            with self.subTest(expected=expected):
                with self.assertRaises(SdkError) as error:
                    parse_draft_global_mix_inventory(source)
                self.assertEqual(error.exception.diagnostic.code, expected)
