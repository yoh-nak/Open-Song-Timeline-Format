"""Probe the former 36 ms z cutoff and a scored 25 ms lead consonant."""
import base64
from copy import deepcopy
import math
from pathlib import Path
import sys
from unittest.mock import patch

import continuous
from check_stop_ending import suffix
from check_z_curve import encode, generate, previous, samples, verify
from check_vibrato_phase import db


def sweep(entry, name):
    job, _, points = entry
    part = deepcopy(suffix(job, points[27], 27))
    part["phonemes"] = part["phonemes"][:3]
    left, z, right = part["phonemes"]
    right["endFrame"] = 199200
    part["pcm"]["frameCount"] = 11400
    pulse = continuous.glottal_pulse
    rows = []
    for frames in (48, 288, 480, 960, 1200, 1680, 1727, 1728, 1729):
        left["endFrame"] = z["startFrame"] = 196800-frames
        phases = []

        def observe(t, *args):
            phases.append(t)
            return pulse(t, *args)

        with patch.object(continuous, "glottal_pulse", observe):
            result = continuous.render(part, job["capabilities"], continuous.PROFILES[name])
        pitches = [6900+1200*math.log2((phases[i]-phases[i-1])%1*48000/440)
                   for i in range(8999-frames, 9001)]
        moves = [a-b for a, b in zip(pitches, pitches[1:])]
        assert abs(moves[0]) < .001 and abs(pitches[-1]-6235) < .001
        assert min(moves) >= -.001 and max(moves) <= 1.5*665/frames
        x = samples(base64.b64decode(result["audio"]))
        rows.append(dict(frames=frames, maxStepCents=max(moves), releaseCents=moves[-1],
                         levelDbfs=db(x[9000-frames:9000])))
    for key in ("maxStepCents", "levelDbfs"):
        values = [r[key] for r in rows[-3:]]
        assert max(values)-min(values) < .1
    return rows


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root, z_ticks=32)
    verify(root, z_ticks=32)
    rows = {name: sweep(previous(root/folder, 0), name)
            for name, folder in (("compact", "new"), ("extended", "new-swap"))}
    (root/"cutoff.json").write_bytes(encode(rows))
