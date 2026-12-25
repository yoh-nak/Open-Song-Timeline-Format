"""Cross-check an independently reconstructed pitch plan against rendered duet stems."""
from copy import deepcopy
import json
import math
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave

from check_formant_bank import selection, fixture, render


def generate(root):
    source, edits = fixture()
    root.mkdir(parents=True,exist_ok=True)
    (root/"duet.ostf").open("xb").write(source)
    opts = selection()
    for label,changes in (("base",{}),("edited",edits)):
        packet = dict(bindings=deepcopy(opts["singer_bindings"]),startFrame=12000,
                      moves=deepcopy(changes.get("boundaries",{}).get("moves",[])),
                      pitchEdit=deepcopy(changes.get("pitch_edit")))
        reports,audit = render(source,root/label,**opts,**changes,start_frame=12000,pitch_plan=True,
                               reuse=root/"base" if changes else None)
        packet.update(report=dict(voices=reports),audit=audit)
        (root/(label+".json")).write_bytes(json.dumps(packet,ensure_ascii=False).encode())
        print(label,[v["mode"] for v in reports],flush=True)


def receive(root,packet,valid=True):
    result = subprocess.run(["node",str(Path(__file__).with_name("read_issues.mjs")),
                             str(root/"duet.ostf"),"--pitch"],input=json.dumps(packet).encode(),
                            capture_output=True,timeout=20)
    if valid:
        assert result.returncode == 0,result.stderr
        return json.loads(result.stdout)
    assert result.returncode == 2 and not result.stdout and b"Invalid diagnostic" in result.stderr

def estimate(samples,center):
    """Unbiased by the requested note. Search 170–650 Hz over a 30 ms window."""
    def corr(lag):
        left = center-720-lag//2
        a = samples[left:left+1440]
        b = samples[left+lag:left+lag+1440]
        return sum(x*y for x,y in zip(a,b))/math.sqrt(sum(x*x for x in a)*sum(y*y for y in b))
    scores = {lag:corr(lag) for lag in range(73,285)}
    peaks = [i for i in range(74,284) if scores[i-1] < scores[i] >= scores[i+1]]
    best = max(scores[i] for i in peaks)
    lag = next(i for i in peaks if scores[i] >= best-0.015)
    a,b,c = (scores[i] for i in (lag-1,lag,lag+1))
    return 48000/(lag+0.5*(a-c)/(a-2*b+c)),b


def samples_at(root,label,index):
    with wave.open(str(root/label/f"{index}.wav")) as w:
        assert w.getparams()[:4] == (1,2,48000,240480)
        return struct.unpack("<240480h",w.readframes(240480))


def measure(root,label,rows):
    measurements = []
    for index,row in enumerate(rows):
        samples = samples_at(root,label,index)
        for pos in ([31200,40800,50400,112800,120000,139200] if index==0 else [31200,40800,50400]):
            (note,seg), = [(n,s) for n in row["notes"] for s in n["segments"]
                           if s["startFrame"] <= pos < s["endFrame"]]
            ratio = (pos-seg["startFrame"])/(seg["endFrame"]-1-seg["startFrame"])
            target = seg["firstCents"] + ratio*(seg["lastCents"]-seg["firstCents"])
            hz,peak = estimate(samples,pos-12000)
            cents = 1200*math.log2(hz/440) - 100*(note["midi"]-69)
            measurements.append(dict(voiceId=row["voiceId"],frame=pos,targetCents=target,
                                     estimatedHz=hz,errorCents=cents-target,correlation=peak))
    return measurements


def check(root):
    results = {}
    for label in ("base","edited"):
        packet = json.loads((root/(label+".json")).read_bytes())
        rows = receive(root,packet)
        assert len(rows)==2 and sum(len(r["phones"]) for r in rows)==12
        assert [v["mode"] for v in packet["report"]["voices"]] == (
            ["full","full"] if label=="base" else ["partial","reused"])
        lead,lower = rows
        assert lead["phones"][0]["segments"] == []
        assert lead["notes"][0]["segments"][1]["firstCents"] == 50
        assert lower["notes"][0]["segments"][1]["firstCents"] == 100
        assert lead["phones"][4]["segments"][0]["firstCents"] == (-31 if label=="edited" else 0)
        (root/(label+".targets.json")).write_bytes(json.dumps(rows,indent=2,ensure_ascii=False).encode())
        measurements = measure(root,label,rows)
        results[label] = measurements
        assert all(abs(m["errorCents"])<1 and m["correlation"]>0.98 for m in measurements)
        samples = samples_at(root,label,0)
        gain = 2200/math.sqrt(sum(x*x for x in samples)/len(samples))
        with wave.open(str(root/(label+"-matched.wav")),"wb") as w:
            w.setparams((1,2,48000,0,"NONE","NONE"))
            w.writeframes(struct.pack("<240480h",*(round(x*gain) for x in samples)))
    assert samples_at(root,"base",1) == samples_at(root,"edited",1)
    (root/"estimates.json").write_bytes(json.dumps(results,indent=2).encode())
    print("18 windows, max absolute cents",max(abs(m["errorCents"]) for ms in results.values() for m in ms))
    # Corrupt the host evidence, never the source file.
    for case in range(10):
        bad = deepcopy(packet)
        plan,low = [v["pitchPlan"] for v in bad["report"]["voices"]]
        point = plan["pitchCurves"][0]["points"][1]
        links = bad["audit"]["eventLinks"]["voice.lead"]
        if case==0: point["value"] = 100/3  # linear in seconds instead of ticks
        if case==1: point.pop("derived")
        if case==2: low["notes"][0]["segments"][0]["lastCents"] = 100
        if case==3: plan["notes"][0]["segments"][0]["lastCents"] = 50
        if case==4: links[4]["scorePitchSegments"][0]["firstCents"] = -35
        if case==5: bad["pitchEdit"]["cents"] = -36
        if case==6: bad["audit"]["pitchEdit"]["firstPhoneFrame"] = 108000
        if case==7: plan["phonemes"][4]["startFrame"] -= 1
        if case==8: links[0]["scorePitchSegments"] = links[1]["scorePitchSegments"]
        if case==9:
            point["value"] = 51
            plan["notes"][0]["segments"][1]["firstCents"] = 51
            links[1]["scorePitchSegments"][1]["firstCents"] = 51
        receive(root,bad,False)
    print("10 inconsistent pitch plans rejected")


if __name__ == "__main__":
    if len(sys.argv)==2:
        root = Path(sys.argv[1])
        generate(root)
        check(root)
    else:
        with TemporaryDirectory() as tmp:
            generate(Path(tmp))
            check(Path(tmp))
