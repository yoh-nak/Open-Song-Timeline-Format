"""Check rapid p and t releases without changing bursts, vowels or pitch."""
import base64
import json
import math
from pathlib import Path
import struct
import sys
import tempfile

from check_alveolar_t import high_share
from check_join import rms
from check_legato import matched
from check_quick_voicing import compare, shadow
from check_unrounded_ku import singer
from check_voice_choices import encode
from continuous import P_RELEASE, PROFILES, T_RELEASE, render
from negotiate import run
from reuse import previous


def flutter():
    score = json.loads(shadow())
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "ぱたぱたと"
    for unit, text, kana, ipa in zip(score["lyrics"]["units"], "ぱたぱたと", "パタパタト",
                                     ("pa", "ta", "pa", "ta", "to"), strict=True):
        unit.update(text=text, pronunciation=kana)
        unit["phonetics"][0]["symbols"] = list(ipa)
    for i, track in enumerate(score["tracks"]):
        clip = track["clips"][0]
        clip["notes"][2]["pitch"] = clip["notes"][1]["pitch"]
        events = clip["vocalPerformances"][0]["phonemeEvents"]
        for event, symbol in zip(events, "patapatato" if not i else "aaaao", strict=True):
            event["symbol"] = symbol
    return encode(score)


def dip(x):
    # Compare the weakest interior 5 ms window with the quieter endpoint.
    floor = min(rms(x[:240]), rms(x[-240:]))
    middle = min(rms(x[i:i+240]) for i in range(240, len(x)-479, 48))
    return max(0., 20*math.log10(floor/middle))


def paired(job, profile, phone, width=4000, gap=0):
    # Identical clock, seed and following vowel for both places of articulation.
    stop, vowel = job["phonemes"][4:6]
    edge = vowel["startFrame"]
    phones = [dict(stop, symbol=phone, startFrame=edge-width-gap, endFrame=edge-gap), vowel]
    shape = dict(job["pcm"], startFrame=edge-width-gap, frameCount=width+gap+2000)
    result = render(dict(job, phonemes=phones, pcm=shape), job["capabilities"], profile)
    raw = base64.b64decode(result["audio"])
    return struct.unpack(f"<{len(raw)//2}h", raw)


def verify(root):
    data = flutter()
    (root / "flutter.ostf").write_bytes(data)
    fixed = singer("extended")

    def save(label, engine, prior=None, source=data):
        return run(source, root / label, fixed, routes={"voice.lead": engine}, strict=True,
                   mix=True, reuse=root / prior if prior else None)

    metrics = {}
    for name in ("extended", "compact-wide"):
        profile = PROFILES[name]
        cmd = singer(name)+["--alveolar-t", "--bilabial-p", "--quick-voicing", "--air-level"]
        old = name+"-before"
        save(old, cmd)
        cmd.append("--release-bridge")
        modes = save(name, cmd, old)
        assert [r["mode"] for r in modes] == ["full", "reused"]
        a, b = matched(root, (old, name)).values()
        job, pcm, states = previous(root / name, 0)
        control, _, prior = previous(root / old, 0)
        assert states == prior and previous(root / name, 1) == previous(root / old, 1)
        for key in ("sourceSha256", "units", "phonemes", "notes", "pitchCurves", "tempos", "pcm"):
            assert job[key] == control[key]
        origin = job["pcm"]["startFrame"]
        compare(root, old, name, origin)
        cursor = 0
        values = []
        for i in range(0, 10, 2):
            stop, vowel = job["phonemes"][i:i+2]
            assert stop["endFrame"] == vowel["startFrame"]
            span = min(P_RELEASE if stop["symbol"] == "p" else T_RELEASE,
                       (stop["endFrame"]-stop["startFrame"])//2)
            end = stop["endFrame"]-origin
            start = end-span
            assert a[cursor:start+240] == b[cursor:start+240]
            cursor = end-240
            assert all(abs(u) <= abs(v) <= 1.413*abs(u)+1 for u, v in zip(a[start:end], b[start:end]))
            row = [dip(x[start:end]) for x in (a, b)]
            assert row[1] <= row[0]+.001
            values.append(row)
        assert a[cursor:] == b[cursor:] and max(map(abs, b)) < 32767
        shares = {}
        for phone, span in (("t", T_RELEASE), ("p", P_RELEASE)):
            x, y = (paired(j, profile, phone) for j in (control, job))
            offset = 4000-span
            assert x[:offset+240] == y[:offset+240] and x[3760:] == y[3760:]
            shares[phone] = high_share(y[offset:offset+240])
            for width, gap in ((1000, 0), (4000, 1)):
                assert paired(control, profile, phone, width, gap) == paired(job, profile, phone, width, gap)
        print(name, values, shares, flush=True)
        assert shares["t"] > .6 and shares["p"] < .1
        assert sum(row[1] for row in values) < sum(row[0] for row in values)
        metrics[name] = dict(dips=values, highShare=shares)
        for i in (4, 5, 6):
            frame = states[i]["frame"]
            split = frame-origin
            shape = dict(job["pcm"], startFrame=frame, frameCount=job["pcm"]["frameCount"]-split)
            part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
            result = render(part, job["capabilities"], profile)
            assert base64.b64decode(result["audio"]) == pcm[2*split:]
            assert result["checkpoints"] == states[i:]
    edited = json.loads(data)
    edited["tracks"][0]["clips"][0]["notes"][3]["pitch"] += 2
    changed = encode(edited)
    modes = save("partial", cmd, name, changed)
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", cmd, source=changed)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))
    print("Verified release dips, place contrast, short and gapped controls, resumes and partial mix")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
