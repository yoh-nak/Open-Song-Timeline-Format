"""Check listening stimuli and renderer state without assigning listener ratings."""
import base64
import hashlib
import itertools
import json
from pathlib import Path
import sys
import tempfile
import wave

from blind_vowels import PROFILES, RATE, VOWELS, command, generate, stimulus
from check_carry_resonance import level_span
from check_join import rms
from check_palatal_flow import samples
from continuous import PROFILES as TRACTS, render
from negotiate import run
from reuse import previous
from wind_song import encode

MODES = ("original", "tuned", "detail")


def read_wav(path, frames):
    with wave.open(str(path), "rb") as stream:
        assert stream.getparams()[:4] == (1, 2, RATE, frames)
        return stream.readframes(frames)


def verify(root):
    generate(root)
    key = json.loads((root / "key.json").read_bytes())
    metrics = json.loads((root / "measurements.json").read_bytes())
    for i, name in enumerate(PROFILES):
        folder = root / f"set-{i+1}"
        rows = key[name]["trials"]
        assert len(rows) == 36
        assert {(r["midi"], r["mode"], r["ipa"]) for r in rows} == set(
            itertools.product((72, 79), MODES, VOWELS))
        answers = json.loads((folder / "responses.json").read_bytes())
        assert answers == [dict(file=f"{n:02}.wav", heard=None, naturalness=None) for n in range(1, 37)]
        reel = read_wav(folder / "listen.wav", RATE*36)
        for n, r in enumerate(rows):
            assert r["file"] == answers[n]["file"]
            pcm = read_wav(folder / r["file"], 11520)
            assert hashlib.sha256(pcm).hexdigest() == r["pcmSha256"]
            assert reel[2*n*RATE:2*(n+1)*RATE] == pcm+bytes(2*RATE-len(pcm))
            y = samples(pcm)
            assert y[0] == y[-1] == 0 and abs(rms(y)-key[name]["rms"]) < 1
            _, raw, _ = previous(root / f"{r['midi']}-{r['mode']}", i)
            at = 7440+24000*VOWELS.index(r["ipa"])
            x = samples(raw[2*at:2*(at+11520)])
            # The central region must be a single positive scaling of the keyed source.
            scale = rms(y[480:-480])/rms(x[480:-480])
            assert max(abs(b-scale*a) for a, b in zip(x[480:-480], y[480:-480])) < 1
        for midi in (72, 79):
            reference, baseline, detail = [metrics[f"{name}/{midi}/{m}"] for m in MODES]
            assert all(v["maxErrorHz"] < .1 and len(v["distance"]) == 15 for v in (reference, baseline, detail))
            assert min(detail["distance"].values()) > min(baseline["distance"].values())
            assert sum(detail["distance"].values()) > sum(baseline["distance"].values())
            job, pcm, states = previous(root / f"{midi}-detail", i)
            old, raw, _ = previous(root / f"{midi}-original", i)
            for field in ("sourceSha256", "notes", "phonemes", "units", "pcm"):
                assert old[field] == job[field]
            spans = [level_span(samples(z), 6000+2*24000) for z in (raw, pcm)]
            print(name, midi, "unrounded vowel dB", spans, flush=True)
            assert spans[1] < spans[0]
            k = 9
            frame = states[k]["frame"]
            offset = frame-job["pcm"]["startFrame"]
            shape = dict(job["pcm"], startFrame=frame, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[k], pcm=shape, phonemes=job["phonemes"][k:])
            result = render(part, job["capabilities"], TRACTS[name])
            assert base64.b64decode(result["audio"]) == pcm[2*offset:]
            assert result["checkpoints"] == states[k:]
    song = json.loads(stimulus(72))
    song["tracks"][0]["clips"][0]["notes"][9]["pitch"] += 2
    for label, prior in (("partial", root / "72-detail"), ("fresh", None)):
        report = run(encode(song), root / label, command(PROFILES[1], "lower", "detail"),
                     routes={"voice.lead": command(PROFILES[0], "lead", "detail")},
                     strict=True, mix=True, reuse=prior)
        if prior:
            assert [r["mode"] for r in report] == ["partial", "reused"]
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    print("Verified 72 anonymous clips, two reels, blank ratings, four resumes and edited mix")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
