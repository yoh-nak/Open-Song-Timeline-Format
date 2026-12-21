"""A short /si/ before a tap in a bilingual duet."""
import json
from pathlib import Path
import sys

from check_fast_si import route, supported, validate_core_vocal_references
from check_upper_rest_e import encode, excerpt, level, listening, pitch, previous, read, run, samples, velocity_only


def score(prior):
    data = json.loads((prior/"sirena.ostf").read_bytes())
    for track in data["tracks"]:
        clip = track["clips"][0]
        si,re = clip["notes"][14:16]
        vowel,tap,body = clip["vocalPerformances"][0]["phonemeEvents"][23:26]
        assert [e["symbol"] for e in (vowel,tap,body)] == ["i","ɾ","e"]
        shift = vowel["duration"]-144
        si["duration"] -= shift
        re["start"] -= shift
        re["duration"] += shift
        vowel["duration"] -= shift
        tap["start"] -= shift
        body["start"] -= shift
        body["duration"] += shift
    source = encode(data)
    validate_core_vocal_references(source,1048576)
    return source


def compare(dest,source):
    for name,engine in [("base",route),("revised",supported)]:
        run(source,dest/name,engine(0),routes={"voice.lower":engine(1)},strict=True,mix=True)
        velocity_only(source,dest/name,dest/f"extended-{name}")
    for i in (0,1):
        j,x,_ = previous(dest/"base",i)
        k,y,_ = previous(dest/"revised",i)
        assert {f for f in j if j[f]!=k[f]} == {"capabilities","requestId"}
        assert k["capabilities"]["engineId"].endswith("-sientry/2")
        event,tap = j["phonemes"][23:25]
        a,b = event["startFrame"],event["endFrame"]
        assert b==tap["startFrame"] and b-a==3724
        origin = j["pcm"]["startFrame"]
        pos = a-origin
        assert x[:2*(pos+192)]==y[:2*(pos+192)] and x[2*(pos+1536):]==y[2*(pos+1536):]
        early = [level(z,pos+384,pos+960) for z in (x,y)]
        body = level(y,pos+1536,pos+2304)
        print(i,early,body,flush=True)
        if i:
            assert x==y
        else:
            assert .5 < early[1]-early[0] < .9 and early[1]<body
            f,g = [pitch(z,pos,77)[:2] for z in (x,y)]
            print(f,g,flush=True)
            assert max(abs(l-r) for l,r in zip(f,g)) < .5
        cuts = (a-600,a,a+720,a+2112,b,b+480)
        parts = [excerpt(dest/"revised",i,l,r,supported(i))[0] for l,r in zip(cuts,cuts[1:])]
        assert b"".join(parts)==y[2*(cuts[0]-origin):2*(cuts[-1]-origin)]
    left,right,mix = [samples(read(dest/"extended-revised"/f"{n}.wav")) for n in ("0","1","mix")]
    assert all((a+b)//2==m for a,b,m in zip(left,right,mix,strict=True))
    listening(dest,len(mix),pos)


def edit(dest,source):
    data = json.loads(source)
    data["tracks"][0]["clips"][0]["notes"][14]["pitch"] -= 1
    changed = encode(data)
    validate_core_vocal_references(changed,1048576)
    for name,prior in [("edit",dest/"revised"),("fresh",None)]:
        run(changed,dest/name,supported(0),routes={"voice.lower":supported(1)},strict=True,mix=True,reuse=prior)
    for name in ("0.wav","1.wav","mix.wav"):
        assert (dest/"edit"/name).read_bytes()==(dest/"fresh"/name).read_bytes()
    assert (dest/"edit/0.wav").read_bytes()!=(dest/"revised/0.wav").read_bytes()
    for i,mode in enumerate(("partial","reused")):
        assert json.loads((dest/"edit"/f"{i}.report.json").read_bytes())["mode"]==mode


def gates():
    import struct
    from continuous import _support_s_i
    # Two steady reference levels, a weak attack and exact gate lengths.
    raw = b"".join(struct.pack("<h",v)*n for v,n in [(1200,1536),(4200,768),(1800,4896)])
    last = None
    for ms in range(50,151):
        size = 2*48*ms
        audio = bytearray(raw[:size])
        _support_s_i(audio,0,size//2)
        assert audio[:384]==raw[:384] and audio[4224:]==raw[4224:size]
        gain = level(audio,384,960)-level(raw,384,960)
        assert 0 <= gain <= 2.501
        if ms<=56:
            assert gain==0
        if last is not None:
            assert abs(gain-last)<.2
        if ms==140:
            assert .8 < gain < 1.2
        last = gain
    for ms in (56,76,80,100,140):
        values = []
        for length in (ms*48-1,ms*48,ms*48+1):
            audio = bytearray(raw[:2*length])
            _support_s_i(audio,0,length)
            values.append(level(audio,384,960))
        assert max(values)-min(values)<.01


def singer(dest,source):
    for name,engine in [("off",route),("on",supported)]:
        lead = engine(0)
        lead[lead.index("--singer")+1] = "extended"
        run(source,dest/name,lead,routes={"voice.lower":engine(1)},strict=True,mix=True)
    j,x,_ = previous(dest/"off",0)
    k,y,_ = previous(dest/"on",0)
    pos = j["phonemes"][23]["startFrame"]-j["pcm"]["startFrame"]
    assert x[:2*(pos+192)]==y[:2*(pos+192)] and x[2*(pos+1536):]==y[2*(pos+1536):]
    levels = [level(z,pos+384,pos+960) for z in (x,y)]
    print("extended",levels,flush=True)
    assert .5 < levels[1]-levels[0] < 1
    assert (dest/"off/1.wav").read_bytes()==(dest/"on/1.wav").read_bytes()


if __name__ == "__main__":
    prior,dest = map(Path,sys.argv[1:])
    dest.mkdir()
    source = score(prior)
    (dest/"short.ostf").write_bytes(source)
    gates()
    compare(dest,source)
    edit(dest,source)
    singer(dest,source)
