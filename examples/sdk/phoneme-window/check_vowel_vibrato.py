"""A continuous host vibrato over changing IPA vowels and a tempo change."""
import base64
import json
import math
from pathlib import Path
import sys

from check_phrase_vibrato import example, encode, run, JOIN, BASE, EXTENDED, COMPACT, previous, at_edge
from check_palatal_flow import compare, samples
from continuous import PROFILES, render

FLAGS = JOIN + ["--vowel-blend","--vowel-level","--tuned-vowel-level","--curved-vowel-level"]


def fixture():
    song = example("joined")
    lyrics = song["lyrics"]
    lyrics["phrases"][0]["text"] = "みあい"
    unit = lyrics["units"][0]
    unit.update(text="みあい",pronunciation="ミアイ")
    unit["phonetics"][0]["symbols"] = ["m","i","a","i"]
    clip = song["tracks"][0]["clips"][0]
    clip["vocalPerformances"][0]["phonemeEvents"][2]["symbol"] = "a"
    return encode(song)


def save(root,label,extra):
    root.mkdir(parents=True,exist_ok=True)
    raw = fixture()
    for name,cmd in (("extended",EXTENDED),("compact",COMPACT)):
        run(raw,root/(name+"-"+label),EXTENDED+BASE,routes={"voice.lead":cmd+FLAGS+extra},
            strict=True,mix=True)
        print(name,label,flush=True)


def steep(x,edge):
    levels = [10*math.log10(sum(v*v for v in x[i:i+480])/480)
              for i in range(edge-1440,edge-479,48)]
    return max(abs(a-b) for a,b in zip(levels,levels[5:]))


def check(root):
    for name in ("extended","compact"):
        job,pcm,states = previous(root/(name+"-new"),0)
        prior = previous(root/(name+"-base"),0)
        assert prior[2]==states
        x,y = samples(prior[1]),samples(pcm)
        assert x!=y and previous(root/(name+"-base"),1)[1]==previous(root/(name+"-new"),1)[1]
        assert [e["symbol"] for e in job["phonemes"]]==["m","i","a","i"]
        assert all(a==b or any(edge-1200<=pos<edge-240 for edge in (39000,87000))
                   for pos,(a,b) in enumerate(zip(x,y)))
        compare(root/(name+"-ab.wav"),(x,y))
        for i,boundary in enumerate((60000,108000),2):
            edge = boundary-job["pcm"]["startFrame"]
            print(boundary,steep(x,edge),steep(y,edge),at_edge(y,edge),flush=True)
            assert steep(y,edge)<=steep(x,edge)
            if i==3:
                assert steep(y,edge)<steep(x,edge)
            assert abs(at_edge(y,edge)[1]-at_edge(x,edge)[1])<.001
            assert abs(at_edge(y,edge)[0]-(66.72 if i==2 else 22.72))<2
            shape = dict(job["pcm"],startFrame=boundary,frameCount=job["pcm"]["frameCount"]-edge)
            answer = render(dict(job,resume=states[i],pcm=shape,phonemes=job["phonemes"][i:]),
                            job["capabilities"],PROFILES[name])
            assert base64.b64decode(answer["audio"])==pcm[2*edge:]
            assert answer["checkpoints"]==states[i:]


if __name__=="__main__":
    root = Path(sys.argv[1])
    save(root,"base",[])
    save(root,"new",["--spread-vowel-level"])
    check(root)
