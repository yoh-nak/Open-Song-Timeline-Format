"""Measure sustained-vowel level variation while preserving the vibrato contour."""
import math
from pathlib import Path
import sys
import tempfile

from check_legato import matched
from check_mapping import COMPACT, EXTENDED
from check_nasal_n import longer_phrase
from check_voice_choices import encode
from negotiate import run
from reuse import previous

FLAGS = ["--glottal", "--nasal-m", "--nasal-n", "--velar-k", "--palatal-k", "--vibrato"]
WINDOW = [.5-.5*math.cos(math.tau*i/1919) for i in range(1920)]


def phrase():
    score = longer_phrase()
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "ねえ、きみに"
    for unit, text, kana, ipa in zip(score["lyrics"]["units"], "ねえきみに", "ネエキミニ",
                                     (["n", "e"], ["e"], ["kʲ", "i"], ["m", "i"], ["n", "i"]), strict=True):
        unit.update(text=text, pronunciation=kana)
        unit["phonetics"][0]["symbols"] = ipa
    for i, track in enumerate(score["tracks"]):
        events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        if i == 0:
            events[-2]["duration"] -= 120
            events.insert(-1, dict(events[-1], id="n.before.i", start=3720, duration=120))
        symbols = ["n", "e", "e", "kʲ", "i", "m", "i", "n", "i"] if i == 0 else list("eeiii")
        for event, symbol in zip(events, symbols, strict=True):
            event["symbol"] = symbol
    notes = score["tracks"][0]["clips"][0]["notes"]
    for note, midi in zip(notes[1:], (67, 75, 79, 71), strict=True):
        note["pitch"] = midi
    return score


def levels(samples, start):
    # 40 ms Hann-weighted power, every 10 ms during full vibrato depth.
    def db(center):
        x = samples[center-960:center+960]
        return 10*math.log10(sum(v*v*w for v, w in zip(x, WINDOW, strict=True))/sum(WINDOW))
    return [db(start+48*t) for t in range(500, 741, 10)]


def pitch_cents(samples, start, midi):
    # Fit a period near the note rather than picking the loudest harmonic.
    period = 48000 / (440*2**((midi-69)/12))
    values = []
    for ms in range(500, 741, 10):
        left = start+48*ms-600-round(period/2)
        def error(lag):
            return sum((samples[i]-samples[i+lag])**2 for i in range(left, left+1200))
        errors = {k: error(k) for k in range(round(period)-5, round(period)+6)}
        best = min(errors, key=errors.get)
        a, b, c = (errors[k] for k in (best-1, best, best+1))
        fitted = best + .5*(a-c)/(a-2*b+c)
        values.append(1200*math.log2(period/fitted))
    return values


def verify(root):
    source = encode(phrase())
    (root / "kimi.ostf").write_bytes(source)
    results = {}
    for name, cmd in (("extended", EXTENDED), ("compact", COMPACT)):
        control = name+"-control"
        run(source, root / control, EXTENDED+FLAGS, routes={"voice.lead": cmd+FLAGS},
            strict=True, mix=True)
        modes = run(source, root / name, EXTENDED+FLAGS, routes={"voice.lead": cmd+FLAGS+["--vibrato-level"]},
            strict=True, mix=True, reuse=root / control)
        samples, adjusted = matched(root, (control, name)).values()
        assert [r["mode"] for r in modes] == ["full", "reused"]
        job, _, states = previous(root / name, 0)
        old, _, prior_states = previous(root / control, 0)
        assert states == prior_states
        for key in ("sourceSha256", "phonemes", "notes", "pitchCurves", "pcm", "tempos"):
            assert job[key] == old[key]
        assert previous(root / control, 1)[1] == previous(root / name, 1)[1]
        origin = job["pcm"]["startFrame"]
        assert samples[:60000-origin] == adjusted[:60000-origin]
        notes = {n["id"]: n["midi"] for n in job["notes"]}
        results[name] = {}
        for p in job["phonemes"]:
            if p["symbol"] in ("e", "i") and p["startFrame"] >= 60000:
                x = levels(samples, p["startFrame"]-job["pcm"]["startFrame"])
                y = levels(adjusted, p["startFrame"]-job["pcm"]["startFrame"])
                midi = notes[p["resolvedNoteId"]]
                start = p["startFrame"]-origin
                before, after = (pitch_cents(s, start, midi) for s in (samples, adjusted))
                delta = max(abs(a-b) for a, b in zip(before, after, strict=True))
                raw, balanced = max(x)-min(x), max(y)-min(y)
                print(name, midi, raw, balanced, min(after), max(after), delta, flush=True)
                assert samples[start:start+12480] == adjusted[start:start+12480]
                assert delta < .5 and min(after) < -16 and max(after) > 16
                if raw > 1:
                    assert balanced < .8*raw
                else:
                    assert abs(balanced-raw) < .05
                results[name][str(midi)] = dict(controlDb=raw, balancedDb=balanced,
                                                beforeCents=before, afterCents=after, maxDeltaCents=delta)
    (root / "measurements.json").write_bytes(encode(results))
    score = phrase()
    score["tracks"][0]["clips"][0]["notes"][3]["pitch"] -= 1
    edited = encode(score)
    routes = {"voice.lead": EXTENDED+FLAGS+["--vibrato-level"]}
    modes = run(edited, root / "partial", EXTENDED+FLAGS, routes=routes,
                strict=True, mix=True, reuse=root / "extended")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    run(edited, root / "fresh", EXTENDED+FLAGS, routes=routes, strict=True, mix=True)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    print("Verified pitch, curve, attack, harmony, checkpoints and partial mix")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
