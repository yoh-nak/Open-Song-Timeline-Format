"""Measure t burst and airflow without changing closure, pitch or vowel PCM."""
import base64
from pathlib import Path
import struct
import sys
import tempfile
import wave

from check_blue_sky import matched_mix
from check_linked_palatal import band
from check_long_breath import db
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from continuous import PROFILES, _balance_t_burst, render
from negotiate import run
from reuse import previous
from wind_song import connected_singer, encode, lead_choices, sing, supported_lead, wind, wind_sustains


def controls():
    # Direct PCM controls for weak air, steady releases and borderline gates.
    def shape(n, initial, air):
        values = [initial]*192+[air]*(n-192)
        data = bytearray(struct.pack(f"<{n}h", *values))
        _balance_t_burst(data, n, n)
        return tuple(values), samples(data)

    for n, first, body in ((1056, 12000, 0), (1056, 9000, 6000), (960, 12000, 2000)):
        x, y = shape(n, first, body)
        assert x == y
    drops = []
    for n in (961, 984, 1008, 1032, 1056):
        x, y = shape(n, 12000, 2000)
        drops.append(db(x, 0, 96)-db(y, 0, 96))
        assert x[-96:] == y[-96:]
        assert max(map(abs, y)) <= 12000
    assert drops == sorted(drops) and drops[0] < .01 and 1.5 < drops[-1] < 2.01


def mix_levels(root):
    rows = []
    for label in ("before", "after"):
        with wave.open(str(root / label / "mix.wav"), "rb") as f:
            x = samples(f.readframes(f.getnframes()))
        assert max(map(abs, x)) < 32767
        at = 48000-21600-1056
        rows.append(dict(contrastDb=db(x, at, 96)-db(x, at+240, 528),
                         bandDb=band(x, at)-band(x, at+480), totalDbfs=db(x, at, 1056)))
    a, b = rows
    assert a["contrastDb"]-b["contrastDb"] > 1
    assert 0 < a["bandDb"]-b["bandDb"] < 2 and b["bandDb"] > 10
    assert abs(a["totalDbfs"]-b["totalDbfs"]) < .25
    return rows


def verify(root):
    controls()
    source = wind()
    (root / "wind.ostf").write_bytes(source)
    flags = wind_sustains(source)
    lead = supported_lead("extended")+["--nasal-slide"]+flags["voice.lead"]
    lower = connected_singer("compact-wide")+flags["voice.lower"]+["--low-carry"]
    for cmd in (lead, lower):
        cmd.remove("--t-burst-balance")
    run(source, root / "before", lower, routes={"voice.lead": lead},
        voice_choices={"voice.lead": lead_choices(source)}, strict=True, mix=True)
    modes = sing(source, root / "after", "extended", root / "before", sustain=True)
    assert [m["mode"] for m in modes] == ["full", "full"]
    matched_mix(root)
    metrics = {"duet": mix_levels(root)}
    for i, name in enumerate(("extended", "compact-wide")):
        old, raw, baseline = previous(root / "before", i)
        job, pcm, states = previous(root / "after", i)
        for key in ("sourceSha256", "notes", "units", "phonemes", "pitchCurves", "tempos", "pcm"):
            assert old[key] == job[key]
        assert states == baseline
        x, y = samples(raw), samples(pcm)
        compare(root / (name+"-ab.wav"), [x, y])
        cursor = 0
        rows = metrics[name] = []
        for k, frame in ((6, 48000), (15, 110400), (21, 153600)):
            event = job["phonemes"][k]
            assert event["symbol"] == "t" and event["endFrame"] == frame
            edge = frame-job["pcm"]["startFrame"]
            burst = edge-1056
            assert x[cursor:burst+1] == y[cursor:burst+1]
            cursor = edge-96
            attack = [db(z, burst, 96) for z in (x, y)]
            air = [db(z, burst+240, 528) for z in (x, y)]
            delta = [u-v for u, v in zip(attack, air)]
            total = [db(z, burst, 1056) for z in (x, y)]
            print(name, k, delta, total, flush=True)
            assert abs(total[0]-total[1]) < .5
            if delta[0] <= 7.5:
                assert x[burst:edge] == y[burst:edge]
            else:
                assert 6 < delta[1] < delta[0]
                assert attack[1] < attack[0] and air[1] > air[0]
            rows.append(dict(frame=frame, burstDbfs=attack, airDbfs=air,
                             contrastDb=delta, totalDbfs=total))
        assert x[cursor:] == y[cursor:]
        if i == 0:
            assert rows[0]["contrastDb"][0]-rows[0]["contrastDb"][1] > 3
        else:
            assert raw == pcm
        result = render(suffix(job, states[6], 6), job["capabilities"], PROFILES[name])
        offset = states[6]["frame"]-job["pcm"]["startFrame"]
        assert base64.b64decode(result["audio"]) == pcm[2*offset:]
        assert result["checkpoints"] == states[6:]
    (root / "measurements.json").write_bytes(encode(metrics))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
