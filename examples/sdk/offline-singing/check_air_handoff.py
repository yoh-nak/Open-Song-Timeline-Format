"""Residual air at the onset of para. Keep the preceding /p/ and clock intact."""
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
from check_brief_entry import HANDOFF_CASES, prepare, sing
from check_long_breath import db
from check_palatal_flow import samples
from check_stop_ending import suffix
from continuous import PROFILES, _ease_air_handoff, render
from reuse import previous

TRIAL = "--air-handoff"


def measure(x, edge):
    levels = [db(x, edge+144*i, 144) for i in range(3)]
    return dict(levels=levels, dip=max(0., min(levels[0], levels[2])-levels[1]),
                vowel=db(x, edge, 5400))


def controls():
    for air, a, b, c in ((432, 4000, 1200, 8000), (576, 5000, 0, 8000),
                         (576, 8000, 7000, 5000), (576, 5000, 4500, 8000),
                         (576, 32767, 5000, 20000)):
        data = struct.pack("<432h", *([a]*144+[b]*144+[c]*144))
        new = bytearray(data)
        _ease_air_handoff(new, 0, air)
        assert new == data
    data = struct.pack("<432h", *([5000]*144+[1200]*144+[8000]*144))
    levels = []
    for air in (432, 468, 504, 540, 576):
        new = bytearray(data)
        _ease_air_handoff(new, 0, air)
        levels.append(db(samples(new), 144, 144))
        assert new[:144] == data[:144] and new[-144:] == data[-144:]
    assert levels == sorted(levels) and 2 < levels[-1]-levels[0] <= 2.51


def sweep(job, states, name, *, include_stop=False):
    # A fixed vowel checkpoint is a diagnostic control. For actual syllables
    # /p/ needs the new vowel target and the new note before the burst.
    index = 23 if include_stop else 24
    part = deepcopy(suffix(job, states[index], index))
    # Preserve the following phrase through the declared lookahead for the
    # full vowel. Cutting at /u/ can trigger the phrase-ending envelope.
    if not include_stop:
        part["phonemes"] = part["phonemes"][:1]
        part["pcm"]["frameCount"] = 5400
    vowel = part["phonemes"][24-index]
    edge = vowel["startFrame"]-part["pcm"]["startFrame"]
    note = next(n for n in part["notes"] if n["id"] == vowel["resolvedNoteId"])

    def pair(p):
        replies = [render(p, dict(job["capabilities"], airHandoff=en), PROFILES[name])
                   for en in (False, True)]
        assert replies[0]["checkpoints"] == replies[1]["checkpoints"]
        return [samples(base64.b64decode(r["audio"])) for r in replies]

    for guard in ("curve", "namespace"):
        p = deepcopy(part)
        if guard == "curve":
            p["pitchCurves"].append(dict(p["pitchCurves"][0], targetNoteId=note["id"],
                                          points=[dict(frame=vowel["startFrame"], value=10)]))
        else:
            p["phonemes"][24-index]["namespace"] = "private"
        x, y = pair(p)
        assert x == y
    rows = []
    for midi in (55, 60, 65, 69, 76):
        note["midi"] = midi
        for symbol in "aiueo":
            vowel["symbol"] = symbol
            x, y = pair(part)
            first, second = measure(x, edge), measure(y, edge)
            assert x[:edge+72] == y[:edge+72] and x[edge+360:edge+5400] == y[edge+360:edge+5400]
            if first["dip"] <= 1:
                assert x[:edge+5400] == y[:edge+5400]
            assert second["dip"] <= first["dip"]+.001
            assert max(map(abs, y)) < 32767
            rows.append(dict(midi=midi, symbol=symbol, before=first, after=second, changed=x[:edge+5400]!=y[:edge+5400]))
    return rows


def verify(root):
    controls()
    check_pack(root, HANDOFF_CASES)
    check_page(root, HANDOFF_CASES)
    assert (root / "short.ostf").read_bytes() == song()
    metrics = {}
    for name, part in HANDOFF_CASES:
        paths = [root / f"{name}-{mode}" for mode in ("base", "revised")]
        x, y = [take(p, part) for p in paths]
        edge = 160800-24000
        assert x[:edge+72] == y[:edge+72] and x[edge+360:] == y[edge+360:]
        a, b = [measure(z, edge) for z in (x,y)]
        assert abs(b["vowel"]-a["vowel"]) < .01
        entry = metrics[name+"-"+part] = dict(onset=[a,b])
        if part == "duet":
            continue
        assert b["dip"] < 1 < 2 < a["dip"]
        for i in (0, 1):
            old, raw, prior = previous(paths[0], i)
            job, pcm, states = previous(paths[1], i)
            assert states == prior
            for key in ("sourceSha256", "notes", "units", "phonemes", "pitchCurves", "tempos", "pcm"):
                assert job[key] == old[key]
            assert job["capabilities"]["timing"] == old["capabilities"]["timing"]
            assert job["capabilities"]["engineId"] != old["capabilities"]["engineId"]
            assert job["pcm"]["startFrame"] == 24000
            stop, vowel = job["phonemes"][23:25]
            assert stop["symbol"] == "p" and vowel["symbol"] == "a"
            assert stop["startFrame"] == 157920 and stop["endFrame"] == vowel["startFrame"] == 160800
            if i:
                assert raw == pcm
                if name == "compact":
                    continue
            profile = "compact-wide" if i else name
            for k in (23,24):
                reply = render(suffix(job, states[k], k), job["capabilities"], PROFILES[profile])
                offset = states[k]["frame"]-job["pcm"]["startFrame"]
                assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
                assert reply["checkpoints"] == states[k:]
            metrics[profile+"-sweep"] = sweep(job, states, profile)
            print(profile, flush=True)
    edited = json.loads(song())
    edited["tracks"][0]["clips"][0]["notes"][14]["pitch"] += 1
    data = encode(edited)
    modes = sing(data, root / "partial", "extended", True, root / "extended-revised", trial=TRIAL)
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    sing(data, root / "fresh", "extended", True, trial=TRIAL)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        dest = Path(sys.argv[1])
        dest.mkdir(parents=True, exist_ok=False)
        prepare(dest, trial=TRIAL)
        verify(dest)
    else:
        with tempfile.TemporaryDirectory() as folder:
            prepare(Path(folder), 731, trial=TRIAL)
            verify(Path(folder))
