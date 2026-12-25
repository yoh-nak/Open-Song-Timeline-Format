import base64
import hashlib
import io
import json
import os
import unittest
from unittest.mock import patch
import zipfile

import external_session as api


def call(session, op, **args):
    return session.handle(json.dumps(dict(protocol=api.PROTOCOL, op=op, args=args)).encode())


class ExternalTest(unittest.TestCase):
    def setUp(self):
        self.session = api.Session()
        self.args = dict(lite=base64.b64encode(api.routes.SAMPLE.read_bytes()).decode(),
                         projectId="session-1", title="試作")

    def test_archive(self):
        result = call(self.session, "project.create", **self.args)
        with zipfile.ZipFile(io.BytesIO(base64.b64decode(result["candidate"]))) as archive:
            manifest = json.loads(archive.read("manifest.json"))
            self.assertEqual(manifest["packageVersion"], "1.4.0")
            self.assertEqual(manifest["title"], "試作")
            score = archive.read(manifest["score"]["path"])
            self.assertEqual(hashlib.sha256(score).hexdigest(), result["scoreSha256"])
            self.assertEqual(manifest["score"]["sha256"], result["scoreSha256"])
            note = json.loads(score)["tracks"][0]["clips"][0]["notes"][0]
            self.assertEqual((note["start"], note["duration"], note["pitch"]), (3360, 480, 60))

    def test_simulated_stop(self):
        args = dict(lite=self.args["lite"], stopTick=3500, defaultVelocity=80)
        events = call(self.session, "device.simulate", **args)["events"]
        self.assertEqual([(e["tick"], e["midi"]) for e in events],
                         [(2880, "903750"), (3360, "903c54"), (3500, "803700"), (3500, "803c00")])
        self.assertEqual(events[0]["osc"], "2f6e6f74650000002c6969000000003700000050")
        self.assertEqual(events[-1]["osc"], "2f6e6f74650000002c6969000000003c00000000")
        self.assertEqual(call(self.session, "device.simulate", **dict(args, stopTick=2880))["events"], [])
        score = json.loads(api.routes.SAMPLE.read_bytes())
        score["sections"][0]["notes"][1]["pitch"] = 60
        args["lite"] = base64.b64encode(json.dumps(score).encode()).decode()
        self.assertEqual(call(self.session, "device.simulate", **args)["error"]["code"], "request")

    def test_errors(self):
        for changes in [dict(lite="!"), dict(lite="e30="), dict(projectId="bad/id"),
                        dict(path="x"), dict(title=True)]:
            response = call(self.session, "project.create", **(self.args | changes))
            self.assertIn("error", response)
            self.assertNotIn("candidate", response)
        for raw in [b'[]', b'\xff', b'{"op":"x","op":"describe","args":{},"protocol":"ostf-local/1"}',
                    b'{"protocol":"ostf-local/2","op":"describe","args":{}}']:
            self.assertEqual(self.session.handle(raw)["error"]["code"], "request")
        self.assertEqual(self.session.handle(b"x" * (api.MAX_REQUEST + 1))["error"]["code"], "limit")

    def test_no_authority(self):
        info = call(self.session, "describe")
        self.assertFalse(info["realtime"])
        self.assertEqual(info["devices"], [])
        self.assertFalse(info["operations"]["audio.gain"]["available"])
        for op in ["audio.gain", "device.play", "project.adopt", "tools.execute"]:
            self.assertEqual(call(self.session, op)["error"]["code"], "unsupported")
        with patch.object(api.routes, "registry", return_value={}):
            session = api.Session()
            self.assertFalse(session.describe()["operations"]["project.create"]["available"])
            self.assertEqual(call(session, "project.create", **self.args)["error"]["code"], "unsupported")

    def test_library_checks(self):
        with patch.object(api.ctypes, "CDLL") as load:
            lib = load.return_value
            lib.portable_dsp_c_abi_version.return_value = 2
            self.assertEqual(api.native_gain(__file__)[1], "abi-mismatch")
            lib.portable_dsp_c_abi_version.return_value = 1
            lib.portable_dsp_c_capability_id.return_value = None
            self.assertEqual(api.native_gain(__file__)[1], "missing-gain")

    def test_bounds_before_native(self):
        with patch.object(self.session, "gain") as gain:
            for samples, level in [([], 1), ([1]*4097, 1), ([True], 1), ([2], 1),
                                   ([float("nan")], 1), ([0], -1), ([0], 1.01), ([0], False)]:
                result = call(self.session, "audio.gain", samples=samples, linearGain=level)
                self.assertEqual(result["error"]["code"], "request")
            gain.assert_not_called()

    @unittest.skipUnless(os.getenv("OSTF_TEST_DSP"), "set OSTF_TEST_DSP to a trusted library")
    def test_native(self):
        session = api.Session(os.environ["OSTF_TEST_DSP"])
        self.assertTrue(session.describe()["operations"]["audio.gain"]["available"])
        result = call(session, "audio.gain", samples=[-1, 0, 0.25, 1], linearGain=0.5)
        self.assertEqual(result["samples"], [-0.5, 0, 0.125, 0.5])


if __name__ == "__main__":
    unittest.main()
