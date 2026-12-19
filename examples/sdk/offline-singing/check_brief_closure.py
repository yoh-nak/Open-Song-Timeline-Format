"""Check short vowels before an early /m/ or /n/ in mixed lyrics."""
import base64
from copy import deepcopy
import json
from math import dist
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_front_join import span
from check_mixed_nasal import FULL, command, phrase
from check_nasal_flow import verify_edits
from check_nasal_support import source_phases
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_voice_choices import encode
from check_vowel_core import spectrum
from continuous import PROFILES, render
from mixed_entries import mapping
from negotiate import run
from reuse import previous


def brief():
    song = json.loads(phrase())
    events = song["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    for i in (4, 6, 8):
        events[i-1]["duration"] -= 50
        events[i]["start"] -= 50
        events[i]["duration"] += 50
    return encode(song)


def measure(job, states, name):
    caps = job["capabilities"]
    profile = PROFILES[name]
    rows = []
    for i in (3, 5, 7):
        hz = 440*2**((job["notes"][i//2]["midi"]-69)/12)
        for ticks in (24, 30, 40, 60, 80):
            part = deepcopy(suffix(job, states[i-1], i-1))
            vowel, nasal, following = part["phonemes"][1:4]
            width = 30*ticks
            vowel["endFrame"] = nasal["startFrame"] = vowel["startFrame"]+width
            part["phonemes"] = part["phonemes"][:4]
            offset = vowel["startFrame"]-part["pcm"]["startFrame"]
            part["pcm"]["frameCount"] = following["endFrame"]-part["pcm"]["startFrame"]
            a, b = [samples(base64.b64decode(render(part, c, profile)["audio"]))
                    for c in (dict(caps, briefNasalClosure=False), caps)]
            if ticks == 80:
                assert a == b
                continue
            assert a[:offset+width//2] == b[:offset+width//2]
            delta = dist(spectrum(a[offset:], hz, width), spectrum(b[offset:], hz, width))
            rows.append((span(a, offset+width), span(b, offset+width), delta))
    means = [sum(col)/len(rows) for col in zip(*rows)]
    print(name, means, "improved", sum(b < a for a, b, _ in rows),
          "max increase", max(b-a for a, b, _ in rows),
          "max distance", max(d for _, _, d in rows), flush=True)
    assert means[1] < means[0] and all(d < .02 for _, _, d in rows)


def check(output, root):
    data = brief()
    (output/"brief.ostf").write_bytes(data)

    def save(label, name, source=data, prior=None):
        cmd = command(name, True)
        policy = mapping(cmd)[1] if name == "compact" else None
        return run(source, root/label, FULL, routes={"voice.lead": cmd}, strict=True,
                   mix=True, ipa_map=policy, reuse=root/prior if prior else None)

    for name, label in (("extended", "after"), ("compact", "small")):
        reports = save(label, name, prior="after" if name == "compact" else None)
        job, pcm, states = previous(root/label, 0)
        caps = job["capabilities"]
        assert caps["briefNasalClosure"]
        if name == "compact":
            assert [r["mode"] for r in reports] == ["full", "reused"]
            assert previous(root/label, 1)[1] == previous(root/"after", 1)[1]
            assert [(d["source"], d["requested"]) for d in reports[0]["ipaDecisions"]
                    if d["action"] == "approximation"] == [("ɯ", "u"), ("y", "i"), ("ɛ", "e")]
        old = dict(job, capabilities=dict(caps, briefNasalClosure=False))
        raw = base64.b64decode(render(old, old["capabilities"], PROFILES[name])["audio"])
        assert source_phases(old, name, raw) == source_phases(job, name, pcm)
        before, after = samples(raw), samples(pcm)
        origin = job["pcm"]["startFrame"]
        assert origin == 22600 and job["pcm"]["frameCount"] == 45800
        assert len(before) == len(after) == 45800+caps["timing"]["tailFrames"] == 46280
        compare(output/f"{name}.wav", (before, after))
        for k, frame in zip((4, 6, 8), (36900, 40500, 44100), strict=True):
            assert states[k]["frame"] == frame == job["notes"][k//2]["startFrame"]-2700
            edge = frame-origin
            print(name, k, span(before, edge), span(after, edge), flush=True)
            if k != 8:
                assert span(after, edge) < span(before, edge)
            tail = render(suffix(job, states[k], k), caps, PROFILES[name])
            assert base64.b64decode(tail["audio"]) == pcm[2*edge:]
            assert tail["checkpoints"] == states[k:]
        measure(job, states, name)
    verify_edits(root, data, save)


if __name__ == "__main__":
    output = Path(sys.argv[1])
    output.mkdir(parents=True, exist_ok=False)
    with TemporaryDirectory() as temp:
        check(output, Path(temp))
