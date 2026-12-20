"""Check the fundamental phase adjustment inside wide nasal descents."""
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
        cmd = route(singer)+["--i-nasal-link","--nasal-period","--wide-nasal-period"]+(["--nasal-phase-lead"] if enabled else [])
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


def phase_probe(root):
    from check_nasal_phase import PHASES, WIDTHS, paired, take, window
    rows = []
    for singer in SINGERS:
        job,pcm,states = previous(root/f"{singer}-81-48-base",1)
        for phase in PHASES:
            def synth(enabled):
                caps = dict(job["capabilities"],nasalPhaseLead=enabled)
                return take(dict(job,capabilities=caps),states,singer,phase,True)
            x,a = synth(False)
            y,b = synth(True)
            assert a==b and x[:7200]==y[:7200] and x[10080:]==y[10080:]
            if not phase:
                start = (193751-job["pcm"]["startFrame"])*2
                assert x[:10080]==pcm[start:start+10080]
            metrics = [measure(raw,3600,clock(81,48)) for raw in (x,y)]
            windows = [paired(window(x,81,48,w),window(y,81,48,w)) for w in WIDTHS]
            rows.append(dict(singer=singer,phase=phase,metrics=metrics,windows=windows))
            print(singer,phase,*[round(m["meanAbsCents"],2) for m in metrics],flush=True)
    (root/"launch.json").write_bytes(encode(rows))


def harmonics(raw,pos,phase):
    """Matched oscillator projections centered on a cycle, with two-cycle Hann support."""
    import cmath
    from check_nasal_period import samples
    x = samples(raw)[pos:pos+1441]
    out = []
    for ms in (6,10,14,18,20):
        center = phase[ms*48]
        lo = bisect.bisect_right(phase,center-1)
        hi = bisect.bisect_left(phase,center+1)
        assert lo>0 and hi<len(phase)
        values = []
        for h in (1,2):
            total = 0j
            for k in range(lo,hi):
                t = phase[k]
                w = (1+math.cos(math.pi*(t-center)))*(phase[k]-phase[k-1])
                total += x[k]*w*cmath.exp(-1j*math.tau*h*t)
            values.append(total)
        out.append(values)
    return out


def phase_delta(x,y,pos,phase):
    import cmath
    a,b = (harmonics(raw,pos,phase) for raw in (x,y))
    return [dict(ms=ms,leadDegrees=math.degrees(cmath.phase(v[0]/u[0])),
                 h1Db=20*math.log10(abs(v[0]/u[0])),h2Db=20*math.log10(abs(v[1]/u[1])))
            for ms,u,v in zip((6,10,14,18,20),a,b,strict=True)]


def check_harmonics(root):
    rows = []
    for singer in SINGERS:
        for midi,target in CASES:
            if midi-target<=24:
                continue
            old,new = [previous(root/f"{singer}-{midi}-{target}-{k}",1) for k in ("base","revised")]
            pos = old[0]["phonemes"][29]["startFrame"]-old[0]["pcm"]["startFrame"]
            changes = phase_delta(old[1],new[1],pos,clock(midi,target))
            center = changes[2]
            assert 0<center["leadDegrees"]<7 and -1<center["h1Db"]<0
            assert abs(center["h2Db"])<.2
            rows.append(dict(singer=singer,midi=midi,target=target,changes=changes))
    (root/"harmonics.json").write_bytes(encode(rows))


def check_projection():
    from check_nasal_period import samples
    # A stationary H1 plus H2 separates phase lead from broadband gain.
    phase = [(i+1)/64 for i in range(1440)]
    x = [round(8000*math.cos(math.tau*p)+4000*math.sin(2*math.tau*p)) for p in phase]
    raw = bytearray(struct.pack("<1440h",*x))
    continuous._nasal_phase_lead(raw,0,phase,1.)
    y = samples(raw)
    assert list(y[:64])==x[:64] and list(y[-64:])==x[-64:]
    def projection(values,h):
        import cmath
        return sum(v*cmath.exp(-1j*h*math.tau*p)
                   for p,v in zip(phase[256:1152],values[256:1152]))/448
    assert abs(projection(y,1)/projection(x,1)-(.9+.1j))<.002
    assert abs(projection(y,2)/projection(x,2)-1)<.002
    for z in ([0]*1440,[24000,-24000]*720):
        data = bytearray(struct.pack("<1440h",*z))
        continuous._nasal_phase_lead(data,0,phase,1.)
        assert list(samples(data))==z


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
             for m,t in ((78,48),(78,50),(81,48))]
    blind(dest,secrets.randbits(63),cases=cases,reader=read)
    page(dest,cases,frames=frames)
    check_pack(dest,cases,reader=read,frames=frames)
    check_page(dest,cases,frames=frames)


def verify(root):
    check_projection()
    rows,trials = [],[]
    for singer in SINGERS:
        cmd = route(singer)+["--i-nasal-link","--nasal-period","--wide-nasal-period","--nasal-phase-lead"]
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
            assert caps["nasalPhaseLead"] and caps["engineId"].endswith("-nasalphaselead/1")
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
            assert first==second and (x!=y)==(midi-target>24)
            phase = clock(midi,target)
            # The first double is oscillator phase for this example state format.
            a,b = [struct.unpack_from("<d",base64.b64decode(q["state"]))[0] for q in second[29:31]]
            residual = math.remainder(b-a-phase[-1],1)
            assert abs(residual)<1e-8
            head = bisect.bisect_right(phase,1)
            tail = bisect.bisect_left(phase,phase[-1]-1)
            assert x[:2*(pos+head)]==y[:2*(pos+head)] and x[2*(pos+tail):]==y[2*(pos+tail):]
            before,after = [measure(z,pos,phase) for z in (x,y)]
            if x!=y:
                assert after["meanAbsCents"]<before["meanAbsCents"]
                assert after["correlation"]>before["correlation"]
                assert abs(after["level"]-before["level"])<.5
                trials.extend([(name,"lower"),(name,"duet")])
            rows.append(dict(singer=singer,midi=midi,target=target,phaseResidual=residual,
                             fixedWindow=[direct(z,pos,midi,target) for z in (x,y)],
                             before=before,after=after,changed=x!=y))
            print(name,round(before["meanAbsCents"],2),round(after["meanAbsCents"],2),flush=True)
            if (midi,target) in ((78,50),(81,48)):
                full = continuous.render(job,caps,continuous.PROFILES[singer])
                assert base64.b64decode(full["audio"])==y and full["checkpoints"]==second
                cuts = (end-1440,end,end+240,end+480,end+768,end+1104,end+1440,end+1920)
                pieces = [excerpt(new,1,l,r,cmd)[0] for l,r in zip(cuts,cuts[1:])]
                assert b"".join(pieces)==y[2*(pos-1440):2*(pos+1920)]
    (root/"period.json").write_bytes(encode(rows))
    assert sum(r["changed"] for r in rows)==16
    blind(root,secrets.randbits(63),cases=trials,reader=listen)
    page(root,trials,frames=64000)
    check_pack(root,trials,reader=listen,frames=64000)
    check_page(root,trials,frames=64000)
    focus(root)
    check_harmonics(root)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True)
    render(root,False)
    render(root,True)
    phase_probe(root)
    verify(root)
