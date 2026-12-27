"""Offline plug-in worker regression for mixed manual and inferred timing."""
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from render_voice import HERE, _time_missing


def fixture():
    doc = json.loads((HERE.parent/"melisma.ostf").read_bytes())
    lyrics = doc["lyrics"]
    lyrics["phrases"][0]["text"] = "させ"
    lyrics["units"].append(dict(id="unit.se",phraseId="lite.lyric.phrase",text="せ",pronunciation="セ"))
    last = lyrics["alignments"][0]["noteIds"].pop()
    lyrics["alignments"].append(dict(id="link.se",voiceId="voice.lead",unitIds=["unit.se"],noteIds=[last]))
    events = doc["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    events.pop()
    events[0]["id"] = "auto.phone.1"
    return doc


def check():
    doc = fixture()
    source = json.dumps(doc,ensure_ascii=False).encode()
    assert _time_missing(source)==source
    filled = _time_missing(source,fill_untimed=True)
    timed = json.loads(filled)
    def phones(d):
        return d["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    assert phones(timed)[:-2]==phones(doc) and timed["tracks"][1]==doc["tracks"][1]
    assert timed["lyrics"]==doc["lyrics"] and _time_missing(filled,fill_untimed=True)==filled
    new = phones(timed)[-2:]
    assert [x["symbol"] for x in new]==["s","e"]
    assert all(x["noteId"]=="lead.2" and x["unitId"]=="unit.se" for x in new)
    assert new[0]["start"]==1920 and sum(e["duration"] for e in new)==960
    assert new[0]["id"]=="auto.phone.2"
    expected=deepcopy(doc)
    for idx,symbol,start,duration in [(2,"s",1920,68),(3,"e",1988,892)]:
        phones(expected).append(dict(id=f"auto.phone.{idx}",unitId="unit.se",noteId="lead.2",
                                     alphabet="ipa",symbol=symbol,start=start,duration=duration))
    assert expected==timed
    explicit=json.dumps(expected,ensure_ascii=False).encode()
    print("new events",new,flush=True)
    for change,reason in [({"duration":961},"overlaps"),({"start":-130},"unordered")]:
        bad=deepcopy(doc)
        phones(bad)[-1].update(change)
        try:
            _time_missing(json.dumps(bad).encode(),fill_untimed=True)
        except ValueError as error:
            assert reason in str(error),error
        else:
            raise AssertionError(reason)
    with TemporaryDirectory() as name:
        folder=Path(name)
        def render(data,singer,*extra,reason=None):
            path=folder/"input.ostf"
            path.write_bytes(data)
            output=folder/"voice.ostfpcm"
            result=subprocess.run([sys.executable,"-I","-B","-X","utf8",HERE/"render_voice.py",
                "--score",path,"--voice=voice.lead","--singer",singer,"--output",output,*extra],
                capture_output=True,timeout=120)
            assert path.read_bytes()==data
            if reason:
                assert result.returncode and reason in result.stderr and not output.exists(),result.stderr
                return
            assert result.returncode==0,result.stderr
            packet=output.read_bytes()
            output.unlink()
            assert packet.startswith(b"OSTFPCM1") and any(packet[24:])
            return packet
        render(source,"extended",reason=b"untimed note")
        partial=deepcopy(doc)
        phones(partial).pop()
        render(json.dumps(partial).encode(),"extended","--fill-untimed",reason=b"untimed note")
        unknown=deepcopy(doc)
        unknown["lyrics"]["units"][-1]["pronunciation"]="unsupported"
        render(json.dumps(unknown).encode(),"extended","--fill-untimed",reason=b"unsupported untimed pronunciation")
        for singer in ("extended","compact-wide"):
            assert render(source,singer,"--fill-untimed")==render(explicit,singer)
            print("PASS mixed timing",singer,flush=True)


if __name__=="__main__":
    check()
