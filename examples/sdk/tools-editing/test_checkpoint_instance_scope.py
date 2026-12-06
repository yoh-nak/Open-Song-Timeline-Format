"""Check instance discovery before sending a proposal in a new host process."""

import unittest

from check_parameter_checkpoint import DEVICES, REOPEN_STAGES, frame, read_catalog_requests, with_session_discovery


class CheckpointInstanceScopeTests(unittest.TestCase):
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
