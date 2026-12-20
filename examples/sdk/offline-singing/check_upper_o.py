"""Short upper /o/ in a bilingual duet. Run with a fresh output directory."""
import json
from pathlib import Path
import secrets
import sys

from check_low_no import (PROFILES, blind, check_pack, check_page, command, db,
                          encode, page, previous, ridge, run, samples, score, trace)
from linked_nasal import take

CASES = [(name,part) for name in PROFILES for part in ("lead","duet")]


def phrase(edit=False):
    data = json.loads(score())
    for track in data["tracks"]:
        for note in track["clips"][0]["notes"][4:]:
            note["pitch"] += 5
    if edit:
        data["tracks"][0]["clips"][0]["notes"][5]["pitch"] += 1
    return encode(data)


def verify(root):
    root.mkdir(parents=True)
    data,edit = phrase(),phrase(True)
    (root/"duet.ostf").write_bytes(data)
    (root/"edit.ostf").write_bytes(edit)
    rows = []
    for name in PROFILES:
        cmd = command(name)+["--low-no-balance","--upper-o"]
        cmd[1] = str(Path(__file__).with_name("continuous.py").resolve())
        old,new = root/(name+"-base"),root/(name+"-revised")
        run(data,old,cmd[:-1],strict=True,mix=True)
        run(data,new,cmd,strict=True,mix=True)
        for voice in (0,1):
            ref,prior,points = previous(old,voice)
            job,raw,states = previous(new,voice)
            assert points==states and ref["capabilities"]["engineId"]!=job["capabilities"]["engineId"]
            for field in ("sourceSha256","notes","phonemes","pitchCurves","pcm"):
                assert ref[field]==job[field]
            if voice:
                assert prior==raw
                continue
            a,b = samples(prior),samples(raw)
            assert [states[i]["frame"] for i in (11,12)]==[53840,55280]
            s = 53840-job["pcm"]["startFrame"]
            e = s+1440
            assert a[:s+1]==b[:s+1] and a[e-1:]==b[e-1:]
            assert trace(ref,points,11,name,prior)==trace(job,states,11,name,raw)
            peak = ridge(b[s:e],680,720)
            row = dict(name=name,nasalEnd=db(a[s-480:s]),before=db(a[s:s+480]),
                       after=db(b[s:s+480]),peakHz=peak,maximum=max(map(abs,b[s:e])))
            # Compare nuclei, since the closing /n/ itself weakens at F5.
            def level(index):
                p = job["phonemes"][index]
                origin = job["pcm"]["startFrame"]
                return db(a[p["startFrame"]-origin:p["endFrame"]-origin])
            reference = (level(9)+level(13))/2
            row.update(reference=reference,oldRms=db(a[s:e]),newRms=db(b[s:e]))
            print(row,flush=True)
            rows.append(row)
            assert row["oldRms"]<row["newRms"]<=reference
            assert row["newRms"]>reference-5
            assert abs(peak-698.46)<10 and row["maximum"]<32767
        partial,fresh = root/(name+"-partial"),root/(name+"-fresh")
        reports = run(edit,partial,cmd,strict=True,mix=True,reuse=new)
        assert [r["mode"] for r in reports]==["partial","reused"]
        run(edit,fresh,cmd,strict=True,mix=True)
        for voice in (0,1):
            assert previous(partial,voice)==previous(fresh,voice)
        assert (partial/"mix.wav").read_bytes()==(fresh/"mix.wav").read_bytes()
    (root/"measurements.json").write_bytes(encode(rows))
    blind(root,secrets.randbits(63),cases=CASES,reader=take)
    page(root,CASES,frames=51680)
    check_pack(root,CASES,reader=take,frames=51680)
    check_page(root,CASES,frames=51680)


if __name__=="__main__":
    verify(Path(sys.argv[1]))
