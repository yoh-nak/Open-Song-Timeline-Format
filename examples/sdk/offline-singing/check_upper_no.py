"""A rising octave into /no/ and a late pitch-curve edit in a duet."""
import json
from pathlib import Path
import secrets
import sys

from check_low_no import (PROFILES, blind, check_pack, check_page, command, db,
                          encode, page, previous, run, samples, trace)
from check_upper_o import CASES, phrase, take


def octave(bend=0):
    data = json.loads(phrase())
    clip = data["tracks"][0]["clips"][0]
    clip["notes"][4]["pitch"] = 65
    if bend:
        clip["vocalPerformances"][0]["pitchCurves"].insert(-1, dict(
            id="curve.lead.5", targetNoteId="lead.5", unit="cents", interpolation="linear",
            points=[dict(at=2416, value=bend), dict(at=2496, value=0)]))
    return encode(data)


def measure(old, new, name, bend):
    ref, prior, points = previous(old, 0)
    job, raw, states = previous(new, 0)
    assert ref["capabilities"]["engineId"] != job["capabilities"]["engineId"]
    for field in ("sourceSha256", "notes", "phonemes", "pitchCurves", "pcm"):
        assert ref[field] == job[field]
    assert points == states
    assert [states[i]["frame"] for i in (10, 11)] == [52400, 53840]
    assert trace(ref, points, 10, name, prior) == trace(job, states, 10, name, raw)
    assert previous(old, 1)[1:] == previous(new, 1)[1:]
    a, b = samples(prior), samples(raw)
    end = 53840-job["pcm"]["startFrame"]
    assert a[:end-864+1] == b[:end-864+1] and a[end-1:] == b[end-1:]

    def gap(x):
        return db(x[end-576:end-288])-db(x[end-288:end])

    delta = db(b[end-1440:end])-db(a[end-1440:end])
    assert abs(delta) < .001 and 0 < gap(b) < gap(a)
    row = dict(name=name, bend=bend, before=gap(a), after=gap(b), nasalDeltaDb=delta)
    print(row, flush=True)
    return row


def verify(root):
    root.mkdir(parents=True)
    data, edit = octave(), octave(60)
    (root/"duet.ostf").write_bytes(data)
    (root/"bend.ostf").write_bytes(edit)
    rows = []
    for name in PROFILES:
        cmd = command(name)+["--low-no-balance", "--upper-o", "--upper-no"]
        cmd[1] = str(Path(__file__).with_name("continuous.py").resolve())
        old, new = root/(name+"-base"), root/(name+"-revised")
        run(data, old, cmd[:-1], strict=True, mix=True)
        run(data, new, cmd, strict=True, mix=True)
        rows.append(measure(old, new, name, 0))
        partial, fresh = root/(name+"-partial"), root/(name+"-fresh")
        reports = run(edit, partial, cmd, strict=True, mix=True, reuse=new)
        assert [r["mode"] for r in reports] == ["partial", "reused"]
        run(edit, fresh, cmd, strict=True, mix=True)
        for voice in (0, 1):
            assert previous(partial, voice) == previous(fresh, voice)
        assert (partial/"mix.wav").read_bytes() == (fresh/"mix.wav").read_bytes()
        control = root/(name+"-bend-base")
        run(edit, control, cmd[:-1], strict=True, mix=True)
        rows.append(measure(control, fresh, name, 60))
    (root/"measurements.json").write_bytes(encode(rows))
    blind(root, secrets.randbits(63), cases=CASES, reader=take)
    page(root, CASES, frames=51680)
    check_pack(root, CASES, reader=take, frames=51680)
    check_page(root, CASES, frames=51680)


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
