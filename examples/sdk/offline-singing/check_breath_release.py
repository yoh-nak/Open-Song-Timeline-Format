"""Check the two pre-rest vowels in Wind Song without filling the rests."""
import base64
import json
import math
from pathlib import Path
import sys
import tempfile

from check_blue_sky import matched_mix
from check_join import rms
from check_mixed_entries import frequency
from check_palatal_flow import compare, samples
from continuous import PROFILES, render
from negotiate import run
from reuse import previous
from wind_song import encode, lead_choices, singer, wind


def residual(x, end, hz):
    # Fraction of power unexplained by a one-period copy, -30 to -15 ms.
    # This includes pitch movement and decay as well as aspiration.
    lag = round(48000/hz)
    a = x[end-1440:end-720]
    b = x[end-1440+lag:end-720+lag]
    corr = sum(v*w for v, w in zip(a, b))/(len(a)*rms(a)*rms(b))
    return 10*math.log10(max(1e-12, 1-corr*corr))


def verify(root):
    data = wind()
    (root / "wind.ostf").write_bytes(data)

    def save(label, source=data, prior=None, release=True):
        args = ["--breath-release"] if release else []
        return run(source, root / label, singer("compact-wide")+args,
                   routes={"voice.lead": singer("extended")+args},
                   voice_choices={"voice.lead": lead_choices(source)},
                   strict=True, mix=True, reuse=root / prior if prior else None)

    save("before", release=False)
    modes = save("after", prior="before")
    assert [r["mode"] for r in modes] == ["full", "full"]
    matched_mix(root)
    metrics = {}
    for i, profile in enumerate(("extended", "compact-wide")):
        old, raw, baseline = previous(root / "before", i)
        job, pcm, states = previous(root / "after", i)
        for key in ("sourceSha256", "notes", "units", "phonemes", "pitchCurves", "tempos", "pcm"):
            assert old[key] == job[key]
        assert states == baseline
        x, y = samples(raw), samples(pcm)
        origin = job["pcm"]["startFrame"]
        assert max(map(abs, y)) < 32767
        if i == 0:
            compare(root / "lead-ab.wav", (x, y))
            # Fade the cut points of a short excerpt around the language change.
            clips = []
            for z in (x, y):
                part = z[117600-origin:168000-origin]
                clips.append([v*min(1., k/480, (len(part)-1-k)/480) for k, v in enumerate(part)])
            compare(root / "boundary-ab.wav", clips)
        rows = []
        cursor = 0
        for index, note, stop, next_at in ((7, 4, 67200, 71520), (19, 11, 139200, 146400)):
            event, following = job["phonemes"][index:index+2]
            assert event["symbol"] == "o" and event["endFrame"] == stop
            assert following["startFrame"] == next_at
            end = stop-origin
            assert x[cursor:end-2880] == y[cursor:end-2880]
            assert not any(y[end:next_at-origin])
            assert x[end-1] != 0 and y[end-1] == 0
            assert rms(y[end-240:end]) < rms(x[end-240:end])
            cursor = end
            hz = 440*2**((job["notes"][note]["midi"]-69)/12)
            noise = [residual(z, end, hz) for z in (x, y)]
            assert noise[1] > noise[0]
            rows.append(dict(end=stop, finalSample=[x[end-1], y[end-1]], residualDb=noise,
                             last5msRms=[rms(z[end-240:end]) for z in (x, y)]))
            for k in (index, index+1):
                start = states[k]["frame"]
                offset = start-origin
                shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-offset)
                part = dict(job, resume=states[k], pcm=shape, phonemes=job["phonemes"][k:])
                reply = render(part, job["capabilities"], PROFILES[profile])
                assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
                assert reply["checkpoints"] == states[k:]
        assert x[cursor:] == y[cursor:]
        pitch = 440*2**((job["notes"][12]["midi"]-69)/12)
        measured = frequency(y, 146400-origin+1400, pitch)
        assert abs(measured-pitch) < .5
        metrics[profile] = dict(endings=rows, frenchOnsetHz=measured)
        print(profile, metrics[profile], flush=True)

    edited = json.loads(data)
    clip = edited["tracks"][0]["clips"][0]
    clip["notes"][11]["pitch"] -= 2
    changed = encode(edited)
    modes = save("partial", changed, "after")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", changed)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    # Changing the event bounds invalidates reuse on that voice.
    clip["notes"][11]["duration"] += 240
    clip["vocalPerformances"][0]["phonemeEvents"][19]["duration"] += 240
    joined_data = encode(edited)
    modes = save("joined", joined_data, "fresh")
    assert [r["mode"] for r in modes] == ["full", "reused"]
    save("joined-control", joined_data, release=False)
    job, joined, _ = previous(root / "joined", 0)
    assert job["phonemes"][19]["endFrame"] == job["phonemes"][20]["startFrame"]
    offset = 2*(67200-job["pcm"]["startFrame"])
    assert joined[offset:] == previous(root / "joined-control", 0)[1][offset:]
    (root / "measurements.json").write_bytes(encode(metrics))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
