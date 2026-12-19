"""One changing vocal effort across three notes and a tempo change."""
import base64
import json
import math
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_curve_join import JOIN, bent, measure_path
from check_high_join import level
from check_phrase_join import BASE, COMPACT, CONNECTED, EXTENDED, POLICY, score, single
from check_soft_voice import compare, measure, samples
from check_stop_ending import suffix
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous


def verify(root, name, cmd, output, curves=False):
    policy = json.loads(POLICY)
    policy["choices"][0].update(sourceSymbols=["m", "i", "i", "i"], symbols=["m", "i"])
    mapping = encode(policy)

    def save(label, data, prior=None):
        connected = JOIN+["--phrase-dynamics", "--soft-ending", "--phrase-join", "--curve-swell"]
        flags = (connected if curves else CONNECTED)+["--soft-voice", "1"]
        if label != "fixed":
            flags += ["--swell-voice"]
        reports = run(data, root/label, EXTENDED+BASE, routes={"voice.lead": cmd+flags},
                      strict=True, mix=True, ipa_choices=None if label == "single" else mapping,
                      reuse=root/prior if prior else None)
        modes = [r["mode"] for r in reports]
        print(name, label, modes, flush=True)
        return modes

    source = (output/"split.ostf").read_bytes()
    save("fixed", source)
    assert save("swell", source, "fixed") == ["full", "reused"]
    job, data, states = previous(root/"swell", 0)
    old, dry, _ = previous(root/"fixed", 0)
    for key in ("notes", "pcm", "phonemes", "pitchCurves", "tempos", "units"):
        assert job[key] == old[key]
    assert previous(root/"fixed", 1)[1] == previous(root/"swell", 1)[1]
    assert data[:6000] == dry[:6000] and len(data) == len(dry) == 135480*2
    pair = samples(dry), samples(data)
    if curves:
        for x in pair:
            print("pitch", measure_path(x, job["pcm"]["startFrame"]), flush=True)
    changes = []
    midi = {28000: 77.33, 60000: 79, 84000: 78.5, 108000: 78, 150000: 79.75}
    for frame in midi:
        i = frame-job["pcm"]["startFrame"]
        (f, h, r), (g, k, s) = [measure(x[i-1920:i+1920], midi[frame] if curves else 79) for x in pair]
        cents = 1200*math.log2(g/f)
        print(frame, round(k-h, 3), round(cents, 3), round(s-r, 3), flush=True)
        assert abs(cents) < .5 and abs(s-r) < .5
        changes.append(k-h)
    assert max(abs(changes[0]), abs(changes[-1])) < .5 and min(changes[1:-1]) > 2
    compare(output/(name+".wav"), pair)
    save("single", (output/"single.ostf").read_bytes())
    assert previous(root/"single", 0)[1] == data
    for i in (2, 3):
        tail = suffix(job, states[i], i)
        response = render(tail, job["capabilities"], PROFILES[name])
        start = states[i]["frame"]-job["pcm"]["startFrame"]
        assert base64.b64decode(response["audio"]) == data[2*start:]
        assert response["checkpoints"] == states[i:]
    edited = bent(jump=100) if curves else score((79, 79, 77))
    assert save("edit", edited, "swell") == ["partial", "reused"]
    save("fresh", edited)
    changed = previous(root/"edit", 0)
    assert changed == previous(root/"fresh", 0)
    if curves:
        # 50 ms either side of the deliberate +100 cent onset jump.
        signal = samples(changed[1])
        path = []
        for frame, target in ((105600, 7805), (110400, 7905), (132000, 7950)):
            center = frame-changed[0]["pcm"]["startFrame"]
            peak = max(range(7600, 8101, 5), key=lambda p: level(signal, center, p/100))
            path.append(peak)
            assert abs(peak-target) <= 5, (frame, peak, target)
        print("edited pitch", path, flush=True)
    assert (root/"edit/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert (root/"edit/mix.wav").read_bytes() != (root/"swell/mix.wav").read_bytes()


def check(output, *, curves=False):
    output.mkdir(parents=True, exist_ok=False)
    (output/"split.ostf").write_bytes(bent() if curves else score())
    (output/"single.ostf").write_bytes(bent(single=True) if curves else single())
    for name, cmd in (("compact", COMPACT), ("extended", EXTENDED)):
        with TemporaryDirectory() as temp:
            verify(Path(temp), name, cmd, output, curves)


if __name__ == "__main__":
    check(Path(sys.argv[1]))
