"""Approach a short /z/ during a plain vowel while respecting written bends."""
import base64
from copy import deepcopy
import math
from pathlib import Path
import sys

from check_stop_ending import suffix
from check_z_curve import encode, generate, previous, resume, verify
from continuous import PROFILES, render


def probe(entry, name, frames, guard=False, *, target=6235):
    job, _, points = entry
    part = deepcopy(suffix(job, points[27], 27))
    part["phonemes"] = part["phonemes"][:3]
    left, z, right = part["phonemes"]
    left["endFrame"] = z["startFrame"] = 196800-frames
    right["endFrame"] = 199200
    part["pcm"]["frameCount"] = 11400
    if guard:
        part["pitchCurves"].append(dict(
            id="guard", targetNoteId=left["resolvedNoteId"], interpolation="linear", unit="cents",
            points=[dict(frame=187800, value=10), dict(frame=196800, value=20)]))
    result = render(part, job["capabilities"], PROFILES[name])
    pcm = base64.b64decode(result["audio"])
    if guard:
        return pcm
    take = part, pcm, result["checkpoints"]
    phases = resume(take, name, 0)
    assert resume(take, name, 1) == phases[9000-frames:]
    pitches = [6900+1200*math.log2((phases[i]-phases[i-1])%1*48000/440)
               for i in range(8999-max(frames, 1152), 9001)]
    assert abs(pitches[0]-6900) < .001 and abs(pitches[-1]-target) < .001
    steps = [a-b for a, b in zip(pitches, pitches[1:])]
    assert min(steps) >= -.001
    return pcm, max(steps)


def sweep(root, tag, name):
    old, new = [previous(root/(label+tag), 0) for label in ("old", "new")]
    assert probe(old, name, 48, True) == probe(new, name, 48, True)
    rows = []
    for frames in (1, 2, 48, 288, 600, 1151, 1152, 1153):
        a, before = probe(old, name, frames)
        b, after = probe(new, name, frames)
        assert (a == b) == (frames >= 1152)
        assert after <= 1.5*665/max(frames, 1152)
        rows.append(dict(frames=frames, oldMaxStepCents=before, newMaxStepCents=after))
    return rows


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root, z_ticks=16, anticipate=True)
    verify(root, z_ticks=16, anticipate=True)
    rows = {name: sweep(root, tag, name) for tag, name in (("", "compact"), ("-swap", "extended"))}
    (root/"early.json").write_bytes(encode(rows))
