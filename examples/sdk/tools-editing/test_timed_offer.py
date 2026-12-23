"""Check that local timing discovery is limited to each active connection."""

from base64 import b64decode
from hashlib import sha256
import json
import struct
import unittest

from block_automation_host import AUTOMATION, LINEAR_RAMP, OfflineStepOffer
from parameter_pipe import MAX_FRAME_BYTES, dispatch_parameter_frame, encode_parameter_reply
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession
from timed_audio_result import AUDIO_CHUNK_BYTES, AUDIO_RESULT_TTL_SECONDS, TimedAudioResult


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

    def make_offer(self, operation=LINEAR_RAMP, sample_rate=48000, instance="lead", render=None, *,
                   pcm_channels=1, pcm_layout="planar", frame_count=512):
        return OfflineStepOffer(
            {"id": "block-1", "frameCount": frame_count, "linearParameterIds": ["gain"]},
            lambda: self.session.catalog(instance), lambda _: True, render or self.unexpected_edit,
            max_points=2, operation=operation, sample_rate=sample_rate, pcm_channels=pcm_channels, pcm_layout=pcm_layout,
        )

    def unexpected_edit(self, *_):
        self.fail("discovery must not confirm or dispatch edits")

    def client(self, *, discover=True, visible=lambda _: True, allows=lambda *_: True, active=None, confirm=None):
        client = ReferenceParameterClient(
            self.session, visible, allows, confirm or self.unexpected_edit, active=active,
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
        methods = {entry["name"]: entry for entry in descriptor["methods"]}
        self.assertEqual(methods["read-timed-offer"]["inputSchema"]["required"], ["method", "instanceId"])
        self.assertFalse(methods["read-timed-offer"]["hostConfirmation"])
        self.assertFalse(methods["preview-timed-render"]["hostConfirmation"])
        self.assertTrue(methods["render-timed"]["hostConfirmation"])
        self.assertEqual(self.exchange(ordinary, instanceId="lead"), {"status": "invalid-request"})
        self.assertEqual(self.exchange(timed, instanceId="lead", frameCount=1), {"status": "invalid-request"})
        found = self.exchange(timed, instanceId="lead")["offer"]
        self.assertEqual(found, {
            "operation": LINEAR_RAMP, "target": "plugin-parameter", "revision": 1,
            "requiredHostFeatures": ["offline-linear-render"], "projectId": "song", "instanceId": "lead",
            "projectRevision": 1, "catalogRevision": 1, "parameterIds": ["gain"], "maxPoints": 2,
            "block": {"id": "block-1", "frameCount": 512, "sampleRate": 48000},
            "audioFormat": {"sampleRate": 48000, "frameCount": 512, "channelCount": 1, "layout": "planar"},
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

    def proposal(self, **changes):
        fields = {
            "projectId": "song", "instanceId": "lead", "projectRevision": 1, "catalogRevision": 1,
            "parameterId": "gain", "blockId": "block-1", "before": 75, "unit": "percent",
            "points": [{"frameOffset": 1, "durationFrames": 2, "value": 25}],
        }
        return json.dumps({"revision": 1, "operation": LINEAR_RAMP, "target": "plugin-parameter",
                           "input": {**fields, **changes}})

    def test_only_confirmation_dispatches_once(self):
        events = []
        samples = [0.375, -0.1875] * 256

        def render(key, points):
            events.append((key, points))
            return {"status": "rendered", "samples": samples}

        def confirm(action, instance, _source):
            events.append((action, instance))
            return len(events) > 1

        self.offer = self.make_offer(render=render)
        client = self.client(confirm=confirm)
        request = {"instanceId": "lead", "proposal": self.proposal()}
        peer = self.client()
        audio_format = self.exchange(client, instanceId="lead")["offer"]["audioFormat"]
        self.assertEqual(self.exchange(peer, instanceId="lead"), {"offer": None})
        self.assertEqual(self.exchange(peer, "render-timed", **request), {"status": "denied"})
        self.assertEqual(self.exchange(client, "preview-timed-render", **request), {"status": "checked"})
        self.assertEqual(self.exchange(client, "render-timed", **request, confirmed=True), {"status": "invalid-request"})
        self.assertEqual(self.exchange(client, "render-timed", **{**request, "instanceId": "copy"}), {"status": "denied"})
        self.assertEqual(events, [])
        self.assertEqual(self.exchange(client, "render-timed", **request), {"status": "confirmation-declined"})
        self.assertEqual(self.exchange(client, "render-timed", **request),
                         {"status": "rendered", "samples": samples, "audioFormat": audio_format})
        self.assertEqual(self.exchange(client, "render-timed", **request), {"status": "stale-block"})
        self.assertEqual(events, [("render-timed", "lead"), ("render-timed", "lead"), ("gain", [(1, 2, 25)])])

    def test_confirmation_rechecks_caller_and_offer_identity(self):
        permitted = True

        def revoke(*_):
            nonlocal permitted
            permitted = False
            return True

        def replace_offer(*_):
            self.offer = self.make_offer()
            return True

        first = self.client(
            allows=lambda _, access, _key: access == "read" or permitted, confirm=revoke,
        )
        second = self.client(confirm=replace_offer)
        request = {"instanceId": "lead", "proposal": self.proposal()}
        self.assertIsNotNone(self.exchange(first, instanceId="lead")["offer"])
        self.assertEqual(self.exchange(first, "render-timed", **request), {"status": "denied"})
        self.offer = self.make_offer()
        self.assertIsNotNone(self.exchange(second, instanceId="lead")["offer"])
        self.assertEqual(self.exchange(second, "render-timed", **request), {"status": "stale-block"})

    def test_cancellation_before_render_does_not_consume_block(self):
        class Cancelled(Exception):
            pass

        def cancel():
            raise Cancelled

        client = self.client(confirm=lambda *_: True)
        self.assertIsNotNone(self.exchange(client, instanceId="lead")["offer"])
        with self.assertRaises(Cancelled):
            client.render_timed("lead", self.proposal().encode(), before_render=cancel)
        self.assertIsNotNone(self.exchange(client, instanceId="lead")["offer"])

    def test_handoff_rechecks_grant_and_offer_before_dispatch(self):
        for change, status in (("revoke", "denied"), ("hide", "denied"), ("close", "denied"),
                               ("replace", "stale-block"), ("expire", "stale-block")):
            with self.subTest(change=change):
                self.offer = self.make_offer()
                granted = True
                client = self.client(visible=lambda _: change != "hide" or granted,
                                     allows=lambda _, access, key: change == "hide" or access == "read" or granted,
                                     confirm=lambda *_: True)
                self.assertIsNotNone(self.exchange(client, instanceId="lead")["offer"])

                def handoff():
                    nonlocal granted
                    if change in ("hide", "revoke"):
                        granted = False
                    elif change == "close":
                        client.close()
                    elif change == "replace":
                        self.offer = self.make_offer()
                    else:
                        self.offer.expire()

                result = client.render_timed("lead", self.proposal().encode(), before_render=handoff)
                self.assertEqual(result, {"status": status})
                if change == "revoke":
                    granted = True
                    self.assertEqual(client.preview_timed_render("lead", self.proposal().encode()),
                                     {"status": "checked"})

    def test_pcm_layout_and_result_validation(self):
        request = {"instanceId": "lead", "proposal": self.proposal()}
        cases = [
            ([1, -1] * 512, "rendered"), ([0] * 512, "invalid-render-result"),
            ([0] * 1023 + [float("nan")], "invalid-render-result"), ([0] * 1023 + [True], "invalid-render-result"),
            ([0] * 1023 + [10**400], "invalid-render-result"),
        ]
        for samples, expected in cases:
            with self.subTest(expected=expected):
                def render(*_):
                    return {"status": "rendered", "samples": samples}

                self.offer = self.make_offer(render=render, pcm_channels=2, pcm_layout="interleaved")
                client = self.client(confirm=lambda *_: True)
                predicted = self.exchange(client, instanceId="lead")["offer"]["audioFormat"]
                self.assertEqual(predicted, {"sampleRate": 48000, "frameCount": 512,
                                             "channelCount": 2, "layout": "interleaved"})
                actual = self.exchange(client, "render-timed", **request)
                self.assertEqual(actual["status"], expected)
                if expected == "rendered":
                    self.assertEqual(actual, {"status": "rendered", "samples": samples, "audioFormat": predicted})
                else:
                    self.assertEqual(actual, {"status": "invalid-render-result"})
                self.assertEqual(self.exchange(client, "render-timed", **request), {"status": "stale-block"})

    def test_render_artifact_reconstructs_stereo_and_expires(self):
        samples = [0, .125, .25, .5] * 12000 + [0, -.125, -.25, -.5] * 12000
        expected = struct.pack("<96000d", *samples)
        events = []
        now = 100

        def render(*_):
            events.append("render")
            return {"status": "rendered", "samples": samples, "heldValue": 25}

        self.offer = self.make_offer(render=render, pcm_channels=2, frame_count=48000)
        client = self.client(confirm=lambda *_: True)
        client._timed_audio = TimedAudioResult(clock=lambda: now)
        peer = self.client()
        route = {"instanceId": "lead"}
        proposal = self.proposal()
        self.assertIsNotNone(self.exchange(client, **route)["offer"])
        rendered = self.exchange(client, "render-timed", proposal=proposal, **route)
        self.assertEqual(rendered["status"], "rendered")
        self.assertNotIn("samples", rendered)
        self.assertEqual(rendered["heldValue"], 25)
        self.assertEqual(rendered["audioFormat"]["frameCount"], 48000)
        artifact = rendered["audioArtifact"]
        self.assertEqual(artifact["encoding"], "f64le")
        self.assertEqual(artifact["byteLength"], len(expected))
        self.assertEqual(artifact["maxChunkBytes"], AUDIO_CHUNK_BYTES)
        self.assertEqual(artifact["ttlSeconds"], AUDIO_RESULT_TTL_SECONDS)
        block_route = {**route, "blockId": "block-1"}
        recovered = self.exchange(client, "read-timed-audio-result", **block_route)
        self.assertEqual(recovered, rendered)
        recovered["audioArtifact"]["sha256"] = "altered"
        self.assertEqual(self.exchange(client, "read-timed-audio-result", **block_route), rendered)
        self.assertEqual(self.exchange(peer, "read-timed-audio-result", **block_route), {"status": "not-found"})
        self.assertEqual(self.exchange(client, "read-timed-audio-result", instanceId="lead", blockId="other"),
                         {"status": "not-found"})

        def read(reader, offset, length, *, instance="lead"):
            return self.exchange(reader, "read-timed-audio", instanceId=instance,
                                 artifactId=artifact["id"], byteOffset=offset, byteLength=length)

        self.assertEqual(read(peer, 0, 1), {"status": "not-found"})
        self.assertEqual(read(client, 0, 1, instance="copy"), {"status": "not-found"})
        self.assertEqual(read(client, 0, AUDIO_CHUNK_BYTES + 1), {"status": "invalid-range"})
        self.assertEqual(read(client, len(expected), 1), {"status": "invalid-range"})
        self.assertEqual(read(client, False, 1), {"status": "invalid-request"})
        first = read(client, 0, AUDIO_CHUNK_BYTES)
        self.assertEqual(read(client, 0, AUDIO_CHUNK_BYTES), first)
        assembled = bytearray()
        for offset in range(0, len(expected), AUDIO_CHUNK_BYTES):
            length = min(AUDIO_CHUNK_BYTES, len(expected) - offset)
            reply = read(client, offset, length)
            self.assertEqual((reply["status"], reply["byteOffset"], reply["byteLength"]), ("read", offset, length))
            self.assertLess(len(encode_parameter_reply(reply)), MAX_FRAME_BYTES)
            assembled += b64decode(reply["dataBase64"], validate=True)
        self.assertEqual(assembled, expected)
        self.assertEqual(artifact["sha256"], sha256(assembled).hexdigest())
        now += AUDIO_RESULT_TTL_SECONDS
        self.assertEqual(self.exchange(client, "read-timed-audio-result", **block_route), {"status": "not-found"})
        self.assertEqual(read(client, 0, 1), {"status": "not-found"})
        self.assertEqual(self.exchange(client, "render-timed", proposal=proposal, **route), {"status": "stale-block"})
        self.assertEqual(events, ["render"])

    def test_render_artifact_revocation_discards_audio(self):
        permitted = True
        self.offer = self.make_offer(
            render=lambda *_: {"status": "rendered", "samples": [0] * 96000}, pcm_channels=2, frame_count=48000,
        )
        client = self.client(allows=lambda *_: permitted, confirm=lambda *_: True)
        route = {"instanceId": "lead"}
        self.assertIsNotNone(self.exchange(client, **route)["offer"])
        report = self.exchange(client, "render-timed", proposal=self.proposal(), **route)
        args = {**route, "artifactId": report["audioArtifact"]["id"], "byteOffset": 0, "byteLength": 8}
        self.assertEqual(self.exchange(client, "read-timed-audio", **args)["status"], "read")
        permitted = False
        self.assertEqual(self.exchange(client, "read-timed-audio-result", **route, blockId="block-1"),
                         {"status": "not-found"})
        self.assertEqual(self.exchange(client, "read-timed-audio", **args), {"status": "not-found"})
        permitted = True
        self.assertEqual(self.exchange(client, "read-timed-audio", **args), {"status": "not-found"})
        client.close()

    def test_over_capacity_refused_before_confirmation(self):
        self.offer = self.make_offer(frame_count=1 << 20)
        client = self.client()
        self.assertIsNotNone(self.exchange(client, instanceId="lead")["offer"])
        response = self.exchange(client, "render-timed", instanceId="lead", proposal=self.proposal())
        self.assertEqual(response, {"status": "response-too-large"})


if __name__ == "__main__":
    unittest.main()
