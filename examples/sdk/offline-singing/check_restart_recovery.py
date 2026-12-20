"""Recover soft vowel onsets with a peak bound from the verified takes."""
import json
import struct
import sys
from pathlib import Path

from check_restart_batch import (duet, engine, excerpt, pitch,
                                  previous, read, targets, verify_time)
from check_step_i_entry import (blind, check_pack, check_page, continuous, encode,
                                page, samples, SINGERS)
from restart_host import apply, batch, match_contour


def scan(root, prior):
    from negotiate import _plan_voice
    from ostf_sdk._offline_singing import _project_score
    import base64
    job,_,_ = previous(prior/"extended-base",0)
    caps = job["capabilities"]
    assert "compact-unrounded" in caps["engineId"]
    rows = []
    for midi in (60,64,67,69,70,72,74,76,79):
        for gap in (0,4,16,48,64):
            data = json.loads(duet())
            clip = data["tracks"][0]["clips"][0]
            notes = clip["notes"]
            notes[13]["pitch"],notes[14]["pitch"] = midi-1,midi
            length = notes[14]["start"]-notes[13]["start"]-gap
            notes[13]["duration"] = clip["vocalPerformances"][0]["phonemeEvents"][26]["duration"] = length
            requests,expansions = _project_score(encode(data))
            part,_ = _plan_voice(requests[0],caps,{},{},expansions,False,False)
            part["phonemes"] = part["phonemes"][26:29]
            start = part["phonemes"][0]["startFrame"]
            pos = part["phonemes"][1]["startFrame"]-start
            part["pcm"].update(startFrame=start,frameCount=part["phonemes"][-1]["endFrame"]-start)
            result = continuous.render(part,caps,continuous.PROFILES["compact-unrounded"])
            raw = base64.b64decode(result["audio"])
            if not gap:
                ref = raw
                continue
            legacy,old = match_contour(raw,ref,pos,7200)
            wet,new = match_contour(raw,ref,pos,7200,recover=True)
            assert wet[:2*(pos+480)] == legacy[:2*(pos+480)]
            assert wet[2*(pos+4320):] == legacy[2*(pos+4320):]
            active = new.get("contour",{}).get("recovery",False)
            if active:
                c = new["contour"]
                assert abs(new["afterDb"]) < abs(old["afterDb"])
                assert all(abs(b)<=abs(a) for a,b in zip(c["beforeDb"],c["afterDb"]))
                assert max(map(abs,samples(wet)[pos+480:pos+c["endOffsetFrames"]])) <= c["peakCeiling"]
            else:
                assert wet == legacy and new == old
            rows.append(dict(midi=midi,gapTicks=gap,active=active,
                             before=old["afterDb"],after=new["afterDb"]))
        print(midi,round(old["afterDb"],3),round(new["afterDb"],3),flush=True)
    assert sum(r["active"] for r in rows) == 8
    (root/"scan.json").write_bytes(encode(rows))


def listening(root,frames,pos):
    import secrets
    import wave
    cases = [("extended","lead"),("extended","duet")]
    for focus in (False,True):
        dest = root/"focus" if focus else root
        if focus:
            dest.mkdir()
        length = 28800 if focus else frames
        def listen(folder,part):
            path = root/folder.name/("0.wav" if part=="lead" else "mix.wav")
            with wave.open(str(path),"rb") as w:
                assert w.getparams()[:4] == (1,2,48000,frames)
                if focus:
                    w.setpos(pos-12000)
                return samples(w.readframes(length))
        blind(dest,secrets.randbits(63),cases=cases,reader=listen)
        page(dest,cases,frames=length)
        check_pack(dest,cases,reader=listen,frames=length)
        check_page(dest,cases,frames=length)


def limits():
    def signal(level,peak):
        data = [level]*4800
        data[1500] = peak
        return struct.pack("<4800h",*data)
    ref = signal(10000,12000)
    for peak in (-32768,32767,13000):
        raw = signal(6000,peak)
        assert match_contour(raw,ref,0,6000,recover=True) == match_contour(raw,ref,0,6000)
    raw = signal(6000,6500)
    for duration in (2400,4800):
        assert match_contour(raw,ref,0,duration,recover=True) == match_contour(raw,ref,0,duration)
    wet,row = match_contour(raw,ref,0,6000,recover=True)
    assert 0 < row["peakGainDb"] <= 2.400001 and row["contour"]["recovery"]
    assert max(map(abs,samples(wet))) <= 12000
    assert match_contour(ref,raw,0,6000,recover=True) == match_contour(ref,raw,0,6000)


def verify(root,prior):
    source = (prior/"duet.ostf").read_bytes()
    assert source == duet()
    results = []
    for singer in SINGERS:
        dry = prior/f"{singer}-base"
        base,new = root/f"{singer}-base",root/f"{singer}-revised"
        selections = targets(prior,singer)
        old = batch(source,dry,base,selections,contour=True)
        for name in ("0.wav","1.wav","mix.wav","restart.json"):
            assert (base/name).read_bytes() == (prior/f"{singer}-revised"/name).read_bytes()
        report = batch(source,dry,new,selections,recover=True)
        job,x,_ = previous(dry,0)
        ctrl,y,_ = previous(prior/f"{singer}-lead.14.p1",0)
        verify_time(job,json.loads(source),0,vowel="a")
        verify_time(ctrl,json.loads(selections[1][2]),0,vowel="a")
        assert job["pcm"] == ctrl["pcm"]
        row, = [r for r in report["changes"] if r["eventId"]=="lead.14.p1"]
        assert row["contour"]["recovery"] and 0 < row["peakGainDb"] <= 2.4
        assert row["contour"]["peakCeiling"] == 9386
        edge = job["phonemes"][27]["startFrame"]
        pos = edge-job["pcm"]["startFrame"]
        assert edge == 201735 and (row["startFrame"],row["endFrame"]) == (edge+480,edge+4320)
        a,b = read(base/"0.wav"),read(new/"0.wav")
        assert a[:2*(pos+480)] == b[:2*(pos+480)] and a[2*(pos+4320):] == b[2*(pos+4320):]
        assert read(base/"1.wav") == read(new/"1.wav")
        assert max(map(abs,samples(b)[pos+480:pos+4320])) <= row["contour"]["peakCeiling"]
        assert all((t+u)//2==v for t,u,v in zip(samples(b),samples(read(new/"1.wav")),
                                                samples(read(new/"mix.wav")),strict=True))
        for left,right in zip(old["changes"],report["changes"],strict=True):
            if left["eventId"] != row["eventId"]:
                assert left == right
        previous_row, = [r for r in old["changes"] if r["eventId"] == row["eventId"]]
        assert abs(row["afterDb"]) < abs(previous_row["afterDb"])
        tones = [pitch(raw,pos,72) for raw in (a,b)]
        assert max(abs(p-q) for p,q in zip(*tones)) < .2
        if not results:
            block,_ = excerpt(dry,0,edge,edge+4320,engine(True))
            control,_ = excerpt(prior/f"{singer}-lead.14.p1",0,edge,edge+4320,engine(True))
            piece,metrics = match_contour(block,control,0,7200,recover=True)
            assert all(row[k] == v for k,v in metrics.items())
            assert piece == b[2*pos:2*(pos+4320)]
        else:
            assert b == read(root/f"{SINGERS[0]}-revised"/"0.wav")
        results.append(dict(lower=singer,oldDb=previous_row["afterDb"],newDb=row["afterDb"],
                            pitchCents=tones,peak=max(map(abs,samples(b)[pos+480:pos+4320]))))
        print(results[-1],flush=True)
    (root/"levels.json").write_bytes(encode(results))
    listening(root,len(b)//2,pos)


if __name__ == "__main__":
    prior,root = map(Path,sys.argv[1:])
    root.mkdir(parents=True)
    limits()
    scan(root,prior)
    verify(root,prior)
