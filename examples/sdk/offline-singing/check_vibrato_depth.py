"""Compare full and reduced automatic vibrato at a fixed harmony phase."""
import base64
import math
from pathlib import Path
from statistics import correlation, mean, pstdev
import sys

from check_vibrato_phase import (EVOLVE, EXTENDED, PROFILES, capabilities, comparisons,
                                 encode, frequency, generate, held, previous, render, samples, suffix, take)

DEPTH = ["--vibrato-depth", "60"]


def pair(args):
    lower = ["--vibrato-phase", "-60"]
    take(args, common_flags=["--z-entry", "--z-opening"], compare_flags=[],
         lower_flags=lower+DEPTH, old_lower_flags=lower)


def check_zero(entry, name):
    job, _, states = entry
    part = suffix(job, states[29], 29)
    # Extend the final vowel to exercise the delayed vibrato entrance.
    stop = part["pcm"]["startFrame"]+57600
    part.update(phonemes=[dict(part["phonemes"][0], endFrame=stop)],
                notes=job["notes"][:-1]+[dict(job["notes"][-1], endFrame=stop)],
                pcm=dict(part["pcm"], frameCount=57600))
    caps = job["capabilities"]
    assert caps["timedVibrato"]
    for depth in (0., 60.):
        a, b = [render(part, dict(caps, vibratoPhaseDegrees=phase, vibratoDepthPercent=depth),
                       PROFILES[name]) for phase in (-60., 90.)]
        assert (a["audio"] == b["audio"]) == (depth == 0.)
        if not depth:
            assert a["checkpoints"] == b["checkpoints"]
            x = samples(base64.b64decode(a["audio"]))
            hz = 440*2**((part["notes"][-1]["midi"]-69)/12)
            cents = [1200*math.log2(frequency(x, i, hz)/hz) for i in (16000, 24000, 35000, 46000, 51000, 54000)]
            assert max(map(abs, cents[:4])) < .5
            assert -25 < cents[-1] < -15 < cents[-2] < -4


def verify(root):
    assert capabilities(EXTENDED+EVOLVE) == capabilities(EXTENDED+EVOLVE+["--vibrato-depth", "100"])
    assert previous(root/"split", 0)[0]["capabilities"]["vibratoDepthPercent"] == 60
    rows = []
    for name, melody, curves, entries in comparisons(root):
        old, new = [j["capabilities"] for j, _, _ in entries]
        assert old["vibratoPhaseDegrees"] == new["vibratoPhaseDegrees"] == -60
        assert new["vibratoDepthPercent"] == 60
        assert {k for k in new if old.get(k) != new[k]} == {"engineId", "vibratoDepthPercent"}
        gaps = [[a-b for a, b in zip(melody, c, strict=True)] for c in curves]
        corr = [correlation(melody, c) for c in curves]
        assert abs(corr[0]-corr[1]) < .01
        assert .58 < pstdev(curves[1])/pstdev(curves[0]) < .62
        assert abs(mean(curves[1])) < abs(mean(curves[0]))
        assert pstdev(gaps[1]) < .85*pstdev(gaps[0])
        assert max(map(abs, gaps[1])) < max(map(abs, gaps[0]))
        rows.append(dict(lower=name, correlation=corr, meanCents=list(map(mean, curves)),
                         pitchSdCents=list(map(pstdev, curves)), intervalSdCents=list(map(pstdev, gaps)),
                         intervalPeakCents=[max(map(abs, g)) for g in gaps]))
        check_zero(entries[1], name)
    (root/"depth.json").write_bytes(encode(rows))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root, pair)
        held(root, DEPTH)
    verify(root)
