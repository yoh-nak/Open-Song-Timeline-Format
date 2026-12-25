import unittest

from test_external_session import api, call


def step(ms, action, **fields):
    return dict(atMs=ms, action=action, **fields)


def note(ms, seq, pitch=60, epoch=1):
    return step(ms, "on", epoch=epoch, seq=seq, pitch=pitch, velocity=90)


START = [step(0, action) for action in ("connect", "inspect", "arm")]


class DeviceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.host = api.Session()

    def run_trace(self, *steps):
        response = call(self.host, "device.rehearse", steps=START + list(steps))
        self.assertTrue(response["simulated"])
        journal = response["journal"]
        self.assertFalse(journal[-1]["armed"])
        self.assertEqual(journal[-1]["active"], [])
        return journal[3:]

    def test_disconnect(self):
        rows = self.run_trace(note(10, 1), note(11, 2, 64), step(12, "disconnect"),
                              step(13, "connect"), step(14, "arm"), note(15, 3),
                              step(16, "inspect"), step(17, "arm"), note(18, 1),
                              note(19, 1, epoch=2), step(20, "stop"))
        self.assertEqual([p["midi"] for p in rows[2]["packets"]], ["803c00", "804000"])
        self.assertEqual(rows[2]["packets"][0]["osc"], "2f6e6f74650000002c6969000000003c00000000")
        self.assertEqual([rows[i]["outcome"] for i in (4, 5, 8, 9)],
                         ["invalid-state", "disarmed", "stale-epoch", "ok"])
        self.assertEqual(rows[-1]["packets"], rows[2]["packets"][:1])

    def test_timeout(self):
        rows = self.run_trace(note(249, 1), step(250, "heartbeat", epoch=1, seq=2))
        self.assertEqual([(r["atMs"], r["outcome"]) for r in rows],
                         [(249, "ok"), (250, "halted"), (250, "disarmed")])
        self.assertEqual(rows[1]["packets"][0]["midi"], "803c00")
        rows = self.run_trace(step(249, "heartbeat", epoch=1, seq=1), note(300, 2),
                              step(400, "heartbeat", epoch=1, seq=1))
        self.assertEqual(rows[-2]["outcome"], "out-of-order")
        self.assertEqual(rows[-1]["atMs"], 499)

    def test_emergency(self):
        rows = self.run_trace(note(1, 1), step(2, "emergency"), step(3, "emergency"),
                              step(4, "disconnect"), step(5, "connect"), step(6, "inspect"),
                              step(7, "reset"), step(8, "arm"), step(9, "inspect"),
                              step(10, "arm"), note(11, 1, epoch=2))
        self.assertEqual(len(rows[1]["packets"]), 1)
        self.assertEqual(rows[2]["packets"], [])
        self.assertEqual(rows[5]["outcome"], "emergency-latched")
        self.assertEqual(rows[7]["outcome"], "invalid-state")
        self.assertEqual(rows[10]["active"], [60])

    def test_capacity_and_order(self):
        rows = self.run_trace(*(note(1, i + 1, i) for i in range(9)), note(2, 10, 0),
                              step(3, "off", epoch=1, seq=11, pitch=0), note(4, 12, 8))
        self.assertEqual(rows[8]["outcome"], "voice-limit")
        self.assertEqual(rows[9]["outcome"], "duplicate-note")
        self.assertEqual(rows[10]["packets"][0]["midi"], "800000")
        self.assertEqual(rows[11]["active"], list(range(1, 9)))
        self.assertEqual(len(rows[-1]["packets"]), 8)

    def test_validation_and_isolation(self):
        for steps in [[], START * 171, [step(1, "stop"), step(0, "connect")],
                      [note(True, 1)], [note(0, 1, 128)], [step(0, "arm", path="x")],
                      [step(0, "send")], [step(60001, "stop")]]:
            result = call(self.host, "device.rehearse", steps=steps)
            self.assertEqual(result["error"]["code"], "request")
            self.assertNotIn("journal", result)
        self.run_trace(note(0, 1))
        result = call(self.host, "device.rehearse", steps=[note(0, 1)])
        self.assertEqual(result["journal"][0]["outcome"], "disconnected")


if __name__ == "__main__":
    unittest.main()
