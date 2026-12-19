"""Measure pre-rest decay without filling authored gaps or changing the next onset."""
import base64
import json
import math
from pathlib import Path
import sys
import tempfile

from check_join import rms
from check_legato import matched
from check_voice_choices import encode
from check_vowel_entry import ENTRY, song
from continuous import EXTENDED, PHRASE_END, render
from negotiate import run
from reuse import previous

REST = ENTRY + ["--short-rest"]


def phrase(ticks):
    score = json.loads(song())
    events = score["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    events[1]["duration"] = 960-ticks
    return encode(score)


def db(samples, stop):
    return 20*math.log10(rms(samples[stop-4800:stop-2880])/32768)


def verify(root):
    def save(label, data, cmd=REST, prior=None):
        return run(data, root / label, ENTRY, routes={"voice.lead": cmd},
                   strict=True, mix=True, reuse=root / prior if prior else None)

    results = {}
    for ticks in (24, 120, 240, 0):
        label = f"gap-{ticks*50//48}"
        control = label+"-control"
        data = phrase(ticks)
        (root / (label+".ostf")).write_bytes(data)
        save(control, data, ENTRY)
        modes = save(label, data, prior=control)
        assert [r["mode"] for r in modes] == ["full", "reused"]
        before, after = matched(root, (control, label)).values()
        job, pcm, states = previous(root / label, 0)
        old = previous(root / control, 0)[0]
        for key in ("notes", "phonemes", "units", "pitchCurves", "tempos", "pcm", "sourceSha256"):
            assert job[key] == old[key]
        assert previous(root / label, 1)[1] == previous(root / control, 1)[1]
        origin = job["pcm"]["startFrame"]
        start = job["phonemes"][2]["startFrame"]-origin
        stop = job["phonemes"][1]["endFrame"]-origin
        assert start+origin == 108000 and start-stop == ticks*50
        assert not any(after[stop:start])
        assert before[:stop-PHRASE_END] == after[:stop-PHRASE_END]
        assert before[start:] == after[start:]
        a, b = db(before, stop), db(after, stop)
        print(label, a, b, "last sample", before[stop-1], after[stop-1], flush=True)
        results[label] = dict(controlDbfs=a, restDbfs=b, gapFrames=start-stop)
        if ticks == 0:
            assert before == after
        elif ticks == 240:
            assert before[:stop-144] == after[:stop-144] and a == b
            assert after[stop-1] == 0
        else:
            assert b > a+2 and after[stop-1] == 0
            for i in (1, 2):
                frame = states[i]["frame"]
                shape = dict(job["pcm"], startFrame=frame, frameCount=job["pcm"]["frameCount"]-frame+origin)
                suffix = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
                answer = render(suffix, job["capabilities"], EXTENDED)
                assert base64.b64decode(answer["audio"]) == pcm[2*(frame-origin):]
                assert answer["checkpoints"] == states[i:]
    # The SDK invalidates this voice when any phoneme boundary moves.
    modes = save("early", phrase(120), prior="gap-25")
    assert [r["mode"] for r in modes] == ["full", "reused"]
    assert (root / "early/mix.wav").read_bytes() == (root / "gap-125/mix.wav").read_bytes()
    edited = json.loads(phrase(24))
    edited["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][4]["duration"] -= 24
    modes = save("late", encode(edited), prior="gap-25")
    assert [r["mode"] for r in modes] == ["full", "reused"]
    edited["tracks"][0]["clips"][0]["notes"][3]["pitch"] -= 2
    source = encode(edited)
    modes = save("partial", source, prior="late")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", source)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(results))
    print("Verified silence, onset, resumes, harmony, full rests and partial mix")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
