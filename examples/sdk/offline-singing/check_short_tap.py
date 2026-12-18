"""Sing さらさらと with a rising and falling /ɾ/ before the note."""
import base64
import json
import math
from pathlib import Path
import sys
import tempfile

from check_join import rms
from check_palatal_flow import compare, samples
from check_quick_voicing import shadow
from check_tap_smooth import CARRY, SMOOTH
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous


def stream(texts="さらさらと", readings="サラサラト", phones=("sa", "ɾa", "sa", "ɾa", "to"),
           lead=(56, 24, 48, 32, 48, 0)):
    song = json.loads(shadow())
    lyrics = song["lyrics"]
    song["song"]["title"] = lyrics["phrases"][0]["text"] = texts
    for unit, text, reading, ipa in zip(lyrics["units"], texts, readings, phones, strict=True):
        unit.update(text=text, pronunciation=reading,
                    phonetics=[dict(alphabet="ipa", language="ja", symbols=list(ipa))])
    for index, track in enumerate(song["tracks"]):
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        perf["pitchCurves"] = []
        vowels = perf["phonemeEvents"][1::2] if not index else perf["phonemeEvents"]
        events = perf["phonemeEvents"] = []
        advances = lead if not index else (0,)*6
        for i, (note, vowel, ipa, midi) in enumerate(zip(clip["notes"], vowels, phones,
                                                         (64, 69, 69, 64, 62), strict=True)):
            at = (0, 480, 600, 720, 840)[i]
            note.update(pitch=midi-index*12)
            if advances[i]:
                events.append(dict(vowel, id=f"attack.{i}", symbol=ipa[0],
                                   start=at-advances[i], duration=advances[i]))
            events.append(dict(vowel, symbol=ipa[1], start=at, duration=note["duration"]-advances[i+1]))
    return encode(song)


def contour(x, start, stop):
    # Normalized autocorrelation in an 8 ms window centered on each probe.
    def estimate(center):
        def score(lag):
            left = center-192-lag//2
            a, b = x[left:left+384], x[left+lag:left+lag+384]
            return sum(p*q for p, q in zip(a, b))/(384*rms(a)*rms(b))
        lag = max(range(98, 162), key=score)
        return round(69+12*math.log2(48000/(440*lag)), 2)
    return [estimate(start+round(t*(stop-start))) for t in (-.4, .1, .3, .5, .7, .9, 1.4)]


def verify(root):
    data = stream()
    (root / "stream.ostf").write_bytes(data)
    def save(label, cmd, source=data, prior=None):
        return run(source, root / label, SMOOTH, routes={"voice.lead": cmd}, strict=True, mix=True,
                   reuse=root / prior if prior else None)
    save("before", CARRY)
    modes = save("after", SMOOTH, prior="before")
    assert [r["mode"] for r in modes] == ["full", "reused"]
    old, raw, _ = previous(root / "before", 0)
    job, pcm, states = previous(root / "after", 0)
    assert previous(root / "before", 1)[1] == previous(root / "after", 1)[1]
    for key in ("sourceSha256", "units", "notes", "phonemes", "pitchCurves", "pcm", "tempos"):
        assert old[key] == job[key]
    origin = job["pcm"]["startFrame"]
    results = {}
    for name in ("extended", "compact-wide"):
        if name == "extended":
            x, y = samples(raw), samples(pcm)
        else:
            def switch(cmd):
                return ["compact-wide" if arg == "extended" else arg for arg in cmd]
            save("wide-control", switch(CARRY))
            save("wide", switch(SMOOTH), prior="after")
            x, y = [samples(previous(root / label, 0)[1]) for label in ("wide-control", "wide")]
            assert previous(root / "after", 1)[1] == previous(root / "wide", 1)[1]
        compare(root / (name+"-ab.wav"), (x, y))
        results[name] = []
        for i, left, right in ((2, 64, 69), (6, 69, 64)):
            tap = job["phonemes"][i]
            a, b = tap["startFrame"]-origin, tap["endFrame"]-origin
            before, after = contour(x, a, b), contour(y, a, b)
            print(name, i, before, after, flush=True)
            assert abs(after[1]-left) < .5 and abs(before[1]-left) > 2
            assert abs(after[-1]-right) < .25
            assert min(left, right)+1 < after[3] < max(left, right)-1
            mid = (a+b)//2
            contact = rms(y[mid-120:mid+120])/rms(y[b+480:b+960])
            assert .10 < contact < .55
            results[name].append(dict(frames=b-a, before=before, after=after, contactRatio=contact))
    for i in (2, 3, 6, 7):
        start = states[i]["frame"]
        offset = start-origin
        shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-offset)
        part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
        reply = render(part, job["capabilities"], PROFILES["extended"])
        assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
        assert reply["checkpoints"] == states[i:]
    changed = json.loads(data)
    changed["tracks"][0]["clips"][0]["notes"][3]["pitch"] += 2
    edited = encode(changed)
    modes = save("partial", SMOOTH, edited, "after")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", SMOOTH, edited)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(results))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
