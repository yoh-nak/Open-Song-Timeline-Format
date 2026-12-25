import unittest

from device_receiver import Receiver, frame, LEASE_NS
from test_external_session import api, call


class ReceiverTest(unittest.TestCase):
    def setUp(self):
        self.rx = Receiver()
        self.rx.arm(1, 0)

    def test_wire_and_gap(self):
        # Independently specified OSC strings, padding and big-endian int32s.
        first = "2f6f7374662f312f6e6f7465000000002c6969696900000000000001000000010000003c0000005a"
        third = "2f6f7374662f312f62656174000000002c6969000000000100000003"
        self.assertEqual(frame(1, 1, 60, 90).hex(), first)
        self.assertEqual(frame(1, 3).hex(), third)
        session = api.Session()
        self.assertEqual(session.describe()["operations"]["device.receive"]["limits"]["leaseMs"], 250)
        rows = call(session, "device.receive", epoch=1, frames=[
            dict(atMs=1, osc=first), dict(atMs=10, osc=third), dict(atMs=11, osc=first)])["journal"]
        self.assertEqual([r["outcome"] for r in rows], ["note", "gap", "disarmed"])
        self.assertEqual(rows[1]["packets"][0]["midi"], "803c00")
        self.assertEqual(rows[2]["active"], [])

    def test_expiry_and_rearm(self):
        self.rx.receive(1, frame(1, 1, 60, 90))
        self.rx.receive(LEASE_NS - 1, frame(1, 2))
        due = 2 * LEASE_NS - 1
        self.assertEqual(self.rx.deadline, due)
        expiry = self.rx.receive(due, frame(1, 3))
        self.assertEqual(expiry["outcome"], "timeout")
        self.assertEqual(expiry["packets"][0]["midi"], "803c00")
        self.assertEqual(self.rx.receive(due)["packets"], [])
        with self.assertRaises(ValueError):
            self.rx.arm(1, due)
        self.rx.arm(2, due)
        self.assertEqual(self.rx.receive(due, frame(1, 1))["outcome"], "wrong-epoch")
        self.assertEqual(self.rx.receive(due, frame(2, 1, 67, 70))["active"], [67])

    def test_invalid_traffic_cannot_extend(self):
        self.rx.receive(0, frame(1, 1, 60, 70))
        for data in [frame(1, 2)[:-1], frame(1, 2) + b"x", frame(1, 2, 128, 1),
                     frame(1, 2, 1, -1), b"/note", b""]:
            self.assertEqual(self.rx.receive(1, data)["outcome"], "malformed")
        self.assertEqual(self.rx.receive(2, frame(1, 1))["outcome"], "replay")
        self.assertEqual(self.rx.deadline, LEASE_NS)
        self.assertEqual(self.rx.receive(LEASE_NS)["active"], [])

    def test_normal_release_and_clock_fault(self):
        self.rx.receive(0, frame(1, 1, 60, 70))
        self.assertEqual(self.rx.receive(1, frame(1, 2, 60, 0))["active"], [])
        self.rx.receive(2, frame(1, 3, 64, 90))
        fault = self.rx.receive(1)
        self.assertEqual(fault["outcome"], "clock-regression")
        self.assertEqual(fault["packets"][0]["midi"], "804000")

    def test_capacity(self):
        for i in range(8):
            self.rx.receive(i, frame(1, i + 1, i, 100))
        result = self.rx.receive(9, frame(1, 9, 8, 100))
        self.assertEqual(result["outcome"], "voice-conflict")
        self.assertEqual(len(result["packets"]), 8)
        self.assertFalse(result["armed"])

    def test_trace_bounds(self):
        session = api.Session()
        first = dict(atMs=10, osc=frame(1, 1, 60, 80).hex())
        for frames in [[first] * 513, [first, dict(first, atMs=0)], [dict(first, atMs=True)],
                       [dict(first, osc="aa ")], [dict(first, osc="00"*41)], [dict(first, host="x")]]:
            self.assertEqual(call(session, "device.receive", epoch=1, frames=frames)["error"]["code"],
                             "request")
        rows = call(session, "device.receive", epoch=1, frames=[first, dict(first, atMs=260)])["journal"]
        self.assertEqual([(r["atMs"], r["outcome"]) for r in rows],
                         [(10, "note"), (250, "timeout"), (260, "disarmed")])


if __name__ == "__main__":
    unittest.main()
