import unittest

from device_receiver import frame
from test_external_session import api, call


def event(ms, seq, *note, epoch=1):
    return dict(atMs=ms, osc=frame(epoch, seq, *note).hex())


def device(key, *frames, epoch=1):
    return dict(id=key, epoch=epoch, frames=list(frames))


class EnsembleTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.session = api.Session()

    def trace(self, *devices, **options):
        result = call(self.session, "device.ensemble", devices=list(devices), **options)
        self.assertTrue(result["simulated"])
        return result["journal"]

    def test_independent_fault(self):
        onset = event(10, 1, 60, 90)
        left = device("left", onset, event(30, 3), event(40, 2, 60, 0))
        right = device("right", onset, event(35, 2), event(45, 3, 60, 0))
        rows = self.trace(right, left)
        self.assertEqual(rows, self.trace(left, right))
        self.assertEqual([(r["atMs"], r["deviceId"], r["outcome"]) for r in rows], [
            (10, "left", "note"), (10, "right", "note"), (30, "left", "gap"),
            (35, "right", "heartbeat"), (40, "left", "disarmed"), (45, "right", "note"),
            (285, "right", "timeout")])
        self.assertEqual(rows[3]["active"], [60])
        self.assertEqual(rows[2]["packets"], rows[5]["packets"])
        self.assertEqual(rows[4]["packets"], [])

    def test_host_stop_precedes_input(self):
        a = device("a", event(0, 1, 60, 90), event(250, 2, 61, 90))
        b = device("b", event(1, 1, 64, 80), event(200, 2), event(251, 3))
        rows = self.trace(a, b, stopAtMs=250)
        self.assertEqual([r["outcome"] for r in rows[-4:]],
                         ["group-stop", "group-stop", "disarmed", "disarmed"])
        self.assertEqual([r["packets"][0]["midi"] for r in rows[-4:-2]], ["803c00", "804000"])
        self.assertTrue(all(not r["armed"] and not r["active"] for r in rows[-4:]))

    def test_separate_epochs_and_deadlines(self):
        a = device("a", event(10, 1, 60, 90))
        b = device("b", event(10, 1, 60, 90), event(200, 1, epoch=2),
                   event(250, 2, 60, 90, epoch=2), epoch=2)
        rows = self.trace(a, b, stopAtMs=300)
        self.assertEqual([r["outcome"] for r in rows],
                         ["note", "wrong-epoch", "heartbeat", "timeout", "note", "group-stop"])
        self.assertEqual(rows[-1]["atMs"], 300)

    def test_bounds_and_strict_fields(self):
        info = self.session.describe()["operations"]["device.ensemble"]
        self.assertEqual(info["limits"]["devices"], [2, 8])
        eight = [device("D" + str(i), *[event(j, j + 1) for j in range(64)]) for i in range(8)]
        self.assertEqual(len(self.trace(*eight)), 520)
        for devices in [[device("a")], [device("a"), device("a")], eight + [device("x")],
                        [device("a"), device("../b")], [device("a"), dict(device("b"), port=1)],
                        [device("a", *[event(1, 1)] * 512), device("b", event(1, 1))]]:
            result = call(self.session, "device.ensemble", devices=devices)
            self.assertEqual(result["error"]["code"], "request")
            self.assertNotIn("journal", result)
        for stop in [None, True, -1, 60001]:
            result = call(self.session, "device.ensemble", devices=eight, stopAtMs=stop)
            self.assertEqual(result["error"]["code"], "request")


if __name__ == "__main__":
    unittest.main()
