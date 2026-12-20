"""Compare the first voiced cycles of /a/ after an anticipated /s/."""
import base64
import json
from pathlib import Path
import secrets
import sys
import wave

from negotiate import UnsupportedPhonemes

from check_brief_s_join import (TEMPOS, blind, check_pack, check_page, continuous, db, encode,
                                engine, excerpt, page, previous, read, run, samples, score, verify_time)


def command(enabled):
    return engine(True)+(["--s-voicing-ease"] if enabled else [])


def render(root):
    root.mkdir(parents=True)
    for bpm in TEMPOS:
        data = score(bpm)
        (root/f"{bpm}.ostf").write_bytes(data)
        for enabled in (False,True):
            folder = root/f"{bpm}-{'revised' if enabled else 'base'}"
            run(data,folder,command(enabled),strict=True,mix=True)
            print(folder.name,flush=True)


def switch(root):
    data = score(200)
    for enabled in (False, True):
        mode = "revised" if enabled else "base"
        prior = root/f"200-{mode}"
        dest = root/f"extended-{mode}"
        cmd = command(enabled)
        alt = cmd.copy()
        alt[alt.index("--singer")+1] = "extended"
        reports = run(data,dest,cmd,routes={"voice.lower":alt},strict=True,mix=True,reuse=prior)
        assert [r["mode"] for r in reports] == ["reused","full"]
        assert previous(dest,0)[1:] == previous(prior,0)[1:]
        old,x,_ = previous(prior,1)
        new,y,_ = previous(dest,1)
        assert x != y and new["capabilities"]["engineId"] != old["capabilities"]["engineId"]
        assert not new["unsupported"]
        for key in ("pcm","phonemes","notes","pitchCurves","units"):
            assert old[key] == new[key]
        print(mode, "extended lower",flush=True)


def unsupported(root):
    cmd = command(True)
    alt = cmd.copy()
    alt[alt.index("--singer")+1] = "compact"
    dest = root/"missing"
    try:
        run(score(200),dest,cmd,routes={"voice.lower":alt},strict=True,mix=True)
    except UnsupportedPhonemes as error:
        lead,lower = error.report["voices"]
        assert error.report["blockedVoiceCount"] == error.report["unsupportedEventCount"] == 1
        assert not lead["unsupported"] and lower["voiceId"] == "voice.lower"
        assert lower["unsupported"] == [dict(eventId="lower.11.p1",alphabet="ipa",symbol="ɯ")]
        assert not dest.exists()
    else:
        raise AssertionError("missing IPA was accepted")


def listen(folder,part):
    if part!="lead":
        return read(folder,part)
    with wave.open(str(folder/"0.wav"),"rb") as stream:
        stream.setpos(151000-25920)
        return samples(stream.readframes(41311))


def levels(x,pos):
    hiss,head,pulse,body = [db(x[pos+k*144:pos+(k+1)*144]) for k in (-1,0,1,2)]
    return dict(entry=head-hiss,rise=pulse-head,body=body-pulse)


def verify(root):
    unsupported(root)
    rows,trials = [],[]
    for name in [str(t) for t in TEMPOS]+["extended"]:
        bpm = 200 if name=="extended" else int(name)
        assert (root/f"{bpm}.ostf").read_bytes() == score(bpm)
        old,new = root/f"{name}-base",root/f"{name}-revised"
        for voice,part in enumerate(("lead","lower")):
            ref,x,states = previous(old,voice)
            job,y,other = previous(new,voice)
            assert {k for k in ref if ref[k]!=job[k]} == {"capabilities","requestId"}
            assert job["capabilities"]["sVoicingEase"] and "-svoicing/1" in job["capabilities"]["engineId"]
            assert states == other and len(x)==len(y)
            _,start = verify_time(job,json.loads(score(bpm)),voice)
            pos = start-job["pcm"]["startFrame"]
            assert x[:2*(pos+1)]==y[:2*(pos+1)] and x[2*(pos+288):]==y[2*(pos+288):]
            if part=="lead":
                active = name in ("225","175")
            else:
                active = name in ("200","250","260","225","extended")
            assert (x!=y) == active
            if not active:
                continue
            a,b = samples(x),samples(y)
            before,after = levels(a,pos),levels(b,pos)
            assert before["entry"] < after["entry"] <= 0
            assert 0 < after["rise"] < before["rise"]
            assert abs(after["body"]) < after["rise"]
            assert max(map(abs,b[pos:pos+432])) <= max(map(abs,a[pos:pos+432]))
            assert all(l*r>=0 for l,r in zip(a[pos:pos+288],b[pos:pos+288]))
            rows.append(dict(name=name,voice=part,before=before,after=after))
            print(name,part,round(before["entry"],3),round(after["entry"],3),flush=True)
            trials.append((name,part))
            if name!="extended" and (name,"duet") not in trials:
                trials.append((name,"duet"))
            if name in ("225","extended"):
                cmd = command(True)
                if name=="extended":
                    cmd[cmd.index("--singer")+1] = "extended"
                cuts = (start-144,start,start+96,start+240,start+576)
                pieces = [excerpt(new,voice,l,r,cmd)[0] for l,r in zip(cuts,cuts[1:])]
                assert b"".join(pieces) == y[2*(pos-144):2*(pos+576)]
    assert len(rows)==7
    (root/"voicing.json").write_bytes(encode(rows))
    assert len(trials)==12
    blind(root,secrets.randbits(63),cases=trials,reader=listen)
    page(root,trials,frames=41311)
    check_pack(root,trials,reader=listen,frames=41311)
    check_page(root,trials,frames=41311)


def pitch_edit(root):
    data = json.loads(score(225))
    data["tracks"][1]["clips"][0]["notes"][13]["pitch"] += 1
    prior,dest = root/"225-revised",root/"pitch"
    reports = run(encode(data),dest,command(True),strict=True,mix=True,reuse=prior)
    assert [r["mode"] for r in reports] == ["reused","partial"]
    assert previous(prior,0)[1:] == previous(dest,0)[1:]
    job,x,states = previous(dest,1)
    assert x!=previous(prior,1)[1]
    verify_time(job,data,1)
    full = continuous.render(job,job["capabilities"],continuous.PROFILES["compact-unrounded"])
    assert base64.b64decode(full["audio"])==x and full["checkpoints"]==states


if __name__ == "__main__":
    root = Path(sys.argv[1])
    render(root)
    switch(root)
    verify(root)
    pitch_edit(root)
