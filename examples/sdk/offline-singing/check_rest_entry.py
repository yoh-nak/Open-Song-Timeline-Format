"""Measure vowel attacks across the former 50 ms rest threshold."""
import base64
import json
import math
from pathlib import Path
import struct
import sys
import tempfile

from check_join import rms
from check_legato import matched
from check_mapping import COMPACT
from check_melisma import pitch
from check_short_rest import REST, phrase
from check_voice_choices import encode
from continuous import ENTRY_AIR, ENTRY_DRY, EXTENDED, PROFILES, render
from negotiate import run
from reuse import previous

SMOOTH = REST + ["--rest-entry"]


def db(x):
    return 20*math.log10(rms(x)/32768)


def sweep(job, baseline):
    # Sub-tick gaps exercise the renderer directly, without rounding OSTF ticks.
    left, right = job["phonemes"][1:3]
    start = right["startFrame"]
    origin = start-12000
    shape = dict(job["pcm"], startFrame=origin, frameCount=21600)
    results = {}
    for gap in (959, 960, 961, 1440, 1920, 2399, 2400, 2401, 2880, 3360, 3840, 4320, 4799, 4800, 4801):
        phones = [dict(left, startFrame=origin, endFrame=start-gap), dict(right, endFrame=start+9600)]
        trial = dict(job, pcm=shape, phonemes=phones)
        replies = [render(trial, caps, EXTENDED) for caps in (baseline, job["capabilities"])]
        a, b = (base64.b64decode(r["audio"]) for r in replies)
        assert a[:24000] == b[:24000] and not any(b[24000-2*gap:24000])
        if gap <= ENTRY_DRY or gap >= ENTRY_AIR:
            assert a == b
        point = replies[1]["checkpoints"][1]
        suffix = dict(trial, resume=point, phonemes=phones[1:],
                      pcm=dict(shape, startFrame=start, frameCount=9600))
        answer = render(suffix, job["capabilities"], EXTENDED)
        assert base64.b64decode(answer["audio"]) == b[24000:]
        results[gap] = [db(struct.unpack_from("<480h", x, 24000)) for x in (a, b)]
    for gap, pair in results.items():
        print(gap, [round(v, 4) for v in pair], flush=True)
    assert abs(results[2399][0]-results[2400][0]) > 15
    for edge in (960, 2400, 4800):
        values = [results[i][1] for i in range(edge-1, edge+2)]
        assert max(values)-min(values) < .05
    return results


def vowel_edges(job, vowels):
    # Isolate the gap dependence from the first phone and the end of the phrase.
    a, b = job["phonemes"][1:3]
    start = b["startFrame"]
    shape = dict(job["pcm"], startFrame=start-4800, frameCount=14400)
    deltas = {}
    for symbol in "aiueo":
        values = []
        for gap in (2399, 2400, 2401):
            phones = [dict(a, startFrame=start-4800, endFrame=start-gap),
                      dict(b, symbol=symbol, endFrame=start+9600)]
            trial = dict(job, pcm=shape, phonemes=phones)
            answer = render(trial, job["capabilities"], vowels)
            pcm = base64.b64decode(answer["audio"])
            values.append(db(struct.unpack_from("<480h", pcm, 9600)))
        deltas[symbol] = max(values)-min(values)
        assert deltas[symbol] < .05
    return deltas


def duration_edges(job, baseline):
    left, right = job["phonemes"][1:3]
    start = right["startFrame"]
    results = {}
    for length in (2399, 2400, 2401, 4799, 4800, 4801, 5999, 6000, 6001):
        phones = [dict(left, startFrame=start-12000, endFrame=start-6000),
                  dict(right, endFrame=start+length)]
        shape = dict(job["pcm"], startFrame=start-12000, frameCount=12000+length)
        trial = dict(job, pcm=shape, phonemes=phones)
        a, b = (base64.b64decode(render(trial, caps, EXTENDED)["audio"])
                for caps in (baseline, job["capabilities"]))
        assert a[:24000] == b[:24000]
        if length <= 2400 or length >= 6000:
            assert a == b
        results[length] = [db(struct.unpack_from("<480h", x, 24000)) for x in (a, b)]
    assert abs(results[4799][0]-results[4800][0]) > 14
    for edge in (2400, 4800, 6000):
        values = [results[i][1] for i in range(edge-1, edge+2)]
        assert max(values)-min(values) < .05
    return results


def verify(root):
    def save(label, data, cmd=SMOOTH, prior=None):
        return run(data, root / label, REST, routes={"voice.lead": cmd},
                   strict=True, mix=True, reuse=root / prior if prior else None)

    results = {}
    for ticks in (47, 48):
        label = f"ticks-{ticks}"
        control = label+"-control"
        data = phrase(ticks)
        (root / (label+".ostf")).write_bytes(data)
        save(control, data, REST)
        modes = save(label, data, prior=control)
        assert [r["mode"] for r in modes] == ["full", "reused"]
        old, new = matched(root, (control, label)).values()
        job, pcm, states = previous(root / label, 0)
        original = previous(root / control, 0)[0]
        for key in ("sourceSha256", "notes", "units", "phonemes", "pitchCurves", "pcm", "tempos"):
            assert job[key] == original[key]
        assert previous(root / label, 1)[1] == previous(root / control, 1)[1]
        start = 108000-job["pcm"]["startFrame"]
        assert old[:start] == new[:start] and not any(new[start-ticks*50:start])
        cents = 1200*math.log2(pitch(new, start+4800)/pitch(old, start+4800))
        assert abs(cents) < 1
        results[label] = [db(x[start:start+480]) for x in (old, new)]
        print(label, results[label], cents, flush=True)
        shape = dict(job["pcm"], startFrame=108000, frameCount=job["pcm"]["frameCount"]-start)
        suffix = dict(job, resume=states[2], phonemes=job["phonemes"][2:], pcm=shape)
        answer = render(suffix, job["capabilities"], EXTENDED)
        assert base64.b64decode(answer["audio"]) == pcm[2*start:]
        assert answer["checkpoints"] == states[2:]
    assert abs(results["ticks-48"][1]-results["ticks-47"][1]) < .5
    results["frames"] = sweep(job, original["capabilities"])
    results["durations"] = duration_edges(job, original["capabilities"])
    compact = COMPACT + ["--glottal", "--nasal-m", "--phrase-dynamics", "--vowel-entry", "--short-rest", "--rest-entry"]
    save("compact", phrase(48), compact)
    for name, folder in (("compact", "compact"), ("extended", "ticks-48")):
        results[name] = vowel_edges(previous(root / folder, 0)[0], PROFILES[name])
        print(name, results[name], flush=True)
    edited = json.loads(phrase(48))
    edited["tracks"][0]["clips"][0]["notes"][3]["pitch"] -= 2
    source = encode(edited)
    modes = save("partial", source, prior="ticks-48")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    assert modes[0]["resumedAt"] == 108000
    save("fresh", source)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(results))
    print("Verified silence, onset, pitch, resumes and harmony")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
