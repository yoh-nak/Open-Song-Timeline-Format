"""Compare the last 24 ms before a delayed IPA /a/ and verify both restarts."""
import base64
import json
from pathlib import Path
import struct
import sys
from tempfile import TemporaryDirectory
import wave

import continuous
from check_cv_opening import CASES, metrics, rms, samples, score, trial
from check_nasal_slope import local_pitch
from check_stop_ending import suffix
from reuse import previous


def compare(root, singer):
    folder = root/singer
    a,b = [samples(folder/m) for m in ("before","after")]
    before,_,_ = previous(folder/"before",0)
    job,pcm,states = previous(folder/"after",0)
    assert before["capabilities"]["engineId"] != job["capabilities"]["engineId"]
    for field in ("notes","phonemes","pitchCurves","units","pcm"):
        assert before[field] == job[field]
    last = 0
    rows = []
    for i,(key,c,v) in enumerate(CASES):
        edge = i*38400+6000
        target = key == 72 and c in "mn" and v == "a"
        x,y = metrics(a,i),metrics(b,i)
        if target:
            assert a[last:edge-1152] == b[last:edge-1152]
            last = edge-1
            assert 0 < y[1] < 1.2 and x[1]-y[1] > 2
            p,q = (local_pitch(z,edge-480,key) for z in (a,b))
            if c == "m":
                assert p is not None and q is not None and abs(p-q) < .1
            print(singer,c+v,x[1],y[1],p,q,flush=True)
        rows.append(dict(midi=key,syllable=c+v,before=x,after=y))
    assert a[last:] == b[last:]
    (folder/"levels.json").write_text(json.dumps(rows,indent=2),"utf8")
    first = CASES.index((72,"m","a"))
    for idx in (2*first,2*first+1):
        frame = states[idx]["frame"]
        assert frame == first*38400+6000*(idx%2)
        part = suffix(job,states[idx],idx)
        result = continuous.render(part,job["capabilities"],continuous.PROFILES[singer])
        assert base64.b64decode(result["audio"]) == pcm[2*frame:]
        assert result["checkpoints"] == states[idx:]
    for label,data in (("before",a),("after",b)):
        pair = data[first*38400:(first+2)*38400]
        gain = 2200/rms(pair)
        with wave.open(str(folder/(label+"-matched.wav")),"wb") as stream:
            stream.setparams((1,2,48000,0,"NONE","NONE"))
            stream.writeframes(struct.pack(f"<{len(pair)}h",*(round(x*gain) for x in pair)))


def check(root):
    root.mkdir(parents=True,exist_ok=True)
    (root/"syllables.ostf").write_bytes(score())
    for singer in ("extended","compact-wide"):
        flags = ["--delayed-vowel-balance"]
        trial(root,singer,flags,"before")
        trial(root,singer,flags+["--delayed-nasal-release"],"after")
        compare(root,singer)


if __name__ == "__main__":
    if len(sys.argv)==2:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
