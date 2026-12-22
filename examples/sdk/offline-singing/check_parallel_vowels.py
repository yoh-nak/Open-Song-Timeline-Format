"""Compare parallel and swept tract responses using identical score curves."""
import base64
import json
import math
from pathlib import Path
import struct
import sys
import wave
import zipfile

from check_approach import fundamental, pitch
from check_stored_ranges import pcm
from continuous import STATE
from negotiate import exchange
from ostf_sdk._singing_mapping import _map_phones, _read_map
from ostf_sdk._singing_transport import _prepare
from reuse import render

HERE=Path(__file__).resolve().parent


def samples(raw):
    return [x[0] for x in struct.iter_unpack("<h",raw)]


def rms(x):
    return math.sqrt(sum(v*v for v in x)/len(x))


def compare(folder):
    # Only locally generated approach_preview fixtures are used as test oracles.
    dest=folder/"parallel"
    dest.mkdir()
    policy=json.loads((HERE/"compact.json").read_bytes())
    policy["engines"]["formants-compact-parallel/1"]=policy["engines"].pop("formants-compact/1")
    rules=_read_map(json.dumps(policy).encode())
    (dest/"map.json").write_text(json.dumps(policy,ensure_ascii=False,indent=2),encoding="utf8")
    pairs={}
    for singer in ("extended","compact"):
        command=[sys.executable,str(HERE/"parallel_vowels.py"),"--singer",singer]
        caps=exchange(command,dict(protocol="offline-singing/0.2",operation="capabilities"))
        assert caps["timing"]["lookaheadFrames"]==2304
        prior={}
        for label in ("before","after"):
            with zipfile.ZipFile(folder/(label+".ostfp")) as z:
                for v in json.loads(z.read("assets/transfer.json"))["voices"]:
                    j=v["request"]
                    key=j["voice"]["id"]
                    ref,=[r for r in v["renders"] if r["singer"]==singer]
                    projected,decisions=_map_phones(j,caps,rules)
                    assert decisions==ref["decisions"]
                    job=_prepare(projected,caps,strict=True)
                    _,reply,raw=render(command,job,None,exchange)
                    if label=="before":
                        prior[key]=(job,raw,reply["checkpoints"])
                        continue
                    _,partial,edited=render(command,job,prior[key],exchange)
                    assert partial["mode"]=="partial" and edited==raw
                    assert partial["checkpoints"]==reply["checkpoints"]
                    # Phase is the first float64. Compare only the excitation clock,
                    # since the three resonator memories should change.
                    def phases(points):
                        return [(p["eventId"],p["frame"],STATE.unpack(base64.b64decode(p["state"]))[0])
                                for p in points]
                    assert phases(reply["checkpoints"])==phases(ref["resumeIndex"]["points"])
                    a=samples(pcm(z.read("assets/"+ref["assetId"]+".wav")))
                    b=samples(raw)
                    pairs[key,singer]=(a,b)
                    origin=j["pcm"]["startFrame"]
                    assert len(a)==len(b)==148584 and not any(b[132184-origin:139306-origin])
                    for gate,midi in ([(87491,59)] if key=="voice.lower" else [])+[(110819,72 if key=="voice.lead" else 60)]:
                        g=gate-origin
                        levels=[round(20*math.log10(rms(b[k:k+480])/rms(a[k:k+480])),2)
                                for k in range(g-2400,g+960,480)]
                        print(key,singer,gate,"dB",levels,flush=True)
                        if gate==87491:
                            for low in (False,True):
                                rows=[]
                                for x in (a,b):
                                    y=fundamental(x,60) if low else x
                                    rows.append([pitch(y,g+offset,midi) for offset in (-2880,-1152,-528,960)])
                                print("lowpass" if low else "wideband",rows,flush=True)
                                old,new=rows
                                assert abs(new[3]-new[2])<30 and abs(new[3]-new[2])<abs(old[3]-old[2])
                                assert abs(new[0])<2 and abs(new[3]-100)<2
    for tag,cast in [("A",("compact","extended")),("B",("extended","compact"))]:
        for i,label in enumerate(("sweep","parallel")):
            mix=[(x+y)//2 for x,y in zip(pairs["voice.lead",cast[0]][i],pairs["voice.lower",cast[1]][i])]
            gain=2048/rms(mix)
            data=[round(x*gain) for x in mix]
            assert max(map(abs,data))<32768 and abs(rms(data)-2048)<.1
            with wave.open(str(dest/f"{tag}-{label}.wav"),"wb") as out:
                out.setparams((1,2,48000,0,"NONE","NONE"))
                out.writeframes(struct.pack(f"<{len(data)}h",*data))


if __name__=="__main__":
    compare(Path(sys.argv[1]))
