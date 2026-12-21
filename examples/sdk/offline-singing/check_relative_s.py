"""Probe relative /s/ level without moving a vowel or changing oscillator state."""
import base64
from pathlib import Path
import sys

from check_sibilant_vowels import audition, db, fraction, samples
from continuous import PROFILES
from ostf_sdk._offline_singing import _requests
from parallel_vowels import capabilities, render_balanced


def check(score_path,root):
    root.mkdir()
    source=score_path.read_bytes()
    j,=[v for v in _requests(source) if v["voice"]["id"]=="voice.lead"]
    for midi in (48,59,69,76):
        changes=[]
        for n in (360,720,1500,2880):
            for singer in ("extended","compact"):
                for vowel in "aiu":
                    for length in (2880,12000):
                        notes=[dict(j["notes"][0],midi=midi,startFrame=n,endFrame=n+length)]
                        phones=[dict(p,symbol=s,startFrame=a,endFrame=b)
                                for p,s,a,b in zip(j["phonemes"],"s"+vowel,(0,n),(n,n+length))]
                        outputs=[]
                        for mode in ("sibilant","balanced"):
                            caps=capabilities(singer,**{mode:True})
                            job=dict(j,protocol=caps["protocol"],operation="render",capabilities=caps,
                                     pcm=dict(j["pcm"],startFrame=0,frameCount=n+length),
                                     notes=notes,phonemes=phones,pitchCurves=[],unsupported=[])
                            result=render_balanced(job,caps,PROFILES[singer])
                            outputs.append((samples(base64.b64decode(result["audio"])),result["checkpoints"]))
                        (a,pa),(b,pb)=outputs
                        assert pa==pb and a[n-1:]==b[n-1:] and a[0]==b[0]
                        assert max(map(abs,b[:n]))<32767
                        delta=db(b[:n])-db(a[:n])
                        assert 0<=delta<=3.01 and abs(fraction(b[:n])-fraction(a[:n]))<.02
                        if db(a[:n])>=min(-24,db(a[n+576:n+1536])-9):
                            assert a==b
                        changes.append(delta)
        print(midi,len(changes),sum(v>0 for v in changes),round(max(changes),3),flush=True)
        assert any(changes)
    audition(source,root,("sibilant","balanced"))


if __name__=="__main__":
    check(Path(sys.argv[1]),Path(sys.argv[2]))
