"""Verify a fresh comparison pack. No listener answers are generated."""
import base64
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import wave

from blind_phrase import encode, generate, render_pair, song, take
from check_blue_sky import frame
from check_join import rms
from check_long_breath import db
from check_palatal_flow import samples
from check_stop_ending import suffix
from check_wind_sustain import track
from continuous import PROFILES, render
from reuse import previous


def check_pack(root, cases=None, *, reader=take, frames=209280):
    # Only the original default trial uses an alias for the lower stem.
    legacy = cases is None
    listen = root / "listen"
    key = json.loads((root / "key.json").read_bytes())["pairs"]
    sheet = json.loads((listen / "responses.json").read_bytes())
    if cases is None:
        cases = (("extended", "lead"), ("compact", "lead"),
                 ("compact-wide", "lower"), ("extended", "duet"))
    n = len(cases)
    assert {p.name for p in listen.iterdir()} == {"responses.json"} | {f"{i+1:02}.wav" for i in range(n)}
    assert len(sheet) == len(key) == n
    assert sum(row["order"][0] == "base" for row in key) == n//2
    assert {(r["profile"], r["part"]) for r in key} == set(cases)
    for i, (row, response) in enumerate(zip(key, sheet), 1):
        name = f"{i:02}.wav"
        assert response["file"] == row["file"] == name
        digest = hashlib.sha256((listen / name).read_bytes()).hexdigest()
        assert response["wavSha256"] == row["wavSha256"] == digest
        assert all(response[k] is None for k in ("heardA", "heardB", "naturalnessA",
                                                  "naturalnessB", "preference", "notes"))
        assert sorted(row["order"]) == ["base", "revised"]
        with wave.open(str(listen / name), "rb") as stream:
            assert stream.getparams()[:4] == (1, 2, 48000, 2*frames+24000)
            a = stream.readframes(frames)
            assert stream.readframes(24000) == bytes(48000)
            b = stream.readframes(frames)
        assert a != b and abs(rms(samples(a))-rms(samples(b))) < 1
        profile = "extended" if legacy and row["part"] == "lower" else row["profile"]
        for pcm, mode, digest in zip((a, b), row["order"], row["pcmSha256"], strict=True):
            assert hashlib.sha256(pcm).hexdigest() == digest
            raw = reader(root / f"{profile}-{mode}", row["part"])
            scale = row["rms"]/rms(raw)
            assert 0 < scale <= 1 and samples(pcm) == tuple(round(v*scale) for v in raw)


def verify(root):
    check_pack(root)
    source = song()
    assert (root / "ana.ostf").read_bytes() == source
    metrics = {}
    for singer, i in (("extended", 0), ("compact", 0), ("extended", 1)):
        profile = singer if not i else "compact-wide"
        old, raw, _ = previous(root / (singer+"-base"), i)
        job, pcm, states = previous(root / (singer+"-revised"), i)
        for field in ("sourceSha256", "notes", "tempos", "pitchCurves", "units", "phonemes", "pcm"):
            assert job[field] == old[field]
        assert [p["bpm"] for p in job["tempos"]] == [120, 100, 80]
        assert [p["frame"] for p in job["pitchCurves"][0]["points"]] == [48000, 60000, 63600, 67200]
        assert len(job["phonemes"]) == 30
        for event in job["phonemes"]:
            assert event["startFrame"] == frame(event["start_tick"]-960)
            assert event["endFrame"] == frame(event["end_tick"]-960)
        assert [job["phonemes"][k]["symbol"] for k in (3, 4)] == ["u" if singer == "compact" else "ɯ"]*2
        assert {u["phonetics"][0]["language"] for u in job["units"]} == {"ja", "es"}
        assert job["pcm"]["startFrame"] == 24000 and job["pcm"]["frameCount"] == 208800
        rows = metrics[profile] = []
        pair = samples(raw), samples(pcm)
        for index, boundary in ((0, 30000), (2, 42000), (15, 187800)):
            a, b = [n["midi"] for n in job["notes"][index:index+2]]
            edge = boundary-24000
            traces = [track(x, edge, min(a, b), max(a, b)) for x in pair]
            steps = [max(abs(u-v) for u, v in zip(t, t[1:])) for t in traces]
            drop = [db(x, edge-1440, 480)-db(x, edge, 480) for x in pair]
            print(profile, boundary, steps, drop, flush=True)
            assert steps[1] < .8*steps[0]
            assert abs(traces[1][0]-a) < .15 and abs(traces[1][-1]-b) < .15
            if index == 15:
                assert 5 < drop[1] < 10
            rows.append(dict(frame=boundary, maxStep=steps, dropDb=drop, midi=traces))
        part = suffix(job, states[27], 27)
        answer = render(part, job["capabilities"], PROFILES[profile])
        assert base64.b64decode(answer["audio"]) == pcm[2*(187800-24000):]
        assert answer["checkpoints"] == states[27:]
    edited = json.loads(source)
    edited["tracks"][0]["clips"][0]["notes"][16]["pitch"] -= 1
    data = encode(edited)
    modes = render_pair(data, root / "partial", "extended", True, root / "extended-revised")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    render_pair(data, root / "fresh", "extended", True)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        dest = Path(sys.argv[1])
        dest.mkdir(parents=True, exist_ok=False)
        generate(dest)
        verify(dest)
    else:
        with tempfile.TemporaryDirectory() as folder:
            generate(Path(folder), 731)
            verify(Path(folder))
