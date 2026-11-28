import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ostf_sdk import DRAFT_VST3_TOOL_DISCOVERY_ID, negotiate_draft_tool
from ostf_sdk import DraftVelocityChange, SdkError, inspect_core, write_draft_core_note_velocities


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

    def test_core_velocity_round_trip_matches_shared_bytes(self):
        path = Path(__file__).resolve().parents[2] / "fixtures" / "tool-velocity-core-cases.json"
        fixture = json.loads(path.read_text(encoding="utf-8"))
        changes = [DraftVelocityChange(row["noteId"], row["before"], row["after"]) for row in fixture["changes"]]
        args = {"track_id": fixture["target"]["trackId"], "clip_id": fixture["target"]["clipId"],
                "selected_note_ids": fixture["selection"], "changes": changes}
        for version in ("5.4.0", "6.0.0-draft.1"):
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
