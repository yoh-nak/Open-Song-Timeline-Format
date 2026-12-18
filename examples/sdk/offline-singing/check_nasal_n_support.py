"""Compare the high n in そのなのり across the same register as m."""
import base64
from copy import deepcopy
import json
import math
from pathlib import Path
import sys
import tempfile

from check_nasal_support import verify
from check_short_tap import stream
from check_voice_choices import encode
from check_palatal_flow import samples
from check_tap_curve import BENT, SMOOTH
from continuous import PROFILES, render
from negotiate import run
from reuse import previous


def fourth(pcm, start):
    # Hann-windowed amplitudes over the first 12.5 ms of the A4 consonant.
    x = samples(pcm)[start:start+600]
    def amplitude(h):
        angle = math.tau*440*h/48000
        return abs(sum(v*(1-math.cos(math.tau*i/(len(x)-1))) *
                       complex(math.cos(i*angle), math.sin(i*angle)) for i, v in enumerate(x)))
    return 20*math.log10(amplitude(4)/amplitude(1))


def contrast(root, data, name, label):
    cmd = [name if arg == "extended" else arg for arg in BENT]
    cmd.extend(["--nasal-curve", "--nasal-n-support", "--nasal-support"])
    run(data, root / (label+"-both"), SMOOTH, routes={"voice.lead": cmd}, strict=True, mix=True)
    job, pcm, _ = previous(root / (label+"-both"), 0)
    assert pcm == previous(root / label, 0)[1]
    origin = job["pcm"]["startFrame"]
    cut = job["phonemes"][4]["startFrame"]-origin
    def synth(request):
        return render(request, job["capabilities"], PROFILES[name])
    # Isolate articulation from the singer, pitch, timing and preceding vowel.
    other = deepcopy(job)
    other["phonemes"][4]["symbol"] = "m"
    m = fourth(base64.b64decode(synth(other)["audio"]), cut)
    n = fourth(pcm, cut)
    assert n-m > 12
    # Synthetic n-m-n adjacency exercises both filter handoffs without vowels.
    adjacent = deepcopy(job)
    adjacent["phonemes"][5]["symbol"] = "m"
    full = synth(adjacent)
    for index in (5, 6):
        state = full["checkpoints"][index]
        offset = state["frame"]-origin
        shape = dict(job["pcm"], startFrame=state["frame"], frameCount=job["pcm"]["frameCount"]-offset)
        part = dict(adjacent, pcm=shape, resume=state, phonemes=adjacent["phonemes"][index:])
        reply = synth(part)
        assert base64.b64decode(reply["audio"]) == base64.b64decode(full["audio"])[2*offset:]
        assert reply["checkpoints"] == full["checkpoints"][index:]
    return dict(m=m, n=n)


def check(root):
    song = json.loads(stream("そのなのり", "ソノナノリ", ("so", "no", "na", "no", "ɾi"),
                             (56, 48, 78, 78, 78, 0)))
    song["timeline"]["tempoChanges"][1]["bpm"] = 150
    data = encode(song)
    verify(root, data, "n", "--nasal-n-support")
    ratios = {name: contrast(root, data, name, label)
              for name, label in (("extended", "after"), ("compact-wide", "wide"))}
    (root / "fourth.json").write_bytes(encode(ratios))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        check(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            check(Path(folder))
