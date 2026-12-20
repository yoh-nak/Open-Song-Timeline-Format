"""Change /o/ length before /t/, then change pitch with fixed phone timing."""
import json
from pathlib import Path
import sys

from check_low_no import PROFILES, command, db, encode, previous, run, samples, score


def retime(ticks):
    data=json.loads(score())
    clip=data["tracks"][1]["clips"][0]
    perf=clip["vocalPerformances"][0]
    delta=ticks-96
    clip["notes"][5]["duration"]+=delta
    clip["notes"][6]["start"]+=delta
    clip["notes"][6]["duration"]-=delta
    phones=perf["phonemeEvents"]
    phones[11]["duration"]+=delta
    phones[12]["start"]+=delta
    phones[13]["start"]+=delta
    phones[13]["duration"]-=delta
    for p in perf["pitchCurves"][-1]["points"]:
        p["at"]+=delta
    return encode(data)


def levels(folder):
    job,raw,_=previous(folder,1)
    origin=job["pcm"]["startFrame"]
    x=samples(raw)
    s,e=[p["startFrame"]-origin for p in job["phonemes"][11:13]]
    return [round(db(y),3) for y in (x[s:e],x[s:s+480],x[e-480:e])],max(abs(x[i]-x[i-1]) for i in range(e-48,e+48)),x[e-1],x[e]


def compare(source, dest, cmd, prior, mode):
    dest.mkdir()
    (dest/"score.ostf").write_bytes(source)
    reports=run(source,dest/"edit",cmd,strict=True,mix=True,reuse=prior)
    run(source,dest/"full",cmd,strict=True,mix=True)
    assert [r["mode"] for r in reports]==["reused",mode]
    for file in ("0.wav","1.wav","mix.wav"):
        assert (dest/"edit"/file).read_bytes()==(dest/"full"/file).read_bytes()
    for voice in (0,1):
        assert previous(dest/"edit",voice)==previous(dest/"full",voice)
    return reports[1]


def verify(out):
    out.mkdir(parents=True)
    rows=[]
    for name in PROFILES:
        cmd=command(name)+["--low-no-balance"]
        base=out/(name+"-initial")
        run(score(),base,cmd,strict=True,mix=True)
        for ticks in (48,80,81,160,320):
            dest=out/(name+str(ticks))
            source=retime(ticks)
            compare(source,dest,cmd,base,"full")
            job,_,_=previous(dest/"full",1)
            vowel=job["phonemes"][11]
            assert vowel["symbol"]=="o" and vowel["startFrame"]==53840
            assert vowel["endFrame"]==53840+15*ticks
            changed=json.loads(source)
            changed["tracks"][1]["clips"][0]["notes"][5]["pitch"]=59
            r=compare(encode(changed),dest/"pitch",cmd,dest/"full","partial")
            assert r["resumedAt"]<vowel["startFrame"] and r["verifiedOverlapFrames"]>0
            values,step,last,first=levels(dest/"full")
            row=dict(profile=name,ticks=ticks,vowelFrames=15*ticks,
                     wholeDbfs=values[0],first10msDbfs=values[1],last10msDbfs=values[2],
                     maxStepNearT=step,stepAtT=abs(last-first),
                     resumedAt=r["resumedAt"],overlap=r["verifiedOverlapFrames"])
            rows.append(row)
            print(row,flush=True)
    (out/"measurements.json").write_bytes(encode(rows))


if __name__=="__main__":
    verify(Path(sys.argv[1]))
