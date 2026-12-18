"""Measure marked vowel level across pitch jumps, including a limited singer."""
import base64
import json
import math
from pathlib import Path
import sys
import tempfile

from check_blue_sky import matched_mix
from check_join import rms
from check_long_vowel import connected
from check_mixed_entries import frequency
from check_palatal_flow import compare, samples
from continuous import PROFILES, render
from negotiate import run
from reuse import previous
from wind_song import encode, lead_choices, wind

INTERVALS = [(53, 57), (57, 65), (62, 65), (60, 67), (67, 60), (65, 72), (72, 65),
             (60, 72), (72, 60), (65, 76), (76, 65), (69, 79), (79, 69)]


def level_span(x, edge):
    # 12 ms windows spaced by 6 ms from -60 to +18 ms relative to the note.
    values = [rms(x[j:j+576]) for j in range(edge-2880, edge+961, 288)]
    return 20*math.log10(max(values)/min(values))


def trial(job, profile, pitches):
    notes = [dict(n, midi=m) for n, m in zip(job["notes"], pitches)]
    shape = dict(job["pcm"], frameCount=12000)
    part = dict(job, phonemes=job["phonemes"][:3], notes=notes, pcm=shape, pitchCurves=[])
    result = render(part, job["capabilities"], profile)
    return base64.b64decode(result["audio"])


def verify(root):
    song = json.loads(wind())
    lead = song["tracks"][0]["clips"][0]["notes"]
    for note, pitch in zip(lead, (65, 72, 72, 65)):
        note["pitch"] = pitch
    source = encode(song)
    (root / "high-wind.ostf").write_bytes(source)

    def save(label, name="extended", enabled=True, prior=None, data=source):
        cmd = connected(name, "lead") + (["--carry-resonance"] if enabled else [])
        return run(data, root / label, connected("compact-wide", "lower"),
                   routes={"voice.lead": cmd}, strict=True, mix=True,
                   voice_choices={"voice.lead": lead_choices(data)}, reuse=root / prior if prior else None)

    save("before", enabled=False)
    metrics = {}
    for name, a, b in (("extended", "before", "after"), ("compact", "limited", "supported"),
                       ("compact-wide", "wide", "tuned")):
        if a != "before":
            save(a, name, False, "before")
        modes = save(b, name, True, a)
        assert [r["mode"] for r in modes] == ["full", "reused"]
        assert previous(root / a, 1) == previous(root / b, 1)
        old, raw, _ = previous(root / a, 0)
        job, pcm, states = previous(root / b, 0)
        for key in ("sourceSha256", "notes", "units", "phonemes", "pitchCurves", "pcm"):
            assert old[key] == job[key]
        profile = PROFILES[name]
        origin = job["pcm"]["startFrame"]
        x, y = samples(raw), samples(pcm)
        assert x[:30000-origin-2304] == y[:30000-origin-2304]
        compare(root / (name+"-ab.wav"), (x, y))
        rows = []
        for j, split, midi in ((2, 30000, 72), (5, 42000, 65)):
            edge = split-origin
            spans = [level_span(z, edge) for z in (x, y)]
            hz = 440*2**((midi-69)/12)
            measured = frequency(y, edge+600, hz)
            # Include the second note up to 15 ms before the next consonant.
            body = [rms(y[k:k+480]) for k in range(edge, edge+2401, 240)]
            drift = 20*math.log10(max(body)/min(body))
            rows.append(dict(frame=split, spanDb=spans, measuredHz=measured, bodyDb=drift))
            assert drift < 3
            assert spans[1] < spans[0] and abs(measured-hz) < 1
            assert states[j]["frame"] == split
            shape = dict(job["pcm"], startFrame=split, frameCount=job["pcm"]["frameCount"]-edge)
            part = dict(job, resume=states[j], pcm=shape, phonemes=job["phonemes"][j:])
            reply = render(part, job["capabilities"], profile)
            assert base64.b64decode(reply["audio"]) == pcm[2*edge:]
            assert reply["checkpoints"] == states[j:]
        print(name, rows, flush=True)
        probes = []
        for pitches in INTERVALS:
            original, adjusted = [trial(req, profile, pitches) for req in (old, job)]
            spans = [level_span(samples(z), 8400) for z in (original, adjusted)]
            probes.append(dict(midi=pitches, spanDb=spans, identical=original == adjusted))
            if max(pitches) <= 65:
                assert original == adjusted
            if max(pitches) >= 72:
                assert spans[1] < spans[0]
        metrics[name] = dict(host=rows, probes=probes)
    matched_mix(root)
    lead[3]["pitch"] = 69
    changed = encode(song)
    modes = save("partial", prior="after", data=changed)
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", data=changed)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
