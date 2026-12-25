import unittest

from check_device_clock import check
from device_receiver import frame
from test_external_session import api, call


def device(key, ppm=0, origin=0):
    anchors = [dict(hostUs=i * 500000, localUs=origin + i * (500000 + ppm // 2))
               for i in range(3)]
    return dict(id=key, epoch=1, anchors=anchors, frames=[])


def note(t, epoch=1, seq=1):
    return dict(localUs=t, cue="attack", osc=frame(epoch, seq, 60, 90).hex())


class ClockTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.host = api.Session()

    def align(self, *devices):
        return call(self.host, "device.align", devices=list(devices))

    def test_independent_clocks(self):
        data = check()
        self.assertEqual(data["drift"], dict(rawUs=51730, offsetOnlyUs=11730, alignedUs=0))
        self.assertEqual(data["late"]["alignedUs"], 3000)

    def test_local_expiry_wins(self):
        a, b = device("a", 1000), device("b", -1000)
        for peer in (a, b):
            peer["frames"] = [note(100), dict(localUs=250000, osc=frame(1, 2).hex())]
        data = self.align(a, b)
        stops = [r for r in data["journal"] if r["outcome"] == "timeout"]
        self.assertEqual([r["hostUs"] for r in stops], [249750, 250250])
        for row in stops:
            self.assertEqual(row["localUs"], 250000)
            self.assertEqual(row["packets"][0]["midi"], "803c00")
        self.assertEqual(sum(r["outcome"] == "disarmed" for r in data["journal"]), 2)

    def test_missing_or_rejected_cue(self):
        a, b = device("a"), device("b")
        a["frames"] = [note(500)]
        for frames in ([], [note(500, epoch=2)], [note(500, seq=3)]):
            b["frames"] = frames
            self.assertEqual(self.align(a, b)["cues"]["attack"], {"matched": False})

    def test_anchor_bounds(self):
        a = device("a")
        for ppm, residual in [(1002, 0), (-1002, 0), (0, 251), (0, -251)]:
            b = device("b", ppm)
            b["anchors"][1]["localUs"] += residual
            self.assertEqual(self.align(a, b)["error"]["code"], "request")
        b = device("b")
        b["anchors"][1]["localUs"] += 250
        self.assertEqual(self.align(a, b)["clocks"]["b"]["maxAnchorErrorUs"], 250)

    def test_eight_clocks_and_unmodelled_jitter(self):
        peers = []
        for i in range(8):
            peer = device(f"D{i}", 100 * i, 10000 * i)
            peer["anchors"][1]["localUs"] += 10 * i
            peer["frames"] = [note(10000 * i + 100000 + 10 * i + 5 * i)]
            peers.append(peer)
        result = self.align(*peers)
        self.assertEqual(result["cues"]["attack"]["alignedUs"], 35)
        self.assertEqual(result["clocks"]["D7"]["driftPpm"], 700)
        self.assertEqual(self.align(*peers, device("extra"))["error"]["code"], "request")

    def test_reject_unbound_input(self):
        a, b = device("a"), device("b", origin=100)
        bad = [a, dict(b, anchors=b["anchors"][:2]), dict(b, anchors=b["anchors"][::-1]),
               dict(b, frames=[note(99)]), dict(b, frames=[note(1000101)]),
               dict(b, frames=[note(200), note(300)]), dict(b, frames=[note(True)]),
               dict(b, frames=[dict(note(200), cue=None)]), dict(b, frames=[note(200)] * 513),
               dict(b, frames=[note(300), dict(note(200), cue="second")])]
        longer = device("b")
        longer["anchors"][-1] = dict(hostUs=2000000, localUs=2000000)
        for other in bad + [longer]:
            result = self.align(a, other)
            self.assertEqual(result["error"]["code"], "request")
            self.assertNotIn("journal", result)

    def test_capture_end_and_order(self):
        a, b = device("a"), device("b", origin=2**53 - 1000001)
        for peer in (a, b):
            start = peer["anchors"][0]["localUs"]
            peer["frames"] = [dict(localUs=start + i * 200000, osc=frame(1, i).hex())
                              for i in range(1, 5)] + [note(start + 900000, seq=5)]
        data = self.align(b, a)
        self.assertEqual(self.align(a, b), data)
        self.assertEqual(data["cues"]["attack"]["alignedUs"], 0)
        for row in data["journal"][-2:]:
            self.assertEqual((row["hostUs"], row["outcome"], row["active"]),
                             (1000000, "capture-end", []))


if __name__ == "__main__":
    unittest.main()
