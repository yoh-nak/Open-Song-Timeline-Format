from pathlib import Path
import sys, json, math, base64, subprocess
from check_air_valley import HOST, events, render, samples, rms, preview, transcribe
from reuse import previous
from continuous import PROFILES, render as synth
from check_stop_ending import suffix


def source(gap=0):
    score=json.loads((HOST/"mixed.ostf").read_bytes())
    lead=events(score)
    lead[0].update(symbol="ɸ",start=-40,duration=40)
    lead[2].update(duration=940-gap)
    lead[3].update(symbol="ɸ",start=1900,duration=20)
    xs,issues=transcribe(score,[u["id"] for u in score["lyrics"]["units"]],"ipa","xsampa")
    assert not issues
    return json.dumps(xs).encode()


def level(x):
    return round(20*math.log10(max(1,rms(x))),2)


def check(root):
    cmd=[sys.executable,"-B",str(HOST/"continuous.py"),"--singer"]
    bad=subprocess.run(cmd[:-1]+["--lip-join"],input=b"",capture_output=True)
    assert bad.returncode==2 and b"--lip-join requires" in bad.stderr
    routes={"voice.lower":cmd+["extended"]}
    opts="--glottal --bilabial --brief-lip --phrase-dynamics --vowel-entry --rest-entry --phrase-air".split()
    for singer in ("extended","compact-wide"):
        before=root/(singer+"-base")
        base=cmd+[singer]+opts
        render(source(),before,base,routes)
        after=root/singer
        trial=base+["--lip-join"]
        reports,_=render(source(),after,trial,routes,reuse=before)
        assert [r["mode"] for r in reports]==["full","reused"]
        job,pcm,states=previous(after,0)
        edge=job["phonemes"][3]["startFrame"]-job["pcm"]["startFrame"]
        assert edge==84000 and states[3]["frame"]==107000
        x,y=samples(before),samples(after)
        assert x[:edge-288]==y[:edge-288] and x[edge+288:]==y[edge+288:]
        assert max(map(abs,y))<32767
        for part in (slice(edge-96,edge),slice(edge,edge+96)):
            assert 2<level(y[part])-level(x[part])<11
        for label,track in (("before",x),("after",y)):
            preview(root/(singer+"-"+label+".wav"),track)
            print(singer,label,[level(track[i:i+96]) for i in range(edge-288,edge+288,96)],flush=True)
        caps=job["capabilities"]
        def audio(part,config):
            return base64.b64decode(synth(part,config,PROFILES[singer])["audio"])
        assert audio(suffix(job,states[3],3),caps)==pcm[2*edge:]
        # The reset on even one silent frame must discard the vowel marker.
        old=previous(before,0)[0]["capabilities"]
        for gap in (1,48,960):
            phones=job["phonemes"].copy()
            phones[2]=dict(phones[2],endFrame=107000-gap)
            part=dict(job,phonemes=phones)
            assert audio(part,caps)==audio(part,old)
        print("suffix and gaps PASS",flush=True)
    edited=json.loads(source())
    events(edited)[4]["symbol"]="a"
    data=json.dumps(edited).encode()
    reports,_=render(data,root/"partial",trial,routes,reuse=after)
    assert [r["mode"] for r in reports]==["partial","reused"]
    render(data,root/"fresh",trial,routes)
    assert previous(root/"partial",0)==previous(root/"fresh",0)
    assert (root/"partial/mix.wav").read_bytes()==(root/"fresh/mix.wav").read_bytes()
    print("partial PASS",flush=True)


if __name__=="__main__":
    check(Path(sys.argv[1]).resolve())
