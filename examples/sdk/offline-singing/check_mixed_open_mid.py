"""Native French vowel vs explicit IPA fallback in a five-language phrase."""
import base64
import json
import math
from pathlib import Path
import struct
import sys

import continuous
from check_mapping import SCORE, _requests
from check_voice_choices import encode
from mixed_entries import FULL, line_route, mapping
from negotiate import run, UnsupportedPhonemes
from reuse import previous
from checkpoint_excerpt import plan


def score(depth=400,*,english=False):
    data=json.loads(SCORE)
    clip=data["tracks"][0]["clips"][0]
    note=clip["notes"][1 if english else -1]
    note["pitch"]=81
    clip["vocalPerformances"][0]["pitchCurves"].append(dict(
        id="ah.step" if english else "est.step",targetNoteId=note["id"],unit="cents",interpolation="step",
        points=[dict(at=note["start"]+t,value=c)
                for t,c in ((0,0),(241,depth),(481,0),(960,0))]))
    return encode(data)


def save(root,name,profile,enabled,prior=None,*,english=False,depth=400,relative=False,release=None,extra=()):
    raw=score(depth,english=english)
    lead=_requests(raw)[0]
    cmd,_=line_route(lead,profile)
    cmd+=["--mid-vowel-balance","--mid-vowel-curve","--mid-vowel-step"]
    if enabled:
        cmd.append("--open-vowel-balance" if english else "--open-mid-balance")
    if relative:
        cmd.append("--open-relative")
    if release is not None:
        cmd.append("--linked-s-release")
        if release:
            cmd.append("--open-s-release")
    cmd.extend(extra)
    policy=mapping(cmd)[1] if profile=="compact" else None
    return run(raw,root/name,FULL,routes={"voice.lead":cmd},strict=True,
               mix=True,ipa_map=policy,reuse=prior)


def level(raw,at,n=960):
    vals=struct.unpack_from("<%dh"%n,raw,2*at)
    return 10*math.log10(sum(x*x for x in vals)/n/32768**2)


def span(raw,at):
    db=[level(raw,at+k) for k in range(9600,28801,240)]
    return max(db)-min(db)


def compare(folder):
    before,x,states=previous(folder/"base",0)
    after,y,revised=previous(folder/"revised",0)
    at=after["phonemes"][-1]["startFrame"]-after["pcm"]["startFrame"]
    assert x[:2*at]==y[:2*at] and x!=y
    assert before["notes"]==after["notes"] and before["units"]==after["units"]
    assert before["pitchCurves"]==after["pitchCurves"] and states==revised
    print(folder.name,span(x,at),span(y,at),flush=True)
    assert span(y,at)<span(x,at)-1
    assert after["phonemes"][-1]["symbol"]=="ɛ"


def listen(root,*,english=False,profiles=None):
    import secrets
    from blind_phrase import blind
    from blind_turn import page
    from check_blind_phrase import check_pack
    from check_blind_turn import check_page
    cases=[("compact-wide","lead"),("extended","lead")]
    if english:
        cases=[(profile,part) for profile in (profiles or ("extended","compact-wide","compact"))
               for part in ("lead","duet")]
    output=root/"comparison"
    output.mkdir()
    frames=231480  # Include the 480-frame release tail.
    def reader(folder,part):
        profile,mode=folder.name.rsplit("-",1)
        source=root/("mapped" if profile=="compact" else profile)/mode
        if part=="duet":
            import wave
            with wave.open(str(source/"mix.wav")) as stream:
                assert (stream.getframerate(),stream.getnchannels(),stream.getsampwidth(),
                        stream.getnframes())==(48000,1,2,frames)
                return struct.unpack("<%dh"%frames,stream.readframes(frames))
        return struct.unpack("<%dh"%frames,previous(source,0)[1])
    blind(output,secrets.randbits(63),cases=cases,reader=reader)
    page(output,cases,frames=frames)
    check_pack(output,cases,reader=reader,frames=frames)
    check_page(output,cases,frames=frames)


def verify(root,*,english=False,depth=400,profiles=None,release=False,entry=False,reattack=False):
    raw=score(depth,english=english)
    assert (root/"mixed-step.ostf").read_bytes()==raw
    source=json.loads(encode(_requests(raw)[0]))  # Compare the JSON wire representation.
    cmd,_=line_route(source,"compact")
    try:
        run(raw,root/"blocked",FULL,routes={"voice.lead":cmd},strict=True)
    except UnsupportedPhonemes as exc:
        issues=exc.report["voices"][0]["unsupported"]
        assert [i["symbol"] for i in issues]==["ɯ","ɑ","y","ɛ"]
        assert not (root/"blocked").exists()
    else:
        raise AssertionError("missing unsupported IPA diagnostics")
    if not english and not release and not reattack:
        for profile in ("extended","compact-wide"):
            compare(root/profile)
    for filename in ("0.wav","1.wav","mix.wav"):
        assert (root/"compact"/filename).read_bytes()==(root/"fresh"/filename).read_bytes()
    lower=previous(root/"extended/base",1)[1]
    for profile in ("extended","compact-wide","compact"):
        f=root/profile if profile=="compact" else root/profile/"revised"
        job,pcm,states=previous(f,0)
        assert previous(f,1)[1]==lower
        assert len(pcm)==2*231480 and job["pcm"]["startFrame"]==21000
        reports=[json.loads((f/f"{i}.report.json").read_bytes()) for i in (0,1)]
        assert [r["mode"] for r in reports]==["full","reused"]
        assert [(n["at"],n["bpm"]) for n in job["tempos"]]==[(0,120),(1440,60)]
        for field in ("sourceSha256","notes","pitchCurves","alignments"):
            assert job[field]==source[field]
        for a,b in zip(job["phonemes"],source["phonemes"],strict=True):
            for key in ("id","unit_id","resolvedNoteId","startFrame","endFrame"):
                assert a[key]==b[key]
        if profile=="compact":
            changes=[(d["language"],d["source"],d["requested"])
                     for d in reports[0]["ipaDecisions"] if d["action"]=="approximation"]
            assert changes==[("ja","ɯ","u"),("en","ɑ","a"),("zh","y","i"),("fr","ɛ","e")]
            assert job["capabilities"]["reattackEvents"]==["a.lead.3"]
        else:
            assert job["phonemes"]==source["phonemes"]
        origin=job["pcm"]["startFrame"]
        edges=(60000,72050,84050,102000) if english else (156000,204000,216050,228050)
        if release:
            edges=(101712,101856,102000,108000)
        if entry:
            edges=(108000,108144,108480,109152)
        if reattack:
            edges=(154560,156000,156120,157536)
        for edge in edges:
            a,b=edge-120,edge+1440
            part=plan(job,states,a,b)
            out=continuous.render(part,part["capabilities"],continuous.PROFILES[profile])
            skip=a-part["pcm"]["startFrame"]
            assert (base64.b64decode(out["audio"])[2*skip:2*(skip+b-a)]
                    ==pcm[2*(a-origin):2*(b-origin)])
        print(profile,"timing, lower voice and four excerpts exact",flush=True)
    listen(root,english=english or release,profiles=profiles)


if __name__=="__main__":
    root=Path(sys.argv[1])
    root.mkdir()
    (root/"mixed-step.ostf").write_bytes(score())
    prior=None
    for profile in ("extended","compact-wide"):
        folder=root/profile
        folder.mkdir()
        for name in ("base","revised"):
            save(folder,name,profile,name=="revised",prior)
            prior=folder/name
    save(root,"compact","compact",True,prior)
    save(root,"fresh","compact",True)
    verify(root)
