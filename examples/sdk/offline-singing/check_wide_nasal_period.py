"""Calibrate two local lag estimators and check short /n/ descents."""
import base64
import bisect
import hashlib
import json
import math
from pathlib import Path
import secrets
import struct
import sys

from check_nasal_period import (SINGERS, blind, check_pack, check_page, clock, continuous, direct,
                                encode, engine, excerpt, listen, measure, page, phrase, previous,
                                route, run, verify_time)


CASES = [(78,48),(78,71),(78,78),(78,50),(78,52),(78,55),(78,59),
         (77,48),(79,48),(80,48),(81,48),(82,48)]


def render(root,enabled):
    for singer in SINGERS:
        prior = None
        cmd = route(singer)+["--i-nasal-link","--nasal-period"]+(["--wide-nasal-period"] if enabled else [])
        for midi,target in CASES:
            data = phrase(midi,target)
            name = f"{singer}-{midi}-{target}"
            dest = root/f"{name}-{'revised' if enabled else 'base'}"
            if not enabled:
                (root/f"{name}.ostf").write_bytes(data)
            reports = run(data,dest,engine(True),routes={"voice.lower":cmd},
                          strict=True,mix=True,reuse=prior)
            print(dest.name,[r["mode"] for r in reports],flush=True)
            prior = dest


def calibration():
    rows = []
    for midi,target in CASES:
        phase = clock(midi,target)
        for harmonic in (0.,.4,1.):
            for offset in (0.,.25,.5,.75):
                values = []
                for p in phase:
                    theta = math.tau*(p+offset)
                    values.append(round(9000*(math.sin(theta)+harmonic*math.sin(2*theta))))
                raw = struct.pack("<1441h",*values)
                fixed = direct(raw,0,midi,target)
                aligned = measure(raw,0,phase)["meanAbsCents"]
                assert aligned<1
                rows.append(dict(midi=midi,target=target,harmonic=harmonic,offset=offset,
                                 fixedWindow=fixed,phaseAligned=aligned))
    return rows


def focus(root):
    # Center a short lower-voice clip on /n/. Keep the paired fades
    # identical and outside the region whose waveform can change.
    dest = root/"focus"
    dest.mkdir()
    frames = 28800
    def read(folder,part):
        at = 197351-154000-frames//2
        clip = list(listen(root/folder.name,part)[at:at+frames])
        assert len(clip)==frames
        for i in range(240):
            gain = .5-.5*math.cos(math.pi*i/239)
            clip[i] = round(clip[i]*gain)
            clip[-i-1] = round(clip[-i-1]*gain)
        return clip
    cases = [(f"{singer}-{m}-{t}","lower") for singer in SINGERS
             for m,t in ((78,48),(78,55),(79,48))]
    blind(dest,secrets.randbits(63),cases=cases,reader=read)
    page(dest,cases,frames=frames)
    check_pack(dest,cases,reader=read,frames=frames)
    check_page(dest,cases,frames=frames)


def verify(root):
    reference = calibration()
    (root/"controls.json").write_bytes(encode(reference))
    rows,trials = [],[]
    for singer in SINGERS:
        cmd = route(singer)+["--i-nasal-link","--nasal-period","--wide-nasal-period"]
        for midi,target in CASES:
            data = phrase(midi,target)
            name = f"{singer}-{midi}-{target}"
            assert (root/f"{name}.ostf").read_bytes()==data
            old,new = root/f"{name}-base",root/f"{name}-revised"
            assert previous(old,0)[1:]==previous(new,0)[1:]
            ref,x,first = previous(old,1)
            job,y,second = previous(new,1)
            assert job["sourceSha256"]==hashlib.sha256(data).hexdigest()
            assert {k for k in ref if ref[k]!=job[k]}=={"capabilities","requestId"}
            caps = job["capabilities"]
            assert caps["wideNasalPeriod"] and caps["engineId"].endswith("-widenasalperiod/1")
            for key in ("range","timing"):
                assert caps[key]==ref["capabilities"][key]
            verify_time(job,json.loads(data),1)
            if singer==SINGERS[1]:
                other = root/f"{SINGERS[0]}-{midi}-{target}-revised"
                assert previous(new,0)[1:]==previous(other,0)[1:]
                prior,z,_ = previous(other,1)
                for key in ("notes","units","phonemes","pitchCurves","pcm"):
                    assert job[key]==prior[key]
                assert y!=z
            n,i,next_n,o = job["phonemes"][27:31]
            assert [p["symbol"] for p in (n,i,next_n,o)]==["n","i","n","o"]
            edge = i["startFrame"]
            end = edge+3600
            assert edge==193751==n["endFrame"]==second[28]["frame"]
            assert end==i["endFrame"]==next_n["startFrame"]==second[29]["frame"]
            assert end+1440==next_n["endFrame"]==o["startFrame"]
            pos = end-job["pcm"]["startFrame"]
            assert first==second and (x!=y)==(midi-target>12)
            phase = clock(midi,target)
            # The first double is oscillator phase for this example state format.
            a,b = [struct.unpack_from("<d",base64.b64decode(q["state"]))[0] for q in second[29:31]]
            residual = math.remainder(b-a-phase[-1],1)
            assert abs(residual)<1e-8
            head = bisect.bisect_right(phase,2)
            tail = bisect.bisect_left(phase,phase[-1]-2)
            assert x[:2*(pos+head)]==y[:2*(pos+head)] and x[2*(pos+tail):]==y[2*(pos+tail):]
            before,after = [measure(z,pos,phase) for z in (x,y)]
            if x!=y:
                assert after["meanAbsCents"]<before["meanAbsCents"]
                assert after["correlation"]>before["correlation"]-.01
                assert abs(after["level"]-before["level"])<.5
                trials.extend([(name,"lower"),(name,"duet")])
            rows.append(dict(singer=singer,midi=midi,target=target,phaseResidual=residual,
                             fixedWindow=[direct(z,pos,midi,target) for z in (x,y)],
                             before=before,after=after,changed=x!=y))
            print(name,round(before["meanAbsCents"],2),round(after["meanAbsCents"],2),flush=True)
            if midi==78 and target in (50,55):
                full = continuous.render(job,caps,continuous.PROFILES[singer])
                assert base64.b64decode(full["audio"])==y and full["checkpoints"]==second
                cuts = (end-1440,end,end+240,end+480,end+768,end+1104,end+1440,end+1920)
                pieces = [excerpt(new,1,l,r,cmd)[0] for l,r in zip(cuts,cuts[1:])]
                assert b"".join(pieces)==y[2*(pos-1440):2*(pos+1920)]
    (root/"period.json").write_bytes(encode(rows))
    assert sum(r["changed"] for r in rows)==20
    blind(root,secrets.randbits(63),cases=trials,reader=listen)
    page(root,trials,frames=64000)
    check_pack(root,trials,reader=listen,frames=64000)
    check_page(root,trials,frames=64000)
    focus(root)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True)
    render(root,False)
    render(root,True)
    verify(root)
