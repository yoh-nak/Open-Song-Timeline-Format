import sys, json, base64, struct, math
from pathlib import Path
from check_lip_join import previous, synth, PROFILES, level
def measure(root):
    rows=[]
    for singer in ("extended","compact-wide"):
        job=previous(root/singer,0)[0]
        for midi in (45,52,60,69,76):
            for v in ("a","i","ɯ","e","o"):
                phones=[dict(e) for e in job["phonemes"][2:5]]
                edge=phones[1]["startFrame"]
                phones[0].update(startFrame=edge-4800,symbol=v)
                phones[2].update(endFrame=edge+5800)
                notes=[dict(t,midi=midi) for t in job["notes"][1:3]]
                notes[0].update(startFrame=edge-4800)
                notes[1].update(endFrame=edge+5800)
                part=dict(job,notes=notes,phonemes=phones,pitchCurves=[],
                          pcm=dict(job["pcm"],startFrame=edge-4800,frameCount=10600))
                answer=synth(part,job["capabilities"],PROFILES[singer])
                assert not answer["diagnostics"]
                data=base64.b64decode(answer["audio"])
                x=struct.unpack(f"<{len(data)//2}h",data)
                assert 0<max(map(abs,x))<32767
                rows.append(dict(singer=singer,midi=midi,vowel=v,body=level(x[1440:3360]),
                                 join=level(x[4704:4896]),jet=level(x[5100:5500])))
    return rows
if __name__=="__main__":
    rows=measure(Path(sys.argv[1]))
    assert len(rows)==50
    for key in ("body","join","jet"):
        print(key,min(r[key] for r in rows),max(r[key] for r in rows))
    Path(sys.argv[2]).open("x",encoding="utf8").write(json.dumps(rows,indent=2))
