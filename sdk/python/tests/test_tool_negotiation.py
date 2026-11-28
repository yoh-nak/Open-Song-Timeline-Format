import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ostf_sdk import DRAFT_VST3_TOOL_DISCOVERY_ID, negotiate_draft_tool


class ToolNegotiationTest(unittest.TestCase):
    def test_shared_vectors(self):
        path = Path(__file__).resolve().parents[2] / "fixtures" / "tool-negotiation-cases.json"
        fixture = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(DRAFT_VST3_TOOL_DISCOVERY_ID, fixture["discoveryId"])
        for row in fixture["cases"]:
            with self.subTest(target=row["target"], features=row["features"], revisions=row.get("toolRevisions")):
                host = {**fixture["host"], "revisions": row.get("hostRevisions", fixture["host"]["revisions"])}
                tool = {**fixture["tool"], "revisions": row.get("toolRevisions", fixture["tool"]["revisions"])}
                self.assertEqual(negotiate_draft_tool(host, tool, row["target"], row["features"]), row["agreement"])
