"""Voice-specific saved readings in the first in-memory region."""
from copy import deepcopy
from pathlib import Path
import json
import sys
from unittest.mock import patch
from check_formant_bank import HOST, selection
from batch import record
from timed_notation import transcribe
from xsampa_host import render, render_score_region
import negotiate


def encode(value):
    return json.dumps(value,ensure_ascii=False).encode()


def fixture():
    score=json.loads((HOST/"mixed.ostf").read_bytes())
    units=score["lyrics"]["units"]
    units[1]["phonetics"][0]["symbols"]=["o"]
    units[2]["phonetics"][0]["symbols"]=["s","a"]
    for track in score["tracks"]:
        for event in track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]:
            if event["unitId"]=="u.1":
                event["symbol"]="o"
            if event["unitId"]=="u.2" and event["symbol"]=="i":
                event["symbol"]="a"
    base,issues=transcribe(score,[u["id"] for u in units],"ipa","xsampa")
    assert not issues
    edits=[dict(unitId="u.1",language="en",manual=dict(alphabet="xsampa",symbols=["A"])),
           dict(unitId="u.1",language="en",manual=dict(alphabet="ipa",symbols=["a"])),
           dict(unitId="u.2",language="es")]
    candidate,journal,_=record(base,edits)
    saved=dict(before=encode(base),journal=journal,selections={"voice.lead":[0,2],"voice.lower":[1]})
    options=selection()
    inventory={"ja":["s","ɯ"],"en":["o","ɑ","a"],"es":["s","a","i"],"zh":["y"],"fr":["ɛ"]}
    options["language_policies"]={v:dict(singerBinding=pin,ipaByLanguage=deepcopy(inventory))
                                  for v,pin in options["singer_bindings"].items()}
    return encode(candidate),saved,options

def check(root):
    import wave
    raw,saved,opts=fixture()
    start,end=59999,108001
    def take(config,**kw):
        return render_score_region(raw,start=start,end=end,event_plan=True,
                                   saved_pronunciation=saved,**config,**kw)
    _,review=render(raw,None,**opts,inspect_only=True,review=True,pitch_plan=True,
                    saved_pronunciation=saved)
    with patch.object(negotiate,"exchange",wraps=negotiate.exchange) as calls:
        blocked=deepcopy(opts)
        blocked["language_policies"]["voice.lead"]["ipaByLanguage"]["en"]=["o","a"]
        try:
            take(blocked)
        except negotiate.SingerLanguageError as exc:
            issue,=exc.notation["diagnostics"]
            print(issue,flush=True)
            assert issue["voiceId"]=="voice.lead" and issue["eventId"]=="a.lead.1"
            assert issue["inputSymbol"]=="o" and issue["requested"]=="ɑ"
            assert issue["savedToken"]==dict(alphabet="xsampa",symbol="A",index=0,origin="manual")
        else:
            raise AssertionError("unsupported language token accepted")
        assert all(c.args[1]["operation"]=="capabilities" for c in calls.call_args_list)
    region,audit=take(opts,reviewed_sha256=review["reviewSha256"])
    lead,lower=[region["stems"][v]["events"] for v in ("voice.lead","voice.lower")]
    assert lead[0]["frameCount"]==1 and lead[0]["offsetFrames"]==0
    assert lead[0]["scorePitchSegments"][0]["startFrame"]==start
    assert lead[1]["requestedIPA"]=="ɑ" and lower[1]["requestedIPA"]=="a"
    assert lead[1]["symbol"]==lower[1]["symbol"]=="o"
    assert lead[1]["savedToken"]["symbol"]=="A" and lower[1]["savedToken"]["index"]==1
    assert lead[2]["sourceNoteId"] is None and lead[2]["scorePitchSegments"]==[]
    assert lead[2]["resolvedNoteId"]=="lead.2" and lead[2]["noteOffsetFrames"]==-6000
    assert lead[-1]["savedToken"]["origin"]=="fixture-dictionary/1"
    assert lead[-1]["requestedIPA"]=="i" and lead[-1]["frameCount"]==1
    assert lead[-1]["offsetFrames"]==end-start-1 and lower[-1]["savedToken"] is None
    assert [e["language"] for e in lead]==["ja","en","es","es"]
    assert [e["unitId"] for e in lower]==["unit.sa","u.1","u.2"]
    render(raw,root,**opts,saved_pronunciation=saved,pitch_plan=True,reviewed_sha256=audit["reviewSha256"])
    for name,voice in (("0","voice.lead"),("1","voice.lower"),("mix",None)):
        with wave.open(str(root/(name+".wav")),"rb") as wav:
            wav.setpos(start-21000)
            assert wav.readframes(end-start)==(region["stems"][voice]["audio"] if voice else region["mix"])
    (root/"events.json").write_bytes(encode(dict(lead=lead,lower=lower)))
    assert abs(lead[0]["scorePitchSegments"][0]["firstCents"]-99.99791666666667)<1e-8
    ambiguous=json.loads(raw)
    ambiguous["lyrics"]["units"][0]["phonetics"].append(
        dict(alphabet="ipa",language="en",symbols=["s","ɯ"]))
    direct,_=render_score_region(encode(ambiguous),start=start,end=end,event_plan=True,**selection())
    rows=direct["stems"]["voice.lead"]["events"]
    assert [r["language"] for r in rows]==[None,"en","es","es"]
    assert all(r["savedToken"] is None for r in rows)
    print("voice selections, ambiguous language and clipped pitch PASS",flush=True)


if __name__=="__main__":
    check(Path(sys.argv[1]).resolve())
