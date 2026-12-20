"""Pitch-automated /se/ in a Japanese and Spanish duet, with a late pitch edit."""
import base64
import json
from pathlib import Path
import sys

from check_air_onset import step
from check_palatal_flow import compare, samples
from check_s_tract import balance
from check_s_inflection import pitch_error
from first_hearing import command, encode, previous, run, score
from check_phrase_v7 import read_stem
from check_stop_ending import suffix
from continuous import PROFILES, render


def source(edit=False):
    data = json.loads(score(2))
    for i, track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        note = clip["notes"][4]
        t = note["start"]
        bend = -45 if i == 0 else 35
        if edit and not i:
            bend = -75
        clip["vocalPerformances"][0]["pitchCurves"] = [
            dict(id=f"curve.se.{i}", targetNoteId=note["id"], unit="cents", interpolation="linear",
                 points=[dict(at=t,value=bend),dict(at=t+80,value=0),dict(at=t+240,value=0)])]
    return encode(data)


def verify(root):
    root.mkdir(parents=True,exist_ok=False)
    original,edited = source(),source(True)
    (root/"duet.ostf").write_bytes(original)
    (root/"edit.ostf").write_bytes(edited)
    rows = []
    for name in ("extended","compact"):
        old,new = root/(name+"-old"),root/(name+"-new")
        flags = command(name)+["--s-curve-tract"]
        for folder,cmd in ((old,command(name)),(new,flags)):
            run(original,folder,cmd,strict=True,mix=True)
        positions = []
        for voice in (0,1):
            before,raw,points = previous(old,voice)
            job,pcm,states = previous(new,voice)
            assert points == states
            assert before["capabilities"]["engineId"] != job["capabilities"]["engineId"]
            for field in ("sourceSha256","notes","phonemes","pitchCurves","pcm"):
                assert before[field]==job[field]
            s, = [p for p in job["phonemes"] if p["symbol"]=="s"]
            curve, = job["pitchCurves"]
            assert curve["targetNoteId"]==s["resolvedNoteId"]
            positions.append(s["endFrame"])
            edge = s["endFrame"]-job["pcm"]["startFrame"]
            a,b = samples(raw),samples(pcm)
            assert a[:edge-288]==b[:edge-288] and a[edge+960:]==b[edge+960:] and a!=b
            assert a[edge-48:edge]==b[edge-48:edge]
            assert max(map(abs,b))<32767
            (low,hiss),(low2,hiss2) = [balance(x[edge-288:edge-48]) for x in (a,b)]
            error = pitch_error(b,edge+4800,job["notes"][4]["midi"])
            row = dict(singer=name,voice=voice,frame=s["endFrame"],openingDb=low2-low,
                       hissDb=hiss2-hiss,stepBefore=step(a,edge),stepAfter=step(b,edge),cents=error)
            print(row,flush=True)
            assert low2>low and abs(hiss2-hiss)<.25 and abs(error)<10
            assert row["stepAfter"] <= row["stepBefore"]
            k = job["phonemes"].index(s)
            for j in (k,k+1):
                part = suffix(job,states[j],j)
                reply = render(part,job["capabilities"],PROFILES[name])
                offset = states[j]["frame"]-job["pcm"]["startFrame"]
                assert base64.b64decode(reply["audio"])==pcm[2*offset:]
                assert reply["checkpoints"]==states[j:]
            flat = dict(suffix(job,states[k],k),pitchCurves=[])
            def no_curve(caps):
                return render(dict(flat,capabilities=caps),caps,PROFILES[name])["audio"]
            assert no_curve(job["capabilities"])==no_curve(before["capabilities"])
            rows.append(row)
            compare(root/f"{name}-{voice}.wav",(a,b))
        assert positions[0]==positions[1]
        compare(root/f"{name}-mix.wav",[read_stem(p/"mix.wav") for p in (old,new)])
        if name=="extended":
            reports = run(edited,root/"partial",flags,strict=True,mix=True,reuse=new)
            print([r["mode"] for r in reports],flush=True)
            assert [r["mode"] for r in reports]==["partial","reused"]
            run(edited,root/"fresh",flags,strict=True,mix=True)
            for i in (0,1):
                assert previous(root/"partial",i)==previous(root/"fresh",i)
            assert (root/"partial/mix.wav").read_bytes()==(root/"fresh/mix.wav").read_bytes()
    (root/"measurements.json").write_bytes(encode(rows))


if __name__=="__main__":
    verify(Path(sys.argv[1]))
