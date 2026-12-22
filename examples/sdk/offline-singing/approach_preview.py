"""Create an audition copy of the mixed fixture, before any singer-specific mapping."""
import json
from pathlib import Path
import sys
import zipfile

from check_stored_ticks import frame
from make_transfer import build, encode, package
from ostf_sdk._offline_singing import _requests


def approach(source):
    score=json.loads(source)
    vowels=set("aeiouɯɑyɛ")
    for job in _requests(source):
        clip,=[c for track in score["tracks"] for c in track["clips"] if c["id"]==job["clipId"]]
        perf,=[p for p in clip["vocalPerformances"] if p["id"]==job["performanceId"]]
        curves=perf["pitchCurves"]
        authored={c["targetNoteId"] for c in curves}
        notes={n["id"]:n for n in job["notes"]}
        for left,right in zip(job["phonemes"],job["phonemes"][1:]):
            if any(p["alphabet"]!="ipa" or p["namespace"] is not None or p["symbol"] not in vowels
                   for p in (left,right)) or left["unit_id"]==right["unit_id"]:
                continue
            a,b=(notes[p["resolvedNoteId"]] for p in (left,right))
            end=a["endTick"]
            delta=b["midi"]-a["midi"]
            if (a["id"] in authored or b["id"] in authored or not 1<=abs(delta)<=3
                    or not left["end_tick"]==end==right["start_tick"]==b["startTick"]
                    or min(left["endFrame"]-left["startFrame"],right["endFrame"]-right["startFrame"])<9600):
                continue
            # Locate the last 48 ms on the exact tempo map, then sample a cubic in seconds.
            lo,hi=max(left["start_tick"],a["startTick"]),end
            while lo<hi:
                mid=(lo+hi)//2
                if frame(mid,score)<a["endFrame"]-2304:
                    lo=mid+1
                else:
                    hi=mid
            if end-lo<8 or lo<=a["startTick"]:
                continue
            start=frame(lo,score)
            points=[dict(at=a['startTick']-job['clipStartTick'],value=0)]
            for i in range(9):
                tick=lo+(end-lo)*i//8
                t=(frame(tick,score)-start)/(a["endFrame"]-start)
                points.append(dict(at=tick-job["clipStartTick"],value=round(100*delta*t*t*(3-2*t),6)))
            curves.append(dict(id="approach."+a["id"],targetNoteId=a["id"],unit="cents",
                               interpolation="linear",points=points))
    return encode(score)


def preview(root):
    root.mkdir()
    base=root/"before.ostfp"
    build(base,mixed=True,fractional=True)
    with zipfile.ZipFile(base) as z:
        source=z.read("score.ostf")
        prior={}
        for v in json.loads(z.read("assets/transfer.json"))["voices"]:
            for r in v["renders"]:
                key=r["assetId"]
                prior[key]=(v["request"],r,z.read("assets/"+key+".wav"))
    edited=approach(source)
    (root/"preview.ostf").write_bytes(edited)
    reports={}
    pin=package(root/"after.ostfp",edited,True,prior,reports)
    (root/"pin.txt").write_text(pin,encoding="ascii")
    print(reports,flush=True)
    (root/"reuse.json").write_text(json.dumps(reports),encoding="ascii")


if __name__=="__main__":
    preview(Path(sys.argv[1]))
