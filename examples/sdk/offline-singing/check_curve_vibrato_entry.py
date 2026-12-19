"""Enter vibrato on the unscored middle of a bent Japanese vowel."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_curve_join import JOIN, bent
from check_high_join import level
from check_mapping import COMPACT, EXTENDED
from check_melisma import POLICY
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_vibrato_level import pitch_cents
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous

FLAGS = JOIN+["--phrase-dynamics", "--soft-ending", "--phrase-join", "--curve-swell",
              "--soft-voice", "1", "--swell-voice", "--vibrato", "--vibrato-level", "--vibrato-join"]


def mixed(explicit=False):
    song = json.loads(bent())
    curves = song["tracks"][0]["clips"][0]["vocalPerformances"][0]["pitchCurves"]
    curves[1]["points"][-1]["value"] = 0
    curves[2]["points"][0]["value"] = -200
    if not explicit:
        del curves[1]
    return encode(song)


def guards(job, name):
    # Probe the renderer in isolation. Both cases must restart the onset.
    for mismatch in (False, True):
        probe = deepcopy(job)
        caps = dict(job["capabilities"])
        if mismatch:
            probe["pitchCurves"][0]["points"][-1]["value"] -= 1
        else:
            caps["reattackEvents"] = [job["phonemes"][2]["id"]]
        a, b = [render(probe, dict(caps, curveVibratoEntry=v), PROFILES[name])["audio"]
                for v in (False, True)]
        assert a == b


def verify(root, name, cmd, output):
    policy = json.loads(POLICY)
    policy["choices"][0].update(sourceSymbols=["m", "i", "i", "i"], symbols=["m", "i"])

    def save(label, explicit=False, prior=None):
        flags = FLAGS+([] if label == "fixed" else ["--curve-vibrato-entry"])
        reports = run(mixed(explicit), root/label, EXTENDED+JOIN, routes={"voice.lead": cmd+flags},
                      strict=True, mix=True, ipa_choices=encode(policy), reuse=root/prior if prior else None)
        modes = [r["mode"] for r in reports]
        print(name, label, modes, flush=True)
        return modes

    save("fixed")
    assert save("joined", prior="fixed") == ["full", "reused"]
    job, data, states = previous(root/"joined", 0)
    old, dry, _ = previous(root/"fixed", 0)
    for key in ("pcm", "notes", "phonemes", "pitchCurves", "tempos"):
        assert job[key] == old[key]
    origin = job["pcm"]["startFrame"]
    edge = 60000-origin
    assert data[:2*edge] == dry[:2*edge] and len(data) == len(dry) == 135480*2
    pair = samples(dry), samples(data)
    # pitch_cents probes 500 to 740 ms after its reference.
    before, after = [pitch_cents(x, edge-24000, 79) for x in pair]
    print(name, "initial 240 ms", max(map(abs, before)), max(map(abs, after)), flush=True)
    assert max(map(abs, before)) < 1
    assert max(map(abs, after[:5])) < 3 and 18 < max(map(abs, after)) < 24
    assert max(abs(a-b) for a, b in zip(after, after[1:])) < 9
    for i in (2, 3):
        answer = render(suffix(job, states[i], i), job["capabilities"], PROFILES[name])
        start = states[i]["frame"]-origin
        assert base64.b64decode(answer["audio"]) == data[2*start:]
        assert answer["checkpoints"] == states[i:]
    compare(output/(name+".wav"), pair)
    modes = save("edit", True, "joined")
    assert modes[1] == "reused"
    save("fresh", True)
    fixed = previous(root/"fresh", 0)
    assert previous(root/"edit", 0) == fixed
    assert (root/"edit/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    straight = samples(fixed[1])
    assert max(map(abs, pitch_cents(straight, edge, 79))) < 1
    guards(job, name)
    # Probe both bends outside the vibrato region.
    for x in (*pair, straight):
        for frame, target in ((30000, 7750), (48000, 7850), (110400, 7905), (132000, 7950)):
            peak = max(range(7600, 8101, 5), key=lambda p: level(x, frame-origin, p/100))
            assert abs(peak-target) <= 5, (frame, peak, target)


def check(output):
    output.mkdir(parents=True, exist_ok=False)
    (output/"mixed.ostf").write_bytes(mixed())
    (output/"explicit.ostf").write_bytes(mixed(True))
    for name, cmd in (("compact", COMPACT), ("extended", EXTENDED)):
        with TemporaryDirectory() as temp:
            verify(Path(temp), name, cmd, output)


if __name__ == "__main__":
    check(Path(sys.argv[1]))
