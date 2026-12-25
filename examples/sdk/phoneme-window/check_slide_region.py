from check_held_region import options, score, preview, render_score_region
from region_pitch import _period, compare_slide_pitch
from copy import deepcopy
import math,struct,sys,json
from pathlib import Path

def take(singer,depth):
    opts=options(singer)
    opts['default']+=['--vibrato-depth',str(depth)]
    return render_score_region(score((69,72,69)),start=21000,end=156480,event_plan=True,**opts)


def check(root):
    root.mkdir(parents=True)
    results={}
    voice="voice.lead"
    for singer in ("extended","compact-wide"):
        dry,wet=[take(singer,depth) for depth in (0,100)]
        assert dry[0]["stems"]["voice.lower"]["audio"]==wet[0]["stems"]["voice.lower"]["audio"]
        for label,entry in (("dry",dry),("wet",wet)):
            audio=entry[0]["stems"][voice]["audio"]
            preview(root/(singer+"-"+label+".wav"),struct.unpack("<135480h",audio))
        results[singer]=[]
        for i,edge in enumerate((60000,108000)):
            ids=[f"vowel.{i}",f"vowel.{i+1}"]
            result=compare_slide_pitch(dry,wet,voice,*ids)
            rows=result["observations"]
            assert result["boundaryFrame"]==edge and len(rows)==19
            assert all("differenceCents" in row for row in rows)
            dry_cents=[1200*math.log2(row["reference"]["measuredHz"]/440) for row in rows]
            expected=(300,0) if i else (0,300)
            assert abs(dry_cents[0]-expected[0])<1 and abs(dry_cents[-1]-expected[1])<1
            assert all((b-a)*(-1 if i else 1)>0 for a,b in zip(dry_cents[3:12],dry_cents[4:13]))
            diff=rows[12]["differenceCents"]
            assert 15 < diff*(-1 if i else 1) < 25
            assert max(abs(row["differenceCents"]) for row in rows)<30
            print(singer,edge,round(diff,3),flush=True)
            results[singer].append(result)
        for key in ("singer","source","curve","gap","unit","pitch"):
            a,b=deepcopy((dry,wet))
            if key=="singer":
                b[1]["singerBindings"][voice]["singer"]["id"]="different"
            elif key=="source":
                b[1]["sourceSha256"]="0"*64
            else:
                for data,_ in (a,b):
                    e=data["stems"][voice]["events"][2]
                    e.update(dict(curve={"curveId":"curve"},gap={"startFrame":60001},
                                  unit={"unitId":"other"},pitch={"noteMidi":42})[key])
            try:
                compare_slide_pitch(a,b,voice,"vowel.0","vowel.1")
            except ValueError:
                continue
            raise AssertionError(key)
    for hz in (330,440,523.25,880):
        x=[round(8000*math.sin(math.tau*hz*i/48000)) for i in range(576)]
        measured=_period(x,short=True)["measuredHz"]
        assert abs(1200*math.log2(measured/hz))<.25
    assert _period([0]*576,short=True)["status"]=="flat"
    (root/"slides.json").write_text(json.dumps(results,indent=2),encoding="utf8")


if __name__=="__main__":
    check(Path(sys.argv[1]))
