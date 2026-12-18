"""Test a half-millisecond edit at the former 100 ms breath threshold."""
import base64
import json
from pathlib import Path
import sys
import tempfile

from blind_vowels import PROFILES, VOWELS, stimulus
from check_join import rms
from check_palatal_flow import compare, samples
from continuous import PROFILES as TRACTS, render
from negotiate import run
from reuse import previous
from wind_song import encode, singer

GAPS = (0, 10, 20, 40, 90, 150, 250)


def score(ticks):
    song = json.loads(stimulus(72))
    song["song"]["title"] = "Short vowel endings"
    song["timeline"]["tempoChanges"][0]["bpm"] = 125  # 24 frames per tick
    for track, pitch in zip(song["tracks"], (65, 60), strict=True):
        clip = track["clips"][0]
        events = clip["vocalPerformances"][0]["phonemeEvents"]
        for j, (note, event) in enumerate(zip(clip["notes"], events, strict=True)):
            at = j//2*960 + 500*(j%2)
            length = 300 if j%2 else ticks
            note.update(start=at, duration=length, pitch=pitch)
            event.update(start=at, duration=length)
    return encode(song)


def change(a, b):
    # Same start, common samples only. Do not include the extra half millisecond.
    return 100*rms([u-v for u, v in zip(a, b)])/rms(a)


def probe(job, profile, j, ticks, gap):
    # Isolate two existing note/phone pairs at a common absolute onset.
    events, notes = [], []
    start = 23040
    for k in (2*j, 2*j+1):
        at = start if k%2 == 0 else start+ticks*24+gap*48
        end = at + (ticks*24 if k%2 == 0 else 2400)
        events.append(dict(job["phonemes"][k], startFrame=at, endFrame=end))
        notes.append(dict(job["notes"][k], startFrame=at, endFrame=end))
    shape = dict(job["pcm"], startFrame=start, frameCount=end-start)
    part = dict(job, notes=notes, phonemes=events, pcm=shape)
    reply = render(part, job["capabilities"], TRACTS[profile])
    x = samples(base64.b64decode(reply["audio"]))
    assert not any(x[ticks*24:ticks*24+gap*48])
    return x[:ticks*24]


def verify(root):
    data = score(200)
    shorter = score(199)
    (root / "short.ostf").write_bytes(data)
    (root / "shorter.ostf").write_bytes(shorter)

    def save(label, source, gradual, prior=None):
        args = ["--breath-release"] + (["--gradual-release"] if gradual else [])
        return run(source, root / label, singer("compact-wide")+args, strict=True, mix=True,
                   routes={"voice.lead": singer("extended")+args}, reuse=root / prior if prior else None)

    for label, gradual in (("before", False), ("after", True)):
        save(label, data, gradual)
        save(label+"-short", shorter, gradual)
    metrics = {}
    for i, name in enumerate(PROFILES):
        old, raw, _ = previous(root / "before", i)
        job, pcm, states = previous(root / "after", i)
        for key in ("sourceSha256", "notes", "units", "phonemes", "pcm", "tempos"):
            assert job[key] == old[key]
        x, y = samples(raw), samples(pcm)
        compare(root / (name+"-ab.wav"), (x, y))
        short = [samples(previous(root / (label+"-short"), i)[1]) for label in ("before", "after")]
        origin = job["pcm"]["startFrame"]
        rows = {}
        for j, vowel in enumerate(VOWELS):
            at = 23040*(j+1)-origin
            end = at+4800
            assert job["phonemes"][2*j]["endFrame"] == end+origin
            assert not any(y[end:at+12000]) and y[end-1] == 0
            assert x[at:at+2400] == y[at:at+2400]
            assert x[end:at+23040] == y[end:at+23040]
            changes = [change(a[at:at+4776], b[at:end]) for a, b in zip(short, (x, y))]
            assert changes[1] < changes[0] and changes[1] < 3
            rows[vowel] = changes
        print(name, ascii(rows), flush=True)
        metrics[name] = dict(hostPercent=rows)
        for k in (4, 5):
            first = states[k]["frame"]
            offset = first-origin
            shape = dict(job["pcm"], startFrame=first, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[k], pcm=shape, phonemes=job["phonemes"][k:])
            result = render(part, job["capabilities"], TRACTS[name])
            assert base64.b64decode(result["audio"]) == pcm[2*offset:]
            assert result["checkpoints"] == states[k:]
        sweep = {}
        for gap in GAPS:
            results = []
            for j in range(len(VOWELS)):
                pairs = [[probe(req, name, j, t, gap) for t in (199, 200)] for req in (old, job)]
                if gap == 0:
                    assert pairs[0] == pairs[1]
                else:
                    errors = [change(*pair) for pair in pairs]
                    assert errors[1] < errors[0] and errors[1] < 3
                    results.append(errors)
            sweep[str(gap)] = results
        metrics[name]["gapPercent"] = sweep
        for ticks in (120, 280):
            assert probe(old, name, 2, ticks, 150) == probe(job, name, 2, ticks, 150)
    edited = json.loads(data)
    edited["tracks"][0]["clips"][0]["notes"][8]["pitch"] += 2
    modified = encode(edited)
    modes = save("partial", modified, True, "after")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", modified, True)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))
    print("Verified six vowels, two voices, seven gaps, four resumes and edited mix")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
