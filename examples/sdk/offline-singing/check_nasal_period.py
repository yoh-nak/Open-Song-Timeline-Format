"""Compare /n/ waveforms against independently integrated glide cycles."""
import base64
import bisect
import hashlib
import json
import math
from pathlib import Path
import secrets
import struct
import sys

from check_i_nasal_link import (CASES, SINGERS, blind, check_pack, check_page, continuous,
                                db, encode, engine, excerpt, listen, page, phrase,
                                previous, route, run, samples, verify_time)


def render(root,enabled):
    for singer in SINGERS:
        prior = None
        cmd = route(singer)+["--i-nasal-link"]+(["--nasal-period"] if enabled else [])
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


def clock(midi,target):
    phase = [0.]
    for i in range(1440):
        t = i/1440
        pitch = midi+(target-midi)*t*t*(3-2*t)
        phase.append(phase[-1]+440*2**((pitch-69)/12)/48000)
    return phase


def track(raw,pos,phase):
    # Interpolate onto the reference phase clock, 64 samples per nominal cycle.
    x = samples(raw)[pos:pos+1441]
    z = []
    for k in range(1,int(phase[-1]*64)):
        p = k/64
        i = bisect.bisect_left(phase,p)-1
        z.append(x[i]+(x[i+1]-x[i])*(p-phase[i])/(phase[i+1]-phase[i]))
    def corr(mid,lag):
        a = z[mid-48-lag//2:mid+48-lag//2]
        b = z[mid-48-lag//2+lag:mid+48-lag//2+lag]
        power = sum(u*u for u in a)*sum(v*v for v in b)
        if not power:
            raise ValueError("silent window")
        return sum(u*v for u,v in zip(a,b))/math.sqrt(power)
    out = []
    for ms in range(2,30,2):
        mid = round(phase[ms*48]*64)-1
        if not 90<=mid<=len(z)-90:
            continue
        k = max(range(50,80),key=lambda lag:corr(mid,lag))
        a,b,c = [corr(mid,k+j) for j in (-1,0,1)]
        if b<=a or b<=c or k in (50,79):
            raise ValueError("ambiguous period in reference fixture")
        offset = .5*(a-c)/(a-2*b+c)
        out.append((ms,round(1200*math.log2(64/(k+offset)),1),round(b,3)))
    return out


def direct(raw,pos,midi,target):
    # Check fixed-time PCM as well. No phase resampling or time warping.
    x = samples(raw)[pos:pos+1440]
    estimates = []
    for ms in range(4,21,2):
        t = ms/30
        hz = 440*2**((midi-69+(target-midi)*t*t*(3-2*t))/12)
        lag = round(48000/hz)
        mid = ms*48
        def rho(k):
            left = mid-96-k//2
            a,b = x[left:left+192],x[left+k:left+k+192]
            return sum(u*v for u,v in zip(a,b))/math.sqrt(sum(u*u for u in a)*sum(v*v for v in b))
        k = max(range(round(.8*lag),round(1.2*lag)+1),key=rho)
        a,b,c = rho(k-1),rho(k),rho(k+1)
        if b<=max(a,c):
            continue
        offset = .5*(a-c)/(a-2*b+c)
        estimates.append(abs(1200*math.log2(48000/(k+offset)/hz)))
    assert len(estimates)==9
    return sum(estimates)/len(estimates)


def compare_direct(x,y,pos,midi,target):
    off,on = [direct(z,pos,midi,target) for z in (x,y)]
    assert on<off if target<midi else on==off
    return [off,on]


def controls():
    for a,b in CASES:
        phase = clock(a,b)
        for shift in (-80,0,80):
            wave = [round(12000*math.sin(math.tau*t*2**(shift/1200))) for t in phase]
            points = track(struct.pack("<1441h",*wave),0,phase)
            assert len(points)>=8 and all(abs(c-shift)<2 and r>.99 for _,c,r in points)
    try:
        track(bytes(2882),0,phase)
    except ValueError:
        pass
    else:
        raise AssertionError("silence must not get a pitch")


def measure(raw,pos,phase):
    points = track(raw,pos,phase)
    return dict(points=points,meanAbsCents=sum(abs(c) for _,c,r in points)/len(points),
                correlation=sum(r for _,c,r in points)/len(points),
                minimum=min(r for _,c,r in points),level=db(samples(raw)[pos:pos+1440]))


def figure(rows):
    """Plot only complete windows, with the measured agreement below each trace."""
    row = next(r for r in rows if r["singer"]=="compact-unrounded"
               and r["midi"]==78 and r["target"]==48)
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 740 402">',
           '<title>/n/ · MIDI 78 → 48 · compact-unrounded</title>',
           '<rect width="740" height="402" fill="#fcfbf7"/>',
           '<g font-family="sans-serif" font-size="14" fill="#182c43">',
           '<text x="24" y="30" font-size="18">/n/ · MIDI 78 → 48 · compact-unrounded</text>']
    def x(ms):
        return 84+ms*20
    for field,y0,scale,low,ticks in ((1,210,.50,-40,(0,100,200)),
                                     (2,350,320,.65,(.7,.8,.9,1.))):
        def y(value):
            return y0-(value-low)*scale
        for tick in ticks:
            v = y(tick)
            svg.append(f'<path d="M84 {v}H684" stroke="#ccd4da"/>')
            svg.append(f'<text x="70" y="{v+5}" text-anchor="end">{tick}</text>')
        for key,color in (("before","#a54123"),("after","#006a64")):
            pts = [(x(p[0]),y(p[field])) for p in row[key]["points"]]
            coords = " ".join(f"{u},{v:.2f}" for u,v in pts)
            dash = ' stroke-dasharray="6 4"' if key=="before" else ""
            svg.append(f'<polyline points="{coords}" fill="none" stroke="{color}" stroke-width="2.5"{dash}/>')
            for u,v in pts:
                svg.append(f'<circle cx="{u}" cy="{v:.2f}" r="3.4" fill="{color}"/>')
    for t in range(0,31,5):
        svg.append(f'<text x="{x(t)}" y="380" text-anchor="middle">{t}</text>')
    svg.extend(['<text x="16" y="61">cent</text><text x="16" y="232">r</text>',
                '<text x="707" y="380">ms</text>',
                '<text x="525" y="30" fill="#a54123">- - OFF</text>',
                '<text x="621" y="30" fill="#006a64">━ ON</text></g></svg>'])
    return ("\n".join(svg)+"\n").encode()


def verify(root):
    controls()
    rows,trials = [],[]
    for singer in SINGERS:
        cmd = route(singer)+["--i-nasal-link","--nasal-period"]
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
            assert caps["nasalPeriod"] and caps["engineId"].endswith("-nasalperiod/1")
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
            assert first==second and (x!=y)==(target<midi)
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
                assert abs(after["level"]-before["level"])<1.
                trials.extend([(name,"lower"),(name,"duet")])
            rows.append(dict(singer=singer,midi=midi,target=target,phaseResidual=residual,
                             fixedWindow=compare_direct(x,y,pos,midi,target),
                             before=before,after=after,changed=x!=y))
            print(name,round(before["meanAbsCents"],2),round(after["meanAbsCents"],2),flush=True)
            if midi==78 and target in (48,71):
                full = continuous.render(job,caps,continuous.PROFILES[singer])
                assert base64.b64decode(full["audio"])==y and full["checkpoints"]==second
                cuts = (end-1440,end,end+240,end+480,end+768,end+1104,end+1440,end+1920)
                pieces = [excerpt(new,1,l,r,cmd)[0] for l,r in zip(cuts,cuts[1:])]
                assert b"".join(pieces)==y[2*(pos-1440):2*(pos+1920)]
    (root/"period.json").write_bytes(encode(rows))
    (root/"period.svg").write_bytes(figure(rows))
    blind(root,secrets.randbits(63),cases=trials,reader=listen)
    page(root,trials,frames=64000)
    check_pack(root,trials,reader=listen,frames=64000)
    check_page(root,trials,frames=64000)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True)
    render(root,False)
    render(root,True)
    verify(root)
