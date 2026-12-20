"""Pitch and oscillator-phase checks at the start of Spanish /a/."""
import base64
import json
from pathlib import Path
import secrets
import struct
import sys

from check_s_voicing import (blind, check_pack, check_page, command, continuous, encode,
                             excerpt, listen, page, previous, run, samples, score, verify_time)
from check_brief_s_join import db
from checkpoint_excerpt import plan


PITCHES = (55,54,53,56,57)


def engine(enabled):
    return command(True)+(["--s-cycle-rise"] if enabled else [])


def source(midi):
    data = json.loads(score(200))
    data["tracks"][1]["clips"][0]["notes"][13]["pitch"] = midi
    return encode(data)


def render(root):
    root.mkdir(parents=True)
    for enabled in (False,True):
        prior = None
        for midi in PITCHES:
            data = source(midi)
            if not enabled:
                (root/f"{midi}.ostf").write_bytes(data)
            dest = root/f"{midi}-{'revised' if enabled else 'base'}"
            reports = run(data,dest,engine(enabled),strict=True,mix=True,reuse=prior)
            modes = [r["mode"] for r in reports]
            assert modes == (["reused","partial"] if prior else ["full","full"])
            print(dest.name,modes,flush=True)
            prior = dest


def cycle_difference(x,n):
    return db(x[n:2*n])-db(x[:n])


def phase_probe(job,states):
    # Private DSP stress test only. Deliberately vary the oscillator phase
    # in memory, never export these synthetic checkpoints or use them for playback.
    start = states[26]["frame"]
    context = plan(job,states,start,start+720)
    event = context["phonemes"][0]
    assert event["symbol"]=="a" and event["startFrame"]==start
    context["phonemes"] = [event]
    context["pcm"]["frameCount"] = event["endFrame"]-start
    packed = base64.b64decode(context["resume"]["state"])
    midi = job["notes"][13]["midi"]
    n = round(48000/(440*2**((midi-69)/12)))
    rows = []
    for k in range(8):
        state = struct.pack("<d",k/8)+packed[8:]
        context["resume"] = dict(context["resume"],state=base64.b64encode(state).decode())
        # Render once without either envelope, then compare just the level changes.
        caps = dict(context["capabilities"],sVoicingEase=False,sCycleRise=False)
        result = continuous.render(context,caps,continuous.PROFILES["compact-unrounded"])
        raw = base64.b64decode(result["audio"])
        old,new = bytearray(raw),bytearray(raw)
        for buf,period in ((old,None),(new,n)):
            continuous._ease_s_voicing(buf,0,len(raw)//2,start-job["phonemes"][25]["startFrame"],period)
            assert buf[:2]==raw[:2] and buf[576:]==raw[576:]
        before,after = [cycle_difference(samples(buf),n) for buf in (old,new)]
        rows.append(dict(midi=midi,phase=k/8,before=before,after=after))
    return rows


def estimate(x,n):
    # Find the closest waveform repetition at 30–70 ms within ±10% of the note.
    def error(lag):
        return sum((x[k]-x[k+lag])**2 for k in range(1440,3360))
    return min(range(round(.9*n),round(1.1*n)+1),key=error)


def verify(root):
    rows,phases = [],[]
    for midi in PITCHES:
        data = source(midi)
        assert (root/f"{midi}.ostf").read_bytes() == data
        old,new = root/f"{midi}-base",root/f"{midi}-revised"
        assert previous(old,0)[1:] == previous(new,0)[1:]
        ref,x,first = previous(old,1)
        job,y,second = previous(new,1)
        assert {k for k in ref if ref[k]!=job[k]} == {"capabilities","requestId"}
        assert job["capabilities"]["sCycleRise"] and "-scyclerise/1" in job["capabilities"]["engineId"]
        assert first == second and job["notes"][13]["midi"] == midi
        _,start = verify_time(job,json.loads(data),1)
        pos = start-job["pcm"]["startFrame"]
        assert x[:2*(pos+1)]==y[:2*(pos+1)] and x[2*(pos+288):]==y[2*(pos+288):]
        a,b = samples(x)[pos:],samples(y)[pos:]
        n = round(48000/(440*2**((midi-69)/12)))
        measured = estimate(b,n)
        assert abs(measured-n)<=1 and estimate(a,n)==measured
        # The old envelope trimmed the second pulse. The headroom limit
        # is the untreated local peak, not the already attenuated version.
        context = plan(job,second,start,start+720)
        caps = dict(job["capabilities"],sVoicingEase=False,sCycleRise=False)
        original = continuous.render(context,caps,continuous.PROFILES["compact-unrounded"])
        untreated = samples(base64.b64decode(original["audio"]))
        peak = max(map(abs,b[:432]))
        assert peak <= max(map(abs,untreated[:432])) < 32767
        assert peak <= 10**(1/20)*max(map(abs,a[:432]))
        assert all(l*r>=0 for l,r in zip(a[:288],b[:288]))
        before,after = [cycle_difference(z,n) for z in (a,b)]
        short = [cycle_difference(z,144) for z in (a,b)]
        assert 0 < after < before and 0 < short[1] <= short[0]
        rows.append(dict(midi=midi,nominal=n,measured=measured,before=before,after=after,short=short))
        phases.extend(phase_probe(job,second))
        print(midi,round(before,3),round(after,3),short,flush=True)
        if midi in (53,57):
            full = continuous.render(job,job["capabilities"],continuous.PROFILES["compact-unrounded"])
            assert base64.b64decode(full["audio"])==y and full["checkpoints"]==second
            cuts = (start-144,start,start+96,start+n,start+576)
            pieces = [excerpt(new,1,l,r,engine(True))[0] for l,r in zip(cuts,cuts[1:])]
            assert b"".join(pieces)==y[2*(pos-144):2*(pos+576)]
    assert len(phases)==40 and all(0 < r["after"] < r["before"] for r in phases)
    (root/"cycles.json").write_bytes(encode(dict(scores=rows,syntheticPhases=phases)))
    trials = [(str(m),part) for m in PITCHES for part in ("lower","duet")]
    blind(root,secrets.randbits(63),cases=trials,reader=listen)
    page(root,trials,frames=41311)
    check_pack(root,trials,reader=listen,frames=41311)
    check_page(root,trials,frames=41311)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    render(root)
    verify(root)
