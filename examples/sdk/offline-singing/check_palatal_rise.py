"""Compare the first voiced cycles after palatal friction in a bilingual duet."""
import base64
from copy import deepcopy
import json
import math
from pathlib import Path
import sys
import tempfile

from blind_phrase import encode, take
from check_carry_arrival import sing, turn
from check_falling_carry import NAMES
from check_mixed_entries import frequency
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from continuous import PROFILES, render
from reuse import previous


def phrase():
    score = json.loads(turn())
    notes = score["tracks"][0]["clips"][0]["notes"]
    notes[2]["pitch"], notes[3]["pitch"] = 60, 67
    return encode(score)


def prepare(root):
    data = phrase()
    (root / "opening.ostf").write_bytes(data)
    prior = None
    for name in NAMES:
        dirs = [root / (name+"-"+mode) for mode in ("before", "after")]
        for dest, enabled in zip(dirs, (False, True)):
            reports = sing(data, dest, name, True, prior, rise=enabled)
            if prior:
                assert [r["mode"] for r in reports] == ["full", "reused"]
                assert previous(dest, 1) == previous(prior, 1)
            prior = dest
        for part in ("lead", "duet"):
            compare(root / f"{name}-{part}-ab.wav", [take(d, part) for d in dirs])
        print(name, flush=True)


def measure(x, edge):
    def db(t):
        a = edge+t*48-240
        power = sum(v*v*(1-math.cos(math.tau*k/480)) for k, v in enumerate(x[a:a+480]))
        return 10*math.log10(power/480/32768**2)
    early = [db(t) for t in range(10, 26)]
    body = [db(t) for t in range(37, 51)]
    return dict(peakDb=max(early), bodyDb=sum(body)/len(body),
                excessDb=max(early)-sum(body)/len(body), fallDb=max(early)-min(db(t) for t in range(25, 41)))


def sweep(job, states, name):
    # Resume at the vowel using the actual palatal and aspiration state.
    part = deepcopy(suffix(job, states[3], 3))
    part["phonemes"] = part["phonemes"][:2]
    part["pcm"]["frameCount"] = 12000

    def pair(probe):
        def audio(enabled):
            reply = render(probe, dict(job["capabilities"], palatalRise=enabled), PROFILES[name])
            return samples(base64.b64decode(reply["audio"]))
        return audio(False), audio(True)

    rows = []
    for midi in (55, 58, 60, 62, 64, 65, 67, 69, 72, 76, 79):
        part["notes"][2]["midi"] = midi
        x, y = pair(part)
        assert x[1536:] == y[1536:]
        assert all(abs(b) <= abs(a) for a, b in zip(x[:1536], y[:1536]))
        if midi >= 69:
            assert x == y
        a, b = measure(x, 0), measure(y, 0)
        if x != y:
            assert b["excessDb"] < a["excessDb"]
        rows.append(dict(midi=midi, changed=x != y, before=a, after=b))
    part["notes"][2]["midi"] = 60
    for guard in ("short", "curve", "namespace", "other"):
        p = deepcopy(part)
        e = p["phonemes"][0]
        if guard == "short":
            e["endFrame"] = e["startFrame"]+4800
            p["phonemes"] = [e]
            p["pcm"]["frameCount"] = 4800
        elif guard == "curve":
            p["pitchCurves"].append(dict(p["pitchCurves"][0], targetNoteId=e["resolvedNoteId"],
                                          points=[dict(frame=e["startFrame"], value=10)]))
        elif guard == "namespace":
            e["namespace"] = "private"
        else:
            e["symbol"] = "a"
        x, y = pair(p)
        assert x == y, guard
    return rows


def verify(root):
    metrics = {}
    for name in NAMES:
        old, raw, prior = previous(root / (name+"-before"), 0)
        job, pcm, states = previous(root / (name+"-after"), 0)
        for key in ("sourceSha256", "notes", "units", "phonemes", "pitchCurves", "tempos", "pcm"):
            assert job[key] == old[key]
        assert old["capabilities"]["timing"] == job["capabilities"]["timing"]
        assert old["capabilities"]["engineId"] != job["capabilities"]["engineId"]
        assert [e["startFrame"] for e in job["phonemes"][2:6]] == [33600, 36000, 42000, 48000]
        edge = 36000-job["pcm"]["startFrame"]
        x, y = samples(raw), samples(pcm)
        assert x[:edge] == y[:edge] and x[edge+1536:] == y[edge+1536:]
        assert prior == states and max(map(abs, y)) < 32767
        rows = [measure(z, edge) for z in (x, y)]
        for z, row in zip((x, y), rows):
            row["hz"] = frequency(z, edge+12*48, 440*2**(-9/12))
            assert abs(row["hz"]-261.626) < .5
        assert 0 < rows[1]["excessDb"] < 1 < rows[0]["excessDb"]
        assert rows[1]["fallDb"] < 1.2 < rows[0]["fallDb"]
        for k in (2, 3):
            reply = render(suffix(job, states[k], k), job["capabilities"], PROFILES[name])
            offset = states[k]["frame"]-job["pcm"]["startFrame"]
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[k:]
        metrics[name] = dict(onset=rows, sweep=sweep(job, states, name))
        print(name, flush=True)
    edited = json.loads(phrase())
    edited["tracks"][0]["clips"][0]["notes"][16]["pitch"] += 1
    data = encode(edited)
    modes = sing(data, root / "partial", "extended", True, root / "extended-after", rise=True)
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    sing(data, root / "fresh", "extended", True, rise=True)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        prepare(folder)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            prepare(Path(folder))
            verify(Path(folder))
