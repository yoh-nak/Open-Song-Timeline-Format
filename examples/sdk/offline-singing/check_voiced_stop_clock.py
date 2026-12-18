"""Check the voice bar and burst separately in repeated ば, だ and が."""
import base64
from copy import deepcopy
from itertools import combinations
import json
import math
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch

from check_alveolar_t import high_share
from check_breath_variation import VARIED, correlation
from check_fricative_z import fundamental
from check_join import rms
from check_mora_nasal import MORA
from check_mora_stop import STOPS, clock, music
from check_palatal_flow import compare, samples
from check_stop_clock import short_gates, song as unvoiced
from check_voice_choices import encode
from continuous import B_RELEASE, D_RELEASE, G_RELEASE, PROFILES, _mix_voiced_burst, render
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


def air_probe(job, profile, starts, symbols):
    caps = dict(job["capabilities"])
    assert caps.pop("voicedAirClock")
    caps["engineId"] = caps["engineId"].replace("-vburst2", "-vburst")
    parts = []

    def capture(audio, start, frames):
        parts.append(frames)
        _mix_voiced_burst(audio, start, frames)

    # Observe the actual pre-limiter summands without changing the render.
    with patch("continuous._mix_voiced_burst", capture):
        prior = render(job, caps, profile)
        current = render(job, job["capabilities"], profile)
    assert prior["checkpoints"] == current["checkpoints"] and len(parts) == 8
    a, b = [samples(base64.b64decode(r["audio"])) for r in (prior, current)]
    end = 0
    changes = []
    tails = [[], []]
    for i, (t, symbol) in enumerate(zip(starts, symbols, strict=True)):
        at = t+3000-SPANS[symbol]+192
        assert a[end:at] == b[end:at]
        end = t+3000-1
        assert a[at:end] != b[at:end]
        for y, group in zip((a, b), tails):
            group.append(y[at:end])
        changes.append(20*math.log10(rms(b[at:end])/rms(a[at:end])))
        assert [r[1:] for r in parts[i]] == [r[1:] for r in parts[i+4]]
    assert a[end:] == b[end:] and max(map(abs, changes)) < 1.
    return (a, b), parts[:4], tails, changes


def peak_correlation(group):
    return max(abs(correlation(u, v)) for u, v in combinations(group, 2))


def probes(job, profile, old, starts, root, name):
    rows = {}
    part = deepcopy(job)
    part["pitchCurves"] = []
    for note in part["notes"]:
        note["midi"] = 69
    for symbol, duration in SPANS.items():
        for e in part["phonemes"][1::2]:
            e["symbol"] = symbol
        air, parts, tails, shifts = air_probe(part, profile, starts, symbol*4)
        compare(root / (name+"-"+symbol+"-air-ab.wav"), air)
        pair = [samples(base64.b64decode(render(part, old, profile)["audio"])), air[1]]
        voice, noise = [peak_correlation([[r[k] for r in f[:192]] for f in parts]) for k in (0, 1)]
        prior, current = map(peak_correlation, tails)
        print(ascii(symbol), "voice/noise", voice, noise, "tails", prior, current, shifts, flush=True)
        assert voice > .99 and noise < .65 and current < prior
        compare_gates(*pair, starts, symbol*4)
        a, b = [metrics(z, starts, duration) for z in pair]
        changes = [20*math.log10(v/u) for u, v in zip(a["rms"], b["rms"], strict=True)]
        print(ascii(symbol), max(map(abs, b["correlation"])), changes, b["highShare"], flush=True)
        assert min(a["correlation"]) > .99 and max(map(abs, b["correlation"])) < .97
        assert max(map(abs, changes)) < 1.5
        assert a["voiceBar"] == b["voiceBar"]
        assert all(f > .7*r > 100 for f, r in zip(b["voiceBar"], b["closureRms"], strict=True))
        rows[symbol] = dict(before=a, after=b, changeDb=changes, voicePeak=voice, noisePeak=noise,
                            tailPeak=[prior, current], tailDb=shifts)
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
        assert old.pop("voicedAirClock")
        old["engineId"] = old["engineId"].replace("-vburst2", "")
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
        results[name] = probes(job, profile, old, starts, root, name)
        air, _, _, _ = air_probe(job, profile, starts, "bdɡb")
        assert air[1] == y
        compare(root / (name+"-air-ab.wav"), air)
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
