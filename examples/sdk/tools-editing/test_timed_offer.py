"""Check that local timing discovery is limited to each active connection."""

import json
import unittest

from block_automation_host import AUTOMATION, LINEAR_RAMP, OfflineStepOffer
from parameter_pipe import dispatch_parameter_frame
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession


class GainFixture:
    format = "clap"
    plugin_id = "org.ostf.timed-discovery-fixture"

    def snapshot(self):
        return {"catalogRevision": 1, "parameters": [
            {"id": key, "name": key, "type": "number", "unit": "percent",
             "minimum": 0, "maximum": 100, "value": 75, "writable": True}
            for key in ("gain", "color")
        ]}


class TimedOfferTest(unittest.TestCase):
    def setUp(self):
        self.session = ReferencePluginSession("song", {"lead": GainFixture(), "copy": GainFixture()},
                                              lambda _: True, lambda *_: True)
        self.offer = self.make_offer()

    def make_offer(self, operation=LINEAR_RAMP, sample_rate=48000, instance="lead"):
        return OfflineStepOffer(
            {"id": "block-1", "frameCount": 512, "linearParameterIds": ["gain"]},
            lambda: self.session.catalog(instance), lambda _: True, self.unexpected_edit,
            max_points=2, operation=operation, sample_rate=sample_rate,
        )

    def unexpected_edit(self, *_):
        self.fail("discovery must not confirm or dispatch edits")

    def client(self, *, discover=True, visible=lambda _: True, allows=lambda *_: True, active=None):
        client = ReferenceParameterClient(
            self.session, visible, allows, self.unexpected_edit, active=active,
            find_timed_offer=(lambda _: self.offer) if discover else None,
        )
        self.addCleanup(client.close)
        return client

    def exchange(self, client, method="read-timed-offer", **fields):
        return dispatch_parameter_frame(client, json.dumps({"method": method, **fields}).encode() + b"\n")

    def test_discovery_is_opt_in_and_read_only(self):
        ordinary = self.client(discover=False)
        timed = self.client()
        descriptor = self.exchange(timed, "describe")
        self.assertEqual(descriptor["proposalCapabilities"], self.exchange(ordinary, "describe")["proposalCapabilities"])
        self.assertEqual(descriptor["methods"][-1]["inputSchema"]["required"], ["method", "instanceId"])
        self.assertFalse(descriptor["methods"][-1]["hostConfirmation"])
        self.assertEqual(self.exchange(ordinary, instanceId="lead"), {"status": "invalid-request"})
        self.assertEqual(self.exchange(timed, instanceId="lead", frameCount=1), {"status": "invalid-request"})
        found = self.exchange(timed, instanceId="lead")["offer"]
        self.assertEqual(found, {
            "operation": LINEAR_RAMP, "target": "plugin-parameter", "revision": 1,
            "requiredHostFeatures": ["offline-linear-render"], "projectId": "song", "instanceId": "lead",
            "projectRevision": 1, "catalogRevision": 1, "parameterIds": ["gain"], "maxPoints": 2,
            "block": {"id": "block-1", "frameCount": 512, "sampleRate": 48000},
        })
        self.assertEqual(self.exchange(timed, instanceId="lead")["offer"], found)
        self.assertEqual(self.exchange(timed, instanceId="copy"), {"offer": None})

    def test_instance_parameter_and_lifetime_grants(self):
        restricted = self.client(allows=lambda _instance, access, _parameter: access == "read")
        hidden = self.client(visible=lambda key: key == "copy")
        live = True
        moving = self.client(active=lambda: live)
        for client in (restricted, hidden):
            self.assertEqual(self.exchange(client, instanceId="lead"), {"offer": None})
        self.assertIsNotNone(self.exchange(moving, instanceId="lead")["offer"])
        live = False
        self.assertEqual(self.exchange(moving, instanceId="lead"), {"offer": None})

        current = self.client(allows=lambda _instance, _access, key: key == "color")
        self.assertEqual(self.exchange(current, instanceId="lead"), {"offer": None})
        self.offer = self.make_offer(AUTOMATION)
        step = self.exchange(current, instanceId="lead")["offer"]
        self.assertEqual((step["operation"], step["parameterIds"]), (AUTOMATION, ["color"]))
        self.offer.expire()
        self.assertEqual(self.exchange(current, instanceId="lead"), {"offer": None})

    def test_host_block_requires_a_clock(self):
        self.offer = self.make_offer(sample_rate=None)
        self.assertEqual(self.exchange(self.client(), instanceId="lead"), {"offer": None})


if __name__ == "__main__":
    unittest.main()
