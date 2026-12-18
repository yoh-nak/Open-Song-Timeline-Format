"""Measure rising and falling pitch across two vowel changes in one phrase."""
import json
from pathlib import Path
import sys
import tempfile

from check_legato import matched
from check_melisma import pitch
from check_reattack import REPEAT
from check_voice_choices import encode
from check_vowel_entry import ENTRY, song
from continuous import EXTENDED, _syllable_slide
from negotiate import run
from reuse import previous

SLIDE = REPEAT + ["--syllable-slide"]


def blue():
    score = json.loads(song())
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "ああ、あおい"
    unit = score["lyrics"]["units"][3]
    unit.update(text="お", pronunciation="オ")
    unit["phonetics"][0]["symbols"] = ["o"]
    for track in score["tracks"]:
        clip = track["clips"][0]
        events = clip["vocalPerformances"][0]["phonemeEvents"]
        events[:] = [e for e in events if e["symbol"] != "m"]
        events[3]["symbol"] = "o"
        if track is score["tracks"][0]:
            events[2]["duration"] = 960
            for note, midi in zip(clip["notes"][2:], (64, 69, 65), strict=True):
                note["pitch"] = midi
    return score


def verify(root):
    data = encode(blue())
    (root / "aoi.ostf").write_bytes(data)

    def save(name, source=data, cmd=SLIDE, prior=None):
        return run(source, root / name, ENTRY, routes={"voice.lead": cmd}, strict=True, mix=True,
                   reuse=root / prior if prior else None)

    save("step", cmd=REPEAT)
    modes = save("slide", prior="step")
    assert [r["mode"] for r in modes] == ["full", "reused"]
    old, new = matched(root, ("step", "slide")).values()
    job = previous(root / "slide", 0)[0]
    assert previous(root / "step", 1)[1] == previous(root / "slide", 1)[1]
    for key in ("phonemes", "notes", "pitchCurves", "pcm", "tempos"):
        assert job[key] == previous(root / "step", 0)[0][key]
    origin = job["pcm"]["startFrame"]
    notes = {n["id"]: n for n in job["notes"]}
    curves = {c["targetNoteId"]: c for c in job["pitchCurves"]}
    events = job["phonemes"]
    results = []
    for i, length, delta in [(2, 3168, 500), (3, 2880, -400)]:
        left, right = events[i:i+2]
        stop = left["endFrame"]
        assert _syllable_slide(left, right, notes, curves, EXTENDED) == (length, delta)
        if i == 2:
            cut = stop-length-origin
            assert old[:cut] == new[:cut] and old[cut:cut+480] != new[cut:cut+480]
        for fields in (dict(startFrame=stop+1), dict(symbol="m"), dict(symbol=left["symbol"]),
                       dict(endFrame=stop+4799), dict(namespace="custom"), dict(unit_id=left["unit_id"])):
            assert _syllable_slide(left, dict(right, **fields), notes, curves, EXTENDED) == (0, 0)
        centers = [stop-length-576, stop-3*length//4, stop-length//2, stop-length//4, stop+960]
        def track(samples):
            return [pitch(samples, c-origin-360-64, 720) for c in centers]
        before, after = track(old), track(new)
        print(stop, "Hz", [round(x, 2) for x in before], [round(x, 2) for x in after], flush=True)
        assert all((y-x)*delta > 0 for x, y in zip(after, after[1:]))
        assert abs(after[2]-before[2]) > 20 and abs(after[-1]-before[-1]) < 2
        results.append(dict(frames=centers, stepHz=before, slideHz=after))
    (root / "measurements.json").write_bytes(encode(results))
    edited = blue()
    clip = edited["tracks"][0]["clips"][0]
    clip["notes"][3]["pitch"] -= 2
    changed = encode(edited)
    report = save("partial", changed, prior="slide")
    assert [r["mode"] for r in report] == ["partial", "reused"]
    save("fresh", changed)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    # One explicit curve on the middle o protects both adjacent boundaries.
    curves = clip["vocalPerformances"][0]["pitchCurves"]
    curves.append(dict(curves[0], id="curve.middle", targetNoteId=clip["notes"][3]["id"]))
    protected = encode(edited)
    save("curve", protected, REPEAT)
    save("protected", protected)
    assert (root / "curve/mix.wav").read_bytes() == (root / "protected/mix.wav").read_bytes()
    print("Reattack prefix, two curve guards, lower reuse and exact partial mix verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
