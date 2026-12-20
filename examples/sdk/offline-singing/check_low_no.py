"""Repeated Japanese and Spanish /no/ with a late lower-register edit."""
import base64
import json
from pathlib import Path
import secrets
import sys

from check_blind_phrase import check_pack
from check_blind_turn import check_page
from check_linked_nasal import ridge
from check_stop_ending import suffix
from continuous import PROFILES as BANKS, render
from linked_nasal import (PROFILES, blind, command, db, encode, page, phrase, previous,
                          read_stem, run, samples, trace)

CASES = [(name,part) for name in PROFILES for part in ("harmony","duet")]


def score(edit=False):
    data = json.loads(phrase("up"))
    lyrics = data["lyrics"]
    data["song"]["title"] = lyrics["phrases"][0]["text"] = "ささのは、se nota"
    for u,text,ipa in zip(lyrics["units"][4:],("se","no","ta"),("se","no","ta"),strict=True):
        u.update(text=text,pronunciation=text,
                 phonetics=[dict(language="es",alphabet="ipa",symbols=list(ipa))])
    for i,track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        for phone,symbol in zip(perf["phonemeEvents"][8:],"senota",strict=True):
            phone["symbol"] = symbol
        clip["notes"][4]["pitch"] = 55 if i else 67
        clip["notes"][5]["pitch"] = (59 if edit else 60) if i else 72
    return encode(data)


def take(folder,part):
    return read_stem(folder/("mix.wav" if part=="duet" else "1.wav"))


def check_envelope(a,b,s,e):
    assert a[s:s+48]==b[s:s+48] and a[e-48:e]==b[e-48:e]
    assert max(map(abs,b[s:e]))<=max(map(abs,a[s:e]))
    delta = db(b[s:e])-db(a[s:e])
    assert abs(delta)<.001
    def gap(x):
        return db(x[e-480:e])-db(x[s+240:s+960])
    return dict(beforeDb=gap(a),afterDb=gap(b),totalDeltaDb=delta)


def sweep(folder,name):
    job,_,states = previous(folder,1)
    part = suffix(job,states[2],2)
    part["phonemes"] = part["phonemes"][:4]
    part["pcm"]["frameCount"] = part["phonemes"][-1]["endFrame"]-part["pcm"]["startFrame"]
    changed = []
    for midi in range(48,73):
        part["notes"][1]["midi"] = midi-5
        part["notes"][2]["midi"] = midi
        def play(enabled):
            caps = dict(part["capabilities"],lowNoBalance=enabled)
            reply = render(dict(part,capabilities=caps),caps,BANKS[name])
            return samples(base64.b64decode(reply["audio"])),reply["checkpoints"]
        a,old = play(False)
        b,new = play(True)
        assert old==new and a[:3000]==b[:3000] and a[4600:]==b[4600:]
        row = check_envelope(a,b,3000,4600)
        if a!=b:
            assert 52<midi<65
            assert abs(row["afterDb"])<=abs(row["beforeDb"])
            changed.append(midi)
    print(name,"adjusted MIDI",changed,flush=True)
    assert 60 in changed


def verify(root):
    root.mkdir(parents=True)
    data,edit = score(),score(True)
    (root/"duet.ostf").write_bytes(data)
    (root/"edit.ostf").write_bytes(edit)
    rows = []
    for name in PROFILES:
        old,new = root/(name+"-base"),root/(name+"-revised")
        cmd = command(name)+["--low-no-balance"]
        run(data,old,cmd[:-1],strict=True,mix=True)
        run(data,new,cmd,strict=True,mix=True)
        for voice in (0,1):
            ref,prior,points = previous(old,voice)
            job,raw,states = previous(new,voice)
            assert points==states and ref["capabilities"]["engineId"]!=job["capabilities"]["engineId"]
            for field in ("sourceSha256","notes","phonemes","pitchCurves","pcm"):
                assert ref[field]==job[field]
            assert (prior==raw)==(voice==0)
            a,b = samples(prior),samples(raw)
            origin = job["pcm"]["startFrame"]
            cursor = 0
            for k,start,end in ((4,20600,22200),(10,52400,53840)):
                assert [states[j]["frame"] for j in (k,k+1)]==[start,end]
                s,e = start-origin,end-origin
                assert a[cursor:s]==b[cursor:s]
                cursor = e
                if not voice:
                    continue
                row = check_envelope(a,b,s,e)
                assert 0<row["afterDb"]<row["beforeDb"]
                assert trace(ref,points,k,name,prior)==trace(job,states,k,name,raw)
                trace(job,states,k+1,name,raw)
                peaks = [ridge(b[t:t+672],196,262) for t in (s,(s+e-672)//2,e-672)]
                assert peaks[0]<peaks[1]<peaks[2]
                print(name,k,row,peaks,flush=True)
                rows.append(dict(row,name=name,start=start,peaksHz=peaks))
            assert a[cursor:]==b[cursor:]
        partial,fresh = root/(name+"-partial"),root/(name+"-fresh")
        reports = run(edit,partial,cmd,strict=True,mix=True,reuse=new)
        assert [r["mode"] for r in reports]==["reused","partial"]
        run(edit,fresh,cmd,strict=True,mix=True)
        for i in (0,1):
            assert previous(partial,i)==previous(fresh,i)
        assert (partial/"mix.wav").read_bytes()==(fresh/"mix.wav").read_bytes()
        sweep(new,name)
    (root/"measurements.json").write_bytes(encode(rows))
    blind(root,secrets.randbits(63),cases=CASES,reader=take)
    page(root,CASES,frames=51680)
    check_pack(root,CASES,reader=take,frames=51680)
    check_page(root,CASES,frames=51680)


if __name__=="__main__":
    verify(Path(sys.argv[1]))
