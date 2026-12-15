# SPDX-License-Identifier: MIT
import unittest

from frozen_restore_boundary import BINDING_FORMAT, READY_FORMAT, RETAINED_FORMAT, TIMING_FORMAT, select_frozen_source


class FrozenRestoreBoundaryTest(unittest.TestCase):
    def setUp(self):
        self.binding = {"format": BINDING_FORMAT, "archiveSha256": "a" * 64, "reviewSha256": "b" * 64,
                        "stateSha256": "c" * 64, "waveSha256": "d" * 64, "channelId": "lead",
                        "rendererKind": "clap", "rendererId": "org.ostf.example", "routeId": "activation-a",
                        "generation": 3, "sampleRateHz": 48000, "boundaryFrame": 8192}
        self.retained = {"format": RETAINED_FORMAT, "binding": dict(self.binding), "verifiedWaveSha256": "d" * 64}
        self.native = {"format": READY_FORMAT, "binding": dict(self.binding), "readbackSha256": "c" * 64,
                       "readyFrame": 8191}

    def test_current_state_before_boundary_selects_native(self):
        self.assertEqual(select_frozen_source(self.binding, self.retained, self.native),
                         {"selectedSource": "native", "diagnostics": []})

    def test_other_contexts_keep_the_retained_source(self):
        for field, different, reason in (
            ("archiveSha256", "e" * 64, "wrong-project"),
            ("reviewSha256", "f" * 64, "wrong-project"),
            ("channelId", "peer", "wrong-target"),
            ("rendererKind", "vst3", "wrong-target"),
            ("routeId", "activation-b", "wrong-transport-route"),
            ("generation", 2, "wrong-transport-generation"),
            ("generation", 4, "wrong-transport-generation"),
            ("sampleRateHz", 44100, "wrong-playback-boundary"),
            ("boundaryFrame", 8200, "wrong-playback-boundary"),
            ("waveSha256", "f" * 64, "wrong-asset-binding"),
        ):
            with self.subTest(field=field, different=different):
                native = {**self.native, "binding": {**self.binding, field: different}}
                result = select_frozen_source(self.binding, self.retained, native)
                self.assertEqual(result["selectedSource"], "retained")
                issue, = result["diagnostics"]
                self.assertEqual((issue["code"], issue["pointer"], issue["targetId"]),
                                 (reason, f"/prepared/binding/{field}", "lead"))

    def test_late_publications_never_qualify_for_this_boundary(self):
        for ready in (8192, 8193):
            with self.subTest(ready=ready):
                result = select_frozen_source(self.binding, self.retained, {**self.native, "readyFrame": ready})
                self.assertEqual(result["selectedSource"], "retained")
                self.assertEqual(result["diagnostics"][0]["code"], "restore-ready-too-late")

    def test_wrong_readback_and_unverified_audio_leave_this_channel_silent(self):
        result = select_frozen_source(self.binding, {**self.retained, "verifiedWaveSha256": "0" * 64},
                                      {**self.native, "readbackSha256": "0" * 64})
        self.assertEqual(result["selectedSource"], "silence")
        self.assertEqual([issue["pointer"] for issue in result["diagnostics"]],
                         ["/prepared/readbackSha256", "/retained/verifiedWaveSha256"])

    def test_invalid_receipt_counter_is_not_coerced(self):
        for invalid in (True, -1, 1 << 53, 2048.0):
            with self.subTest(invalid=invalid):
                result = select_frozen_source(self.binding, self.retained, {**self.native, "readyFrame": invalid})
                self.assertEqual(result["selectedSource"], "retained")
                self.assertEqual(result["diagnostics"][0]["code"], "invalid-source-receipt")

    def test_optional_alignment_preserves_fallback_for_early_or_unqualified_audio(self):
        expected = [25576, 28651]
        qualified = {"format": TIMING_FORMAT, "binding": dict(self.binding),
                     "observedFrames": expected, "readyFrame": 8191}
        cases = [
            ("aligned", qualified, "native", None, None),
            ("absent", None, "retained", "source-timing-unavailable", "/timing"),
            ("early", {**qualified, "observedFrames": [25575, 28650]},
             "retained", "source-timing-mismatch", "/timing/observedFrames/0"),
            ("foreign", {**qualified, "binding": {**self.binding, "routeId": "activation-b"}},
             "retained", "source-timing-binding-mismatch", "/timing/binding"),
            ("late", {**qualified, "readyFrame": 8192},
             "retained", "source-timing-too-late", "/timing/readyFrame"),
            ("invalid", {**qualified, "observedFrames": [True, 28651]},
             "retained", "invalid-source-timing", "/timing/observedFrames"),
        ]
        for name, receipt, source, code, pointer in cases:
            with self.subTest(name=name):
                result = select_frozen_source(self.binding, self.retained, self.native,
                                              expected_frames=expected, timing=receipt)
                self.assertEqual(result["selectedSource"], source)
                if code is None:
                    self.assertFalse(result["diagnostics"])
                else:
                    issue, = result["diagnostics"]
                    self.assertEqual((issue["targetId"], issue["code"], issue["pointer"]), ("lead", code, pointer))
                    if name == "early":
                        self.assertEqual((issue["expectedFrame"], issue["observedFrame"]), (25576, 25575))


if __name__ == "__main__":
    unittest.main()
