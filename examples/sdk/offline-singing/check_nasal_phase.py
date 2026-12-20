"""Probe short /n/ slides with controlled launch phase and lag window length."""
import base64
import hashlib
import json
import math
from pathlib import Path
import statistics
import struct
import sys

from check_wide_nasal_period import SINGERS, clock, continuous, encode, measure, phrase, previous
from checkpoint_excerpt import plan
from check_nasal_period import samples


PAIRS = ((78,55),(81,48))
WIDTHS = (2,3,4,5,6)


def take(job,states,singer,phase,enabled):
    # Private DSP probe. Rotate only the oscillator before the 75 ms vowel.
    # Never save the artificial state as a host checkpoint.
    part = plan(job,states,193751,198791)
    part["phonemes"] = part["phonemes"][:3]
    part["pcm"]["frameCount"] = part["phonemes"][-1]["endFrame"]-193751
    state = bytearray(base64.b64decode(part["resume"]["state"]))
    angle, = struct.unpack_from("<d",state)
    struct.pack_into("<d",state,0,(angle+phase)%1.)
    part["resume"] = dict(part["resume"],state=base64.b64encode(state).decode())
    caps = dict(part["capabilities"],wideNasalPeriod=enabled)
    result = continuous.render(dict(part,capabilities=caps),caps,continuous.PROFILES[singer])
    return base64.b64decode(result["audio"]),result["checkpoints"]


def window(raw,midi,target,width):
    x = samples(raw)[3600:5040]
    # Half-sample grid so odd lags do not displace the paired windows.
    z = [v for a,b in zip(x,x[1:]) for v in (a,(a+b)/2)]+[x[-1]]
    half = 48*width
    errors = []
    for ms in range(4,21,2):
        t = ms/30
        hz = 440*2**((midi-69+(target-midi)*t*t*(3-2*t))/12)
        lag = round(48000/hz)
        mid = 96*ms
        def corr(k):
            left = mid-half-k
            right = mid-half+k
            a,b = z[left:left+2*half:2],z[right:right+2*half:2]
            assert len(a)==len(b)==half
            power = sum(u*u for u in a)*sum(v*v for v in b)
            if not power:
                raise ValueError("silent pitch window")
            return sum(u*v for u,v in zip(a,b))/math.sqrt(power)
        k = max(range(round(.8*lag),round(1.2*lag)+1),key=corr)
        a,b,c = corr(k-1),corr(k),corr(k+1)
        if b<=max(a,c):
            errors.append(None)
            continue
        p = k+.5*(a-c)/(a-2*b+c)
        errors.append(1200*math.log2(48000/(p*hz)))
    return errors


PHASES = tuple(i/8 for i in range(8))


def paired(a,b):
    common = [(abs(x),abs(y)) for x,y in zip(a,b,strict=True) if x is not None and y is not None]
    if not common:
        raise ValueError("no shared lag peaks")
    return [statistics.mean(col) for col in zip(*common)],len(common)


def compare(root):
    rows = []
    for singer in SINGERS:
        for midi,target in PAIRS:
            name = f"{singer}-{midi}-{target}"
            data = phrase(midi,target)
            assert (root/f"{name}.ostf").read_bytes()==data
            base,x,initial = previous(root/f"{name}-base",1)
            job,y,states = previous(root/f"{name}-revised",1)
            digest = hashlib.sha256(data).hexdigest()
            assert digest==base["sourceSha256"]==job["sourceSha256"]
            assert states==initial and job["capabilities"]["wideNasalPeriod"]
            assert job["phonemes"][29]["startFrame"]==197351
            phases = set()
            for phase in PHASES:
                a,first = take(job,states,singer,phase,False)
                b,second = take(job,states,singer,phase,True)
                assert first==second and a[:7200]==b[:7200] and a[10080:]==b[10080:] and a!=b
                phases.add(hashlib.sha256(a[7200:10080]).digest())
                if not phase:
                    pos = (193751-job["pcm"]["startFrame"])*2
                    assert a[:10080]==x[pos:pos+10080] and b[:10080]==y[pos:pos+10080]
                aligned = [measure(raw,3600,clock(midi,target))["meanAbsCents"] for raw in (a,b)]
                for width in WIDTHS:
                    off,on = [window(raw,midi,target,width) for raw in (a,b)]
                    means,count = paired(off,on)
                    rows.append(dict(singer=singer,midi=midi,target=target,phase=phase,width=width,
                                     off=off,on=on,means=means,count=count,aligned=aligned))
                print(name,phase,aligned,flush=True)
            assert len(phases)==len(PHASES)
    return rows


def controls():
    rows = []
    for midi,target in PAIRS:
        phase = clock(midi,target)
        for shift in (-80,0,80):
            for offset in PHASES:
                for ratio in (0.,.4,1.):
                    values = []
                    for p in phase:
                        angle = math.tau*(offset+2**(shift/1200)*p)
                        values.append(round(9000*(math.sin(angle)+ratio*math.sin(2*angle))))
                    raw = bytes(7200)+struct.pack("<1441h",*values)
                    points = measure(raw,3600,phase)["points"]
                    assert all(abs(c-shift)<2 for ms,c,r in points)
                    for width in WIDTHS:
                        errors = window(raw,midi,target,width)
                        residuals = [abs(c-shift) for c in errors if c is not None]
                        rows.append(dict(midi=midi,target=target,shift=shift,phase=offset,
                                         ratio=ratio,width=width,count=len(residuals),
                                         mae=statistics.mean(residuals) if residuals else None))
    try:
        window(bytes(10080),78,55,4)
    except ValueError:
        pass
    else:
        raise AssertionError("silent window was assigned pitch")
    return rows


def figure(rows):
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 640">',
           '<title>/n/ · Δ cent · ON − OFF · 48 kHz</title>',
           '<rect width="900" height="640" fill="#faf9f6"/>',
           '<g font-family="sans-serif" text-anchor="middle" fill="#193346">',
           '<text x="450" y="30" font-size="20">/n/ · Δ cent · ON − OFF · 48 kHz</text>']
    for i,(m,t) in enumerate(PAIRS):
        for j,singer in enumerate(SINGERS):
            x,y = 24+439*j,64+i*283
            svg.append(f'<text x="{x+201}" y="{y}" font-size="16">{singer} · {m} → {t}</text>')
            svg.append(f'<text x="{x+24}" y="{y+25}">φ</text>')
            for k,w in enumerate(WIDTHS):
                svg.append(f'<text x="{x+88+71*k}" y="{y+25}">{w} ms</text>')
            group = [r for r in rows if r["midi"]==m and r["singer"]==singer]
            for k,phase in enumerate(PHASES):
                v = y+34+k*27
                svg.append(f'<text x="{x+24}" y="{v+18}" font-size="14">{k}/8</text>')
                for col,w in enumerate(WIDTHS):
                    u = x+54+71*col
                    r, = [a for a in group if a["phase"]==phase and a["width"]==w]
                    delta = r["means"][1]-r["means"][0]
                    color = "#da673e" if delta>0 else "#14988d"
                    opacity = min(.58,.07+abs(delta)/68)
                    label = f"{delta:+.1f}"+("*" if r["count"]<9 else "")
                    svg.append(f'<rect x="{u}" y="{v}" width="68" height="25" rx="3" fill="{color}" opacity="{opacity:.3f}"/>')
                    svg.append(f'<text x="{u+34}" y="{v+18}" font-size="14">{label}</text>')
    svg.append('</g></svg>')
    return ("\n".join(svg)+"\n").encode()


def report(root,rows,refs):
    assert len(rows)==160 and len(refs)==720
    for midi,target in PAIRS:
        for singer in SINGERS:
            group = [r for r in rows if r["midi"]==midi and r["singer"]==singer]
            assert len(group)==40 and min(r["count"] for r in group)>=8
            assert all(r["aligned"][1]<r["aligned"][0] for r in group)
            means = [statistics.mean(r["means"][k] for r in group) for k in (0,1)]
            print(midi,target,singer,means,sum(r["means"][1]<r["means"][0] for r in group))
            assert means[1]<means[0]
    (root/"phase-windows.json").write_bytes(encode(rows))
    (root/"phase-controls.json").write_bytes(encode(refs))
    (root/"phase-windows.svg").write_bytes(figure(rows))


if __name__=="__main__":
    root = Path(sys.argv[1])
    report(root,compare(root),controls())
