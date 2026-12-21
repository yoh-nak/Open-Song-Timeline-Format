"""Wide rising and falling melisma across a 120 to 60 BPM change."""
import base64
import json
import math
from pathlib import Path
import sys

import continuous
from check_held_vibrato_ramp import (source, POLICY, COMPACT, EXTENDED, CONNECTED, encode,
                                     run, previous, listen, validate_core_vocal_references)
from check_full_tap_slide import arrival


def save(root,name,cmd,wide,*,middle=79,reuse=None,level=False,vowel="i",crest=False,extra_ticks=0,recovery=False):
    data=json.loads(source(816,60))
    if vowel!="i":
        kana,reading={"e":("め","メ"),"o":("も","モ")}[vowel]
        data["lyrics"]["phrases"][0]["text"]=kana
        unit=data["lyrics"]["units"][0]
        unit.update(text=kana,pronunciation=reading)
        unit["phonetics"][0]["symbols"]=["m",vowel]
        for track in data["tracks"]:
            events=track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
            for event in events:
                if event["symbol"]=="i":
                    event["symbol"]=vowel
    notes=data["tracks"][0]["clips"][0]["notes"]
    for note,pitch in zip(notes,(66,middle,66),strict=True):
        note["pitch"]=pitch
    if extra_ticks:
        events=data["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        for left,right in [(notes[1],notes[2]),(events[2],events[3])]:
            left["duration"]+=extra_ticks
            right["start"]+=extra_ticks
    raw=encode(data)
    validate_core_vocal_references(raw,1048576)
    (root/(name+".ostf")).write_bytes(raw)
    policy=json.loads(POLICY)
    row=policy["choices"][0]
    row.update(sourceSymbols=["m",vowel,vowel,vowel],symbols=["m",vowel])
    times=[840,960,1200,1488+extra_ticks,1776+extra_ticks]
    row["timing"].update(sourceTicks=times,ticks=times)
    flags=CONNECTED+["--held-vibrato-ramp"]+(["--wide-held-slide"] if wide else [])
    if level:
        flags.append("--held-slide-level")
    if crest:
        flags.append("--held-slide-crest")
    if recovery:
        flags.append("--high-mid-recovery")
    run(raw,root/name,EXTENDED+CONNECTED,routes={"voice.lead":cmd+flags},
        strict=True,mix=True,ipa_choices=encode(policy),reuse=reuse)

def measure(folder,label):
    job,pcm,states=previous(folder,0)
    origin=job["pcm"]["startFrame"]
    profile=continuous.PROFILES[label]
    hz={}
    pulse=continuous.glottal_pulse
    def watch(*args,**kwargs):
        env=sys._getframe(1).f_locals
        hz[env["frame"]]=env["hz"]
        return pulse(*args,**kwargs)
    continuous.glottal_pulse=watch
    try:
        out=continuous.render(job,job["capabilities"],profile)
    finally:
        continuous.glottal_pulse=pulse
    assert base64.b64decode(out["audio"])==pcm
    for i in (2,3):
        note=job["notes"][i-1]
        start=note["startFrame"]
        skip=start-origin
        span=(3000 if i==2 else 3456)
        steps=[1200*math.log2(hz[f]/hz[f-1]) for f in range(start-span+1,start+1)]
        peak=max(map(abs,steps))
        pitch=arrival(pcm,skip,note["midi"])
        print(label,folder.name,i,peak,sum(steps),pitch,flush=True)
        if folder.name=="revised":
            assert peak<.66 and abs(pitch)<3
            assert abs(sum(steps)-(1300 if i==2 else -1300))<3
            shape=dict(job["pcm"],startFrame=start,frameCount=job["pcm"]["frameCount"]-skip)
            suffix=dict(job,pcm=shape,resume=states[i],phonemes=job["phonemes"][i:])
            resumed=continuous.render(suffix,job["capabilities"],profile)
            assert base64.b64decode(resumed["audio"])==pcm[2*skip:]
            assert resumed["checkpoints"]==states[i:]
        else:
            assert abs(peak-1300)<.01
    motion=[round(arrival(pcm,38400-origin+k*48,66),2) for k in range(0,240,20)]
    extent=max(motion)-min(motion)
    print("motion",extent,flush=True)
    assert (30<extent<45 if folder.name=="revised" else extent<1)

def guard(folder,label):
    j,x,_=previous(folder/"revised",0)
    old,_,_=previous(folder/"base",0)
    assert j["capabilities"]["timing"]==old["capabilities"]["timing"]
    assert previous(folder/"base",1)[1]==previous(folder/"revised",1)[1]
    notes={n["id"]:dict(n) for n in j["notes"]}
    l,r=j["phonemes"][1:3]
    key=r["resolvedNoteId"]
    for direction in (-1,1):
        for size in range(1,20):
            notes[key]["midi"]=66+direction*size
            def slide(left=l,right=r,curves=None):
                return continuous._legato(left,right,notes,curves or {},wide=True)
            span,delta=slide()
            if size<=18:
                assert span==min(3000,2304+round(1152*continuous._ease((size-6)/6)))
                assert delta==direction*size*100
            else:
                assert (span,delta)==(0,0)
            if size<=6:
                assert slide()==continuous._legato(l,r,notes,{})
            assert slide(left=dict(l,endFrame=l["endFrame"]-1))==(0,0)
            assert slide(right=dict(r,namespace="other"))==(0,0)
            assert slide(right=dict(r,unit_id="other"))==(0,0)
            curve=dict(points=[dict(value=0,frame=r["startFrame"])])
            assert slide(curves={key:curve})==continuous._legato(l,r,notes,{key:curve})
    for caps in [dict(reattackEvents=["held.1","held.2"]),dict(holdAttackEvents=["held.1","held.2"])]:
        def audio(job):
            return continuous.render(job,dict(job["capabilities"],**caps),continuous.PROFILES[label])["audio"]
        assert audio(j)==audio(old)


def verify(root):
    for label in ("compact","extended"):
        folder=root/label
        for name in ("base","revised"):
            measure(folder/name,label)
        guard(folder,label)
        for name in ("0.wav","1.wav","mix.wav"):
            assert (folder/"edit"/name).read_bytes()==(folder/"fresh"/name).read_bytes()
        assert (folder/"edit/0.wav").read_bytes()!=(folder/"revised/0.wav").read_bytes()
        modes=[json.loads((folder/"edit"/f"{i}.report.json").read_bytes())["mode"] for i in (0,1)]
        print(label,modes,flush=True)
        assert modes==["full","reused"]
    listen(root)


if __name__=="__main__":
    root=Path(sys.argv[1])
    root.mkdir()
    for label,cmd in (("compact",COMPACT),("extended",EXTENDED)):
        folder=root/label
        folder.mkdir()
        save(folder,"base",cmd,False)
        save(folder,"revised",cmd,True)
        save(folder,"edit",cmd,True,middle=78,reuse=folder/"revised")
        save(folder,"fresh",cmd,True,middle=78)
    verify(root)
