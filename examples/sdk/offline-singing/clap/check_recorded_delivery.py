"""Measure baked technique pitch on a calibrated monophonic test tone."""
from dataclasses import asdict
from hashlib import sha256
import json
import math
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[3]/"sdk/python/src"))
from recorded_voice import Recording, prepare_score_note, prepare_score_phrase


def check(folder,exe):
    doc = json.loads((HERE.parent/"duet.ostf").read_bytes())
    perf = doc["tracks"][0]["clips"][0]["vocalPerformances"][0]
    # The lower recording also contains /s/. Give it its own explicit pickup.
    lower=doc["tracks"][1]["clips"][0]["vocalPerformances"][0]
    lower["phonemeEvents"].insert(0,dict(perf["phonemeEvents"][0],id="s.lower"))
    explicit = perf.pop("pitchCurves")
    path = folder/"sample.wav"
    signal = [500]*3000+[round(12000*math.sin(math.tau*440*i/48000)) for i in range(36000)]
    with wave.open(str(path),"wb") as w:
        w.setparams((1,2,48000,0,"NONE",""))
        w.writeframes(struct.pack("<39000h",*signal))
    entry = Recording("test","1","ja",("s","a"),sha256(path.read_bytes()).hexdigest(),69,0,3000,39000)
    registry={entry:path}
    def source():
        return json.dumps(doc,ensure_ascii=False).encode()
    def render(*items,depth=1.):
        perf["techniques"]=list(items)
        return prepare_score_note(source(),"voice.lead","lead.a",entry,registry,delivery_depth=depth)[0]
    # A pickup can truncate the voiced region before the fall starts.
    from recorded_delivery import apply_delivery
    for left,right,kind in [(0,24000,"fall"),(7200,36000,"scoop")]:
        job = dict(voice=dict(trackId="tr"),clipId="cl",performanceId="pf",
                   notes=[dict(id="n",startFrame=0,endFrame=36000)],pitchCurves=[],
                   phonemes=[dict(resolvedNoteId="n",startFrame=left,endFrame=right)])
        try:
            apply_delivery(job,{("tr","cl","pf","n"):[(0,36000,kind,1)]})
        except ValueError as error:
            assert "inside recorded vowel" in str(error)
        else:
            raise AssertionError("inaudible "+kind)
    dry = render()
    vib = dict(id="mod",kind="vibrato",targetNoteId="lead.a",start=0,duration=960,intensity=1)
    assert render(dict(vib,intensity=0))==dry
    def measure(packet,t):
        assert packet[:6024]==dry[:6024] and len(packet)==len(dry)
        buf=struct.unpack_from("<36000h",packet,6024)
        at=round(t*48000)
        times=[i-buf[i]/(buf[i]-buf[i-1]) for i in range(at-480,at+480) if buf[i-1]<0<=buf[i]]
        assert len(times)>=6
        return 1200*math.log2((len(times)-1)*48000/(times[-1]-times[0])/440)
    for strength in (.5,1.):
        packet = render(dict(vib,intensity=strength))
        errors=[]
        for i in range(4,69,3):
            t=i/100
            target=65*strength*max(0,min(1,(t-.09)/.14))*math.sin(math.tau*5.4*t)
            errors.append(abs(measure(packet,t)-target))
        print("vibrato",strength,"worst cents",max(errors),flush=True)
        assert max(errors)<5
    scoop=dict(vib,id="up",kind="scoop",duration=240)
    fall=dict(vib,id="down",kind="fall",start=480,duration=480)
    pair=render(scoop,fall)
    for t,want in [(.03,-78.75),(.16,0),(.5,0),(.71,-101.25)]:
        got=measure(pair,t)
        print("scoop/fall",t,got,flush=True)
        assert abs(got-want)<6
    # Exercise overlapping controls with independent, off-grid starts.
    late = dict(scoop,start=337,duration=411)
    blended = render(vib,late,fall)
    assert blended == render(fall,late,vib)
    errors = []
    for t in (.21,.24,.29,.44,.62,.67,.71):
        expected = 65*max(0,min(1,(t-.09)/.14))*math.sin(math.tau*5.4*t)
        expected -= 140*max(0,1-(t-337/1920)/.12)**2
        expected -= 180*max(0,1-(.75-t)/.16)**2
        errors.append(abs(measure(blended,t)-expected))
    print("layered pitch worst cents",max(errors),flush=True)
    assert max(errors)<6
    for items,reason in [([scoop,dict(scoop,id="dup")],"overlapping"),([dict(vib,start=-1)],"outside target"),
                         ([dict(vib,kind="growl")],"unsupported"),([dict(vib,duration=1)],"too short"),
                         ([vib,vib],"duplicate"),([dict(vib,targetNoteId="missing")],"outside target")]:
        try:
            render(*items)
        except ValueError as error:
            assert reason in str(error),error
        else:
            raise AssertionError(reason)
    accent = dict(vib,id="attack",kind="accent")
    for group in [(vib,accent),(scoop,fall,accent),(vib,late,fall,accent)]:
        assert render(*group,depth=0)==dry
        assert render(*group,depth=.5)==render(*(dict(x,intensity=.5) for x in group))
    assert render(dict(accent,intensity=0))==dry
    def gain(before,after):
        assert before[:6024]==after[:6024] and before[-2:]==after[-2:]
        def rms(data):
            samples = struct.unpack_from("<480h",data,6024+480)
            return math.sqrt(sum(x*x for x in samples)/480)
        return rms(after)/rms(before)
    for level in (.5,1):
        ratio = gain(dry,render(dict(accent,intensity=level)))
        print("accent",level,ratio)
        assert abs(ratio-(1+.333*level))<.004
    assert render({**accent,"intensity":.5})==render({k:v for k,v in accent.items() if k!="intensity"})
    for items,reason in [([accent,dict(accent,id="second")],"overlapping"),
                         ([dict(accent,duration=30)],"30 ms")]:
        try:
            render(*items)
        except ValueError as error:
            assert reason in str(error)
        else:
            raise AssertionError(reason)
    from recorded_delivery import apply_accents
    for x in [32000,-32000]:
        loud = apply_accents(struct.pack("<h",x)*4800,0,[(0,4800,1)])
        assert max(map(abs,struct.unpack("<4800h",loud)))==(32767 if x>0 else 32768)
    for x in [0,32767,-32768]:
        try:
            apply_accents(struct.pack("<h",x)*4800,0,[(0,4800,1)])
        except ValueError as error:
            assert "headroom" in str(error)
        else:
            raise AssertionError("unreported silent effect")
    perf["pitchCurves"]=explicit
    assert gain(render(),render(accent))>1.3
    assert render(accent,depth=0)==render()
    try:
        render(vib)
    except ValueError as error:
        assert "conflicts" in str(error)
    else:
        raise AssertionError("double pitch")
    del perf["pitchCurves"]
    # One time range crosses the tempo change. The first quarter note lasts
    # 750 ms, with 250 ms before the change and 500 ms after it.
    packet=render(dict(vib,start=240,duration=720))
    assert abs(measure(packet,.17))<2
    assert abs(measure(packet,.55)-65*math.sin(math.tau*5.4*.425))<5
    perf["breathEvents"]=[dict(id="air",kind="inhale",start=-720,duration=480,intensity=.5)]
    wet=prepare_score_phrase(source(),"voice.lead",{"lead.a":entry},registry)
    assert wet[24+30000:]==packet[24:] and any(wet[24:24024])
    perf["techniques"].append(accent)
    combined=prepare_score_phrase(source(),"voice.lead",{"lead.a":entry},registry)
    assert combined[:36024]==wet[:36024] and gain(packet,packet[:24]+combined[30024:])>1.3
    # Clip constant under a note-local ramp crossing the tempo change.
    shared = dict(id="base",parameter="dynamics",interpolation="step",
                  points=[dict(at=0,value=.25)])
    local = dict(id="ramp",parameter="dynamics",interpolation="linear",
                 targetNoteId="lead.a",points=[dict(at=240,value=0),dict(at=720,value=1)])
    def dynamics(*curves):
        perf["expressionCurves"] = list(curves)
        return prepare_score_phrase(source(),"voice.lead",{"lead.a":entry},registry)
    assert dynamics(dict(shared,points=[dict(at=0,value=1)]))==combined
    def verify(data,base,step=False):
        assert data[:30024]==combined[:30024]
        # Pickup belongs only to the clip. The vowel starts at sample 18000.
        for i in range(-3000,36000):
            pos = 24+2*(18000+i)
            x = struct.unpack_from("<h",combined,pos)[0]
            value = base
            if 6000<=i<=24000:
                value = (i-6000)/12000 if i<12000 else .5+(i-12000)/24000
                if step:
                    value = int(i==24000)
            assert struct.unpack_from("<h",data,pos)[0]==round(x*value),(i,x,value,struct.unpack_from("<h",data,pos)[0],len(data))
    verify(dynamics(local),1)
    verify(dynamics(shared,dict(local,interpolation="step")),.25,True)
    for invalid in [dict(local,parameter="voicing"),dict(local,targetNoteId="absent"),
                    dict(local,points=list(reversed(local["points"]))),
                    dict(local,points=[dict(at=0,value=True)]),
                    dict(local,points=[dict(at=0,value=1.1)]),
                    dict(local,points=[dict(at=961,value=0)]),
                    dict(local,id="base"),dict(shared,id="second")]:
        try:
            dynamics(shared,invalid)
        except ValueError as error:
            assert any(word in str(error) for word in ("expression","dynamics")),error
        else:
            raise AssertionError(invalid)
    wet = dynamics(shared,local)
    verify(wet,.25)
    print("PASS dynamics: 3 x 39000 samples and eight refusals")
    score=folder/"score.ostf"
    score.write_bytes(source())
    table=folder/"map.json"
    mapping=dict(format="recorded-phrase/1",sourceSha256=sha256(source()).hexdigest(),
                 voiceId="voice.lead",notes={"lead.a":dict(asdict(entry),path=str(path))})
    from receive_recordings import RenderResult, receive_switch
    receipts={}
    def worker(config,expected=None,*,input_score=score,receipt=False,extra=()):
        table.write_bytes(json.dumps(config).encode())
        dest=folder/("depth-"+str(len(list(folder.glob("depth-*.pcm"))))+".pcm")
        run = subprocess.run([sys.executable,"-I","-B",HERE/"render_voice.py","--score",input_score,
                              *(["--recording-receipt"] if receipt else []),*extra,
                              "--voice",config["voiceId"],"--recordings",table,"--recordings-sha256",
                              sha256(table.read_bytes()).hexdigest(),"--output",dest],capture_output=True)
        if expected is None:
            assert run.returncode and not dest.exists() and b"Traceback" not in run.stderr,run.stderr
        else:
            assert run.returncode==0 and dest.read_bytes()==expected,run.stderr
            if receipt:
                receipts[dest]=(table.read_bytes(),RenderResult(run.stdout,dest.read_bytes()))
            else:
                assert not run.stdout
        return dest
    worker(mapping,wet)
    v2=dict(mapping,format="recorded-phrase/2")
    full_path=worker(dict(v2,deliveryDepth=1),wet,receipt=True)
    original = perf["techniques"]
    for depth in (0,.5):
        perf["techniques"]=[dict(t,intensity=t["intensity"]*depth) for t in original]
        expected = prepare_score_phrase(source(),"voice.lead",{"lead.a":entry},registry)
        perf["techniques"]=original
        assert expected!=wet and expected[:30024]==wet[:30024]
        variant=worker(dict(v2,deliveryDepth=depth),expected)
        subprocess.run([exe,"--replace",variant,full_path],check=True)
    for invalid in [v2,dict(mapping,deliveryDepth=.5),dict(v2,deliveryDepth=True),
                    dict(v2,deliveryDepth=1.01),dict(v2,deliveryDepth=-.1),
                    dict(v2,deliveryDepth="0.5")]:
        worker(invalid)
    assert source()==score.read_bytes()
    print("PASS deliveryDepth: v1, v2 at 0/.5/1, six refusals")
    from recorded_voice import _fit_fricative
    # Preserve the original edge bytes and every vowel sample for both directions.
    probe=struct.pack("<4000h",*range(4000))
    for target in [2000,2250,3750,4500]:
        fitted=_fit_fricative(probe,"s",3000,target)
        assert len(fitted)==2*(target+1000)
        assert fitted[:480]==probe[:480] and fitted[-2480:]==probe[-2480:]
    for symbol,target in [("b",3750),("s",1999),("s",4501)]:
        try:
            _fit_fricative(probe,symbol,3000,target)
        except ValueError:
            pass
        else:
            raise AssertionError((symbol,target))
    before_path=folder/"before.ostf"
    before_path.write_bytes(score.read_bytes())
    doc["timeline"]["tempoChanges"]=[dict(at=0,bpm=96),dict(at=1440,bpm=80)]
    score.write_bytes(source())
    worker(dict(v2,deliveryDepth=1))  # stale score digest
    fresh=dict(v2,deliveryDepth=1,sourceSha256=sha256(source()).hexdigest())
    worker(fresh)  # old contract still requires exact consonant length
    v3=dict(fresh,format="recorded-phrase/3",fitFricatives=True)
    worker(dict(v3,fitFricatives=False))
    worker(dict(v3,fitFricatives=1))
    edited=prepare_score_phrase(source(),"voice.lead",{"lead.a":entry},registry,
                                fit_fricatives=True)
    assert struct.unpack_from("<IQ",edited,12)==(55500,7500)
    worker(v3,receipt=True,extra=("--start","7500","--frames","100"))
    edited_path=worker(v3,edited,receipt=True)
    from tempo_anchor import tempo_anchor
    before=before_path.read_bytes()
    after=score.read_bytes()
    old_pin=v2["sourceSha256"]
    new_pin=v3["sourceSha256"]
    anchors=[]
    for rate in [44100,48000,96000]:
        result=json.loads(subprocess.check_output([sys.executable,"-I","-B",HERE/"tempo_anchor.py",
            before_path,score,"--tick","1680","--rate",str(rate),"--old-sha256",old_pin,
            "--new-sha256",new_pin]))
        assert result==tempo_anchor(before,after,1680,rate,old_pin,new_pin)
        assert result["oldFrame"]==rate and result["newFrame"]==round(rate*9/8)
        anchors.extend(map(str,[result["rateHz"],result["oldFrame"],result["newFrame"]]))
    for tick,a,b in [(0,0,0),(960,24000,30000),(1440,36000,45000),(1920,60000,63000)]:
        result=tempo_anchor(before,after,tick,48000,old_pin,new_pin)
        assert (result["oldFrame"],result["newFrame"])==(a,b)
    scaled=json.loads(after)
    scaled["ppq"]=480
    scaled["timeline"]["tempoChanges"][1]["at"]=720
    raw=json.dumps(scaled).encode()
    pin=sha256(raw).hexdigest()
    result=tempo_anchor(before,raw,1680,48000,old_pin,pin)
    assert result["newTick"]==840 and result["newFrame"]==54000
    for tick,rate,digest in [(1681,48000,pin),(1680,48000,new_pin),(1680,32000,pin),
                             (-1,48000,pin),(True,48000,pin)]:
        try:
            tempo_anchor(before,raw,tick,rate,old_pin,digest)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid tempo anchor")
    low_path=folder/"lower.wav"
    signal=[-320]*3000+[round(9500*math.sin(math.tau*220*i/48000)) for i in range(36000)]
    with wave.open(str(low_path),"wb") as w:
        w.setparams((1,2,48000,0,"NONE",""))
        w.writeframes(struct.pack("<39000h",*signal))
    low=Recording("low","1","ja",("s","a"),sha256(low_path.read_bytes()).hexdigest(),
                  57,0,3000,39000)
    def lower_render(path):
        data=path.read_bytes()
        config=dict(v3,sourceSha256=sha256(data).hexdigest(),voiceId="voice.lower",
                    notes={"lower.a":dict(asdict(low),path=str(low_path))})
        audio=prepare_score_phrase(data,"voice.lower",{"lower.a":low},{low:low_path},
                                   fit_fricatives=True)
        return worker(config,audio,input_score=path,receipt=True)
    old_low=lower_render(before_path)
    new_low=lower_render(score)
    lead_id,low_id="voice.lead","voice.lower"
    def group(lead,harmony,index):
        return {lead_id:receipts[lead][index],low_id:receipts[harmony][index]}
    om,orr=[group(full_path,old_low,i) for i in range(2)]
    nm,nrr=[group(edited_path,new_low,i) for i in range(2)]
    def bind(rate,maps=nm,results=nrr):
        return receive_switch(before,after,1680,rate,om,maps,orr,results)
    if len(sys.argv)==3:
        # Hand off the raw worker output directly, before the Python receiver.
        for prefix,maps,results in [("old",om,orr),("new",nm,nrr)]:
            for i,voice in enumerate([lead_id,low_id]):
                base=folder/f"{prefix}{i}"
                base.with_suffix(".map").write_bytes(maps[voice])
                base.with_suffix(".json").write_bytes(results[voice].receipt)
                base.with_suffix(".pcm").write_bytes(results[voice].packet)
        subprocess.run([Path(sys.argv[2]).resolve(),old_pin,new_pin,*anchors],cwd=folder,check=True)
    verified=[]
    for rate in (44100,48000,96000):
        anchor,old_packets,new_packets=bind(rate)
        verified.extend(map(str,[rate,anchor["oldFrame"],anchor["newFrame"]]))
    assert verified==anchors
    r=nrr[lead_id]
    for maps,results in [(nm,{lead_id:r}), (nm,{lead_id:nrr[low_id],low_id:r}),
                          (nm,orr), (dict(reversed(list(nm.items()))),nrr),
                          ({**nm,lead_id:nm[lead_id]+b" "},nrr),
                          (nm,{**nrr,lead_id:RenderResult(r.receipt,r.packet[:-1]+bytes([r.packet[-1]^1]))}),
                          (nm,{**nrr,lead_id:RenderResult(r.receipt,r.packet[:-2])}),
                          (nm,{**nrr,lead_id:RenderResult(orr[lead_id].receipt,r.packet)})]:
        try:
            bind(48000,maps,results)
        except ValueError:
            pass
        else:
            raise AssertionError("wrong packet binding")
    # Export only the verified snapshots to the private native fixture directory.
    paths=[]
    for voice in [lead_id,low_id]:
        for packets in [old_packets,new_packets]:
            dest=folder/f"verified-{len(paths)}.pcm"
            dest.write_bytes(packets[voice])
            paths.append(dest)
    subprocess.run([exe,"--tempo",full_path,edited_path,*anchors],check=True)
    subprocess.run([exe,"--tempo-pair",*paths,*verified],check=True)
    print("PASS bound switch: 2 distinct voices, 2 scores, 8 refusals")
    print("PASS CLI anchors, PPQ conversion, five refusals")
    print("PASS tempo edit, fricative fit and refusals")
    dry_path=folder/"note.pcm"
    dry_path.write_bytes(packet)
    subprocess.run([exe,"--curve",dry_path],check=True)
    print("PASS delivery, tempo, air, CLI, seeks and refusals")


if __name__=="__main__":
    if len(sys.argv) not in (2,3):
        sys.exit("usage: check_recorded_delivery.py PLAYER [RECEIVER]")
    with TemporaryDirectory() as tmp:
        check(Path(tmp),Path(sys.argv[1]).resolve())
