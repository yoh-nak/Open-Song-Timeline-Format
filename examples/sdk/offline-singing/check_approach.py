"""Measure fundamental frequency directly from voiced PCM near the edited gates."""
import json
import math
from pathlib import Path
import struct
import sys
import wave
import zipfile

from approach_preview import package
from check_stored_ranges import pcm


def pitch(samples,center,midi):
    # Normalized autocorrelation in a +/- 3 semitone search around the note.
    period=48000/(440*2**((midi-69)/12))
    def correlation(lag):
        a=center-360-lag//2
        x=samples[a:a+720]
        y=samples[a+lag:a+lag+720]
        return sum(u*v for u,v in zip(x,y))/math.sqrt(sum(u*u for u in x)*sum(v*v for v in y))
    lo,hi=int(.83*period),round(1.2*period)
    values={lag:correlation(lag) for lag in range(lo,hi+1)}
    k=max(values,key=values.get)
    assert lo<k<hi and values[k]>.80,(k,values[k])
    a,b,c=(values[j] for j in (k-1,k,k+1))
    lag=k+.5*(a-c)/(a-2*b+c)
    return round(1200*math.log2(period/lag),2)


def fundamental(samples,midi):
    # Four centered moving averages. First zero near the second harmonic.
    radius=round(48000/(4*440*2**((midi-69)/12)))
    for _ in range(4):
        sums=[0]
        for value in samples:
            sums.append(sums[-1]+value)
        samples=[(sums[min(len(samples),i+radius+1)]-sums[max(0,i-radius)])/(2*radius+1)
                 for i in range(len(samples))]
    return samples


def check(root):
    assert [r["mode"] for r in json.loads((root/"reuse.json").read_bytes()).values()]==["partial"]*4
    full=root/"full.ostfp"
    package(full,(root/"preview.ostf").read_bytes(),True)
    pairs={}
    with zipfile.ZipFile(root/"before.ostfp") as old, zipfile.ZipFile(root/"after.ostfp") as new, zipfile.ZipFile(full) as ref:
        original=json.loads(old.read("score.ostf"))
        copy=json.loads(new.read("score.ostf"))
        ids=[]
        for t in copy["tracks"]:
            for clip in t["clips"]:
                for perf in clip.get("vocalPerformances",[]):
                    curves=perf["pitchCurves"]
                    ids.extend(c["targetNoteId"] for c in curves if c["id"].startswith("approach."))
                    curves[:]=[c for c in curves if not c["id"].startswith("approach.")]
        assert sorted(ids)==["lead.2","lower.1","lower.2"] and copy==original
        for voice,midi in (("lead",72),("lower",60)):
            for singer in ("extended","compact"):
                path=f"assets/voice.{voice}.{singer}.wav"
                assert new.read(path)==ref.read(path)
                before,after=[tuple(v[0] for v in struct.iter_unpack("<h",pcm(z.read(path)))) for z in (old,new)]
                assert len(before)==len(after)==148584
                assert before[:87491-2304-19688]==after[:87491-2304-19688]
                assert not any(after[132184-19688:139306-19688])
                pairs[voice,singer]=(before,after)
                filtered=[fundamental(data,midi) for data in (before,after)]
                for gate,note,target in ([(87491,59,100)] if voice=="lower" else [])+[(110819,midi,-100)]:
                    rows=[[pitch(data,gate-19688+t,note) for t in (-2880,-1152,-528,960)]
                          for data in filtered]
                    raw=[[pitch(data,gate-19688+t,note) for t in (-528,960)] for data in (before,after)]
                    print("wideband",raw,flush=True)
                    assert abs(raw[1][1]-raw[1][0])<abs(raw[0][1]-raw[0][0])
                    print(voice,singer,gate,rows,flush=True)
                    a,b=rows
                    assert abs(b[0])<10 and abs(b[-1]-target)<10
                    assert abs(b[1]-target/2)<15 and 0<b[2]/target<1.15
                    assert abs(b[3]-b[2])<abs(a[3]-a[2])/2
    for tag,cast in [("A",("compact","extended")),("B",("extended","compact"))]:
        for i,label in enumerate(("before","after")):
            mix=[(x+y)//2 for x,y in zip(pairs["lead",cast[0]][i],pairs["lower",cast[1]][i])]
            gain=2048/math.sqrt(sum(x*x for x in mix)/len(mix))
            samples=[round(x*gain) for x in mix]
            assert max(map(abs,samples))<32768
            assert abs(math.sqrt(sum(x*x for x in samples)/len(samples))-2048)<.1
            with wave.open(str(root/f"{tag}-{label}.wav"),"wb") as out:
                out.setparams((1,2,48000,0,"NONE","NONE"))
                out.writeframes(struct.pack(f"<{len(samples)}h",*samples))


if __name__=="__main__":
    check(Path(sys.argv[1]))
