from copy import deepcopy
import json
import os
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, os.environ.get("OSTF_TEST_INSTALLED_PYTHON") or str(ROOT / "python" / "src"))

from ostf_sdk import SdkError, plugin
from ostf_sdk.plugin import parse_draft_tool_parameter_catalog

FIXTURE = json.loads((ROOT / "fixtures" / "tool-parameter-catalog.json").read_text(encoding="utf-8"))


def parse(value):
    return parse_draft_tool_parameter_catalog(json.dumps(value).encode())


class ToolParameterCatalogTest(unittest.TestCase):
    def test_valid(self):
        import ostf_sdk

        for name in plugin.__all__:
            self.assertIs(getattr(plugin, name), getattr(ostf_sdk, name), name)
        self.assertEqual(parse(FIXTURE["catalog"]), FIXTURE["catalog"])
        self.assertEqual(parse({**FIXTURE["catalog"], "parameters": []})["parameters"], [])

    def test_rejections(self):
        for case in FIXTURE["cases"]:
            with self.subTest(case=case["name"]):
                input_value = deepcopy(FIXTURE["catalog"])
                parent = input_value
                for key in case["path"][:-1]:
                    parent = parent[key]
                key = case["path"][-1]
                if case.get("remove"):
                    del parent[key]
                else:
                    parent[key] = case["set"]
                with self.assertRaises(SdkError) as error:
                    parse(input_value)
                self.assertEqual(error.exception.diagnostic.code, case.get("code", "SDK.INVALID_STRUCTURE"))
                if "pointer" in case:
                    self.assertEqual(error.exception.pointer, case["pointer"])

    def test_wire_limits(self):
        for source, expected in ((b" " * 65537, "SDK.RESOURCE_LIMIT"),
                                 (b'{"revision":1,"revision":1}', "SDK.DUPLICATE_KEY")):
            with self.subTest(expected=expected):
                with self.assertRaises(SdkError) as error:
                    parse_draft_tool_parameter_catalog(source)
                self.assertEqual(error.exception.diagnostic.code, expected)
