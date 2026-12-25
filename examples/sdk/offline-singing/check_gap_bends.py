"""Verify a short vowel gap after a pitch bend on the 48 kHz clock."""
import json
import math
import struct
import wave
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

from check_gap_vowels import source, render, rms
from check_gap_contexts import level
from ostf_sdk import validate_core_vocal_references
from negotiate import run

CASES = ["returned", "pickup", "ramp", "late", "moving", "offset", "step", "next", "flat"]


def score(overlap=False):
    doc = json.loads(source([(55,"o")]*len(CASES)))
    clip = doc["tracks"][0]["clips"][0]
    perf = clip["vocalPerformances"][0]
    events = perf["phonemeEvents"]
    skip = []
    for i,case in enumerate(CASES):
        start = i*1536
        first, onset, vowel = events[3*i:3*i+3]
        if case != "pickup":
            skip.append(onset)
            clip["notes"][2*i]["duration"] = 849 if i==0 and overlap else 808
            clip["notes"][2*i+1].update(start=start+848,duration=496)
            vowel.update(start=start+848,duration=496)
            unit = doc["lyrics"]["units"][2*i+1]
            unit.update(text="a",pronunciation="a")
            unit["phonetics"][0]["symbols"] = ["a"]
        if case == "flat":
            continue
        if case == "next":
            nid, pts = vowel["noteId"], [(848,100),(1100,0)]
        else:
            nid = first["noteId"]
            end = {"ramp":627,"late":704,"moving":800}.get(case,512)
            pts = [(0,100),(280,100),(end,0 if case!="offset" else 50)]
        perf["pitchCurves"].append(dict(id=f"bend{i}",targetNoteId=nid,unit="cents",
            interpolation="step" if case=="step" else "linear",
            points=[dict(at=start+t,value=v) for t,v in pts]))
    for onset in skip:
        events.remove(onset)
    lyrics = doc["lyrics"]
    lyrics["phrases"][0]["text"] = " ".join(u["text"] for u in lyrics["units"])
    data = json.dumps(doc,ensure_ascii=False).encode()
    validate_core_vocal_references(data,len(data))
    return data


def measured(data, center, note):
    # Fit one period in a 100 ms window around the expected register.
    p = round(48000/(440*2**((note-69)/12)))
    segment = data[center-2400:center+2400]
    def cost(k):
        return sum((a-b)**2 for a,b in zip(segment,segment[k:]))/(len(segment)-k)
    k = min(range(p-14,p+15),key=cost)
    a,b,c = [cost(i) for i in (k-1,k,k+1)]
    return 69+12*math.log2(48000/(k+.5*(a-c)/(a-2*b+c))/440)


def check(root):
    root.mkdir(parents=True,exist_ok=True)
    with patch("negotiate.exchange") as contact:
        try:
            run(score(True),root/"overlap",["unused"],strict=True)
        except ValueError as exc:
            assert "overlapping or empty gate" in str(exc), exc
        else:
            raise AssertionError("overlapping notes accepted")
        contact.assert_not_called()
    raw = score()
    (root/"bends.ostf").write_bytes(raw)
    options = ["--gap-vowel-balance"]
    dry = render(raw,root/"before","extended",options)
    wet = render(raw,root/"after","extended",options+["--settled-release"])
    jobs = [json.loads((root/name/"0.request.json").read_bytes()) for name in ("before","after")]
    for field in ("notes","pitchCurves","phonemes","pcm"):
        assert jobs[0][field] == jobs[1][field]
    previous = 0
    for i,case in enumerate(CASES):
        end = i*38400+20000
        delta = [j-end for j in range(previous,end) if dry[j]!=wet[j]]
        print(case,round(level(dry,end),3),round(level(wet,end),3),delta[:1],delta[-1:],flush=True)
        assert not any(dry[end:end+1200]) and not any(wet[end:end+1200])
        if case in ("returned","pickup","ramp"):
            assert delta and delta[0] >= -960
            assert abs(level(wet,end)+8.75) < abs(level(dry,end)+8.75)
            if case != "ramp":
                for data in (dry,wet):
                    assert abs(measured(data,previous+4000,56)-56) < .01
                    assert abs(measured(data,previous+16500,55)-55) < .01
        else:
            assert not delta
        assert dry[end:end+18400] == wet[end:end+18400]
        previous = end+18400
    assert dry[previous:] == wet[previous:]
    for name,data in (("before",dry),("after",wet)):
        clip = data[:3*38400]
        gain = 2400/rms(clip)
        out = [round(v*gain) for v in clip]
        assert max(map(abs,out)) < 32768
        with wave.open(str(root/(name+"-matched.wav")),"wb") as stream:
            stream.setparams((1,2,48000,len(out),"NONE","NONE"))
            stream.writeframes(struct.pack("<115200h",*out))


if __name__ == "__main__":
    if len(sys.argv)>1:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
