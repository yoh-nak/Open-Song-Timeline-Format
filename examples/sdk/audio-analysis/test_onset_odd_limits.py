# SPDX-License-Identifier: MIT
import hashlib
import json
import math
import os
from pathlib import Path
import unittest

from onset_odd_limits import (FREQUENCIES, LEVELS, ORDERS, RATIOS, REPEATS,
                              SNR, background, detected, recordings, spectrum)


class OddLimits(unittest.TestCase):
    def test_noise(self):
        for hz in FREQUENCIES:
            clean = background(hz,None,3)
            self.assertEqual(len(clean),2048)
            self.assertNotEqual(clean,background(hz,None,4))
            for db in (20,40):
                noisy = background(hz,db,3)
                self.assertEqual(noisy,background(hz,db,3))
                snr = 10*math.log10(sum(x*x for x in clean)/sum((a-b)**2 for a,b in zip(noisy,clean)))
                self.assertAlmostEqual(snr,db,places=10)

    def test_threshold(self):
        for hz in FREQUENCIES:
            for snr in SNR:
                obs = spectrum(background(hz,snr,0),0,hz)
                self.assertEqual(detected(obs,4),{b["order"] for b in obs["bands"] if b["present"]})
                self.assertTrue(detected(obs,4)<=detected(obs,2)<=detected(obs,1.25))
        self.assertFalse(detected(dict(totalPower=1,bands=[dict(order=1,main=0.5,left=0.125,right=0)]),4))
        with self.assertRaises(ValueError):
            recordings(dict(contract="unrelated"))

    @unittest.skipUnless(os.getenv("OSTF_ODD_LIMITS"),"requires measurement report")
    def test_grid(self):
        data = json.loads(Path(os.environ["OSTF_ODD_LIMITS"]).read_bytes())
        self.assertEqual(data["contract"],"onset-odd-limits/1")
        self.assertIsNone(data["confidence"])
        self.assertEqual(data["levelsDb"],list(LEVELS))
        self.assertEqual(len(data["cells"]),12)
        self.assertEqual({(c["hz"],c["snrDb"]) for c in data["cells"]},
                         {(hz,snr) for hz in FREQUENCIES for snr in SNR})
        for c in data["cells"]:
            self.assertEqual(c["controlChecks"],64)
            self.assertEqual(len(c["rows"]),64)
            self.assertEqual({(r["trial"],r["order"]) for r in c["rows"]},
                             {(i,o) for i in range(REPEATS) for o in ORDERS})
            self.assertEqual(c["falseByRatio"]["4"],sum(r["controlHit"] for r in c["rows"]))
            for i,db in enumerate(LEVELS):
                hits = [r for r in c["rows"] if db in r["hitLevelsDb"]]
                self.assertEqual(len(hits),c["hits"][i])
                self.assertEqual(sum(not r["controlHit"] for r in hits),c["newHits"][i])
        for snr,level in [(None,-80),(40,-50),(20,-30)]:
            cells = [c for c in data["cells"] if c["snrDb"]==snr]
            self.assertEqual([sum(c["falseByRatio"][str(k)] for c in cells) for k in RATIOS],
                             [0,0,0] if snr is None else [57,31,7])
            i = LEVELS.index(level)
            self.assertEqual(sum(c["hits"][i] for c in cells),256)
            self.assertEqual(sum(c["hits"][i+1] for c in cells),192 if snr is None else 97)

    @unittest.skipUnless(os.getenv("OSTF_ODD_LIMITS") and os.getenv("OSTF_ODD_BANDS"),
                         "requires both reports")
    def test_replay(self):
        raw = Path(os.environ["OSTF_ODD_BANDS"]).read_bytes()
        source = json.loads(raw)
        result = json.loads(Path(os.environ["OSTF_ODD_LIMITS"]).read_bytes())["recordings"]
        self.assertEqual(result["sha256"],hashlib.sha256(raw).hexdigest())
        self.assertEqual(result["centerOne"],recordings(source)["centerOne"])
        for key,expected in {"1.25":(18,1,3),"2":(14,0,2),"4":(12,0,2)}.items():
            m = result["centerOne"][key]
            self.assertEqual((m["changed"],m["gained"],m["lost"]),expected)
        source["overall"]["modes"]["centerOne"]["lost"] += 1
        with self.assertRaises(ValueError):
            recordings(source)
