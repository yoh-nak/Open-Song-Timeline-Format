"""Compare low-register carry gain with identical long-vowel assignments."""
import base64
from copy import deepcopy
import math
from pathlib import Path
import sys
import tempfile

from check_blue_sky import matched_mix
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_wind_sustain import track
from continuous import PROFILES, render
from negotiate import run
from reuse import previous
from wind_song import connected_singer, encode, lead_choices, sing, supported_lead, wind, wind_sustains


def levels(x, edge, a, b):
    """Three-cycle Hann RMS following the written 48 ms pitch approach."""
    def level(t):
        s = max(0, min(1, (t+48)/48))
        hz = 440*2**((a+(b-a)*s*s*(3-2*s)-69)/12)
        w = round(1.5*48000/hz)
        mid = edge+48*t
        energy = sum((.5+.5*math.cos(math.pi*k/w))*x[mid+k]**2 for k in range(-w, w))
        return 10*math.log10(energy/w/32768**2)
    return [level(t) for t in range(-60, 31, 5)]


def harmonic_ratio(x, edge):
    # The new note is A3 in both lower-line joins. Compare four steady cycles.
    n = round(4*48000/220)
    segment = x[edge+240:edge+240+n]

    def power(h):
        angle = math.tau*h*220/48000
        z = sum(v*(1-math.cos(math.tau*i/n))*complex(math.cos(angle*i), math.sin(angle*i))
                for i, v in enumerate(segment))
        return abs(z)**2
    return 10*math.log10(sum(power(h) for h in range(3, 13))/(power(1)+power(2)))


def sweep(job, old):
    """Renderer probes only. Keep the two sides and all phone clocks fixed."""
    part = deepcopy(job)
    part["phonemes"] = part["phonemes"][:3]
    part["pcm"]["frameCount"] = 12000
    for a, b in ((48, 52), (52, 48), (53, 57), (57, 53), (55, 57), (57, 55),
                 (60, 57), (57, 60), (62, 65), (65, 62), (53, 53), (45, 50)):
        part["notes"][0]["midi"] = a
        part["notes"][1]["midi"] = b

        def audio(caps):
            out = render(part, caps, PROFILES["compact-wide"])
            return samples(base64.b64decode(out["audio"]))

        x, y = audio(old), audio(job["capabilities"])
        if (a, b) in ((53, 57), (55, 57)):
            before, after = [levels(z, 8400, a, b) for z in (x, y)]
            assert max(after)-min(after) < max(before)-min(before)
        else:
            assert x == y


def verify(root):
    source = wind()
    (root / "wind.ostf").write_bytes(source)
    flags = wind_sustains(source)
    lead = supported_lead("extended")+["--nasal-slide"]+flags["voice.lead"]
    run(source, root / "before", connected_singer("compact-wide")+flags["voice.lower"],
        routes={"voice.lead": lead}, voice_choices={"voice.lead": lead_choices(source)},
        strict=True, mix=True)
    modes = sing(source, root / "after", "extended", root / "before", sustain=True)
    assert [m["mode"] for m in modes] == ["reused", "full"]
    assert previous(root / "before", 0) == previous(root / "after", 0)
    matched_mix(root)
    old, raw, _ = previous(root / "before", 1)
    job, pcm, states = previous(root / "after", 1)
    for key in ("sourceSha256", "notes", "units", "phonemes", "pitchCurves", "tempos", "pcm"):
        assert old[key] == job[key]
    x, y = samples(raw), samples(pcm)
    compare(root / "lower-ab.wav", [x, y])
    origin = job["pcm"]["startFrame"]
    assert max(map(abs, y)) < 32767
    rows = []
    cursor = 0
    for k, frame, a in ((2, 30000, 53), (5, 42000, 55)):
        edge = frame-origin
        left, right = edge-1248, edge+1800
        assert x[cursor:left+1] == y[cursor:left+1]
        for u, v in zip(x[left:right], y[left:right]):
            assert u*v >= 0 and abs(u) <= abs(v) <= abs(u)*10**(1.25/20)+.5
        cursor = right-1
        windows = [levels(z, edge, a, 57) for z in (x, y)]
        spans = [max(w)-min(w) for w in windows]
        pitch = [track(z, edge, a, 57) for z in (x, y)]
        error = max(abs(u-v) for u, v in zip(*pitch))
        ratios = [harmonic_ratio(z, edge) for z in (x, y)]
        assert abs(ratios[1]-ratios[0]) < .01
        print(frame, spans, error, ratios, flush=True)
        assert spans[1] < .7*spans[0] and error < .05
        rows.append(dict(frame=frame, dbfs=windows, rangeDb=spans, harmonicsDb=ratios, maxDeltaSemitones=error))
        result = render(suffix(job, states[k], k), job["capabilities"], PROFILES["compact-wide"])
        assert base64.b64decode(result["audio"]) == pcm[2*edge:]
        assert result["checkpoints"] == states[k:]
    assert x[cursor:] == y[cursor:]
    sweep(job, old["capabilities"])
    (root / "measurements.json").write_bytes(encode(rows))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
