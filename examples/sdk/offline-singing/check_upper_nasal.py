"""Upper /a/ into /mi/ or /ni/, with a changing descent interval."""
import base64
import json
import math
import hashlib
from pathlib import Path
import secrets
import sys

from check_nasal_link import (SINGERS, blind, check_pack, check_page, continuous, db, encode,
                              engine, excerpt, listen, measure, page, previous, route, run,
                              samples, score, verify_time)


def phrase(phone,arrival,departure=76):
    data = json.loads(score(departure,40))
    lyrics = data["lyrics"]
    unit = lyrics["units"][14]
    unit.update(text=phone+"i",pronunciation=phone+"i")
    unit["phonetics"][0]["symbols"] = [phone,"i"]
    line = lyrics["phrases"][0]
    line["text"] = line["text"].replace("さmi","さ"+phone+"i")
    for track in data["tracks"]:
        clip = track["clips"][0]
        clip["vocalPerformances"][0]["phonemeEvents"][27]["symbol"] = phone
    data["tracks"][1]["clips"][0]["notes"][14]["pitch"] = arrival
    return encode(data)


CASES = [(p,a,76) for p in ("m","n") for a in (53,64,76)] + [("m",53,67),("n",53,67)]


def render(root,enabled):
    for singer in SINGERS:
        prior = None
        cmd = route(singer)+["--nasal-link-level"]+(["--upper-nasal-link"] if enabled else [])
        for phone,arrival,midi in CASES:
            data = phrase(phone,arrival,midi)
            name = f"{singer}-{phone}-{midi}-{arrival}"
            dest = root/f"{name}-{'revised' if enabled else 'base'}"
            if not enabled:
                (root/f"{name}.ostf").write_bytes(data)
            reports = run(data,dest,engine(True),routes={"voice.lower":cmd},
                          strict=True,mix=True,reuse=prior)
            print(dest.name,[r["mode"] for r in reports],flush=True)
            prior = dest


def fundamental(raw,pos,midi):
    # Hann projection at the score fundamental, not a pitch estimate.
    z = samples(raw)[pos-576:pos]
    hz = 440*2**((midi-69)/12)
    win = [.5-.5*math.cos(2*math.pi*i/(len(z)-1)) for i in range(len(z))]
    amp = abs(sum(w*v*complex(math.cos(i*hz*math.tau/48000),math.sin(i*hz*math.tau/48000))
                  for i,(w,v) in enumerate(zip(win,z))))
    return 20*math.log10(2*amp/(sum(win)*32768))


def check_limits():
    import struct
    # A missing tail, a shallow loss and a very short phone cannot trigger a lift.
    for tail in (0,9000,10000):
        x = struct.pack("<2880h",*([10000]*2304+[tail]*576))
        assert continuous._nasal_link_gain(x,2880,3840,1440,0,upper=1.,phone="n")==0
    x = struct.pack("<2880h",*([10000]*2304+[2000]*576))
    assert continuous._nasal_link_gain(x,2880,3840,768,0,upper=1.,phone="n")==0
    assert continuous._nasal_link_gain(x,2880,3840,1440,0,upper=.5,phone="n")==128
    peak = bytearray(struct.pack("<960h",*([20000]*800+[32766,-32768]+[20000]*158)))
    continuous._shape_nasal_link(peak,960,255,True,upper=1.)
    assert samples(peak)[800:802]==(32767,-32768)
    assert samples(peak)[-1]==round(20000*10**.2)


def verify(root):
    check_limits()
    rows,trials = [],[]
    for singer in SINGERS:
        cmd = route(singer)+["--nasal-link-level","--upper-nasal-link"]
        for phone,arrival,midi in CASES:
            data = phrase(phone,arrival,midi)
            name = f"{singer}-{phone}-{midi}-{arrival}"
            assert (root/f"{name}.ostf").read_bytes()==data
            old,new = root/f"{name}-base",root/f"{name}-revised"
            assert previous(old,0)[1:]==previous(new,0)[1:]
            ref,x,first = previous(old,1)
            job,y,second = previous(new,1)
            assert job["sourceSha256"]==hashlib.sha256(data).hexdigest()
            assert {k for k in ref if ref[k]!=job[k]}=={"capabilities","requestId"}
            caps = job["capabilities"]
            assert caps["upperNasalLink"] and caps["engineId"].endswith("-uppernasal/1")
            for key in ("range","timing"):
                assert caps[key]==ref["capabilities"][key]
            verify_time(job,json.loads(data),1)
            if singer==SINGERS[1]:
                other = root/f"{SINGERS[0]}-{phone}-{midi}-{arrival}-revised"
                assert previous(new,0)[1:]==previous(other,0)[1:]
                prior,z,_ = previous(other,1)
                for key in ("notes","units","phonemes","pitchCurves","pcm"):
                    assert job[key]==prior[key]
                assert y!=z
            a,m,i = job["phonemes"][26:29]
            assert [p["symbol"] for p in (a,m,i)]==["a",phone,"i"]
            edge = m["startFrame"]
            assert edge==a["endFrame"]==second[27]["frame"]==192311
            assert m["endFrame"]==i["startFrame"]==edge+1440
            pos = edge-job["pcm"]["startFrame"]
            assert x[:2*(pos-960)]==y[:2*(pos-960)] and x[2*(pos+768):]==y[2*(pos+768):]
            # This fixture's codec places the byte just before the slide offset.
            # All pre-existing oscillator, filter and breath state must survive.
            for idx,(before,after) in enumerate(zip(first,second,strict=True)):
                assert (before["frame"],before["eventId"])==(after["frame"],after["eventId"])
                raw = base64.b64decode(after["state"])
                prior = base64.b64decode(before["state"])
                assert raw[:116]+raw[117:]==prior[:116]+prior[117:]
                if idx==27:
                    code = raw[116]
                else:
                    assert raw[116]==0
            left,right = measure(x,pos),measure(y,pos)
            assert all(left[k]==right[k] for k in ("body","opening","following"))
            left["fundamental"] = fundamental(x,pos,midi)
            right["fundamental"] = fundamental(y,pos,midi)
            if midi==67:
                assert x==y and first==second
            else:
                assert code==255 and left["tail"]<right["tail"]<right["body"]
                assert left["fundamental"]<right["fundamental"]
                assert left["nasal"]<=right["nasal"]
                assert max(map(abs,samples(y)[pos-960:pos+768]))<32767
                trials.extend([(name,"lower"),(name,"duet")])
            rows.append(dict(singer=singer,midi=midi,phone=phone,arrival=arrival,code=code,before=left,after=right))
            print(name,code,round(left["body"]-left["tail"],3),round(right["body"]-right["tail"],3),flush=True)
            if midi==76 and arrival==64:
                full = continuous.render(job,caps,continuous.PROFILES[singer])
                assert base64.b64decode(full["audio"])==y and full["checkpoints"]==second
                cuts = (edge-1440,edge-480,edge,edge+240,edge+768,edge+1440,edge+2400)
                pieces = [excerpt(new,1,l,r,cmd)[0] for l,r in zip(cuts,cuts[1:])]
                assert b"".join(pieces)==y[2*(pos-1440):2*(pos+2400)]
    (root/"upper.json").write_bytes(encode(rows))
    blind(root,secrets.randbits(63),cases=trials,reader=listen)
    page(root,trials,frames=64000)
    check_pack(root,trials,reader=listen,frames=64000)
    check_page(root,trials,frames=64000)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True)
    render(root,False)
    render(root,True)
    verify(root)
