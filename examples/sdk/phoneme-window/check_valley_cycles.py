"""Probe low and short /ɸɯ/ on a previously rendered, two-singer fixture."""
from unittest.mock import patch
from check_air_valley import rms, preview
from continuous import PROFILES, render, _balance_air_valley
import base64
import json
import math
from pathlib import Path
import struct
import sys


def probe(template, singer, midi, ms, phase, enabled, cents=None):
    first, vowel=template["phonemes"][:2]
    end=vowel["startFrame"]+48*ms
    note=dict(template["notes"][0],midi=midi,endFrame=end)
    job=dict(template,notes=[note],pitchCurves=[],phonemes=[first,dict(vowel,endFrame=end)],
             pcm=dict(template["pcm"],frameCount=end-first["startFrame"]))
    caps=dict(job["capabilities"],pulsePhaseCycles=phase,airValley=enabled)
    if cents is not None:
        left,right=cents if isinstance(cents,tuple) else (cents,cents)
        job["pitchCurves"]=[dict(template["pitchCurves"][0], points=[
            dict(frame=vowel["startFrame"],value=left),dict(frame=end,value=right)])]
    result=render(job,caps,PROFILES[singer])
    assert not result["diagnostics"]
    data=base64.b64decode(result["audio"])
    return struct.unpack(f"<{len(data)//2}h",data)

def db(x):
    return 20*math.log10(max(1,rms(x)))

def run(root, output):
    output.mkdir(parents=True,exist_ok=False)
    rows=[]
    # Reproduce the preceding recipe at the same processing stage by
    # discarding the new cycle count. Do not change engine capabilities.
    def old(audio, offset, frames, cycles):
        _balance_air_valley(audio,offset,frames,2.)

    for singer in ("extended","compact-wide"):
        template=json.loads((root/singer/"0.request.json").read_bytes())
        assert template["phonemes"][0]["symbol"]=="ɸ"
        assert template["phonemes"][1]["symbol"]=="ɯ"
        assert template["phonemes"][1]["startFrame"]-template["pcm"]["startFrame"]==3000
        demos=[[],[]]
        for midi in (36,45,52,57,60,69):
            for ms in (24,60,120):
                for q in range(4):
                    args=template,singer,midi,ms,q/4
                    x=probe(*args,False)
                    with patch("continuous._balance_air_valley",old):
                        y=probe(*args,True)
                    z=probe(*args,True)
                    assert len(x)==len(y)==len(z)==3000+48*ms+480
                    assert 0 < max(map(abs,z)) < 32767
                    assert x[:3000]==z[:3000] and x[3576:]==z[3576:]
                    if midi<=52 or ms==24:
                        assert x==z
                    if midi==69:
                        assert y==z
                    if midi==36 and ms==60:
                        for track,pcm in zip(demos,(y,z)):
                            track.extend(pcm)
                            track.extend([0]*4800)
                    levels=[db(a[3000:3576]) for a in (x,y,z)]
                    rows.append(dict(singer=singer,midi=midi,ms=ms,phase=q/4,
                                     previousDb=levels[1]-levels[0],currentDb=levels[2]-levels[0]))
        for label,track in zip(("before","after"),demos):
            preview(output/(singer+"-"+label+".wav"),track)
        # A downward curve must use actual oscillator steps, not the MIDI key.
        measured=[]
        def watch(audio,start,frames,cycles):
            measured.append(cycles)
            _balance_air_valley(audio,start,frames,cycles)
        with patch("continuous._balance_air_valley",watch):
            for cents in (-2400,-1200,0,(-1200,0)):
                probe(template,singer,69,120,0.,True,cents)
        print(singer,measured,flush=True)
        assert len(measured)==4
        expected=sum(220*2**(frame/5760)/48000 for frame in range(144,432))
        assert abs(measured[3]-expected)<1e-8
        for cycles,hz in zip(measured,(110,220,440)):
            assert abs(cycles-.006*hz)<.001
    # Separate the continuous gain law from signal-dependent qualification.
    raw=struct.pack("<576h",*(v for v in (4000,1600,1800,4000) for _ in range(144)))
    gains=[]
    for cycles in (0.5,1.,1.25,1.5,1.75,2.,3.):
        audio=bytearray(raw)
        _balance_air_valley(audio,0,864,cycles)
        gains.append(struct.unpack_from("<h",audio,400)[0])
    assert gains[0]==gains[1]==1600 and gains[-1]==gains[-2]
    assert all(x<y for x,y in zip(gains[1:5],gains[2:6]))
    assert len(rows)==144
    active=[row for row in rows if abs(row["previousDb"])>.001]
    print("old",len(active),"new",sum(abs(r["currentDb"])>.001 for r in rows),flush=True)
    assert len(active)==4 and all(r["midi"]==36 and r["phase"]==.5 for r in active)
    assert max(abs(r["currentDb"]) for r in rows)<.001
    (output/"levels.json").write_text(json.dumps(rows,indent=2),encoding="utf8")


if __name__=="__main__":
    run(Path(sys.argv[1]),Path(sys.argv[2]))
