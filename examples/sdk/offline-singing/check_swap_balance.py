"""Change one singer at a time and audition a separate harmony-level preview."""
import json
import math
from pathlib import Path
import secrets
import struct
import sys
import wave

from check_crossing import (FRAMES, PROFILES, blind, check_pack, check_page, command,
                            crossing, db, encode, page, previous, run, same, samples)

ORDER = (("extended","extended"), ("compact","extended"),
         ("compact","compact"), ("extended","compact"))
CASES = [("-".join(pair),"duet") for pair in ORDER]


def render_pairs(root):
    root.mkdir(parents=True)
    source = crossing()
    (root/"duet.ostf").write_bytes(source)
    prior = None
    for i,(lead,lower) in enumerate((*ORDER,ORDER[0])):
        folder = root/("-".join((lead,lower))+"-base")
        cmd = command(lead,True)
        routes = {"voice.lower":command(lower,True)}
        if prior is None:
            run(source,folder,cmd,routes=routes,strict=True,mix=True)
        else:
            swap = root/f"switch-{i}"
            reports = run(source,swap,cmd,routes=routes,strict=True,mix=True,reuse=prior)
            modes = [r["mode"] for r in reports]
            print(lead,lower,modes,flush=True)
            changed = (i-1)%2
            assert modes[changed]=="full" and modes[1-changed]=="reused"
            for voice in (0,1):
                old,old_pcm,_ = previous(prior,voice)
                new,new_pcm,_ = previous(swap,voice)
                assert (old_pcm!=new_pcm)==(voice==changed)
                assert (old["capabilities"]["engineId"]!=new["capabilities"]["engineId"])==(voice==changed)
                for key in ("units","alignments","notes","phonemes","pitchCurves","pcm","sourceSha256"):
                    assert old[key]==new[key]
                assert not new["unsupported"] and not reports[voice]["diagnostics"]
            if i < len(ORDER):
                run(source,folder,cmd,routes=routes,strict=True,mix=True)
            same(swap,folder)
            assert (swap/"mix.json").read_bytes()==(folder/"mix.json").read_bytes()
        prior = folder


def preview(folder, output):
    """Only for the aligned, equal-length octave duet produced above."""
    lead, a, _ = previous(folder,0)
    lower, b, _ = previous(folder,1)
    assert [job["voice"]["id"] for job in (lead,lower)] == ["voice.lead","voice.lower"]
    assert lead["pcm"] == lower["pcm"] and lead["sourceSha256"] == lower["sourceSha256"]
    origin = lead["pcm"]["startFrame"]
    x,y = samples(a),samples(b)
    assert len(x)==len(y)==FRAMES and lead["pcm"]["rateHz"]==48000
    original = take(folder,"duet")
    assert original == tuple((v+w)//2 for v,w in zip(x,y))
    mix = list(original)
    rows = []
    for p,q in zip(lead["phonemes"],lower["phonemes"],strict=True):
        assert all(p[k]==q[k] for k in ("unit_id","alphabet","symbol","startFrame","endFrame"))
        if p["alphabet"]!="ipa" or p["symbol"] not in ("a","e","i","o","u"):
            continue
        s,e = p["startFrame"]-origin,p["endFrame"]-origin
        assert 0<=s<e<=FRAMES
        lead_db, lower_db = db(x[s:e]), db(y[s:e])
        excess = lower_db-lead_db
        # No boost. Use a single gain over the vowel body, with 24 ms ramps.
        trim = min(3.,max(0.,excess-.75))
        if trim==0:
            continue
        adjusted = []
        for t in range(s,e):
            u = min(1.,(t-s)/1152,(e-1-t)/1152)
            gain = 10**(-trim*u*u*(3-2*u)/20)
            adjusted.append(round(y[t]*gain))
            mix[t] = (x[t]+adjusted[-1])//2
        result = db(adjusted)-lead_db
        assert 0 < result < excess and mix[s]==original[s] and mix[e-1]==original[e-1]
        rows.append(dict(unit=p["unit_id"],vowel=p["symbol"],startFrame=p["startFrame"],
                         endFrame=p["endFrame"],beforeDb=excess,afterDb=result,trimDb=trim))
    assert rows and max(map(abs,mix))<32767
    output.mkdir()
    with wave.open(str(output/"preview.wav"),"wb") as f:
        f.setparams((1,2,48000,FRAMES,"NONE",""))
        f.writeframes(struct.pack(f"<{FRAMES}h",*mix))
    (output/"levels.json").write_bytes(encode(dict(sourceSha256=lead["sourceSha256"],
        requests=[lead["requestId"],lower["requestId"]],startFrame=origin,
        frameCount=FRAMES,rateHz=48000,changes=rows)))
    saved = take(output,"duet")
    cursor = 0
    for row in rows:
        start,end = row["startFrame"]-origin,row["endFrame"]-origin
        assert saved[cursor:start]==original[cursor:start] and saved[start:end]!=original[start:end]
        cursor = end
    assert saved[cursor:]==original[cursor:]
    return rows


def take(folder, part):
    assert part=="duet"
    file = "preview.wav" if folder.name.endswith("-revised") else "mix.wav"
    with wave.open(str(folder/file),"rb") as f:
        assert f.getparams()[:4]==(1,2,48000,FRAMES)
        return samples(f.readframes(FRAMES))


def listen(root):
    for label,_ in CASES:
        rows = preview(root/(label+"-base"),root/(label+"-revised"))
        worst = max(rows,key=lambda row:row["beforeDb"])
        print(label,len(rows),worst,flush=True)
    blind(root,secrets.randbits(63),cases=CASES,reader=take)
    page(root,CASES,frames=FRAMES)
    check_pack(root,CASES,reader=take,frames=FRAMES)
    check_page(root,CASES,frames=FRAMES)


if __name__=="__main__":
    root = Path(sys.argv[1])
    render_pairs(root)
    listen(root)
