"""Replay the shared OSTF Tools request sequence against the Python SDK."""

import hashlib
from io import BytesIO
import json
from pathlib import Path
import unittest
from unittest.mock import Mock

HERE = Path(__file__).resolve().parent

from check_parameter_pipe import PipeReplayClient, check_descriptor, read_reply, replay_devices
from ostf_sdk import SdkError, encode_draft_tool_proposal_request
from immediate_parameter_replay import make_typed_request
from parameter_pipe import MAX_FRAME_BYTES, describe_parameter_pipe, serve_parameter_pipe
from plugin_parameter_host import OPERATION, TARGET, ReferenceParameterClient, ReferenceParameterHost, ReferencePluginSession


class SimulatedReverb:
    format = "vst3"
    plugin_id = "fixture.reverb"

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


class LiveReplacementTest(unittest.TestCase):
    def setUp(self):
        self.old, self.other, self.new = SimulatedReverb(), SimulatedReverb(), SimulatedReverb()
        self.devices = {"lead": self.old, "backing": self.other}
        self.session = ReferencePluginSession("mix", self.devices, lambda _: True, lambda *_: True)
        self.client = ReferenceParameterClient(self.session, lambda _: True, lambda *_args: _args[-1] == "wet",
                                               lambda *_: True)
        self.addCleanup(self.client.close)
        self.source = make_typed_request(self.client.read_catalog("lead"), 25)

    def swap(self, revision=1):
        return self.session.replace_live_instance("lead", self.old, self.new, expected_revision=revision)

    def test_reject_stale_alias_and_broken_device_without_losing_undo(self):
        self.assertEqual(self.client.apply_change("lead", self.source, request_id="one")["revision"], 2)
        self.assertEqual(self.swap()["status"], "stale")
        for expected, device, status in [(self.other, self.new, "stale"), (self.old, self.other, "already-attached"),
                                         (self.old, self.old, "already-attached")]:
            self.assertEqual(self.session.replace_live_instance("lead", expected, device,
                                                                expected_revision=2)["status"], status)
        self.new.snapshot = Mock(side_effect=OSError("worker failed"))
        self.assertEqual(self.swap(2)["status"], "unavailable")
        self.assertEqual(self.client.read_catalog("lead")["projectRevision"], 2)
        self.assertEqual(self.client.undo_change("lead")["revision"], 3)
        self.assertEqual(self.old.value, 35)

    def test_replacement_during_confirmation_invalidates_pending_apply(self):
        def confirm(*_):
            self.assertEqual(self.swap(), {"status": "replaced", "revision": 2})
            return True
        self.client._confirm = confirm
        self.assertEqual(self.client.apply_change("lead", self.source), {"status": "denied"})
        self.assertIsNone(self.client.read_catalog("lead"))
        self.assertEqual(self.client.read_catalog("backing")["projectRevision"], 2)
        self.assertEqual((self.old.value, self.new.value), (35, 35))

    def test_invalid_catalog_never_replaces_working_device(self):
        self.new.controls["catalogRevision"] = False
        self.assertEqual(self.swap(), {"status": "unavailable"})
        self.assertEqual(self.client.apply_change("lead", self.source)["revision"], 2)
        self.assertEqual((self.old.value, self.new.value), (25, 35))

    def test_edit_during_candidate_snapshot_cancels_replacement(self):
        snapshot = self.new.snapshot

        def concurrent_edit():
            self.assertEqual(self.client.apply_change("lead", self.source)["revision"], 2)
            return snapshot()

        self.new.snapshot = concurrent_edit
        self.assertEqual(self.swap(), {"status": "stale"})
        self.assertEqual((self.old.value, self.new.value), (25, 35))
        self.assertEqual(self.client.undo_change("lead")["revision"], 3)
        self.assertEqual(self.old.value, 35)

    def test_wrong_apply_readback_closes_all_clients_and_sync(self):
        from ostf_sdk import ByteSequence
        sync = self.session.enable_project_sync(lambda: {"gain": ByteSequence.capture(b"35", 16)})
        initial = sync.subscribe("gain")
        self.old.compare_and_set = Mock(return_value={"status": "applied", "value": 24})
        self.assertEqual(self.client.apply_change("lead", self.source, request_id="uncertain"),
                         {"status": "reopen-required"})
        self.assertEqual(self.client.list_instances(), [])
        self.assertIsNone(self.client.read_catalog("backing"))
        self.assertEqual(self.client.read_change_receipt("lead", "uncertain"), {"status": "denied"})
        self.assertEqual(self.client.undo_change("lead"), {"status": "denied"})
        self.assertEqual(sync.project_revision, 1)
        with self.assertRaises(SdkError) as caught:
            sync.read(initial.subscription_id, 1)
        self.assertEqual(caught.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
        self.old.compare_and_set.assert_called_once()

    def test_missing_undo_readback_cannot_issue_a_receipt(self):
        self.assertEqual(self.client.apply_change("lead", self.source)["revision"], 2)
        self.old.compare_and_set = Mock(return_value={"status": "applied"})
        self.assertEqual(self.client.undo_change("lead", expected_revision=2, request_id="uncertain"),
                         {"status": "reopen-required"})
        self.assertEqual(self.client.read_change_receipt("lead", "uncertain"), {"status": "denied"})
        self.old.compare_and_set.assert_called_once()

    def test_boolean_is_not_numeric_readback(self):
        source = make_typed_request(self.client.read_catalog("lead"), 1)
        self.old.compare_and_set = Mock(return_value={"status": "applied", "value": True})
        self.assertEqual(self.client.apply_change("lead", source), {"status": "reopen-required"})

    def test_no_reentry_from_native_write(self):
        def callback():
            self.assertEqual(self.swap(), {"status": "busy"})
        self.assertEqual(self.client.apply_change("lead", self.source, before_write=callback)["revision"], 2)
        self.assertEqual((self.old.value, self.new.value), (25, 35))
        self.assertEqual(self.swap(2)["status"], "replaced")
        self.assertEqual(self.client.undo_change("lead"), {"status": "denied"})

    def test_saved_and_layout_owners_keep_control(self):
        for options in (dict(reconcile_checkpoint=lambda _: None), dict(capture_inventory_layout=lambda: None)):
            session = ReferencePluginSession("mix", self.devices, lambda _: True, lambda *_: True, **options)
            self.assertEqual(session.replace_live_instance("lead", self.old, self.new, expected_revision=1),
                             {"status": "unsupported"})


class ParameterReferenceTest(unittest.TestCase):
    def test_pipe_disconnect_is_checked_before_dispatch_and_at_native_write(self):
        for when in ("buffered-request", "during-confirmation"):
            with self.subTest(when=when):
                backend = SimulatedReverb()
                session = ReferencePluginSession("mix", {"verb": backend}, lambda _: True, lambda *_: True)
                connected = True

                def disconnect():
                    nonlocal connected
                    connected = False

                def confirm(*_args):
                    disconnect()
                    return True

                review = Mock(side_effect=confirm)
                client = ReferenceParameterClient(session, lambda _: True, lambda _key, _access, key: key == "wet",
                                                  review)
                original = client.read_catalog("verb")
                frame = (json.dumps({"method": "apply-change", "instanceId": "verb", "requestId": "apply",
                                     "proposal": make_typed_request(original, 25).decode()}) + "\n").encode()
                requests = BytesIO(frame)
                if when == "buffered-request":
                    def read_after_disconnect(_size):
                        disconnect()
                        return frame
                    requests = Mock()
                    requests.readline.side_effect = read_after_disconnect
                replies = BytesIO()
                serve_parameter_pipe(client, requests, replies, connection_open=lambda: connected)
                self.assertEqual(replies.getvalue(), b"")
                self.assertEqual(backend.value, 35)
                self.assertEqual(review.call_count, int(when == "during-confirmation"))
                self.assertEqual(client.read_change_receipt("verb", "apply"), {"status": "denied"})
                fresh = ReferenceParameterClient(session, lambda _: True, lambda _key, _access, key: key == "wet",
                                                 lambda *_: True)
                try:
                    self.assertEqual(fresh.read_catalog("verb"), original)
                    self.assertEqual(fresh.read_change_receipt("verb", "apply"), {"status": "not-found"})
                finally:
                    fresh.close()

    def test_pipe_disconnect_after_commit_preserves_edit_and_drops_old_receipt(self):
        backend = SimulatedReverb()
        session = ReferencePluginSession("mix", {"verb": backend}, lambda _: True, lambda *_: True)
        connected = True
        write = backend.compare_and_set

        def write_then_disconnect(*args):
            nonlocal connected
            result = write(*args)
            connected = False
            return result

        backend.compare_and_set = write_then_disconnect
        allow_wet = lambda _key, _access, key: key == "wet"
        client = ReferenceParameterClient(session, lambda _: True, allow_wet, lambda *_: True)
        original = client.read_catalog("verb")
        frame = (json.dumps({"method": "apply-change", "instanceId": "verb", "requestId": "apply",
                             "proposal": make_typed_request(original, 25).decode()}) + "\n").encode()
        replies = BytesIO()
        serve_parameter_pipe(client, BytesIO(frame), replies, connection_open=lambda: connected)
        self.assertEqual(replies.getvalue(), b"")
        self.assertEqual(backend.value, 25)
        self.assertEqual(client.read_change_receipt("verb", "apply"), {"status": "denied"})
        self.assertEqual(client.undo_change("verb"), {"status": "denied"})
        fresh = ReferenceParameterClient(session, lambda _: True, allow_wet, lambda *_: True)
        try:
            current = fresh.read_catalog("verb")
            self.assertEqual(current["projectRevision"], original["projectRevision"] + 1)
            self.assertEqual(fresh.read_change_receipt("verb", "apply"), {"status": "not-found"})
            self.assertEqual(fresh.undo_change("verb"), {"status": "no-undo"})
            backend.compare_and_set = write
            result = fresh.apply_change("verb", make_typed_request(current, 30), request_id="apply")
            self.assertEqual(result, {"status": "applied", "revision": current["projectRevision"] + 1, "value": 30})
            self.assertEqual(fresh.read_change_receipt("verb", "apply"), result)
        finally:
            fresh.close()

    def test_pipe_binds_every_catalog_to_the_discovered_device(self):
        fixture = HERE.parents[2] / "sdk" / "fixtures" / "tool-parameter-catalog.json"
        catalog = json.loads(fixture.read_bytes())["catalog"]
        instance = {key: catalog[key] for key in ("instanceId", "plugin")}
        call = Mock(side_effect=[
            {"instances": [instance]}, {"catalog": catalog},
            {"catalog": {**catalog, "instanceId": "second"}},
            {"catalog": {**catalog, "plugin": {**catalog["plugin"], "pluginId": "replacement"}}},
            {"catalog": None}, {"instances": [instance, instance]},
        ])
        client = PipeReplayClient(call)
        client.list_instances()
        self.assertEqual(client.read_catalog(instance["instanceId"]), catalog)
        for _ in range(2):
            with self.assertRaisesRegex(RuntimeError, "catalog identity"):
                client.read_catalog(instance["instanceId"])
        self.assertIsNone(client.read_catalog(instance["instanceId"]))
        with self.assertRaisesRegex(RuntimeError, "duplicate discovered"):
            client.list_instances()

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
