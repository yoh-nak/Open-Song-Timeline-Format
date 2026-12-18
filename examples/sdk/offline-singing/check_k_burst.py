"""Keep the /k/ release audible while moderating a burst above the air."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import struct
import sys
import tempfile

from blind_phrase import encode, song, take
from check_blind_phrase import check_pack
from check_blind_turn import check_page
from check_brief_entry import CASES, prepare, sing
from check_long_breath import db
from check_palatal_flow import samples
from check_release_bridge import dip
from check_stop_ending import suffix
from continuous import PROFILES, _balance_k_burst, render
from reuse import previous


def measure(x, end):
    start = end-1440
    return dict(contrast=db(x, start, 144)-db(x, start+288, 576),
                release=db(x, start, 1440), attack=db(x, start, 144),
                middle=db(x, start+288, 576), dip=dip(x[start:end]))


def probes(job, states, name):
    part = deepcopy(suffix(job, states[21], 21))
    part["phonemes"] = part["phonemes"][:2]
    part["pcm"]["frameCount"] = 7200

    def pair(p):
        replies = [render(p, dict(job["capabilities"], kBurstBalance=flag), PROFILES[name])
                   for flag in (False, True)]
        assert replies[0]["checkpoints"] == replies[1]["checkpoints"]
        return [samples(base64.b64decode(r["audio"])) for r in replies]

    for guard in ("short", "gap", "end", "namespace", "other_namespace", "t", "p"):
        p = deepcopy(part)
        k, vowel = p["phonemes"]
        if guard == "short":
            k["startFrame"] += 960
        elif guard == "gap":
            vowel["startFrame"] += 48
        elif guard == "end":
            p["phonemes"] = [k]
            p["pcm"]["frameCount"] = 2880
        elif guard == "namespace":
            k["namespace"] = "private"
        elif guard == "other_namespace":
            vowel["namespace"] = "private"
        else:
            k["symbol"] = guard
        x,y = pair(p)
        assert x == y, guard
    rows = {}
    for symbol in "aiueo":
        part["phonemes"][1]["symbol"] = symbol
        x,y = pair(part)
        assert x[:1441] == y[:1441] and x[2640:] == y[2640:]
        a,b = [measure(z, 2880) for z in (x,y)]
        if a["contrast"] <= 8:
            assert x == y
        else:
            assert b["contrast"] <= a["contrast"]+.001
            assert b["middle"] >= a["middle"]-.001
        assert b["dip"] < a["dip"]
        assert abs(b["release"]-a["release"]) < .15
        rows[symbol] = [a,b]
    return rows


def verify(root):
    check_pack(root)
    check_page(root, CASES)
    assert (root / "short.ostf").read_bytes() == song()
    for length, peak, air in ((960, 15000, 1500), (1440, 12000, 0), (1440, 3000, 2000)):
        raw = struct.pack("<h", peak)*240+struct.pack("<h", air)*(length-240)
        data = bytearray(raw)
        _balance_k_burst(data, length, length)
        assert data == raw
    metrics = {}
    for name, part in CASES:
        singer = "extended" if part == "lower" else name
        paths = [root / f"{singer}-{mode}" for mode in ("base", "revised")]
        x,y = [take(p, part) for p in paths]
        a,b = [measure(z, 129600) for z in (x,y)]
        assert 6 < b["contrast"] < a["contrast"]-1
        assert b["dip"] < a["dip"] and b["middle"] > a["middle"]
        assert abs(b["release"]-a["release"]) < (.25 if part == "duet" else .001)
        assert x[:128161] == y[:128161] and x[129360:] == y[129360:]
        entry = metrics[name+"-"+part] = dict(release=[a,b])
        if part == "duet":
            continue
        i = int(part == "lower")
        old, _, before = previous(paths[0], i)
        job, pcm, states = previous(paths[1], i)
        assert before == states
        for key in ("sourceSha256", "notes", "units", "phonemes", "pitchCurves", "tempos", "pcm"):
            assert job[key] == old[key]
        assert job["capabilities"]["timing"] == old["capabilities"]["timing"]
        assert job["capabilities"]["engineId"] != old["capabilities"]["engineId"]
        stop, vowel = job["phonemes"][21:23]
        assert stop["symbol"] == "k" and vowel["symbol"] == "a"
        assert stop["startFrame"] == 150720 and stop["endFrame"] == vowel["startFrame"] == 153600
        assert job["pcm"]["startFrame"] == 24000
        for k in (21, 22):
            result = render(suffix(job, states[k], k), job["capabilities"], PROFILES[name])
            offset = states[k]["frame"]-job["pcm"]["startFrame"]
            assert base64.b64decode(result["audio"]) == pcm[2*offset:]
            assert result["checkpoints"] == states[k:]
        entry["probes"] = probes(job, states, name)
        print(name, flush=True)
    edited = json.loads(song())
    edited["tracks"][0]["clips"][0]["notes"][13]["pitch"] += 1
    data = encode(edited)
    modes = sing(data, root / "partial", "extended", True, root / "extended-revised", trial="--k-burst-balance")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    sing(data, root / "fresh", "extended", True, trial="--k-burst-balance")
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        dest = Path(sys.argv[1])
        dest.mkdir(parents=True, exist_ok=False)
        prepare(dest, trial="--k-burst-balance")
        verify(dest)
    else:
        with tempfile.TemporaryDirectory() as folder:
            prepare(Path(folder), 731, trial="--k-burst-balance")
            verify(Path(folder))
