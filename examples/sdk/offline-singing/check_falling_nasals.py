"""Check two successive pre-note descents with departing pitch curves."""
import base64
from copy import deepcopy
import json
from math import log2
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_front_join import span
from check_front_step import pair
from check_mixed_nasal import FULL, command
from check_nasal_support import source_phases
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_upper_n import high_phrase, whole
from check_voice_choices import encode
from continuous import PROFILES, render
from mixed_entries import mapping
from negotiate import run
from reuse import previous


def descent(cents=-35):
    song = json.loads(high_phrase())
    clip = song["tracks"][0]["clips"][0]
    curves = clip["vocalPerformances"][0]["pitchCurves"]
    for note, midi, bend in zip(clip["notes"][2:], (80, 78, 76), (cents, -25, 0), strict=True):
        note["pitch"] = midi
        if bend:
            start = note["start"]
            curves.append(dict(id="fall."+note["id"], targetNoteId=note["id"], unit="cents",
                               interpolation="linear", points=[dict(at=start, value=0),
                                                               dict(at=start+30, value=bend)]))
    return encode(song)


def sweep(job, states, name):
    part = deepcopy(suffix(job, states[4], 4))
    part["phonemes"] = part["phonemes"][:4]
    part["pcm"]["frameCount"] = 7200
    rows = []
    for pitch in (69, 72, 76, 78, 79, 80, 82):
        for step in (-4, -2, 2):
            part["notes"][2]["midi"] = pitch
            part["notes"][3]["midi"] = pitch+step
            a, b = pair(part, job["capabilities"], PROFILES[name], "upperNasalM")
            if pitch <= 72 or step > 0:
                assert a == b
                continue
            rows.append([whole(x, 3600, 6300) for x in (a, b)]
                        + [span(x, 3600) for x in (a, b)])
    means = [sum(col)/len(rows) for col in zip(*rows)]
    print(name, means, "lower", sum(r[1] < r[0] for r in rows),
          "max onset increase", max(r[3]-r[2] for r in rows), flush=True)
    assert means[1] < .85*means[0] and means[3] < means[2]


def check(output, root):
    score = descent()
    (output/"fall.ostf").write_bytes(score)
    for name in ("extended", "compact"):
        cmd = command(name, True)+["--nasal-register"]
        policy = mapping(cmd)[1] if name == "compact" else None

        def save(source, label, prior=None):
            return run(source, root/label, FULL, routes={"voice.lead": cmd}, strict=True,
                       mix=True, ipa_map=policy, reuse=root/prior if prior else None)

        reports = save(score, name, "extended" if name == "compact" else None)
        if name == "compact":
            assert [r["mode"] for r in reports] == ["full", "reused"]
            assert previous(root/name, 1)[1] == previous(root/"extended", 1)[1]
        job, pcm, states = previous(root/name, 0)
        caps = job["capabilities"]
        assert caps["upperNasalM"]
        old = dict(job, capabilities=dict(caps, upperNasalM=False))
        raw = base64.b64decode(render(old, old["capabilities"], PROFILES[name])["audio"])
        phases = source_phases(job, name, pcm)
        assert phases == source_phases(old, name, raw)
        origin = job["pcm"]["startFrame"]
        assert origin == 22600 and len(phases) == 46280
        for frame, target in ((40500, 79.65), (41850, 78.825), (43200, 78),
                              (44100, 77.75), (45450, 76.875), (46800, 76)):
            i = frame-origin
            pitch = 69+12*log2(((phases[i+1]-phases[i]) % 1)*48000/440)
            assert abs(pitch-target) < .005, (frame, pitch, target)
        x, y = samples(raw), samples(pcm)
        compare(output/f"{name}.wav", (x, y))
        for k, frame in ((6, 40500), (7, 43200), (8, 44100), (9, 46800)):
            assert states[k]["frame"] == frame
            tail = render(suffix(job, states[k], k), caps, PROFILES[name])
            assert tail["checkpoints"] == states[k:]
            assert base64.b64decode(tail["audio"]) == pcm[2*(frame-origin):]
            if k in (6, 8):
                a, b = [whole(z, frame-origin, frame-origin+2700) for z in (x, y)]
                print(name, frame, a, b, flush=True)
                assert b < (.8*a if k == 6 else a+.2)
        sweep(job, states, name)
        edit = descent(-55)
        modes = save(edit, name+"-edit", name)
        print(name, [r["mode"] for r in modes], flush=True)
        save(edit, name+"-fresh")
        assert [r["mode"] for r in modes] == ["partial", "reused"]
        assert previous(root/(name+"-edit"), 0)[1] != pcm
        assert previous(root/(name+"-edit"), 0) == previous(root/(name+"-fresh"), 0)
        assert (root/(name+"-edit")/"mix.wav").read_bytes() == (root/(name+"-fresh")/"mix.wav").read_bytes()


if __name__ == "__main__":
    output = Path(sys.argv[1])
    output.mkdir(parents=True, exist_ok=False)
    with TemporaryDirectory() as temp:
        check(output, Path(temp))
