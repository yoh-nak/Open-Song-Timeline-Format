"""Check instance discovery before replaying a proposal on a reopened host."""

import unittest

from check_parameter_checkpoint import DEVICES, REOPEN_STAGES, frame, read_catalog_requests, with_session_discovery


class CheckpointInstanceScopeTests(unittest.TestCase):
    def test_reopen_checks_visibility_before_dispatch(self):
        for stage in REOPEN_STAGES:
            for extra in (False, True):
                with self.subTest(stage=stage, extra=extra):
                    self.check_reopen(stage, extra=extra)

    def check_reopen(self, stage, *, extra):
        plugin = {"format": "VST3", "pluginId": "test"}
        devices = [{"instanceId": instance, "plugin": plugin,
                    "savedDevice": {"channelId": "track", "deviceId": instance}} for instance in DEVICES]
        catalogs = [{"catalog": device} for device in devices]
        reads = read_catalog_requests(DEVICES)
        edit = frame("preview-change" if stage == REOPEN_STAGES[0] else "apply-change")
        sent = []

        def replay(current_stage, requests):
            instances = [*devices, {"instanceId": "outside-grant", "plugin": plugin}] if (
                extra and current_stage == stage) else devices
            available = [{"instances": instances}, *catalogs, {"status": "checked"}]
            replies = []
            for request, reply in zip(requests, available):
                sent.append(request(replies) if callable(request) else request)
                replies.append(reply)
            return replies, []

        scoped_replay = with_session_discovery(replay, DEVICES, require_device_bindings=True,
                                               require_instance_scope=True)
        scoped_replay("discover", reads)
        sent.clear()
        if extra:
            with self.assertRaisesRegex(AssertionError, "instance listing exceeds"):
                scoped_replay(stage, [*reads, edit])
            self.assertEqual(sent, [frame("list-instances"), *reads])
        else:
            scoped_replay(stage, [*reads, edit])
            self.assertEqual(sent, [frame("list-instances"), *reads, edit])


if __name__ == "__main__":
    unittest.main()
