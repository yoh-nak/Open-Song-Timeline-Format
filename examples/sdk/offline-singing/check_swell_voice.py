"""One changing vocal effort across three notes and a tempo change."""
import base64
import json
import math
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_phrase_join import BASE, COMPACT, CONNECTED, EXTENDED, POLICY, score, single
from check_soft_voice import compare, measure, samples
from check_stop_ending import suffix
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous


def verify(root, name, cmd, output):
    policy = json.loads(POLICY)
    policy["choices"][0].update(sourceSymbols=["m", "i", "i", "i"], symbols=["m", "i"])
    mapping = encode(policy)

    def save(label, data, prior=None):
        flags = CONNECTED+["--soft-voice", "1"]
        if label != "fixed":
            flags += ["--swell-voice"]
        reports = run(data, root/label, EXTENDED+BASE, routes={"voice.lead": cmd+flags},
                      strict=True, mix=True, ipa_choices=None if label == "single" else mapping,
                      reuse=root/prior if prior else None)
        modes = [r["mode"] for r in reports]
        print(name, label, modes, flush=True)
        return modes

    save("fixed", score())
    assert save("swell", score(), "fixed") == ["full", "reused"]
    job, data, states = previous(root/"swell", 0)
    old, dry, _ = previous(root/"fixed", 0)
    for key in ("notes", "pcm", "phonemes", "pitchCurves", "tempos", "units"):
        assert job[key] == old[key]
    assert previous(root/"fixed", 1)[1] == previous(root/"swell", 1)[1]
    assert data[:6000] == dry[:6000] and len(data) == len(dry) == 135480*2
    pair = samples(dry), samples(data)
    changes = []
    for frame in (28000, 60000, 84000, 108000, 150000):
        i = frame-job["pcm"]["startFrame"]
        (f, h, r), (g, k, s) = [measure(x[i-1920:i+1920], 79) for x in pair]
        cents = 1200*math.log2(g/f)
        print(frame, round(k-h, 3), round(cents, 3), round(s-r, 3), flush=True)
        assert abs(cents) < .5 and abs(s-r) < .5
        changes.append(k-h)
    assert max(abs(changes[0]), abs(changes[-1])) < .5 and min(changes[1:-1]) > 2
    compare(output/(name+".wav"), pair)
    save("single", single())
    assert previous(root/"single", 0)[1] == data
    for i in (2, 3):
        tail = suffix(job, states[i], i)
        response = render(tail, job["capabilities"], PROFILES[name])
        start = states[i]["frame"]-job["pcm"]["startFrame"]
        assert base64.b64decode(response["audio"]) == data[2*start:]
        assert response["checkpoints"] == states[i:]
    edited = score((79, 79, 77))
    assert save("edit", edited, "swell") == ["partial", "reused"]
    save("fresh", edited)
    assert previous(root/"edit", 0) == previous(root/"fresh", 0)
    assert (root/"edit/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert (root/"edit/mix.wav").read_bytes() != (root/"swell/mix.wav").read_bytes()


def check(output):
    output.mkdir(parents=True, exist_ok=False)
    (output/"split.ostf").write_bytes(score())
    (output/"single.ostf").write_bytes(single())
    for name, cmd in (("compact", COMPACT), ("extended", EXTENDED)):
        with TemporaryDirectory() as temp:
            verify(Path(temp), name, cmd, output)


if __name__ == "__main__":
    check(Path(sys.argv[1]))
