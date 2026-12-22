"""Check instance discovery before sending a proposal in a new host process."""

import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

from check_parameter_checkpoint import (
    BOTH_LOWERED, DEVICES, FIXTURE_PCM, LEAD_LOWERED, ORIGINAL, REOPEN_STAGES, applied, check,
    check_discovery, check_direct_checkpoint_bindings, check_exported_device_isolation, check_reopen_same_checkpoint, file_identity, frame, observation,
    read_catalog_requests, run, with_session_discovery,
)
from native_plugin_state_package import DeviceBinding, NativeState, build_package
from ostf_sdk import SdkError


class CheckpointInstanceScopeTests(unittest.TestCase):
    def test_pair_requires_same_product_format_and_channel_with_distinct_slots(self):
        def verify(first, second):
            replies = [{"instances": [first, second]}, {"catalog": first}, {"catalog": second}]
            return check_discovery(replies, DEVICES, None, require_device_bindings=True,
                                   require_instance_scope=True, pair_format="clap")

        lead, backing = [
            dict(instanceId=role, plugin=dict(format="clap", pluginId="gain"),
                 savedDevice=dict(channelId="shared", deviceId=role)) for role in DEVICES
        ]
        self.assertEqual(len(verify(lead, backing)), 2)
        for wrong in (dict(plugin=dict(format="clap", pluginId="different")),
                      dict(plugin=dict(format="vst3", pluginId="gain")),
                      dict(savedDevice=dict(channelId="other", deviceId="backing")),
                      dict(savedDevice=lead["savedDevice"])):
            with self.subTest(wrong=wrong), self.assertRaises(AssertionError):
                verify(lead, {**backing, **wrong})
        with self.assertRaises(AssertionError):
            verify(dict(lead, plugin=dict(format="vst3", pluginId="gain")),
                   dict(backing, plugin=dict(format="vst3", pluginId="gain")))

    def test_exported_device_states_isolate_both_edits(self):
        bindings = tuple(DeviceBinding("shared-channel", f"{role}-effect") for role in DEVICES)
        listing = {"instances": [
            {"instanceId": role, "plugin": {"format": "au", "pluginId": "aufx/osgp/OSTF"},
             "savedDevice": {"channelId": binding.channel_id, "deviceId": binding.device_id}}
            for role, binding in zip(DEVICES, bindings, strict=True)
        ]}
        scenarios = ((None, None), ("backing-on-lead-edit", "changed the saved backing state"),
                     ("lead-on-backing-edit", "changed the saved lead state"),
                     ("swapped-bindings", "changed the saved backing state"),
                     ("missing-target-state", "did not change its saved state"))
        for mismatch, diagnostic in scenarios:
            with self.subTest(mismatch=mismatch), TemporaryDirectory() as directory:
                artifacts = Path(directory)

                def save(name, phase, lead, backing):
                    path = artifacts / f"{name}.ostfp"
                    states = tuple(NativeState("au", "aufx/osgp/OSTF", data) for data in (lead, backing))
                    path.write_bytes(build_package(states, bindings=bindings))
                    return {"phase": phase, "ostfp": file_identity(path)}

                first = "apply-and-retry"
                second = "reopen-apply-and-undo"
                opening = save(f"{first}-open", "open", b"lead-before", b"backing-before")
                first_edit = save(first, "apply-change", b"lead-after",
                                  b"changed-by-lead" if mismatch == "backing-on-lead-edit" else b"backing-before")
                second_edit = save(f"{second}-apply-change", "apply-change",
                                   b"changed-by-backing" if mismatch == "lead-on-backing-edit" else b"lead-after",
                                   b"backing-before" if mismatch == "missing-target-state" else b"backing-after")
                reported = listing
                if mismatch == "swapped-bindings":
                    lead, backing = listing["instances"]
                    reported = {"instances": [{**lead, "savedDevice": backing["savedDevice"]},
                                              {**backing, "savedDevice": lead["savedDevice"]}]}
                rows = [{"stage": first, "replies": [reported], "adapterSavedObservations": [opening, first_edit]},
                        {"stage": second, "replies": [reported], "adapterSavedObservations": [second_edit]}]
                if diagnostic is None:
                    check_exported_device_isolation(rows, artifacts, DEVICES)
                else:
                    with self.assertRaisesRegex(AssertionError, diagnostic):
                        check_exported_device_isolation(rows, artifacts, DEVICES)

    def test_direct_ostfp_verifies_the_reported_device_binding(self):
        bindings = [DeviceBinding(f"{role}-channel", f"{role}-effect") for role in DEVICES]
        states = [NativeState("vst3", "test-vst3", b"lead"), NativeState("clap", "test-clap", b"backing")]
        with TemporaryDirectory() as directory:
            checkpoint = Path(directory) / "test.ostfp"
            checkpoint.write_bytes(build_package(states, bindings=bindings))
            identity = file_identity(checkpoint)
            for mismatch, diagnostic in ((None, None), ("archive", "checkpoint bytes differ"),
                                         ("channel", "missing from its channel"), ("product", "product differs")):
                with self.subTest(mismatch=mismatch):
                    entries = [{"instanceId": role, "plugin": {"format": state.format, "pluginId": state.plugin_id},
                                "savedDevice": {"channelId": binding.channel_id, "deviceId": binding.device_id}}
                               for role, state, binding in zip(DEVICES, states, bindings, strict=True)]
                    reported = {**identity, "sha256": "0" * 64} if mismatch == "archive" else identity
                    if mismatch == "channel":
                        entries[0]["savedDevice"]["channelId"] = bindings[1].channel_id
                    if mismatch == "product":
                        entries[0]["savedDevice"], entries[1]["savedDevice"] = (
                            entries[1]["savedDevice"], entries[0]["savedDevice"])
                    row = {"replies": [{"instances": entries}], "adapterSavedObservations": [{"ostfp": reported}]}
                    if diagnostic is None:
                        check_direct_checkpoint_bindings(checkpoint, row, DEVICES)
                    else:
                        with self.assertRaisesRegex(AssertionError, diagnostic):
                            check_direct_checkpoint_bindings(checkpoint, row, DEVICES)

    def test_live_reply_is_validated_before_the_next_request(self):
        catalog = {"revision": 1, "projectId": "project", "instanceId": "lead", "projectRevision": 1,
                   "catalogRevision": 1, "plugin": {"format": "VST3", "pluginId": "test"}, "parameters": []}
        cases = (('{"catalog":null,"catalog":null}', ValueError, "Duplicate JSON member"),
                 (json.dumps({"catalog": {**catalog, "revision": 2}}), SdkError, "Invalid parameter catalog"),
                 (json.dumps({"catalog": {**catalog, "instanceId": "backing"}}), AssertionError,
                  "catalog names a different instance"))

        def unexpected_dispatch(_):
            self.fail("sent a follow-up after an invalid adapter reply")

        script = "import sys; sys.stdin.readline(); print(sys.argv[1], flush=True)"
        with TemporaryDirectory() as directory:
            for reply, error, diagnostic in cases:
                with self.subTest(diagnostic=diagnostic):
                    with self.assertRaisesRegex(error, diagnostic):
                        run([sys.executable, "-c", script, reply], Path(directory) / "checkpoint",
                            [frame("read-catalog", instanceId="lead"), unexpected_dispatch], timeout=10)

    def test_same_checkpoint_validates_each_opening_before_dispatch(self):
        scenarios = ((0, "wrong-peer", "unexpected project, instance or revision"),
                     (0, "wrong-gain", "unexpected value"),
                     (1, "reused-identity", "reused the previous project identity"),
                     (1, "wrong-peer", "unexpected project, instance or revision"),
                     (1, "wrong-gain", "unexpected value"))
        for opening, mismatch, diagnostic in scenarios:
            with self.subTest(opening=opening, mismatch=mismatch):
                self.check_same_checkpoint(opening, mismatch, diagnostic)

    def check_same_checkpoint(self, opening, mismatch, diagnostic):
        sent = []

        def replay(stage, requests):
            project_id = "second" if stage == REOPEN_STAGES[1] else "first"
            if stage == REOPEN_STAGES[opening] and mismatch == "reused-identity":
                project_id = "first"
            available = []
            for instance, value in zip(DEVICES, (25, 50), strict=True):
                catalog = {"projectId": project_id, "instanceId": instance, "projectRevision": 1, "catalogRevision": 1}
                parameter = {"id": "gain", "type": "number", "unit": "percent", "minimum": 0, "maximum": 100,
                             "value": value, "access": {"read": True, "write": True}}
                if stage == REOPEN_STAGES[opening] and instance == "backing":
                    if mismatch == "wrong-peer":
                        catalog["projectId"] = "other"
                    if mismatch == "wrong-gain":
                        parameter["value"] = 75
                available.append({"catalog": {**catalog, "parameters": [parameter]}})
            available.append({"status": "checked"})
            replies = []
            for request, reply in zip(requests, available):
                request = request(replies) if callable(request) else request
                sent.append((stage, request["method"]))
                replies.append(reply)
            return replies, [observation("open", 1, FIXTURE_PCM["vst3-clap"][1])]

        with self.assertRaisesRegex(AssertionError, diagnostic):
            check_reopen_same_checkpoint(replay, "vst3-clap", DEVICES, dict.fromkeys(DEVICES, "gain"),
                                         discover_before_retry=True)
        self.assertEqual([method for stage, method in sent if stage == REOPEN_STAGES[opening]], ["read-catalog"] * 2)

    def test_reopened_catalogs_are_checked_before_any_receipt_or_mutation(self):
        for stage in ("reopen-apply-and-undo", "reopen-after-undo"):
            for field, value in (("projectId", "another-project"), ("projectRevision", 9), ("value", 25)):
                with self.subTest(stage=stage, field=field):
                    self.check_reopened_catalog(stage, field, value)

    def check_reopened_catalog(self, failing_stage, field, value):
        missing = {"status": "not-found"}
        sent = []

        def catalogs(revision, lead):
            for instance, gain in zip(DEVICES, (lead, 50), strict=True):
                parameter = {"id": "gain", "type": "number", "unit": "percent", "minimum": 0, "maximum": 100,
                             "value": gain, "access": {"read": True, "write": True}}
                catalog = {"projectId": "project", "instanceId": instance, "projectRevision": revision,
                           "catalogRevision": 1, "parameters": [parameter]}
                yield {"catalog": catalog}

        def replay(stage, requests):
            audio = [observation("open", 1, ORIGINAL)]
            if stage == "discover":
                return list(catalogs(1, 75)), audio
            if stage == "save-failure":
                return [{"status": "checkpoint-failed"}, missing, *catalogs(1, 75)], audio
            if stage == "apply-and-retry":
                return [applied(2, 25)] * 3 + list(catalogs(2, 25)), [
                    *audio, observation("apply-change", 2, LEAD_LOWERED)]

            revision = 2 if stage == "reopen-apply-and-undo" else 4
            opening = list(catalogs(revision, 25))
            if stage == failing_stage:
                backing = opening[1]["catalog"]
                target = backing["parameters"][0] if field == "value" else backing
                target[field] = value
            available = [*opening, missing, {"status": "stale"}, applied(3, 25), applied(4, 50), applied(4, 50)]
            replies = []
            for request, reply in zip(requests, available):
                request = request(replies) if callable(request) else request
                sent.append((stage, request["method"]))
                replies.append(reply)
            return replies, [observation("open", 2, LEAD_LOWERED), observation("apply-change", 3, BOTH_LOWERED),
                             observation("undo-change", 4, LEAD_LOWERED)]

        message = "unexpected value" if field == "value" else "unexpected project, instance or revision"
        with self.assertRaisesRegex(AssertionError, message):
            check(replay, "javascript", DEVICES, dict.fromkeys(DEVICES, "gain"))
        self.assertEqual([method for stage, method in sent if stage == failing_stage], ["read-catalog"] * 2)

    def test_initial_apply_waits_for_both_catalogs_to_match_the_checkpoint(self):
        for field, value in (("projectId", "other-project"), ("projectRevision", 2), ("value", 25)):
            with self.subTest(field=field):
                self.check_opening_catalog(field, value)

    def check_opening_catalog(self, field, value):
        sent = []

        def replay(stage, requests):
            project_id = "discover" if stage == "discover" else "save-failure"
            replies = []
            for request in requests:
                request = request(replies) if callable(request) else request
                sent.append((stage, request["method"]))
                instance = request["instanceId"]
                parameter = {"id": "gain", "type": "number", "unit": "percent", "minimum": 0, "maximum": 100,
                             "value": 75 if instance == "lead" else 50, "access": {"read": True, "write": True}}
                catalog = {"projectId": project_id, "instanceId": instance, "projectRevision": 1, "catalogRevision": 1,
                           "parameters": [parameter]}
                if stage == "save-failure" and instance == "backing":
                    target = parameter if field == "value" else catalog
                    target[field] = value
                replies.append({"catalog": catalog})
            return replies, [observation("open", 1, ORIGINAL)]

        message = "unexpected value" if field == "value" else "unexpected project, instance or revision"
        with self.assertRaisesRegex(AssertionError, message):
            check(replay, "javascript", DEVICES, dict.fromkeys(DEVICES, "gain"), independent_openings=True)
        self.assertEqual(sent, [(stage, "read-catalog") for stage in ("discover", "save-failure") for _ in DEVICES])

    def test_new_host_checks_visibility_and_binding_before_dispatch(self):
        for stage in ("save-failure", "apply-and-retry", *REOPEN_STAGES):
            for error in (None, "instance listing exceeds", "changed saved device binding"):
                with self.subTest(stage=stage, error=error):
                    self.check_session(stage, error)

    def check_session(self, stage, error):
        plugin = {"format": "VST3", "pluginId": "test"}
        devices = [{"instanceId": instance, "plugin": plugin,
                    "savedDevice": {"channelId": "track", "deviceId": instance}} for instance in DEVICES]
        catalogs = [{"catalog": device} for device in devices]
        reads = read_catalog_requests(DEVICES)
        edit = frame("preview-change" if stage == REOPEN_STAGES[0] else "apply-change")
        sent = []

        def replay(current_stage, requests):
            instances = devices
            if current_stage == stage and error == "instance listing exceeds":
                instances = [*devices, {"instanceId": "outside-grant", "plugin": plugin}]
            if current_stage == stage and error == "changed saved device binding":
                instances = [{**device, "savedDevice": other["savedDevice"]}
                             for device, other in zip(devices, reversed(devices), strict=True)]
            available = [{"instances": instances}, *catalogs, {"status": "checked"}]
            replies = []
            for request, reply in zip(requests, available):
                sent.append(request(replies) if callable(request) else request)
                replies.append(reply)
            return replies, []

        scoped_replay = with_session_discovery(replay, DEVICES, require_device_bindings=True,
                                               require_instance_scope=True, discover_before_initial_edit=True)
        scoped_replay("discover", reads)
        sent.clear()
        if error:
            with self.assertRaisesRegex(AssertionError, error):
                scoped_replay(stage, [*reads, edit])
            self.assertEqual(sent, [frame("list-instances"), *reads])
        else:
            scoped_replay(stage, [*reads, edit])
            self.assertEqual(sent, [frame("list-instances"), *reads, edit])


if __name__ == "__main__":
    unittest.main()
