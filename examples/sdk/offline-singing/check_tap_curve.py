"""Check authored cents on either side of two pre-note voiced taps."""
import base64
import json
from pathlib import Path
import sys
import tempfile

from check_join import rms
from check_palatal_flow import compare, samples
from check_short_tap import contour, stream
from check_tap_smooth import SMOOTH
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous


BENT = SMOOTH + ["--tap-curve"]


def bent(source=None, step_lead=32):
    song = json.loads(source or stream())
    clip = song["tracks"][0]["clips"][0]
    curves = clip["vocalPerformances"][0]["pitchCurves"]
    for i, (midi, offsets) in enumerate(((63, (0, 100)), (70, (-100, -100)),
                                         (70, (-100, 75)), (63, (100, 100)))):
        note = clip["notes"][i]
        note["pitch"] = midi
        start = note["start"]
        end = start+note["duration"]-(step_lead if i == 2 else 0)
        curves.append(dict(id=f"tap.{i}", targetNoteId=note["id"], unit="cents",
                           interpolation="step" if i == 2 else "linear",
                           points=[dict(at=start, value=offsets[0]), dict(at=end, value=offsets[1])]))
    return encode(song)


def verify(root, data=None, control=SMOOTH, candidate=BENT, nasal=False):
    data = data or bent()
    (root / "bent.ostf").write_bytes(data)
    def save(label, cmd, source=data, prior=None):
        return run(source, root / label, SMOOTH, routes={"voice.lead": cmd}, strict=True, mix=True,
                   reuse=root / prior if prior else None)
    save("before", control)
    modes = save("after", candidate, prior="before")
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
            save("wide-control", switch(control))
            save("wide", switch(candidate), prior="after")
            x, y = [samples(previous(root / label, 0)[1]) for label in ("wide-control", "wide")]
            assert previous(root / "after", 1)[1] == previous(root / "wide", 1)[1]
        compare(root / (name+"-ab.wav"), (x, y))
        results[name] = []
        for i, left, right in ((2, 63.775 if nasal else 64, 69), (6, 69, 64)):
            attack = job["phonemes"][i]
            a, b = attack["startFrame"]-origin, attack["endFrame"]-origin
            before, after = contour(x, a, b), contour(y, a, b)
            print(name, i, before, after, flush=True)
            assert abs(after[1]-left) < .5 and abs(before[1]-left) > 2
            assert abs(after[-1]-right) < .25
            assert min(left, right)+1 < after[3] < max(left, right)-1
            mid = (a+b)//2
            contact = rms(y[mid-120:mid+120])/rms(y[b+480:b+960])
            if nasal:
                assert (attack["symbol"], a+origin, b+origin) == {
                    2: ("m", 33300, 36000), 6: ("n", 45200, 48000)}[i]
                assert all((q-p)*(right-left) > 0 for p, q in zip(after[1:5], after[2:6]))
                assert abs(after[5]-right) < .4
            else:
                assert .10 < contact < .55
            results[name].append(dict(frames=b-a, before=before, after=after, contactRatio=contact))
    if nasal:
        # Removing the tap feature must not affect either preceding nasal.
        save("nasal-only", [arg for arg in candidate if arg != "--tap-curve"])
        solo = previous(root / "nasal-only", 0)[1]
        stop = 2*(states[7]["frame"]-origin)
        assert solo[:stop] == pcm[:stop]
    verify_edits(root, data, save, candidate)
    (root / "measurements.json").write_bytes(encode(results))


def verify_edits(root, data, save, candidate):
    job, pcm, states = previous(root / "after", 0)
    origin = job["pcm"]["startFrame"]
    for i in (2, 3, 6, 7):
        start = states[i]["frame"]
        offset = start-origin
        shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-offset)
        part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
        reply = render(part, job["capabilities"], PROFILES["extended"])
        assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
        assert reply["checkpoints"] == states[i:]
    # Move both receiving notes onto their sounding pitch. A zero curve
    # and an omitted curve must agree, including the preceding consonant.
    equivalent = json.loads(json.dumps(job))
    for i, delta in ((1, -1), (3, 1)):
        equivalent["notes"][i]["midi"] += delta
        for point in equivalent["pitchCurves"][i]["points"]:
            point["value"] -= 100*delta
    for curves in (equivalent["pitchCurves"], equivalent["pitchCurves"][::2]):
        reply = render(dict(equivalent, pitchCurves=curves), job["capabilities"], PROFILES["extended"])
        assert base64.b64decode(reply["audio"]) == pcm
    changed = json.loads(data)
    changed["tracks"][0]["clips"][0]["vocalPerformances"][0]["pitchCurves"][3]["points"][0]["value"] += 50
    edited = encode(changed)
    modes = save("partial", candidate, edited, "after")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    updated = previous(root / "partial", 0)[1]
    attack, vowel = [states[i]["frame"]-origin for i in (6, 7)]
    assert updated[:2*attack] == pcm[:2*attack]
    assert updated[2*attack:2*vowel] != pcm[2*attack:2*vowel]
    save("fresh", candidate, edited)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
