"""Join i and u while the low support resonance changes its tuning limit."""
import base64
import json
import math
from pathlib import Path
import sys
import tempfile

from check_high_join import level
from check_mixed_curve import SUPPORT, phrase
from check_palatal_flow import compare, samples
from check_voice_choices import encode
from continuous import PROFILES, render
from mixed_entries import BASE, FULL, OPTIONS
from negotiate import run
from reuse import previous


def rounded(jump=0):
    song = json.loads(phrase(jump))
    lyrics = song["lyrics"]
    lyrics["phrases"][0]["text"] = "す ah sí où est"
    lyrics["units"][3].update(text="où", pronunciation="où",
                               phonetics=[dict(alphabet="ipa", language="fr", symbols=["u"])])
    for track in song["tracks"]:
        for phone in track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]:
            if phone["unitId"] == "u.3":
                phone["symbol"] = "u"
    for note in song["tracks"][0]["clips"][0]["notes"][2:4]:
        note["pitch"] -= 3
    return encode(song)


def check_colour(x, y, split):
    # Track H3 on either side of the change without assuming the written F0.
    pitch, h3 = [], []
    for ms in (-100, -15, 0, 15, 100):
        center = split+48*ms
        target = 7600+ms*(.2 if ms < 0 else .1)
        cents = max(range(7550, 7651, 2), key=lambda p: level(y, center, p/100))
        assert abs(cents-target) <= 6
        pitch.append(cents)
        if abs(ms) == 100:
            pair = [level(z, center, cents/100+12*math.log2(3)) for z in (x, y)]
            assert abs(pair[0]-pair[1]) < 1
            h3.append(pair[1])
    assert h3[0]-h3[1] > 6
    return dict(cents=pitch, thirdDb=h3)


def evaluate(x, y, split, midi=76):
    rows = []
    for z in (x, y):
        row = []
        for ms in (-60, -30, -15, 0, 15, 30, 60):
            target = midi+ms*(.002 if ms < 0 else .001)
            row.append(level(z, split+48*ms, target))
        rows.append(row)
    spans = [max(r)-min(r) for r in rows]
    print("F0 span", midi, spans, flush=True)
    assert spans[1] < 6
    if midi == 76:
        assert spans[1] < spans[0]
    return dict(spanDb=spans, levelsDb=rows)


def register(job, profile, reverse):
    # Short renderer probes keep the same absolute curve clocks.
    phones = [dict(job["phonemes"][4], startFrame=144000, symbol="u" if reverse else "i"),
              dict(job["phonemes"][5], endFrame=168000, symbol="i" if reverse else "u")]
    results = {}
    for midi in (72, 79, 81):
        part = dict(job, phonemes=phones, pcm=dict(job["pcm"], startFrame=144000, frameCount=24000),
                    notes=[dict(n, midi=n["midi"]+midi-76) for n in job["notes"]])
        pair = [samples(base64.b64decode(render(part, dict(job["capabilities"], curveJoin=flag),
                                                profile)["audio"])) for flag in (False, True)]
        results[str(midi)] = evaluate(*pair, 12000, midi)
    return results


def verify(root):
    source = rounded()
    (root / "mixed-bends.ostf").write_bytes(source)
    results = {}
    for name in ("extended", "compact-wide"):
        def save(label, data=source, join=True, prior=None):
            cmd = BASE+[name]+OPTIONS+SUPPORT+["--vowel-blend"]+(["--curve-join"] if join else [])
            return run(data, root / label, FULL+SUPPORT, routes={"voice.lead": cmd},
                       strict=True, mix=True, reuse=root / prior if prior else None)

        control = name+"-control"
        save(control, join=False)
        modes = save(name, prior=control)
        assert [r["mode"] for r in modes] == ["full", "reused"]
        old, raw, _ = previous(root / control, 0)
        job, pcm, states = previous(root / name, 0)
        for field in ("sourceSha256", "units", "notes", "phonemes", "pitchCurves", "tempos", "pcm"):
            assert old[field] == job[field]
        assert [p["symbol"] for p in job["phonemes"][4:6]] == ["i", "u"]
        assert previous(root / control, 1)[1] == previous(root / name, 1)[1]
        origin = job["pcm"]["startFrame"]
        split = 156000-origin
        x, y = samples(raw), samples(pcm)
        assert max(map(abs, y)) < 32767
        compare(root / (name+"-ab.wav"), (x, y))
        results[name] = evaluate(x, y, split)
        results[name].update(check_colour(x, y, split))
        results[name]["register"] = register(job, PROFILES[name], False)
        results[name]["reverseRegister"] = register(job, PROFILES[name], True)
        # Renderer-only reverse probe, independent of the authored lyrics.
        phones = list(job["phonemes"])
        phones[4], phones[5] = dict(phones[4], symbol="u"), dict(phones[5], symbol="i")
        reverse = [render(dict(req, phonemes=phones), req["capabilities"], PROFILES[name])
                   for req in (old, job)]
        u, v = [samples(base64.b64decode(r["audio"])) for r in reverse]
        results[name+"-reverse"] = evaluate(u, v, split)
        part = dict(job, resume=states[5], phonemes=job["phonemes"][5:],
                    pcm=dict(job["pcm"], startFrame=156000, frameCount=job["pcm"]["frameCount"]-split))
        result = render(part, job["capabilities"], PROFILES[name])
        assert base64.b64decode(result["audio"]) == pcm[2*split:]
        assert result["checkpoints"] == states[5:]
        edited = rounded(jump=1)
        modes = save(name+"-partial", edited, prior=name)
        assert [r["mode"] for r in modes] == ["partial", "reused"]
        save(name+"-fresh", edited)
        updated = previous(root / (name+"-partial"), 0)
        assert updated == previous(root / (name+"-fresh"), 0)
        assert (root / (name+"-partial/mix.wav")).read_bytes() == (root / (name+"-fresh/mix.wav")).read_bytes()
        assert updated[1] != pcm
    (root / "measurements.json").write_bytes(encode(results))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
