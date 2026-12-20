"""Check the first two 8 ms windows of a rising nasal after a 5 ms rest."""
from pathlib import Path
import secrets
import sys

from check_low_no import (PROFILES, blind, check_pack, check_page, db, encode, page,
                          previous, run, samples, trace)
from check_ni_rise import ascending
from check_upper_o import CASES, take
from check_wind_path import engine, same


def measure(old, new, name):
    ref, before, points = previous(old, 0)
    job, after, states = previous(new, 0)
    assert ref["capabilities"]["engineId"] != job["capabilities"]["engineId"]
    for field in ("sourceSha256", "phonemes", "notes", "pitchCurves", "pcm"):
        assert ref[field] == job[field]
    assert points == states and previous(old, 1)[1:] == previous(new, 1)[1:]
    assert job["phonemes"][15]["endFrame"] == 124176
    assert [states[k]["frame"] for k in (16, 17)] == [124416, 126720]
    assert trace(ref, points, 16, name, before) == trace(job, states, 16, name, after)
    a, b = samples(before), samples(after)
    s = 124416-job["pcm"]["startFrame"]
    assert not any(b[s-240:s])
    assert a[:s+49] == b[:s+49] and a[s+383:] == b[s+383:]
    assert max(map(abs, b[s:s+768])) <= max(map(abs, a[s:s+768]))
    first, revised, second = db(a[s:s+384]), db(b[s:s+384]), db(b[s+384:s+768])
    assert 0 < second-revised < second-first and 2 < revised-first < 3
    row = dict(name=name, firstDb=first, revisedDb=revised, secondDb=second,
               beforeStep=second-first, afterStep=second-revised)
    print(row, flush=True)
    return row


def verify(root):
    root.mkdir(parents=True)
    data, edit = ascending(10), ascending(10, 70)
    (root/"duet.ostf").write_bytes(data)
    (root/"edit.ostf").write_bytes(edit)
    rows = []
    for name in PROFILES:
        cmd = engine(name)+["--close-support", "--short-close-support", "--front-i",
                            "--gap-nasal-power", "--rest-nasal-slide", "--gap-nasal-rise",
                            "--gap-nasal-onset"]
        old, new = root/(name+"-base"), root/(name+"-revised")
        run(data, old, cmd[:-1], strict=True, mix=True)
        run(data, new, cmd, strict=True, mix=True)
        rows.append(measure(old, new, name))
        partial, fresh = root/(name+"-partial"), root/(name+"-fresh")
        reports = run(edit, partial, cmd, strict=True, mix=True, reuse=new)
        assert [r["mode"] for r in reports] == ["partial", "reused"]
        run(edit, fresh, cmd, strict=True, mix=True)
        same(partial, fresh)
    (root/"measurements.json").write_bytes(encode(rows))
    blind(root, secrets.randbits(63), cases=CASES, reader=take)
    page(root, CASES, frames=170400)
    check_pack(root, CASES, reader=take, frames=170400)
    check_page(root, CASES, frames=170400)


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
