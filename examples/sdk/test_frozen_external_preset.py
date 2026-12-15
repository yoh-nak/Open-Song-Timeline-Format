# SPDX-License-Identifier: MIT
"""Check receiver authorization against a frozen instrument and a pinned external asset."""

from importlib import import_module
from io import BytesIO
import json
from pathlib import Path
import unittest
import wave

from ostf_sdk import SdkError, stage_draft_track_freeze

receiver = import_module("open-frozen-tracks")
transfer = import_module("check-instrument-preset-transfer")


class FrozenExternalPresetTest(unittest.TestCase):
    state = b"reviewed instrument state"

    def fixture(self, supplied, renderer=None):
        score = json.loads(Path(__file__).with_name("stacked-notes.ostf").read_bytes())
        del score["performancePlans"]
        archive = transfer.package(transfer.encode(score), self.state, required_preset=supplied)
        buf = BytesIO()
        with wave.open(buf, "wb") as wav:
            wav.setparams((2, 3, 48000, 0, "NONE", "not compressed"))
            wav.writeframes(bytes(8 * 2 * 3))
        audio = buf.getvalue()
        assets = {transfer.REQUIRED_ID: supplied}
        staged = stage_draft_track_freeze(
            archive, receiver.LIMITS, audio, channel_id="lead-channel", render_asset_id="render",
            end_tick=8, input_project_sha256=transfer.digest(archive), external_assets=assets,
        ).output.copy_bytes()
        review = transfer.encode({
            "format": receiver.REVIEW_FORMAT,
            "archiveSha256": transfer.digest(staged),
            "tracks": [{
                "channelId": "lead-channel", "renderId": "render", "endTick": 8,
                "inputSha256": transfer.digest(archive), "stateSha256": transfer.digest(self.state),
                "waveSha256": transfer.digest(audio),
                "renderer": {"kind": "clap", "id": renderer or transfer.PLUGIN_ID},
            }],
        })
        inventories = {"clap": transfer.encode({
            "format": "OSTF-PresetFallbackRendererInventory-1",
            "rendererKind": "clap", "rendererIds": [transfer.PLUGIN_ID],
        })}
        return (staged, review, transfer.digest(review), inventories), assets

    def test_verified_preset_is_confirmed_for_the_reviewed_track(self):
        args, assets = self.fixture(self.state)
        plan, payloads = receiver.prepare(*args, external_assets=assets,
                                          external_presets={"lead-channel": transfer.REQUIRED_ID})
        self.assertEqual(plan["tracks"][0]["verifiedExternalPresetId"], transfer.REQUIRED_ID)
        self.assertEqual(payloads["tracks/1.bin"], self.state)
        previous, original_payloads = receiver.prepare(*args, external_assets=assets)
        self.assertNotIn("verifiedExternalPresetId", previous["tracks"][0])
        self.assertEqual(payloads, original_payloads)

    def test_digest_valid_asset_for_different_state_is_refused(self):
        args, assets = self.fixture(b"a different preset")
        with self.assertRaises(SdkError) as failure:
            receiver.prepare(*args, external_assets=assets, external_presets={"lead-channel": transfer.REQUIRED_ID})
        self.assertEqual(failure.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
        self.assertEqual(failure.exception.pointer, "/externalPresets/0")

    def test_different_reviewed_renderer_is_refused(self):
        args, assets = self.fixture(self.state, renderer="example.other-instrument")
        with self.assertRaises(SdkError) as failure:
            receiver.prepare(*args, external_assets=assets, external_presets={"lead-channel": transfer.REQUIRED_ID})
        self.assertEqual(failure.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
        self.assertEqual(failure.exception.pointer, "/tracks/0")
