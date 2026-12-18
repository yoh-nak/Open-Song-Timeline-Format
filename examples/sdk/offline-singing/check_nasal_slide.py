"""Measure continuous F0 in leading n and m without moving either onset."""
import base64
from pathlib import Path
import sys
import tempfile

from check_legato import matched
from check_melisma import pitch
from check_nasal_n import longer_phrase
from check_soft_ending import SOFT_END
from check_voice_choices import encode
from continuous import EXTENDED, _consonant_offset, render
from negotiate import run
from reuse import previous

CONTROL = SOFT_END + ["--syllable-slide"]
SLIDE = CONTROL + ["--nasal-slide"]


def verify(root):
    source = encode(longer_phrase())
    (root / "name.ostf").write_bytes(source)

    def save(label, data=source, cmd=SLIDE, prior=None):
        return run(data, root / label, CONTROL, routes={"voice.lead": cmd}, strict=True, mix=True,
                   reuse=root / prior if prior else None)

    save("step", cmd=CONTROL)
    modes = save("slide", prior="step")
    assert [r["mode"] for r in modes] == ["full", "reused"]
    old, new = matched(root, ("step", "slide")).values()
    job, pcm, states = previous(root / "slide", 0)
    control = previous(root / "step", 0)[0]
    assert previous(root / "slide", 1)[1] == previous(root / "step", 1)[1]
    for key in ("phonemes", "notes", "pitchCurves", "pcm", "tempos"):
        assert job[key] == control[key]
    origin = job["pcm"]["startFrame"]
    assert old[:102000-origin] == new[:102000-origin]
    notes = {n["id"]: n for n in job["notes"]}
    curves = {c["targetNoteId"]: c for c in job["pitchCurves"]}
    results = {}
    for i, start, symbol, offset in [(3, 102000, "n", -100), (5, 150000, "m", 100)]:
        left, nasal, vowel = job["phonemes"][i-1:i+2]
        assert nasal["symbol"] == symbol and nasal["startFrame"] == start
        assert nasal["endFrame"] == vowel["startFrame"] == start+6000
        assert _consonant_offset(left, nasal, notes, curves, {symbol}) == offset
        for fields in (dict(startFrame=start+1), dict(endFrame=start+1200),
                       dict(namespace="other"), dict(unit_id=left["unit_id"])):
            assert not _consonant_offset(left, dict(nasal, **fields), notes, curves, {symbol})
        # From 101 ms the resonances move toward the vowel. A period fit
        # spanning that change is biased even in the fixed-pitch control.
        times = [12, 30, 45, 60, 80, 90, 100, 110, 120, 140, 160]
        def contour(samples):
            return [pitch(samples, start-origin+48*t-360-64, 720) for t in times]
        before, after = contour(old), contour(new)
        print(symbol, [round(x, 2) for x in before], [round(x, 2) for x in after], flush=True)
        assert all((b-a)*offset < 0 for a, b in zip(after[:5], after[1:6]))
        assert abs(after[0]-before[0]) > 14
        target = 440*2**((notes[nasal["resolvedNoteId"]]["midi"]-69)/12)
        assert all(abs(after[k]-target) < .5 for k in (5, 9, 10))
        assert all(abs(a-b) < .5 for a, b in zip(after[5:], before[5:]))
        results[symbol] = dict(ms=times, stepHz=before, slideHz=after)
        shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-start+origin)
        suffix = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
        answer = render(suffix, job["capabilities"], EXTENDED)
        assert base64.b64decode(answer["audio"]) == pcm[2*(start-origin):]
        assert answer["checkpoints"] == states[i:]
    (root / "measurements.json").write_bytes(encode(results))
    edited = longer_phrase()
    clip = edited["tracks"][0]["clips"][0]
    clip["notes"][2]["pitch"] += 2
    changed = encode(edited)
    reports = save("partial", changed, prior="slide")
    assert [r["mode"] for r in reports] == ["partial", "reused"]
    save("fresh", changed)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    curves = clip["vocalPerformances"][0]["pitchCurves"]
    curves.append(dict(curves[0], id="curve.na", targetNoteId=clip["notes"][2]["id"]))
    protected = encode(edited)
    save("curve", protected, CONTROL)
    save("protected", protected)
    assert (root / "curve/mix.wav").read_bytes() == (root / "protected/mix.wav").read_bytes()
    print("Both pre-note resumes, curve guard, lower PCM and exact partial mix verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
