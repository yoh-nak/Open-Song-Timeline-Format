"""Measure a descending Japanese ね to Spanish a, including resumed entries."""
import base64
import json
from pathlib import Path
import sys
import wave

from restart_host import apply, digest, joined_score, match

from check_falling_vowel_entry import (SINGERS, command, continuous, encode, engine,
                                        excerpt, line, packs, pitch, previous,
                                        run, verify_time)


def phrase(gap, bpm=160, midi=64):
    data = json.loads(line("a",-2,gap,bpm))
    lyrics = data["lyrics"]
    lyrics["phrases"][0]["text"] = lyrics["phrases"][0]["text"].replace("ぬ, a ", "ね, a ")
    unit = lyrics["units"][11]
    unit.update(text="ね",pronunciation="ね")
    unit["phonetics"][0]["symbols"] = ["n","e"]
    for track in data["tracks"]:
        clip = track["clips"][0]
        clip["vocalPerformances"][0]["phonemeEvents"][23]["symbol"] = "e"
    notes = data["tracks"][1]["clips"][0]["notes"]
    notes[11]["pitch"], notes[12]["pitch"] = midi+2, midi
    return encode(data)


def route(singer):
    return command(singer)+["--falling-vowel-entry"]


def render(root):
    for singer in SINGERS:
        for mode in ("joined","base"):
            data = phrase(0 if mode=="joined" else 16)
            name = f"{singer}-ea"
            dest = root/f"{name}-{mode}"
            (root/f"{name}-{mode}.ostf").write_bytes(data)
            prior = root/f"{name}-joined" if mode=="base" else None
            cmd = route(singer)
            reports = run(data,dest,engine(True),routes={"voice.lower":cmd},
                          strict=True,mix=True,reuse=prior)
            print(dest.name,[r["mode"] for r in reports],flush=True)


def probe(caps,singer,gap,midi):
    from negotiate import _plan_voice
    from ostf_sdk._offline_singing import _project_score
    jobs,expansions = _project_score(phrase(gap,midi=midi))
    job,_ = _plan_voice(jobs[1],caps,{},{},expansions,False,False)
    job["phonemes"] = job["phonemes"][23:26]
    start = job["phonemes"][0]["startFrame"]
    pos = job["phonemes"][1]["startFrame"]-start
    job["pcm"].update(startFrame=start,frameCount=job["phonemes"][-1]["endFrame"]-start)
    out = continuous.render(job,caps,continuous.PROFILES[singer])
    return base64.b64decode(out["audio"]),pos


def scan(root):
    rows = []
    for singer in SINGERS:
        caps = previous(root/f"{singer}-ea-base",1)[0]["capabilities"]
        for midi in (57,60,62,64,66,68):
            reference, edge = probe(caps,singer,0,midi)
            for gap in (4,16,48):
                pcm,pos = probe(caps,singer,gap,midi)
                assert pos == edge
                adjusted,row = match(pcm,reference,pos)
                assert pcm[:2*(pos+480)] == adjusted[:2*(pos+480)]
                assert pcm[2*(pos+1200):] == adjusted[2*(pos+1200):]
                assert not any(adjusted[2*(pos-round(gap*18.75)):2*pos])
                assert abs(row["afterDb"]) < abs(row["beforeDb"])
                assert abs(row["peakGainDb"]) <= .600001
                if midi == 64 and gap == 16 and singer == "compact-unrounded":
                    assert abs(row["afterDb"]) < .040
                row.update(midi=midi,singer=singer,gapTicks=gap)
                rows.append(row)
            print(singer,midi,flush=True)
    (root/"scan.json").write_bytes(encode(rows))


def read(path):
    with wave.open(str(path),"rb") as w:
        assert w.getparams()[:3] == (1,2,48000)
        return w.readframes(w.getnframes())


def verify(root):
    trials,rows = [],[]
    voice,event = "voice.lower","lower.12.p1"
    for singer in SINGERS:
        name = f"{singer}-ea"
        dry,joined,new = [root/f"{name}-{k}" for k in ("base","joined","revised")]
        source = (root/f"{name}-base.ostf").read_bytes()
        ref = (root/f"{name}-joined.ostf").read_bytes()
        assert source == phrase(16) and ref == phrase(0)
        expected,edge = joined_score(source,voice,event)
        assert json.loads(expected) == json.loads(ref)
        if not new.exists():
            apply(source,ref,dry,joined,new,voice,event)
        report = json.loads((new/"restart.json").read_bytes())
        assert report["sourceSha256"] == digest(source)
        assert report["referenceSha256"] == digest(ref)
        job,x,_ = previous(dry,1)
        lead,main,_ = previous(dry,0)
        ctrl,y,_ = previous(joined,1)
        for j,data,i in ((job,source,1),(lead,source,0),(ctrl,ref,1)):
            verify_time(j,json.loads(data),i,vowel="a")
        assert job["pcm"] == lead["pcm"] == ctrl["pcm"]
        assert read(new/"0.wav") == main
        z = read(new/"1.wav")
        origin = job["pcm"]["startFrame"]
        pos = edge-origin
        wet,metrics = match(x,y,pos)
        assert z == wet and all(report[k] == v for k,v in metrics.items())
        assert digest(read(new/"mix.wav")) == report["mixPcmSha256"]
        assert abs(metrics["afterDb"]) < abs(metrics["beforeDb"])
        assert not any(z[2*(pos-300):2*pos])
        assert x[:2*(pos+480)] == z[:2*(pos+480)] and x[2*(pos+1200):] == z[2*(pos+1200):]
        tones = [pitch(raw,pos,64) for raw in (x,z)]
        assert max(abs(a-b) for a,b in zip(*tones)) < .25
        # Restore the entire analysis window before cropping a request inside it.
        block, _ = excerpt(dry,1,edge,edge+1440,route(singer))
        control, _ = excerpt(joined,1,edge,edge+1440,route(singer))
        piece,_ = match(block,control,0)
        assert piece == z[2*pos:2*(pos+1440)]
        for alt,folder,error in ((phrase(0,midi=62),joined,"reference must differ"),
                                 (ref,dry,"stale or unsupported")):
            try:
                apply(source,alt,dry,folder,root/"invalid",voice,event)
            except ValueError as exc:
                assert error in str(exc) and not (root/"invalid").exists()
            else:
                raise AssertionError("invalid reference accepted")
        rows.append(dict(singer=singer,pitchCents=tones,**metrics))
        print(rows[-1],flush=True)
        trials.extend([(name,"lower"),(name,"duet")])
    try:
        apply(source,ref,dry,root/f"{SINGERS[0]}-ea-joined",root/"invalid",voice,event)
    except ValueError as exc:
        assert "engine or PCM layout changed" in str(exc)
    else:
        raise AssertionError("different singer accepted")
    (root/"levels.json").write_bytes(encode(rows))
    packs(root,trials,len(z)//2,pos)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True)
    render(root)
    scan(root)
    verify(root)
