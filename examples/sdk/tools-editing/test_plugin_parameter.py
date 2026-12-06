"""Replay the shared OSTF Tools request sequence against the Python SDK."""

import hashlib
from io import BytesIO
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import Mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk" / "python" / "src"))

from ostf_sdk import SdkError, encode_draft_tool_proposal_request
from check_parameter_pipe import check_descriptor, read_reply, replay_devices
from parameter_pipe import MAX_FRAME_BYTES, describe_parameter_pipe
from plugin_parameter_host import OPERATION, TARGET, ReferenceParameterHost


class SimulatedReverb:
    def __init__(self):
        self.controls = {"catalogRevision": 1, "allowed": True, "writable": True}
        self.value = 35

    def snapshot(self):
        descriptor = {
            "id": "wet", "name": "Wet mix", "semanticId": "reverb.wetMix",
            "type": "number", "unit": "percent", "minimum": 0, "maximum": 100,
            "writable": self.controls["writable"], "value": self.value,
        }
        return {"catalogRevision": self.controls["catalogRevision"],
                "parameters": [descriptor, {**descriptor, "id": "private"}]}

    def compare_and_set(self, revision, parameter_id, before, after):
        if revision != self.controls["catalogRevision"]:
            return {"status": "catalog-changed"}
        if parameter_id != "wet" or self.value != before:
            return {"status": "stale"}
        self.value = after
        return {"status": "applied", "value": self.value}


class ParameterReferenceTest(unittest.TestCase):
    def test_replay_rejects_an_inconsistent_discovered_catalog_before_editing(self):
        fixture = HERE.parents[2] / "sdk" / "fixtures" / "tool-parameter-catalog.json"
        catalog = json.loads(fixture.read_text(encoding="utf-8"))["catalog"]
        catalog = {**catalog, "parameters": catalog["parameters"][:1]}
        lead = {**catalog, "instanceId": "lead", "plugin": {"format": "vst3", "pluginId": "first"}}
        peer = {**catalog, "instanceId": "peer", "plugin": {"format": "clap", "pluginId": "second"}}
        for changes, diagnostic in (
            ({"instanceId": "lead"}, "catalog identity"),
            ({"plugin": {"format": "vst3", "pluginId": "second"}}, "catalog identity"),
            ({"plugin": {"format": "clap", "pluginId": "first"}}, "catalog identity"),
            ({"projectId": "other-project"}, "do not share a project revision"),
            ({"projectRevision": peer["projectRevision"] + 1}, "do not share a project revision"),
        ):
            with self.subTest(changes=changes):
                client = Mock()
                client.list_instances.return_value = [
                    {key: item[key] for key in ("instanceId", "plugin")} for item in (lead, peer)
                ]
                client.read_catalog.side_effect = [lead, {**peer, **changes}]
                with self.assertRaisesRegex(RuntimeError, diagnostic):
                    replay_devices(client, {})
                client.preview_change.assert_not_called()
                client.apply_change.assert_not_called()
                client.undo_change.assert_not_called()

    def test_external_client_requires_the_typed_edit_offer(self):
        descriptor = describe_parameter_pipe()
        check_descriptor(descriptor)
        capability = descriptor["proposalCapabilities"]
        operation, = capability["operations"]
        for unsupported in (
            {**capability, "revisions": [2]},
            {**capability, "operations": []},
            {**capability, "operations": [{**operation, "target": "other"}]},
            {**capability, "operations": [{**operation, "requiredHostFeatures": ["other-feature"]}]},
        ):
            with self.subTest(unsupported=unsupported):
                with self.assertRaisesRegex(RuntimeError, "host did not offer immediate typed parameter editing"):
                    check_descriptor({**descriptor, "proposalCapabilities": unsupported})
        malformed = {**capability, "operations": [{**operation, "requiredHostFeatures": ""}]}
        with self.assertRaisesRegex(SdkError, "Invalid OSTF Tools operation declaration"):
            check_descriptor({**descriptor, "proposalCapabilities": malformed})

    def test_external_reply_requires_a_complete_unambiguous_json_object(self):
        self.assertEqual(read_reply(BytesIO(b'{"result":{"value":25}}\n')), {"result": {"value": 25}})
        for frame, error, message in (
            (b'{"result":{"value":25,"value":50}}\n', ValueError, "Duplicate JSON member"),
            (b'{"result":{"value":NaN}}\n', ValueError, "Non-JSON number"),
            (b'{}', RuntimeError, "no complete pipe reply"),
            (b'{}' + b' ' * (MAX_FRAME_BYTES - 2) + b'\n', RuntimeError, "no complete pipe reply"),
            (b'[]\n', RuntimeError, "invalid pipe reply"),
        ):
            with self.subTest(message=message):
                with self.assertRaisesRegex(error, message):
                    read_reply(BytesIO(frame))

    def test_shared_request_and_receipt_vectors(self):
        fixture = json.loads((HERE / "plugin-parameter-vectors.json").read_text(encoding="utf-8"))
        reverb = SimulatedReverb()
        host = ReferenceParameterHost("song-session", "vocal-reverb", reverb,
                                      lambda access, key: key == "wet" and (access == "read" or reverb.controls["allowed"]))
        requests = hashlib.sha256()
        features = {"parameter-edit"}
        capability = {"revisions": [1], "operations": [
            {"operation": OPERATION, "target": TARGET, "requiredHostFeatures": ["parameter-edit"]},
        ]}
        for index, step in enumerate(fixture["steps"], start=1):
            with self.subTest(step=index):
                reverb.controls.update(step.get("controls", {}))
                if step["action"] == "catalog":
                    catalog = host.catalog()
                    observed = {
                        "ids": [parameter["id"] for parameter in catalog["parameters"]],
                        "revision": catalog["revision"], "catalogRevision": catalog["catalogRevision"],
                        "value": catalog["parameters"][0]["value"],
                    }
                elif step["action"] == "proposal":
                    edit = {**fixture["input"], **step.get("change", {})}
                    wire = encode_draft_tool_proposal_request(
                        capability, capability, TARGET, features, OPERATION,
                        json.dumps(edit, separators=(",", ":")).encode(),
                    )
                    requests.update(wire + b"\n")
                    observed = host.proposal(wire, step.get("confirm"))
                else:
                    self.assertEqual(step["action"], "undo")
                    observed = host.undo(step.get("confirm"))
                self.assertEqual(observed, step["expected"])
        self.assertEqual(requests.hexdigest(), fixture["requestStreamSha256"])


if __name__ == "__main__":
    unittest.main()
