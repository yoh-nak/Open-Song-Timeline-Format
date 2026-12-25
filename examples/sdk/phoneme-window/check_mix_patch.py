"""Send only base audio, trusted metadata and patches to a separate Node process."""
import base64
from hashlib import sha256
import json
from pathlib import Path
import struct
import subprocess
import sys
import wave

from check_rest_s_edit import previous, render_edits
from stem_patch import make_stem_patch


def b64(x):
    return base64.b64encode(x).decode("ascii")


def digest(x):
    return sha256(x).hexdigest()


def receive(before,after,mix,items,target,expected,ranges):
    data = dict(before=before,after=after,mix=b64(mix),items=items,
                hashes=dict(beforeMix=digest(mix),afterMix=digest(target),
                            afterStems=[[k,digest(v)] for k,v in expected.items()]))
    # Deliberately change metadata order. Lookup must use voice IDs.
    after["stems"].reverse()
    raw = subprocess.check_output(["node",str(Path(__file__).with_name("check_mix_patch.mjs"))],
                                  input=json.dumps(data).encode())
    result = json.loads(raw)
    assert result["ranges"] == ranges
    assert base64.b64decode(result["mix"]) == target
    assert {k:base64.b64decode(v) for k,v in result["stems"]} == expected


def uneven():
    def pcm(values):
        return struct.pack(f"<{len(values)}h",*values)
    # Two overlapping edits and a disjoint edit after two shorter voices end.
    old = [[0]*7,[0]*4,[0]*3]
    new = [[0,0,0,0,0,-5,8],[0,-2,1,5],[-7,0,2]]
    def plan(rows,key):
        return dict(format="offline-mix/2",divisor=3,
                    pcm=dict(startFrame=12000,frameCount=7,rateHz=48000,channels=1,format="s16le"),
                    stems=[dict(voiceId=v,requestId=key+v,frameCount=len(x))
                           for v,x in zip(("voice.lead","voice.lower","third"),rows)])
    a,b = plan(old,"A"),plan(new,"B")
    items,expected = [],{}
    for i,(start,end) in enumerate(((5,7),(1,4),(0,3))):
        stem = a["stems"][i]
        v = stem["voiceId"]
        x,y = pcm(old[i]),pcm(new[i])
        expected[v] = y
        header = dict(format="stem-patch/1",voiceId=v,origin=12000,frames=len(old[i]),
                      beforeId=stem["requestId"],afterId=b["stems"][i]["requestId"],
                      beforeSha256=digest(x),afterSha256=digest(y),
                      startFrame=12000+start,endFrame=12000+end)
        items.append(dict(header=header,pcm=b64(x),payload=b64(y[2*start:2*end])))
    receive(a,b,pcm([0]*7),items,pcm([-3,-1,1,1,0,-2,2]),expected,[[12000,12004],[12005,12007]])


def analyze(root):
    uneven()
    def mix(folder):
        with wave.open(str(folder/"mix.wav"),"rb") as wav:
            return wav.readframes(wav.getnframes())
    for singer in ("extended","compact-wide"):
        folder = root/singer
        for start,end,fresh in (("base","edited","direct"),("edited","undo","base"),
                                ("edited","direct","direct")):
            before,after = [json.loads((folder/f/"mix.json").read_bytes()) for f in (start,end)]
            items,expected,ranges = [],{},[]
            for i,stem in enumerate(before["stems"]):
                voice = stem["voiceId"]
                header,payload = make_stem_patch(folder/start,folder/end,voice)
                items.append(dict(header=header,payload=b64(payload),pcm=b64(previous(folder/start,i)[1])))
                expected[voice] = previous(folder/fresh,i)[1]
                if payload:
                    ranges.append([header["startFrame"],header["endFrame"]])
            receive(before,after,mix(folder/start),items,mix(folder/fresh),expected,ranges)
            print(singer,end,ranges,flush=True)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    render_edits(root,air_clock=True,vowel_ticks=96)
    analyze(root)
