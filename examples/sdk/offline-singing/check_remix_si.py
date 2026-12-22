"""Compare a host-only velocity edit with fresh routed subprocess renders."""
import hashlib
import json
from pathlib import Path
import shutil
import struct
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

from connected_si import encode,read
from cross_s import HERE
from intent_si import score
from negotiate import run
from remix_si import update
from reuse import previous_by_voice,receipt
from support_si import mix,rms


def check(folder,reverse,tmp):
    src=folder/"paired.ostf"
    assert src.read_bytes()==score()
    song=json.loads(score())
    note=song["tracks"][1]["clips"][0]["notes"][7]
    assert note["velocity"]==64
    note["velocity"]=32
    edited=encode(song)
    out=tmp/"remix"
    def change():
        update(folder,"lower","clip.lower","lower.7",32,out)
    with patch("subprocess.Popen",side_effect=AssertionError("unexpected subprocess")):
        change()
    assert (out/"edited.ostf").read_bytes()==edited
    audit=json.loads((out/"remix.json").read_bytes())
    assert audit["sourceSha256"]==hashlib.sha256(edited).hexdigest()
    assert audit["previousSourceSha256"]==hashlib.sha256(score()).hexdigest()
    full=tmp/"full"
    a=[sys.executable,str(HERE/"parallel_vowels.py"),"--singer","extended","--connected-s"]
    b=[sys.executable,str(HERE/"continuous.py"),"--singer","compact"]
    if reverse:
        a,b=b,a
    reports=run(edited,full,a,routes={"voice.lower":b},strict=True,mix=True,voice_ends=True,
                ipa_map=(HERE/"compact.json").read_bytes())
    assert all(r["mode"]=="full" for r in reports)
    old=previous_by_voice(folder/"edit")
    fresh=previous_by_voice(full)
    for row in audit["bindings"]:
        key=row["voiceId"]
        assert fresh[key][1:]==old[key][1:]
        assert row["previousRequestId"]==old[key][0]["requestId"]!=row["requestId"]
        assert row["requestId"]==fresh[key][0]["requestId"]
        assert row["previousRender"]==receipt(*old[key])
        assert row["render"]==receipt(*fresh[key])
    _,_,before=mix(old,source=score())
    info,_,after=mix(fresh,source=edited)
    assert all(audit[k]==v for k,v in info.items())
    assert after==read(out/"monitor.wav")
    assert audit["monitorSha256"]==hashlib.sha256(struct.pack(f"<{len(after)}h",*after)).hexdigest()
    assert info["softNotes"]["voice.lower"][0]["gainDb"]==-8
    changed=[i+28800 for i,(x,y) in enumerate(zip(before,after,strict=True)) if x!=y]
    assert 141300<=min(changed)<=max(changed)<146100
    assert audit["pcmDifference"]==dict(startFrame=min(changed),endFrame=max(changed)+1,
                                        changedFrameCount=len(changed))
    for label,data in (("before",before),("after",after)):
        saved=read(out/(label+".wav"))
        gain=2048/rms(data)
        assert saved==[round(v*gain) for v in data] and abs(rms(saved)-2048)<.1
    stale=tmp/"stale"
    shutil.copytree(folder/"edit",stale/"edit")
    folder=stale
    out=tmp/"rejected"
    for case in ("pitch","phone","pcm"):
        song=json.loads(score())
        clip=song["tracks"][0]["clips"][0]
        if case=="pitch":
            clip["notes"][1]["pitch"]+=1
        elif case=="phone":
            clip["vocalPerformances"][0]["phonemeEvents"][0]["symbol"]="e"
        else:
            path=stale/"edit/0.wav"
            data=bytearray(path.read_bytes())
            data[-1]^=1
            path.write_bytes(data)
        (stale/"paired.ostf").write_bytes(encode(song))
        try:
            change()
        except ValueError as exc:
            assert "stored request" in str(exc) or "stale singing PCM" in str(exc)
        else:
            raise AssertionError(case)
        assert not out.exists()
    print("full match, stale pitch/phone/PCM rejected",reverse,flush=True)


if __name__=="__main__":
    for label in ("original","reverse"):
        with TemporaryDirectory() as temp:
            check(Path(sys.argv[1])/label,label=="reverse",Path(temp))
