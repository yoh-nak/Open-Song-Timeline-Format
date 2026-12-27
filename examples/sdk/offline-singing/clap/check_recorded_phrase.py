"""Technical CV samples through an OSTF phrase and an independent C++ player."""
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
from recorded_voice import Recording, prepare_score_phrase, prepare_score_note


def check(exe,folder,rate):
    doc = json.loads((HERE.parent/"melisma.ostf").read_bytes())
    lyrics = doc["lyrics"]
    lyrics["phrases"][0]["text"]="させそ"
    lyrics["alignments"][0]["noteIds"]=["lead.0"]
    clip = doc["tracks"][0]["clips"][0]
    clip["notes"][1]["duration"]=720
    perf = clip["vocalPerformances"][0]
    events = perf["phonemeEvents"]
    del events[2:]
    events[1]["duration"]=900
    for i,(unit,text,vowel,start,end) in enumerate([
            ("unit.se","せ","e",900,1680),("unit.so","そ","o",1920,2880)],1):
        note = f"lead.{i}"
        lyrics["units"].append(dict(id=unit,phraseId="lite.lyric.phrase",text=text,
            phonetics=[dict(alphabet="ipa",language="ja",symbols=["s",vowel])]))
        lyrics["alignments"].append(dict(id=f"link.{i}",voiceId="voice.lead",noteIds=[note],unitIds=[unit]))
        for sym,a,b in [("s",start,start+60),(vowel,start+60,end)]:
            events.append(dict(id=f"event.{i}.{sym}",unitId=unit,noteId=note,alphabet="ipa",
                               symbol=sym,start=a,duration=b-a))
    def source():
        return json.dumps(doc,ensure_ascii=False).encode()
    choices,registry = {},{}
    for i,vowel in enumerate("aeo"):
        path = folder/(vowel+".wav")
        lead = round(rate/16)
        tone = [round(11000*math.sin(math.tau*(440*2**(-5/12))*j/rate)) for j in range(round(rate*.625))]
        samples = [500*(i+1)]*lead+tone
        with wave.open(str(path),"wb") as w:
            w.setparams((1,2,rate,0,"NONE",""))
            w.writeframes(struct.pack(f"<{len(samples)}h",*samples))
        entry = Recording("test","1","ja",("s",vowel),sha256(path.read_bytes()).hexdigest(),
                          64,0,lead,len(samples))
        choices[f"lead.{i}"]=entry
        registry[entry]=path
    packet = prepare_score_phrase(source(),"voice.lead",choices,registry)
    assert struct.unpack_from("<8sIIQ",packet)==(b"OSTFPCM1",48000,135000,21000)
    pcm = struct.unpack_from("<135000h",packet,24)
    assert pcm[0]==500 and pcm[36000+143]==1000 and pcm[87000+143]==1500
    assert not any(pcm[75000:87000])
    # Run as a separate plug-in control worker, with no source search path.
    score = folder/"phrase.ostf"
    score.write_bytes(source())
    table = folder/"host.json"
    data = dict(format="recorded-phrase/1",sourceSha256=sha256(source()).hexdigest(),
                voiceId="voice.lead",notes={key:dict(asdict(item),path=str(registry[item]))
                                            for key,item in choices.items()})
    table.write_bytes(json.dumps(data).encode())
    pin = sha256(table.read_bytes()).hexdigest()
    def worker(*extra,error=None):
        output = folder/"worker.pcm"
        proc = subprocess.run([sys.executable,"-I","-B","-X","utf8",HERE/"render_voice.py",
            "--score",score,"--voice","voice.lead","--recordings",table,"--recordings-sha256",pin,
            "--output",output,*extra],capture_output=True,timeout=120)
        if error:
            assert proc.returncode and error in proc.stderr and not output.exists(),proc.stderr
            return
        assert not proc.returncode,proc.stderr
        result = output.read_bytes()
        output.unlink()
        return result
    assert worker()==packet
    region = worker("--start","56990","--frames","320")
    assert struct.unpack_from("<IQ",region,12)==(320,56990)
    assert region[24:]==packet[24+2*35990:24+2*36310]
    score.write_bytes(source()+b" ")
    worker(error=b"does not match")
    score.write_bytes(source())
    table.write_bytes(table.read_bytes()+b" ")
    worker(error=b"stale")
    # Explicit air before, inside and after the phrase. Keep original map
    # validation on the authored bytes, even when only breath data changes.
    inhale = dict(id="pickup",kind="inhale",start=-720,duration=480,intensity=.6)
    rest = dict(id="gap",kind="inhale",start=1680,duration=240,intensity=.45)
    tail = dict(id="tail",kind="exhale",start=2880,duration=240,intensity=.4)
    lower = doc["tracks"][1]["clips"][0]["vocalPerformances"][0]
    lower["breathEvents"]=[dict(inhale,id="lower")]
    perf["breathEvents"]=[dict(rest,intensity=0)]
    assert prepare_score_phrase(source(),"voice.lead",choices,registry)==packet
    perf["breathEvents"]=[inhale,rest,tail]
    authored = source()
    wet = prepare_score_phrase(authored,"voice.lead",choices,registry)
    assert struct.unpack_from("<8sIIQ",wet)==(b"OSTFPCM1",48000,162000,6000)
    def region_bytes(a,b):
        return wet[24+2*(a-6000):24+2*(b-6000)]
    for a,b in [(6000,18000),(96000,108000),(156000,168000)]:
        air = region_bytes(a,b)
        assert any(air) and not any(air[:2]+air[-2:])
    assert not any(region_bytes(18000,21000))
    for a,b in [(21000,96000),(108000,156000)]:
        assert region_bytes(a,b)==packet[24+2*(a-21000):24+2*(b-21000)]
    score.write_bytes(authored)
    data["sourceSha256"]=sha256(authored).hexdigest()
    table.write_bytes(json.dumps(data).encode())
    pin = sha256(table.read_bytes()).hexdigest()
    assert worker()==wet
    assert worker("--start","95900","--frames","2400")[24:]==region_bytes(95900,98300)
    assert score.read_bytes()==authored
    for bad,reason in [([dict(rest,start=1679)],"gap overlaps recorded note lead.1"),
                       ([dict(inhale,start=-120,duration=60)],"pickup overlaps recorded note lead.0"),
                       ([rest,dict(rest,id="duplicate")],"overlapping breaths")]:
        perf["breathEvents"]=bad
        try:
            prepare_score_phrase(source(),"voice.lead",choices,registry)
        except ValueError as error:
            assert reason in str(error),error
        else:
            raise AssertionError(reason)
    del perf["breathEvents"],lower["breathEvents"]
    print("PASS explicit air",rate,"162000 frames, dry regions exact",flush=True)
    # Compare the actual crossfade against a full, isolated preceding vowel.
    events[1]["duration"]=960
    events[2]["start"]=960
    events[2]["duration"]=60
    events[3]["start"]=1020
    events[3]["duration"]-=60
    first,_ = prepare_score_note(source(),"voice.lead","lead.0",choices["lead.0"],registry,fit_vowel=True)
    before = struct.unpack_from("<39000h",first,24)
    assert before[:36000]==pcm[:36000]
    for j in range(144):
        assert pcm[36000+j]==round(before[36000+j]+(1000-before[36000+j])*j/143)
    adjacent = prepare_score_phrase(source(),"voice.lead",choices,registry)
    assert struct.unpack_from("<hh",adjacent,24+2*38999)==(0,0)
    for bad,reason in [({}, "one selection"),(dict(choices,**{"lead.2":choices["lead.1"]}),"lead.2: recorded IPA")]:
        try:
            prepare_score_phrase(source(),"voice.lead",bad,registry)
        except ValueError as error:
            assert reason in str(error),error
        else:
            raise AssertionError(reason)
    dest=folder/"phrase.pcm"
    dest.write_bytes(packet)
    subprocess.run([exe,"--curve",dest,"135000"],check=True)
    print("PASS phrase",rate,"pickup, join, rest, changed lyric, seek",flush=True)


if __name__=="__main__":
    with TemporaryDirectory() as tmp:
        for rate in (44100,48000):
            check(Path(sys.argv[1]).resolve(),Path(tmp),rate)
