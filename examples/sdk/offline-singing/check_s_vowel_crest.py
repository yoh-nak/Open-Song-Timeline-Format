"""Check post-sibilant vowels in Japanese and Spanish, with a real pitch edit."""
import json
from pathlib import Path
import sys

from check_upper_rest_e import cmd, encode, excerpt, level, listening, pitch, previous, read, run, samples, velocity_only


def route(i):
    return cmd(i)+["--s-vowel-crest"]


def check_dynamics():
    from continuous import _ease_s_vowel_crest
    import struct
    prior = None
    for n in range(121):
        # Known crest over a constant reference. Exercise both ends of the knee.
        amp = round(5000*10**(n*.05/20))
        audio = bytearray(struct.pack("<h",amp)*960 + struct.pack("<h",5000)*6240)
        dry = bytes(audio)
        _ease_s_vowel_crest(audio,0,7200)
        now = level(audio,288,864)
        assert prior is None or now >= prior
        assert audio[:288] == dry[:288] and audio[3840:] == dry[3840:]
        assert 0 <= level(dry,288,864)-now <= 2.001
        if n <= 27:
            assert audio == dry
        prior = now
    for duration in (1,2400,4800):
        block = bytearray(struct.pack("<h",12000)*min(duration,960)
                          + struct.pack("<h",5000)*max(0,duration-960))
        dry = bytes(block)
        _ease_s_vowel_crest(block,0,duration)
        assert block == dry


def compare(prior,root):
    check_dynamics()
    root.mkdir()
    source = (prior/"baseline"/"short-tap.ostf").read_bytes()
    old,new = prior/"revised-dry",root/"revised-dry"
    run(source,new,route(0),routes={"voice.lower":route(1)},strict=True,mix=True)
    rows = []
    for i in (0,1):
        j,x,_ = previous(old,i)
        k,y,_ = previous(new,i)
        assert {key for key in j if j[key]!=k[key]} == {"capabilities","requestId"}
        assert k["capabilities"]["engineId"].endswith("-svowelcrest/1")
        last = 0
        for index in (2,12,21):
            event = j["phonemes"][index]
            assert j["phonemes"][index-1]["symbol"] == "s"
            edge = event["startFrame"]
            pos = edge-j["pcm"]["startFrame"]
            assert x[2*last:2*(pos+144)] == y[2*last:2*(pos+144)]
            last = pos+1920
            body = level(x,pos+1920,pos+3840)
            a,b = [level(z,pos+288,pos+864)-body for z in (x,y)]
            print(i,index,a,b,flush=True)
            if not i and index!=2:
                assert a > 1.8 and 1.6 < b < 1.9 and b < a-.25
                note = next(n for n in j["notes"] if n["id"]==event["resolvedNoteId"])
                f,g = [pitch(z,pos,note["midi"]) for z in (x,y)]
                delta = max(abs(l-r) for l,r in zip(f,g))
                print("pitch",delta,flush=True)
                assert delta < .5
            else:
                assert x[2*pos:2*last]==y[2*pos:2*last]
            rows.append(dict(voice=j["voice"]["id"],event=event["id"],before=a,after=b))
        assert x[2*last:]==y[2*last:]
        cuts = (edge-360,edge,edge+432,edge+1920,edge+2880)
        parts = [excerpt(new,i,l,r,route(i))[0] for l,r in zip(cuts,cuts[1:])]
        assert b"".join(parts)==y[2*(pos-360):2*(pos+2880)]
    (root/"levels.json").write_bytes(encode(rows))
    for name,folder in [("base",old),("revised",new)]:
        velocity_only(source,folder,root/f"extended-{name}")
    left,right,mix = [samples(read(root/"extended-revised"/f"{n}.wav")) for n in ("0","1","mix")]
    assert all((a+b)//2==m for a,b,m in zip(left,right,mix,strict=True))
    listening(root,len(mix),pos)
    data = json.loads(source)
    data["tracks"][0]["clips"][0]["notes"][13]["pitch"] -= 1
    for name,reuse in [("edit",new),("fresh",None)]:
        run(encode(data),root/name,route(0),routes={"voice.lower":route(1)},strict=True,mix=True,reuse=reuse)
    for f in ("0.wav","1.wav","mix.wav"):
        assert (root/"edit"/f).read_bytes()==(root/"fresh"/f).read_bytes()
    assert (root/"edit/0.wav").read_bytes()!=(new/"0.wav").read_bytes()
    for i,mode in enumerate(("partial","reused")):
        assert json.loads((root/"edit"/f"{i}.report.json").read_bytes())["mode"]==mode


def switch_singer(prior,root):
    source = (prior/"baseline"/"short-tap.ostf").read_bytes()
    for name,lead,lower in [("before",cmd(0),cmd(1)),("after",route(0),route(1))]:
        lead[lead.index("--singer")+1] = "extended"
        run(source,root/name,lead,routes={"voice.lower":lower},strict=True,mix=True)
    a,x,_ = previous(root/"before",0)
    b,y,_ = previous(root/"after",0)
    assert {k for k in a if a[k]!=b[k]} == {"requestId","capabilities"}
    assert (root/"before/1.wav").read_bytes()==(root/"after/1.wav").read_bytes()
    for index in (12,21):
        pos = a["phonemes"][index]["startFrame"]-a["pcm"]["startFrame"]
        levels = [level(z,pos+288,pos+864)-level(z,pos+1920,pos+3840) for z in (x,y)]
        print("extended",index,levels,flush=True)
        assert 1.6 < levels[1] < levels[0]-.25
        assert x[2*(pos-1920):2*(pos+144)] == y[2*(pos-1920):2*(pos+144)]


if __name__ == "__main__":
    prior,root = map(Path,sys.argv[1:])
    compare(prior,root)
    switch_singer(prior,root)
