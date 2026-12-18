"""Measure the last stop's airflow in two complete bilingual duets."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import sys
import tempfile
import wave

from check_long_breath import db
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from continuous import K_RELEASE, P_RELEASE, T_RELEASE, PROFILES, render
from negotiate import run
from reuse import previous
from wind_song import connected_singer, encode, lead_choices, supported_lead, wind


def levels(x, burst, end):
    return [db(x, burst, 480), db(x, end-192, 192), db(x, end, 480)]


def check_gate(part, profile, old, caps):
    for symbol, span in (("k", K_RELEASE), ("p", P_RELEASE), ("t", T_RELEASE)):
        probe = deepcopy(part)
        event = probe["phonemes"][0]
        event["symbol"] = symbol
        n = probe["pcm"]["frameCount"]
        a, b = [samples(base64.b64decode(render(probe, c, profile)["audio"])) for c in (old, caps)]
        assert a[:n-span+480] == b[:n-span+480]
        assert db(b, n-192, 192) < db(a, n-192, 192)-1
        # A stop beginning exactly on the note is not a post-vowel release.
        probe["notes"][-1]["startFrame"] = event["startFrame"]
        a, b = [render(probe, c, profile)["audio"] for c in (old, caps)]
        assert a == b


def compare_clocks(root):
    mixes = []
    for label in ("plain", "clocked"):
        with wave.open(str(root / label / "mix.wav"), "rb") as stream:
            assert stream.getparams()[:4] == (1, 2, 48000, 211680)
            mixes.append(samples(stream.readframes(211680)))
    for i in (0, 1):
        a, b = [previous(root / label, i)[0] for label in ("plain", "clocked")]
        for key in ("sourceSha256", "phonemes", "notes", "tempos", "pitchCurves", "pcm"):
            assert a[key] == b[key]
    compare(root / "clocks-ab.wav", mixes)


def verify(root):
    source = wind()
    (root / "wind.ostf").write_bytes(source)
    results = {}
    for clock in (False, True):
        label = "clocked" if clock else "plain"
        flags = ["--friction-clock"] if clock else []

        def save(folder, data, prior=None):
            return run(data, root / folder, connected_singer("compact-wide")+flags,
                       routes={"voice.lead": supported_lead("extended")+["--nasal-slide"]+flags},
                       voice_choices={"voice.lead": lead_choices(data)}, strict=True, mix=True,
                       reuse=prior)

        save(label, source)
        pairs, metrics = [], {}
        for i, name in enumerate(("extended", "compact-wide")):
            job, pcm, states = previous(root / label, i)
            profile = PROFILES[name]
            caps = job["capabilities"]
            old = dict(caps)
            assert old.pop("stopAir") and bool(caps.get("stopClock")) == clock
            old["engineId"] = old["engineId"].replace("-softend3", "-softend2")
            prior = render(job, old, profile)
            assert prior["checkpoints"] == states
            a, b = samples(base64.b64decode(prior["audio"])), samples(pcm)
            end = job["pcm"]["frameCount"]
            assert end == 211200 and job["pcm"]["startFrame"] == 21600
            burst = end-K_RELEASE
            assert a[:burst+480] == b[:burst+480] and a[-1] == b[-1] == 0
            assert len(a) == len(b) == end+480
            part = suffix(job, states[-1], 30)
            assert part["phonemes"][0]["symbol"] == "k"
            answer = render(part, caps, profile)
            assert answer["checkpoints"] == states[-1:]
            assert base64.b64decode(answer["audio"]) == pcm[-2*(3600+480):]
            check_gate(part, profile, old, caps)
            pairs.append((a, b))
            metrics[name] = [levels(z, burst, end) for z in (a, b)]
        mixes = [[(a+b)//2 for a, b in zip(*stems, strict=True)] for stems in zip(*pairs)]
        with wave.open(str(root / label / "mix.wav"), "rb") as stream:
            assert list(samples(stream.readframes(stream.getnframes()))) == mixes[1]
        compare(root / (label+"-ab.wav"), mixes)
        metrics["mix"] = [levels(z, burst, end) for z in mixes]
        print(label, metrics, flush=True)
        for x, y in metrics.values():
            assert x[0] == y[0] and y[1] < x[1]-3 and y[2] < x[2]-3
        results[label] = metrics
        if clock:
            edited = json.loads(source)
            edited["tracks"][0]["clips"][0]["notes"][-1]["pitch"] += 1
            changed = encode(edited)
            modes = save("partial", changed, root / label)
            assert [r["mode"] for r in modes] == ["partial", "reused"]
            save("fresh", changed)
            assert previous(root / "partial", 0) == previous(root / "fresh", 0)
            assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    compare_clocks(root)
    (root / "measurements.json").write_bytes(encode(results))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
