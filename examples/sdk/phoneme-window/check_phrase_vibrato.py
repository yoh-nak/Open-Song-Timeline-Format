"""Compare one held Japanese vowel with three connected pitch bends."""
import json
import math
import base64
import sys
from pathlib import Path
from check_rest_resize import HOST
from check_curve_join import score, encode, run, JOIN, BASE, POLICY, EXTENDED, COMPACT, previous
from host_vibrato import overlay_phrase_vibrato, overlay_vibrato


def example(mode):
    single = mode=="single"
    song = json.loads(score((64,65,64),single=single))
    clip = song["tracks"][0]["clips"][0]
    perf = clip["vocalPerformances"][0]
    bends = perf["pitchCurves"] = []
    for i,note in enumerate(clip["notes"]):
        knots = range(4) if single else (i,i+1)
        pts = [dict(at=960*j,value=(6380,6450,6450,6400)[j]-100*note["pitch"]) for j in knots]
        bends.append(dict(id=f"bend.{i}",targetNoteId=note["id"],unit="cents",
                          interpolation="linear",points=pts))
    opts = dict(rate_hz=5.25,depth_cents=32)
    if mode=="joined":
        perf["pitchCurves"] = overlay_phrase_vibrato(song,clip,[b["id"] for b in bends],**opts)
    elif mode in ("single","reset"):
        perf["pitchCurves"] = [overlay_vibrato(song,clip,n,b["id"],**opts)
                               for n,b in zip(clip["notes"],bends)]
    return song


def render(root):
    root.mkdir(parents=True)
    policy = json.loads(POLICY)
    policy["choices"][0].update(sourceSymbols=["m","i","i","i"],symbols=["m","i"])
    for mode in ("joined","single","reset"):
        data = encode(example(mode))
        (root/(mode+".ostf")).write_bytes(data)
        for name,cmd in (("extended",EXTENDED),("compact",COMPACT)):
            run(data,root/(name+"-"+mode),EXTENDED+BASE,routes={"voice.lead":cmd+JOIN},
                strict=True,mix=True,ipa_choices=None if mode=="single" else encode(policy))
            print(name,mode,flush=True)

def at_edge(x, center):
    # Estimate pitch over 25 ms around E4 and compare adjoining 20 ms RMS levels.
    def error(lag):
        start = center-500-lag//2
        return sum((x[i]-x[i+lag])**2 for i in range(start,start+1000))
    lag = min(range(130,157),key=error)
    a,b,c = map(error,(lag-1,lag,lag+1))
    lag += .5*(a-c)/(a-2*b+c)
    power = lambda block: sum(v*v for v in block)
    change = 10*math.log10(power(x[center:center+960])/power(x[center-960:center]))
    return 1200*math.log2(48000/lag/(440*2**(-5/12))), change


def verify(root):
    from continuous import PROFILES, render as synth
    from check_palatal_flow import compare, samples
    for name in ("extended","compact"):
        joined, single, reset = [root/(name+"-"+mode) for mode in ("joined","single","reset")]
        job,pcm,states = previous(joined,0)
        assert pcm==previous(single,0)[1] and pcm!=previous(reset,0)[1]
        assert (joined/"mix.wav").read_bytes()==(single/"mix.wav").read_bytes()
        assert previous(joined,1)[1]==previous(reset,1)[1]
        pair = [samples(previous(folder,0)[1]) for folder in (reset,joined)]
        compare(root/(name+"-ab.wav"),pair)
        for i,boundary in enumerate((60000,108000),2):
            split = boundary-job["pcm"]["startFrame"]
            left,right = job["pitchCurves"][i-2:i]
            target = 50+32*math.sin(math.tau*5.25*((boundary-24000)/48000-.1))
            for k,pt in ((i-2,left["points"][-1]),(i-1,right["points"][0])):
                assert pt["frame"]==boundary
                assert abs((job["notes"][k]["midi"]-64)*100+pt["value"]-target)<.000006
            old,new = [at_edge(x,split) for x in pair]
            print(name,boundary,target,old,new,flush=True)
            assert abs(new[0]-target)<2 and abs(new[1])<.5 and abs(old[0]-50)<2
            shape = dict(job["pcm"],startFrame=boundary,frameCount=job["pcm"]["frameCount"]-split)
            answer = synth(dict(job,resume=states[i],pcm=shape,phonemes=job["phonemes"][i:]),
                           job["capabilities"],PROFILES[name])
            assert base64.b64decode(answer["audio"])==pcm[2*split:]
            assert answer["checkpoints"]==states[i:]


def guards():
    from copy import deepcopy
    for case in ("rest","overlap","jump","duplicate","performance","order","depth","neutral"):
        song = example("dry")
        clip = song["tracks"][0]["clips"][0]
        perf = clip["vocalPerformances"][0]
        curves = perf["pitchCurves"]
        ids = [c["id"] for c in curves]
        if case in ("rest","overlap"):
            delta = 1 if case=="rest" else -1
            clip["notes"][1]["start"] += delta
            for point in curves[1]["points"]:
                point["at"] += delta
        if case=="jump":
            curves[1]["points"][0]["value"] += .1
        if case=="duplicate":
            ids[1] = ids[0]
        if case=="order":
            ids.reverse()
        if case=="performance":
            clip["vocalPerformances"].append(dict(pitchCurves=[curves.pop()]))
        before = deepcopy(song)
        try:
            result = overlay_phrase_vibrato(song,clip,ids,rate_hz=5.25,
                                             depth_cents={"depth":95,"neutral":0}.get(case,32))
        except ValueError:
            assert case!="neutral"
        else:
            assert case=="neutral" and result==curves
            result[1]["points"][0]["value"] = 0
        assert song==before


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    guards()
    render(folder)
    verify(folder)
