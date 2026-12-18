"""Check the last six milliseconds of s without changing the vowel or resume state."""
import base64
from copy import deepcopy
import json
import math
from pathlib import Path
import sys
import tempfile

from check_brief_slide import short_phrase
from check_join import rms
from check_mixed_curve import SUPPORT
from check_palatal_flow import compare, samples
from check_voice_choices import encode
from continuous import PROFILES, render
from mixed_entries import BASE, FULL, OPTIONS
from negotiate import run
from reuse import previous


def db(x, end):
    return 20*math.log10(rms(x[end-48:end])/32768)


def probe(job, profile, i, ms, midi):
    part = deepcopy(job)
    left, right = part["phonemes"][i:i+2]
    part["phonemes"] = [left, right]
    cut = right["startFrame"]
    right["endFrame"] = cut+48*ms
    note = next(n for n in part["notes"] if n["id"] == right["resolvedNoteId"])
    note.update(midi=midi, endFrame=right["endFrame"])
    offset = cut-left["startFrame"]
    part["pcm"].update(startFrame=left["startFrame"], frameCount=offset+ms*48)

    def pair():
        def audio(enabled):
            caps = dict(job["capabilities"], sRelease=enabled)
            return samples(base64.b64decode(render(part, caps, profile)["audio"]))
        return audio(False), audio(True)

    a, b = pair()
    assert a[:offset-288] == b[:offset-288] and a[offset:] == b[offset:]
    assert db(b, offset)-db(a, offset) > 10
    assert abs(db(b, offset)-db(b, offset+48)) < 6
    right["startFrame"] += 1
    x, y = pair()
    assert x == y
    return dict(ms=ms, midi=midi, before=db(a, offset), after=db(b, offset), vowel=db(b, offset+48))


def check(root):
    data = short_phrase()
    (root / "su.ostf").write_bytes(data)
    results = {}
    for name in ("extended", "compact-wide"):
        cmd = BASE+[name]+OPTIONS+SUPPORT+["--vowel-blend", "--syllable-slide", "--s-release"]
        def save(label, source=data, prior=None):
            return run(source, root / label, FULL+SUPPORT, routes={"voice.lead": cmd},
                       strict=True, mix=True, reuse=root / prior if prior else None)

        save(name, prior="extended" if name != "extended" else None)
        job, pcm, states = previous(root / name, 0)
        assert previous(root / name, 1)[1] == previous(root / "extended", 1)[1]
        profile = PROFILES[name]
        caps = job["capabilities"]
        old = deepcopy(caps)
        assert old.pop("sRelease")
        assert old.pop("sReleaseBalance")
        old["engineId"] = old["engineId"].replace("-srelease2-", "-")
        old["timing"]["lookaheadFrames"] -= 432
        reply = render(job, old, profile)
        assert reply["checkpoints"] == states
        x, y = samples(base64.b64decode(reply["audio"])), samples(pcm)
        compare(root / (name+"-ab.wav"), (x, y))
        origin = job["pcm"]["startFrame"]
        rows = results[name] = []
        cursor = 0
        for i in (0, 3):
            end = states[i+1]["frame"]-origin
            assert x[cursor:end-288] == y[cursor:end-288]
            assert x[end-1] == y[end-1]
            assert db(y, end)-db(x, end) > 10
            assert abs(db(y, end)-db(y, end+48)) < 6
            print(name, i, db(x, end), db(y, end), db(y, end+48), flush=True)
            probes = [probe(job, profile, i, ms, midi) for ms, midi in ((20, 60), (40, 69), (75, 81))]
            rows.append(dict(frame=end+origin, before=db(x, end), after=db(y, end),
                             vowel=db(y, end+48), probes=probes))
            cursor = end
        assert x[cursor:] == y[cursor:]
        for i in (1, 3, 4):
            start = states[i]["frame"]
            offset = start-origin
            shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
            reply = render(part, caps, profile)
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[i:]
        score = json.loads(data)
        score["tracks"][0]["clips"][0]["notes"][2]["pitch"] -= 1
        edited = encode(score)
        modes = save(name+"-partial", edited, name)
        assert [r["mode"] for r in modes] == ["partial", "reused"]
        save(name+"-fresh", edited)
        assert previous(root / (name+"-partial"), 0) == previous(root / (name+"-fresh"), 0)
        assert (root / (name+"-partial/mix.wav")).read_bytes() == (root / (name+"-fresh/mix.wav")).read_bytes()
    (root / "measurements.json").write_bytes(encode(results))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        check(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            check(Path(folder))
