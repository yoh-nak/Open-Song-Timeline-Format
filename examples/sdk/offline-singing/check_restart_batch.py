"""Two independent gaps per voice in a Japanese and Spanish duet."""
import json
from pathlib import Path
import sys

from check_restart_contour import (SINGERS, apply, digest, encode, engine, excerpt, packs,
                                   phrase, pitch, previous, read, route, run, verify_time)
from restart_host import joined_score

TARGETS = [(f"voice.{part}",f"{part}.{note}.p1")
           for part in ("lead","lower") for note in (12,14)]


def duet():
    data = json.loads(phrase(48,midi=68))
    lyrics = data["lyrics"]
    lyrics["phrases"][0]["text"] = lyrics["phrases"][0]["text"].replace("さmi no","さ y no")
    unit = lyrics["units"][14]
    unit.update(text="y",pronunciation="i")
    unit["phonetics"][0]["symbols"] = ["i"]
    for track in data["tracks"]:
        clip = track["clips"][0]
        phones = clip["vocalPerformances"][0]["phonemeEvents"]
        notes = clip["notes"]
        if track["id"] == "lead":
            notes[11]["duration"] = phones[23]["duration"] = notes[12]["start"]-notes[11]["start"]-24
        del phones[27]
        gap = 48 if track["id"]=="lead" else 16
        notes[13]["duration"] = phones[26]["duration"] = notes[14]["start"]-notes[13]["start"]-gap
    return encode(data)


def render(root):
    source = duet()
    (root/"duet.ostf").write_bytes(source)
    for singer in SINGERS:
        dry = root/f"{singer}-base"
        routes = {"voice.lower":route(singer)}
        run(source,dry,engine(True),routes=routes,strict=True,mix=True)
        for voice,event in TARGETS:
            ref,_ = joined_score(source,voice,event)
            path = root/f"{event}.ostf"
            if not path.exists():
                path.write_bytes(ref)
            assert path.read_bytes() == ref
            reports = run(ref,root/f"{singer}-{event}",engine(True),routes=routes,
                          strict=True,mix=True,reuse=dry)
            print(singer,event,[r["mode"] for r in reports],flush=True)


def targets(root,singer):
    return [(v,e,(root/f"{e}.ostf").read_bytes(),root/f"{singer}-{e}") for v,e in TARGETS]


def verify_voice(root,singer,source,report,index):
    from restart_host import match_contour
    dry = root/f"{singer}-base"
    job,x,_ = previous(dry,index)
    voice = job["voice"]["id"]
    verify_time(job,json.loads(source),index,vowel="a")
    origin = job["pcm"]["startFrame"]
    cmd = route(singer) if index else engine(True)
    expected = bytearray(x)
    result = []
    for v,e,ref,folder in targets(root,singer):
        if voice != v:
            continue
        other = 1-index
        assert previous(folder,other)[1:] == previous(dry,other)[1:]
        ctrl,y,_ = previous(folder,index)
        verify_time(ctrl,json.loads(ref),index,vowel="a")
        assert job["pcm"] == ctrl["pcm"]
        event, = [p for p in job["phonemes"] if p["id"] == e]
        edge = event["startFrame"]
        duration = event["endFrame"]-edge
        pos = edge-origin
        row, = [r for r in report["changes"] if (r["voiceId"],r["eventId"]) == (v,e)]
        assert row["referenceSha256"] == digest(ref)
        assert row["dryRequest"] == job["requestId"] and row["joinedRequest"] == ctrl["requestId"]
        assert abs(row["afterDb"]) < abs(row["beforeDb"])
        # Independent single-target result must agree with exactly this batch window.
        single = root/f"single-{singer}-{e}"
        one = apply(source,ref,dry,folder,single,v,e,contour=True)
        assert all(one[k] == val for k,val in row.items())
        assert read(single/f"{other}.wav") == previous(dry,other)[1]
        z = read(single/f"{index}.wav")
        a,b = [2*(row[k]-origin) for k in ("startFrame","endFrame")]
        assert x[:a] == z[:a] and x[b:] == z[b:] and x[a:b] != z[a:b]
        expected[a:b] = z[a:b]
        # Rebuild the analysis range from each original checkpoint.
        stop = edge+4320
        raw,_ = excerpt(dry,index,edge,stop,cmd)
        reference,_ = excerpt(folder,index,edge,stop,cmd)
        piece,_ = match_contour(raw,reference,0,duration)
        assert piece == z[2*pos:2*(pos+4320)]
        midi, = [n["midi"] for n in job["notes"] if n["id"] == event["resolvedNoteId"]]
        tones = [pitch(pcm,pos,midi) for pcm in (x,z)]
        result.append(dict(singer=singer,voice=v,event=e,frame=edge,pitchCents=tones,
                           before=row["beforeDb"],after=row["afterDb"]))
        print(singer,e,edge,round(row["beforeDb"],3),round(row["afterDb"],3),tones,flush=True)
    wet = read(root/f"{singer}-revised"/f"{index}.wav")
    assert wet == expected and digest(wet) == report["stemPcmSha256"][index]
    return result


def check_order(root):
    import subprocess
    from restart_host import batch
    source = (root/"duet.ostf").read_bytes()
    singer = SINGERS[0]
    selected = targets(root,singer)
    dry = root/f"{singer}-base"
    output = root/"reverse"
    args = [sys.executable,"-B",str(Path(__file__).with_name("restart_host.py")),
            "batch",str(root/"duet.ostf"),str(dry),str(output),"--contour"]
    for v,e,_,folder in reversed(selected):
        args.extend(["--target",v,e,str(root/f"{e}.ostf"),str(folder)])
    subprocess.run(args,check=True)
    for file in ("restart.json","0.wav","1.wav","mix.wav"):
        assert (output/file).read_bytes() == (root/f"{singer}-revised"/file).read_bytes()
    v,e,ref,folder = selected[-1]
    subset = root/"lower-only"
    batch(source,dry,subset,selected[2:],contour=True)
    assert read(subset/"0.wav") == read(dry/"0.wav")
    assert read(subset/"1.wav") == read(root/f"{singer}-revised"/"1.wav")
    invalid = root/"invalid"
    for items,error in (
            ([],"at least one"),
            ([selected[0],selected[0]],"duplicate"),
            ([selected[0],(v,e,selected[0][2],folder)],"reference must differ"),
            ([selected[0],(v,e,ref,selected[0][3])],"stale"),
            ([selected[0],(v,e,ref,targets(root,SINGERS[1])[-1][3])],"engine or PCM")):
        try:
            batch(source,dry,invalid,items,contour=True)
        except ValueError as exc:
            assert error in str(exc) and not invalid.exists()
        else:
            raise AssertionError("invalid batch accepted")


def verify(root):
    from check_step_i_entry import samples
    from restart_host import batch
    source = (root/"duet.ostf").read_bytes()
    assert source == duet()
    trials,rows = [],[]
    for singer in SINGERS:
        selected = targets(root,singer)
        dry,new = root/f"{singer}-base",root/f"{singer}-revised"
        report = batch(source,dry,new,selected,contour=True)
        assert len(report["changes"]) == 4 and report["sourceSha256"] == digest(source)
        for index in range(2):
            rows.extend(verify_voice(root,singer,source,report,index))
        assert [r["frame"] for r in rows[-4:]] == [183735,201735,181935,201735]
        a,b,mix = [samples(read(new/f"{k}.wav")) for k in (0,1,"mix")]
        assert all((x+y)//2 == z for x,y,z in zip(a,b,mix,strict=True))
        trials.extend([(singer,"lower"),(singer,"duet")])
    check_order(root)
    (root/"levels.json").write_bytes(encode(rows))
    packs(root,trials,len(mix),201735-report["pcm"]["startFrame"])


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True)
    render(root)
    verify(root)
