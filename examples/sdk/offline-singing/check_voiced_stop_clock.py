"""Check the voice bar and burst separately in repeated ば, だ and が."""
import base64
from copy import deepcopy
from itertools import combinations
import json
import math
from pathlib import Path
import sys
import tempfile

from check_alveolar_t import high_share
from check_breath_variation import VARIED, correlation
from check_fricative_z import fundamental
from check_join import rms
from check_mora_nasal import MORA
from check_mora_stop import STOPS, clock, music
from check_palatal_flow import compare, samples
from check_stop_clock import short_gates, song as unvoiced
from check_voice_choices import encode
from continuous import B_RELEASE, D_RELEASE, G_RELEASE, PROFILES, render
from negotiate import run
from reuse import previous


SPANS = {"b": B_RELEASE, "d": D_RELEASE, "ɡ": G_RELEASE}


def song(step=0):
    score = json.loads(unvoiced(step))
    lyrics = score["lyrics"]
    lyrics["phrases"][0]["text"] = score["song"]["title"] = "あ ば だ が ば"
    for i, (text, reading, symbol) in enumerate(zip("ばだがば", "バダガバ", "bdɡb", strict=True), 1):
        unit = lyrics["units"][i]
        unit.update(text=text, pronunciation=reading)
        unit["phonetics"][0]["symbols"] = [symbol, "a"]
        for track in score["tracks"]:
            events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
            events[2*i-1]["symbol"] = symbol
    return encode(score)


def compare_gates(x, y, starts, symbols):
    end = 0
    for t, symbol in zip(starts, symbols, strict=True):
        release = t+3000-SPANS[symbol]
        assert x[end:release] == y[end:release]
        assert x[release:release+192] != y[release:release+192]
        end = t+3000
        assert x[end-1] == y[end-1]
    assert x[end:] == y[end:]


def metrics(x, starts, span):
    onset = [t+3000-span for t in starts]
    bursts = [x[t:t+192] for t in onset]
    closure = [x[t+700:t+1660] for t in starts]
    return dict(correlation=[correlation(a, b) for a, b in combinations(bursts, 2)],
                rms=[rms(a) for a in bursts],
                highShare=[high_share(x[t:t+240]) for t in onset],
                closureRms=[rms(v) for v in closure],
                voiceBar=[fundamental(v, 440) for v in closure])


def probes(job, profile, old, starts):
    rows = {}
    part = deepcopy(job)
    part["pitchCurves"] = []
    for note in part["notes"]:
        note["midi"] = 69
    for symbol, duration in SPANS.items():
        for e in part["phonemes"][1::2]:
            e["symbol"] = symbol
        pair = [samples(base64.b64decode(render(part, caps, profile)["audio"]))
                for caps in (old, job["capabilities"])]
        compare_gates(*pair, starts, symbol*4)
        a, b = [metrics(z, starts, duration) for z in pair]
        changes = [20*math.log10(v/u) for u, v in zip(a["rms"], b["rms"], strict=True)]
        print(ascii(symbol), max(map(abs, b["correlation"])), changes, b["highShare"], flush=True)
        assert min(a["correlation"]) > .99 and max(map(abs, b["correlation"])) < .97
        assert max(map(abs, changes)) < 1.5
        assert a["voiceBar"] == b["voiceBar"]
        assert all(f > .7*r > 100 for f, r in zip(b["voiceBar"], b["closureRms"], strict=True))
        rows[symbol] = dict(before=a, after=b, changeDb=changes)
    assert max(rows["b"]["after"]["highShare"]) < min(rows["d"]["after"]["highShare"])
    return rows


def connected(root):
    data = music()
    (root / "music.ostf").write_bytes(data)
    base = STOPS+["--mora-stop", "--friction-clock"]
    run(data, root / "music", MORA, routes={"voice.lead": base}, strict=True, mix=True)
    job, pcm, states = previous(root / "music", 0)
    old = dict(job["capabilities"], voicedBurstClock=False)
    profile = PROFILES["extended"]
    prior = render(job, old, profile)
    assert prior["checkpoints"] == states
    end = states[3]["frame"]-job["pcm"]["startFrame"]
    x, y = samples(base64.b64decode(prior["audio"])), samples(pcm)
    assert x[:end-G_RELEASE] == y[:end-G_RELEASE] and x[end-1:] == y[end-1:] and x != y
    compare(root / "music-ab.wav", (x, y))
    traces = {}
    for symbol in SPANS:
        hz = clock(job, profile, symbol)
        assert hz == clock(dict(job, capabilities=old), profile, symbol)
        traces[symbol] = hz
    (root / "music-hz.json").write_bytes(encode(traces))


def check(root):
    data = song()
    (root / "repeat.ostf").write_bytes(data)
    results = {}
    base = VARIED+["--bilabial-b", "--alveolar-d", "--velar-g", "--friction-clock"]
    for name in ("extended", "compact-wide"):
        profile = PROFILES[name]
        cmd = [name if token == "extended" else token for token in base]

        def save(label, source=data, prior=None):
            return run(source, root / label, base, routes={"voice.lead": cmd},
                       strict=True, mix=True, reuse=root / prior if prior else None)

        save(name, prior="extended" if name != "extended" else None)
        job, pcm, states = previous(root / name, 0)
        caps = job["capabilities"]
        old = dict(caps)
        assert old.pop("voicedBurstClock")
        old["engineId"] = old["engineId"].replace("-vburst", "")
        prior = render(job, old, profile)
        assert prior["checkpoints"] == states
        x, y = samples(base64.b64decode(prior["audio"])), samples(pcm)
        compare(root / (name+"-ab.wav"), (x, y))
        origin = job["pcm"]["startFrame"]
        starts = [e["frame"]-origin for e in states[1::2]]
        assert [origin+t for t in starts] == [33000, 57000, 81000, 105000]
        assert all(v["frame"]-origin == t+3000 for v, t in zip(states[2::2], starts, strict=True))
        compare_gates(x, y, starts, "bdɡb")
        assert previous(root / name, 1)[1] == previous(root / "extended", 1)[1]
        results[name] = probes(job, profile, old, starts)
        short_gates(job, profile, old)
        for i in (3, 6, 7, 8):
            start = states[i]["frame"]
            offset = start-origin
            shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
            reply = render(part, caps, profile)
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[i:]
        edited = song(-50)
        modes = save(name+"-partial", edited, name)
        assert [r["mode"] for r in modes] == ["partial", "reused"]
        save(name+"-fresh", edited)
        assert previous(root / (name+"-partial"), 0) == previous(root / (name+"-fresh"), 0)
        assert (root / (name+"-partial/mix.wav")).read_bytes() == (root / (name+"-fresh/mix.wav")).read_bytes()
    (root / "measurements.json").write_bytes(encode(results))
    connected(root)


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        check(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            check(Path(folder))
