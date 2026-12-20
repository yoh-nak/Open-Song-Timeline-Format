"""Check a tempo change inside an anticipated IPA /s/ in two voices."""
from fractions import Fraction
import base64
import json
from pathlib import Path
import secrets
import sys

from check_sibilant_entry import (blind, check_pack, check_page, command, continuous, db,
                                  encode, excerpt, lyric, page, previous, read, run, samples)


def score(bpm):
    data = json.loads(lyric("s"))
    changes = data["timeline"]["tempoChanges"]
    for track in data["tracks"]:
        clip = track["clips"][0]
        i, s, a = clip["vocalPerformances"][0]["phonemeEvents"][24:27]
        i["duration"] += 64
        s.update(start=a["start"]-32, duration=32)
        if bpm != 200:
            end = clip["start"]+a["start"]
            changes.extend([dict(at=end-16,bpm=bpm), dict(at=end,bpm=200)])
    changes.sort(key=lambda c:c["at"])
    return encode(data)


TEMPOS = (200, 250, 260, 225, 175, 143)


def engine(enabled):
    return command(True)+(["--brief-s-join"] if enabled else [])


def render(root):
    root.mkdir(parents=True)
    for enabled in (False, True):
        prior = None
        for bpm in TEMPOS:
            data = score(bpm)
            if not enabled:
                (root/f"{bpm}.ostf").write_bytes(data)
            folder = root/f"{bpm}-{'revised' if enabled else 'base'}"
            reports = run(data,folder,engine(enabled),strict=True,mix=True,reuse=prior)
            print(folder.name,[r["mode"] for r in reports],flush=True)
            prior = folder

def verify_time(job, data, voice, consonant="s", *, vowel="i"):
    # Rebuild the tempo integral independently from the score, rounding
    # only the final absolute position, never a segment or a duration.
    changes = data["timeline"]["tempoChanges"]
    clip = data["tracks"][voice]["clips"][0]

    def frame(tick):
        total = Fraction(0)
        for k, point in enumerate(changes):
            end = min(tick,changes[k+1]["at"]) if k+1<len(changes) else tick
            total += Fraction(max(0,end-point["at"])*60*48000, data["ppq"]*point["bpm"])
        return round(total)

    phones = clip["vocalPerformances"][0]["phonemeEvents"]
    for source, events in ((clip["notes"],job["notes"]), (phones,job["phonemes"])):
        for item, event in zip(source,events,strict=True):
            tick = clip["start"]+item["start"]
            assert event["id"] == item["id"]
            assert event["startFrame"] == frame(tick)
            assert event["endFrame"] == frame(tick+item["duration"])
    for curve in job["pitchCurves"]:
        for point in curve["points"]:
            assert point["frame"] == frame(clip["start"]+point["at"])
    i,s,a = job["phonemes"][24:27]
    assert [e["symbol"] for e in (i,s,a)] == [vowel,consonant,"a"]
    assert i["endFrame"] == s["startFrame"]
    assert s["endFrame"] == a["startFrame"] == job["notes"][13]["startFrame"]
    return s["startFrame"],s["endFrame"]


def check_ramp(raw, pos):
    # Hold both windows fixed and vary only the duration sent to the gate.
    base = raw[2*(pos-432):2*(pos+144)]
    levels = []
    for frames in range(287,434):
        x = bytearray(base)
        continuous._support_before_s(x,432,5760,frames,front=True,brief=True)
        assert x[:288] == base[:288] and x[862:] == base[862:]
        if frames<=288:
            assert x == base
        levels.append(db(samples(bytes(x))[288:432]))
    assert all(a<=b for a,b in zip(levels,levels[1:]))
    assert 4 < levels[-1]-levels[0] <= 5.01
    assert max(b-a for a,b in zip(levels,levels[1:])) < .06
    for front,duration in ((False,5760),(True,2400),(True,1440)):
        x,y = bytearray(base),bytearray(base)
        continuous._support_before_s(x,432,duration,420,front=front,brief=True)
        continuous._support_before_s(y,432,duration,420,front=front)
        assert x == y


def verify(root):
    rows = []
    for bpm in TEMPOS:
        data = score(bpm)
        assert (root/f"{bpm}.ostf").read_bytes() == data
        old,new = root/f"{bpm}-base",root/f"{bpm}-revised"
        for voice in (0,1):
            ref,x,states = previous(old,voice)
            job,y,resumed = previous(new,voice)
            assert {k for k in ref if ref[k]!=job[k]} == {"capabilities","requestId"}
            assert job["capabilities"]["briefSJoin"] and "-briefsjoin/1" in job["capabilities"]["engineId"]
            assert states == resumed and len(x) == len(y)
            start,stop = verify_time(job,json.loads(data),voice)
            offset = job["pcm"]["startFrame"]
            pos = start-offset
            assert x[:2*(pos-288)] == y[:2*(pos-288)] and x[2*(pos-1):] == y[2*(pos-1):]
            a,b = samples(x),samples(y)
            hiss = db(a[pos:pos+144])
            before,after = [hiss-db(z[pos-144:pos]) for z in (a,b)]
            if stop-start>=576 or before<=0:
                assert x == y
            else:
                assert 0 <= after < before and before-after<=5.01
            assert max(map(abs,b[pos-288:pos]))<=max(map(abs,a[pos-432:pos]))
            if bpm==250 and voice:
                check_ramp(x,pos)
            if bpm==225 or (bpm==260 and voice):
                # Resume in the correction, at the hiss, and inside its tempo change.
                cuts = (start-432,start-96,start,start+240,stop+480)
                pieces = [excerpt(new,voice,l,r,engine(True))[0] for l,r in zip(cuts,cuts[1:])]
                assert b"".join(pieces) == y[2*(pos-432):2*(stop+480-offset)]
            rows.append(dict(bpm=bpm,voice=voice,start=start,stop=stop,before=before,after=after))
            print(bpm,voice,stop-start,round(before,3),round(after,3),flush=True)
    (root/"anticipation.json").write_bytes(encode(rows))
    trials = [(str(bpm),part) for bpm in TEMPOS if bpm!=143 for part in ("lower","duet")]
    blind(root,secrets.randbits(63),cases=trials,reader=read)
    page(root,trials,frames=41311)
    check_pack(root,trials,reader=read,frames=41311)
    check_page(root,trials,frames=41311)


def verify_edit(root):
    data = json.loads(score(225))
    i,s = data["tracks"][1]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][24:26]
    i["duration"] -= 1
    s["start"] -= 1
    s["duration"] += 1
    prior = root/"225-revised"
    target = root/"earlier"
    reports = run(encode(data),target,engine(True),strict=True,mix=True,reuse=prior)
    print([r["mode"] for r in reports],flush=True)
    assert [r["mode"] for r in reports] == ["reused","full"]
    assert previous(target,0)[1:] == previous(prior,0)[1:]
    job,x,states = previous(target,1)
    start,stop = verify_time(job,data,1)
    original = previous(prior,1)[0]["phonemes"][25]
    assert start == original["startFrame"]-15 and stop == original["endFrame"]
    # The engine contract invalidates the changed alignment. With the new
    # boundaries held fixed, a pitch-only edit can resume from a checkpoint.
    data["tracks"][1]["clips"][0]["notes"][12]["pitch"] -= 1
    changed = root/"pitch"
    reports = run(encode(data),changed,engine(True),strict=True,mix=True,reuse=target)
    assert [r["mode"] for r in reports] == ["reused","partial"]
    assert previous(changed,0)[1:] == previous(target,0)[1:]
    job,y,states = previous(changed,1)
    assert y != x and verify_time(job,data,1) == (start,stop)
    full = continuous.render(job,job["capabilities"],continuous.PROFILES["compact-unrounded"])
    assert base64.b64decode(full["audio"]) == y and full["checkpoints"] == states


if __name__ == "__main__":
    root = Path(sys.argv[1])
    render(root)
    verify(root)
    verify_edit(root)
