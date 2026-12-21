"""Fast Japanese/Spanish duet. Preserve both /s/ pickups in 'esa sirena'."""
import json
from pathlib import Path
import sys

from ostf_sdk import validate_core_vocal_references
from check_s_vowel_crest import route
from check_upper_rest_e import encode, excerpt, level, listening, pitch, previous, read, run, samples, velocity_only


def score(prior):
    data = json.loads((prior/"baseline"/"short-tap.ostf").read_bytes().replace(b"Mira esa arena",b"Mira esa sirena"))
    unit = data["lyrics"]["units"][14]
    unit.update(text="si",pronunciation="si")
    unit["phonetics"][0]["symbols"] = ["s","i"]
    for track in data["tracks"]:
        clip = track["clips"][0]
        notes = clip["notes"]
        phones = clip["vocalPerformances"][0]["phonemeEvents"]
        at = notes[13]["start"]+240
        notes[13]["duration"] = 240
        notes[14].update(start=at,duration=notes[15]["start"]-at)
        phones[21]["duration"] = 168
        phone = phones[22]
        phone.update(start=at,duration=phones[23]["start"]-at,symbol="i")
        phones.insert(22,dict(phone,id=phone["id"]+".s",symbol="s",start=at-72,duration=72))
    source = encode(data)
    validate_core_vocal_references(source,1048576)
    return source


def supported(i):
    return route(i)+["--s-i-entry"]


def compare(dest,source):
    for name,engine in [("base",route),("revised",supported)]:
        folder = dest/name
        run(source,folder,engine(0),routes={"voice.lower":engine(1)},strict=True,mix=True)
        velocity_only(source,folder,dest/f"extended-{name}")
    for i in (0,1):
        j,x,_ = previous(dest/"base",i)
        k,y,_ = previous(dest/"revised",i)
        assert {f for f in j if j[f]!=k[f]} == {"capabilities","requestId"}
        assert k["capabilities"]["engineId"].endswith("-sientry/2")
        s,a,s2,vowel = j["phonemes"][20:24]
        assert [e["symbol"] for e in (s,a,s2,vowel)] == ["s","a","s","i"]
        assert all(l["endFrame"]==r["startFrame"] for l,r in [(s,a),(a,s2),(s2,vowel)])
        edge = vowel["startFrame"]
        pos = edge-j["pcm"]["startFrame"]
        assert x[:2*(pos+192)]==y[:2*(pos+192)] and x[2*(pos+2112):]==y[2*(pos+2112):]
        before,after = [level(z,pos+384,pos+960) for z in (x,y)]
        body = level(y,pos+2304,pos+3840)
        print(i,edge,before,after,body,flush=True)
        if i:
            assert x==y
        else:
            assert 1 < after-before <= 2.5 and after < body
            f,g = [pitch(z,pos,77) for z in (x,y)]
            print(f,g,flush=True)
            assert max(abs(a-b) for a,b in zip(f,g)) < .5
        cuts = (s2["startFrame"]-100,s2["startFrame"],edge,edge+720,edge+2112,edge+2600)
        parts = [excerpt(dest/"revised",i,l,r,supported(i))[0] for l,r in zip(cuts,cuts[1:])]
        origin = j["pcm"]["startFrame"]
        assert b"".join(parts)==y[2*(cuts[0]-origin):2*(cuts[-1]-origin)]
    left,right,mix = [samples(read(dest/"extended-revised"/f"{n}.wav")) for n in ("0","1","mix")]
    assert all((a+b)//2 == m for a,b,m in zip(left,right,mix,strict=True))
    listening(dest,len(mix),pos)


def edit(dest,source):
    data = json.loads(source)
    phones = data["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    # Give the second /s/ 12 more ticks, preserving the vowel and note onset.
    phones[21]["duration"] -= 12
    phones[22]["start"] -= 12
    phones[22]["duration"] += 12
    changed = encode(data)
    validate_core_vocal_references(changed,1048576)
    for name,prior in [("edit",dest/"revised"),("fresh",None)]:
        run(changed,dest/name,supported(0),routes={"voice.lower":supported(1)},strict=True,mix=True,reuse=prior)
    for name in ("0.wav","1.wav","mix.wav"):
        assert (dest/"edit"/name).read_bytes()==(dest/"fresh"/name).read_bytes()
    assert (dest/"edit/0.wav").read_bytes()!=(dest/"revised/0.wav").read_bytes()
    for i,mode in enumerate(("full","reused")):
        assert json.loads((dest/"edit"/f"{i}.report.json").read_bytes())["mode"]==mode


def limits():
    import struct
    from continuous import _support_s_i
    for length in (1,2400,4800,4801,5760,6720,7680):
        for amp in (0,95,150,1000,4000,8000,16000):
            audio = bytearray(struct.pack("<h",amp)*min(length,1056)
                              +struct.pack("<h",8000)*max(0,length-1056))
            before = bytes(audio)
            _support_s_i(audio,0,length)
            assert audio[:192*2]==before[:192*2] and audio[2112*2:]==before[2112*2:]
            if length<=2688 or amp<=95 or amp>=8000:
                assert audio==before
            elif length>=3648 and amp==1000:
                assert audio!=before
    for peak in (-32768,32767):
        audio = bytearray(struct.pack("<h",1500)*1056+struct.pack("<h",9000)*6144)
        struct.pack_into("<h",audio,2*960,peak)
        before = bytes(audio)
        _support_s_i(audio,0,7200)
        assert audio==before


def singer(dest,source):
    for name,engine in [("extended-off",route),("extended-on",supported)]:
        lead = engine(0)
        lead[lead.index("--singer")+1] = "extended"
        run(source,dest/name,lead,routes={"voice.lower":engine(1)},strict=True,mix=True)
    j,x,_ = previous(dest/"extended-off",0)
    k,y,_ = previous(dest/"extended-on",0)
    assert {f for f in j if j[f]!=k[f]} == {"capabilities","requestId"}
    pos = j["phonemes"][23]["startFrame"]-j["pcm"]["startFrame"]
    assert x[:2*(pos+192)]==y[:2*(pos+192)] and x[2*(pos+2112):]==y[2*(pos+2112):]
    assert 1 < level(y,pos+384,pos+960)-level(x,pos+384,pos+960) < 2.5
    print("extended",[level(z,pos+384,pos+960) for z in (x,y)],level(y,pos+2304,pos+3840))
    assert (dest/"extended-off/1.wav").read_bytes()==(dest/"extended-on/1.wav").read_bytes()


def bend(dest,source):
    data = json.loads(source)
    clip = data["tracks"][0]["clips"][0]
    note = clip["notes"][14]
    at = note["start"]
    clip["vocalPerformances"][0]["pitchCurves"].append(dict(
        id="si.bend",targetNoteId=note["id"],unit="cents",interpolation="linear",
        points=[dict(at=at,value=0),dict(at=at+144,value=25),dict(at=at+720,value=0)]))
    changed = encode(data)
    validate_core_vocal_references(changed,1048576)
    for name,prior in [("bend",dest/"revised"),("full-bend",None)]:
        run(changed,dest/name,supported(0),routes={"voice.lower":supported(1)},strict=True,mix=True,reuse=prior)
    for name in ("0.wav","1.wav","mix.wav"):
        assert (dest/"bend"/name).read_bytes()==(dest/"full-bend"/name).read_bytes()
    assert (dest/"bend/0.wav").read_bytes()!=(dest/"revised/0.wav").read_bytes()
    for i,mode in enumerate(("partial","reused")):
        assert json.loads((dest/"bend"/f"{i}.report.json").read_bytes())["mode"]==mode


if __name__ == "__main__":
    prior,dest = map(Path,sys.argv[1:])
    dest.mkdir()
    source = score(prior)
    (dest/"sirena.ostf").write_bytes(source)
    compare(dest,source)
    edit(dest,source)
    limits()
    singer(dest,source)
    bend(dest,source)
