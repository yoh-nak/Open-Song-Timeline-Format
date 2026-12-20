"""Compare short rests with the same connected melody, before and after host velocity."""
from pathlib import Path
import json
import secrets
import sys

from check_velocity_host import (SINGERS, apply, blind, check_pack, check_page, command,
                                 db, encode, engine, listen, page, previous, read, run,
                                 samples, score, verify_time)
from check_linked_i_body import continuous, excerpt
import base64


def route(singer):
    return command(singer)+["--linked-i-body", "--gap-i-body"]


def render(root, dry):
    for singer in SINGERS:
        for gap in (16, 64, 0, 128):
            name = f"{singer}-{gap}"
            data = score(gap)
            old = dry/f"{name}-base"
            assert (dry/f"{name}.ostf").read_bytes() == data
            dest = root/f"{name}-engine"
            reports = run(data, dest, engine(True), routes={"voice.lower": route(singer)},
                          strict=True, mix=True, reuse=old)
            print(name, [r["mode"] for r in reports], flush=True)
            apply(data, old, root/f"{name}-base")
            apply(data, dest, root/f"{name}-revised")

def sweep(root, dry, singer):
    from checkpoint_excerpt import plan
    def body(folder, midi):
        job, _, states = previous(folder, 1)
        part = plan(job, states, 174071, 185951)
        assert part["phonemes"][0]["symbol"] == "ɯ"
        part["notes"] = [dict(n, midi=midi) if n["id"] == "lower.12" else n for n in part["notes"]]
        part["phonemes"] = part["phonemes"][:3]
        part["pcm"]["frameCount"] = part["phonemes"][-1]["endFrame"]-174071
        audio = continuous.render(part, job["capabilities"], continuous.PROFILES[singer])["audio"]
        return level(base64.b64decode(audio), 177911-174071)
    rows = []
    for midi in (67,69,70,72,74,76):
        joined = body(dry/f"{singer}-0-base", midi)
        before = body(dry/f"{singer}-16-base", midi)
        after = body(root/f"{singer}-16-engine", midi)
        print(singer, midi, round(before-joined, 3), round(after-joined, 3), flush=True)
        rows.append(dict(singer=singer, midi=midi, joined=joined, before=before, after=after))
    return rows


def level(raw, pos=177911-25920):
    return db(samples(raw)[pos+480:pos+5160])


def guards(root):
    job, pcm, _ = previous(root/"compact-unrounded-16-engine", 1)
    left, right = job["phonemes"][23:25]
    notes = {n["id"]: n for n in job["notes"]}
    curves = {c["targetNoteId"]: c for c in job["pitchCurves"]}
    def reference(a=left, b=right, bends=curves, gap=240):
        return continuous._gap_i_reference(pcm, job["pcm"]["startFrame"], a, b, notes, bends, gap)
    assert reference() == (178, 255)
    assert reference(gap=1440) == (0, 0)
    assert reference(a=dict(left, namespace="private")) == (0, 0)
    assert reference(b=dict(right, unit_id=left["unit_id"])) == (0, 0)
    assert reference(bends={right["resolvedNoteId"]: {}}) == (0, 0)
    points = curves[left["resolvedNoteId"]]["points"]
    for index in (-1, -2):
        altered = list(points)
        altered[index] = dict(points[index], value=1)
        assert reference(bends={left["resolvedNoteId"]: dict(points=altered)}) == (0, 0)


def verify(root, dry):
    guards(root)
    trials, rows, scan = [], [], []
    for singer in SINGERS:
        joined = level(previous(dry/f"{singer}-0-base", 1)[1])
        for gap in (0, 16, 64, 128):
            name = f"{singer}-{gap}"
            old, dest = dry/f"{name}-base", root/f"{name}-engine"
            lead, main, states = previous(dest, 0)
            assert previous(old, 0)[1:] == (main, states)
            ref, x, first = previous(old, 1)
            job, y, second = previous(dest, 1)
            caps = job["capabilities"]
            assert caps["gapIBody"] and caps["engineId"].endswith("-gapibody/1")
            assert caps["range"]["stateFormat"] == ref["capabilities"]["range"]["stateFormat"].replace(
                "+nasal-core/4", "+nasal-core/5")
            assert {k for k in job if ref[k] != job[k]} == {"requestId", "capabilities"}
            data = json.loads(score(gap))
            verify_time(lead, data, 0)
            verify_time(job, data, 1)
            assert lead["pcm"] == job["pcm"] and len(job["tempos"]) == 6
            edge = job["phonemes"][24]["startFrame"]
            pos = edge-job["pcm"]["startFrame"]
            assert edge == 177911 and pos == 151991
            assert x[:2*pos] == y[:2*pos] and x[2*(pos+5160):] == y[2*(pos+5160):]
            assert not any(y[2*(pos-15*gap):2*pos])
            changed = gap in (16, 64)
            assert (x != y) == changed
            for index, (a,b) in enumerate(zip(first,second,strict=True)):
                assert a["eventId"] == b["eventId"] and a["frame"] == b["frame"]
                u,v = [base64.b64decode(c["state"]) for c in (a,b)]
                # In these profiles the extra two bytes precede the slide and breath history.
                assert u == v[:117]+v[119:]
                assert any(v[117:119]) == (index == 24 and changed)
            before, after = level(x), level(y)
            for key, target in (("base", before), ("revised", after)):
                f = root/f"{name}-{key}"
                assert read(f/"0.wav") == main
                assert abs(level(read(f/"1.wav"))-target+6) < .001
            rows.append(dict(singer=singer, gapMs=gap*15/48, joined=joined, before=before, after=after))
            if changed:
                assert abs(after-joined) < abs(before-joined)
                trials.extend([(name,"lower"),(name,"duet")])
                cuts = (edge-gap*15-480, edge-gap*15//2, edge, edge+720, edge+3600, edge+5640)
                parts = [excerpt(dest,1,l,r,route(singer))[0] for l,r in zip(cuts,cuts[1:])]
                origin = job["pcm"]["startFrame"]
                assert b"".join(parts) == y[2*(cuts[0]-origin):2*(cuts[-1]-origin)]
                try:
                    excerpt(dest,1,edge,edge+480,command(singer)+["--linked-i-body"])
                except ValueError as exc:
                    assert "capabilities changed" in str(exc)
                else:
                    raise AssertionError("incompatible checkpoint reused")
            print(name, round(before-joined,3), round(after-joined,3), flush=True)
        scan.extend(sweep(root, dry, singer))
    for r in scan:
        if r["midi"] == 67:
            assert r["before"] == r["after"]
        else:
            assert abs(r["after"]-r["joined"]) < abs(r["before"]-r["joined"])
    (root/"levels.json").write_bytes(encode(dict(gaps=rows, intervals=scan)))
    blind(root, secrets.randbits(63), cases=trials, reader=listen)
    page(root, trials, frames=278711)
    check_pack(root, trials, reader=listen, frames=278711)
    check_page(root, trials, frames=278711)


if __name__ == "__main__":
    dry, root = map(Path, sys.argv[1:])
    root.mkdir(parents=True)
    render(root, dry)
    verify(root, dry)
