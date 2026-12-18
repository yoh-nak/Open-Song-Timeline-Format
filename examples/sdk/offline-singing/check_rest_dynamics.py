"""Check breath-level continuity without reusing sound across a rest."""
import base64
import json
import math
from pathlib import Path
import sys
import tempfile

from check_join import rms
from check_legato import matched
from check_melisma import pitch
from check_rest_entry import SMOOTH
from check_short_rest import phrase
from check_voice_choices import encode
from continuous import BREATH_LIMIT, EXTENDED, _carry_breath, render
from negotiate import run
from reuse import previous

CARRY = SMOOTH + ["--rest-dynamics"]


def verify(root):
    def save(label, data, cmd=CARRY, prior=None):
        return run(data, root / label, SMOOTH, routes={"voice.lead": cmd},
                   strict=True, mix=True, reuse=root / prior if prior else None)

    results = {}
    for ticks in (24, 120, 240, 0):
        label = f"gap-{ticks*50//48}"
        data = phrase(ticks)
        (root / (label+".ostf")).write_bytes(data)
        control = label+"-control"
        save(control, data, SMOOTH)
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
        def level(x):
            return 20*math.log10(rms(x[start+3840:start+5760])/32768)
        a, b = level(old), level(new)
        cents = 1200*math.log2(pitch(new, start+4800)/pitch(old, start+4800))
        print(label, a, b, cents, flush=True)
        results[label] = dict(controlDbfs=a, carryDbfs=b, cents=cents)
        assert abs(cents) < .5
        if ticks in (0, 240):
            assert old == new
            continue
        assert b > a+1
        shape = dict(job["pcm"], startFrame=108000, frameCount=job["pcm"]["frameCount"]-start)
        suffix = dict(job, resume=states[2], phonemes=job["phonemes"][2:], pcm=shape)
        answer = render(suffix, job["capabilities"], EXTENDED)
        assert base64.b64decode(answer["audio"]) == pcm[2*start:]
        assert answer["checkpoints"] == states[2:]
        # Direct engine control with a different lyric phrase after the gap.
        units = [dict(u, phraseId="next") if u["id"] == job["phonemes"][2]["unit_id"] else u
                 for u in job["units"]]
        boundary = render(dict(job, units=units), job["capabilities"], EXTENDED)
        assert base64.b64decode(boundary["audio"]) == previous(root / control, 0)[1]
    # The second gap retains a blend of the first and second breath levels.
    edited = json.loads(phrase(120))
    events = edited["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    events[4]["duration"] -= 48
    data = encode(edited)
    (root / "two-rests.ostf").write_bytes(data)
    save("two-control", data, SMOOTH)
    save("two", data)
    matched(root, ("two-control", "two"))
    job, pcm, states = previous(root / "two", 0)
    offset = 204000-job["pcm"]["startFrame"]
    assert not any(pcm[2*(offset-2400):2*offset])
    shape = dict(job["pcm"], startFrame=204000, frameCount=job["pcm"]["frameCount"]-offset)
    suffix = dict(job, resume=states[-1], phonemes=job["phonemes"][-1:], pcm=shape)
    assert base64.b64decode(render(suffix, job["capabilities"], EXTENDED)["audio"]) == pcm[2*offset:]
    age, points = 0, ()
    for _ in range(500):
        age, points = _carry_breath(age+240, 961, points)
    assert len(points) < 194 and points[-1][0] == BREATH_LIMIT
    assert 0 < sum(w for _, w in points) <= 1.0000001
    edited = json.loads(phrase(24))
    edited["tracks"][0]["clips"][0]["notes"][3]["pitch"] -= 2
    source = encode(edited)
    modes = save("partial", source, prior="gap-25")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    assert modes[0]["resumedAt"] == 108000
    save("fresh", source)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(results))
    print("Verified phrase guards, silence, pitch, resumes, harmony and partial mix")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
