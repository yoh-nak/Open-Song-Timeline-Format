"""Saved vowel cutoff and rendered air before a rest. All frame positions are absolute."""
import hashlib
import json
import math
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave

from batch import record
from boundaries import adjust_boundaries
from voice_policies import voice_policies

here = Path(__file__).resolve().parent
offline = here.parent/"offline-singing"
sys.path.insert(0,str(offline))
from negotiate import run

base = json.loads((offline/"mixed.ostf").read_bytes())
clip = base["tracks"][0]["clips"][0]
clip["notes"][1]["duration"] = 720
clip["vocalPerformances"][0]["phonemeEvents"][2]["duration"] = 720
_, journal, _ = record(base,[dict(unitId="u.2",language="es",
                                  manual=dict(alphabet="ipa",symbols=["s","a"]))])
selection = {"voice.lead":[0]}
raw, policies = voice_policies(base,journal,selection)
release = dict(voiceId="voice.lead",releaseId="a.lead.1",fromTick=2640,toTick=2520)
pickup = dict(voiceId="voice.lead",eventId="s.lead.2",fromTick=2760,toTick=2700)
moves = dict(version=3,sourceSha256=hashlib.sha256(raw).hexdigest(),startFrame=12000,
             moves=[release,pickup])
adjusted, report = adjust_boundaries(raw,moves)
assert report[0]["fromFrame"] == 96000 and report[0]["toFrame"] == 90000
assert report[0]["gapTicks"] == 180 and report[0]["gapFrames"] == 9000
assert report[1]["toFrame"] == 99000
assert adjust_boundaries(raw,dict(moves,moves=[pickup,release])) == (adjusted,report)
assert json.loads(raw)["tracks"][1] == json.loads(adjusted)["tracks"][1]
reverse = dict(moves,sourceSha256=hashlib.sha256(adjusted).hexdigest(),
               moves=[dict(m,fromTick=m["toTick"],toTick=m["fromTick"]) for m in moves["moves"]])
assert adjust_boundaries(adjusted,reverse)[0] == raw
for invalid in [dict(moves,version=2),dict(moves,moves=[release,release]),
                *(dict(moves,moves=[dict(release,**fields)]) for fields in [
                    dict(toTick=2641),dict(toTick=1920),dict(toTick=True),dict(fromTick=2620),
                    dict(releaseId="s.lead"),dict(voiceId="voice.lower")])]:
    try:
        adjust_boundaries(raw,invalid)
    except ValueError:
        pass
    else:
        raise AssertionError(invalid)


def samples(path):
    with wave.open(str(path)) as stream:
        assert stream.getparams()[:4] == (1,2,48000,240480)
        return struct.unpack("<240480h",stream.readframes(240480))


def rms(values):
    return math.sqrt(sum(x*x for x in values)/len(values))


def check(root):
    root.mkdir(parents=True,exist_ok=True)
    paths = []
    for name,data in [("base.ostf",base),("edits.json",journal),("selection.json",selection),
                      ("moves.json",moves)]:
        path = root/name
        path.write_text(json.dumps(data,ensure_ascii=False),"utf8")
        paths.append(path)
    dest = root/"export"
    subprocess.run([sys.executable,"-B",here/"voice_policies.py",*paths[:3],dest,
                    "--boundaries",paths[3]],check=True)
    assert (dest/"selected.ostf").read_bytes() == adjusted
    assert json.loads((dest/"boundaries.json").read_bytes()) == report
    engine = [sys.executable,"-B",str(offline/"continuous.py"),"--singer"]
    flags = ["--glottal","--phrase-dynamics","--soft-ending","--breath-release",
             "--gradual-release","--breath-tail"]
    def render(source,label,early,prior=None):
        cmd = engine+["extended"]+flags+(["--early-breath-tail"] if early else [])
        return run(source,root/label,cmd,routes={"voice.lower":engine+["compact-wide"]},
                   voice_choices=policies,strict=True,mix=True,start_frame=12000,
                   reuse=root/prior if prior else None)
    render(adjusted,"before",False)
    rows = render(adjusted,"after",True,"before")
    assert [r["mode"] for r in rows] == ["full","reused"]
    render(adjusted,"fresh",True)
    for name in ("0.wav","1.wav","mix.wav"):
        assert (root/"fresh"/name).read_bytes() == (root/"after"/name).read_bytes()
        assert ((root/"before"/name).read_bytes() == (root/"after"/name).read_bytes()) == (name=="1.wav")
    jobs = [json.loads((root/name/"0.request.json").read_bytes()) for name in ("before","after")]
    assert jobs[0]["requestId"] != jobs[1]["requestId"]
    assert all(jobs[0][k] == jobs[1][k] for k in ("pcm","notes","phonemes","tempos","pitchCurves"))
    assert jobs[1]["capabilities"]["earlyBreathTail"]
    assert not jobs[0]["capabilities"].get("earlyBreathTail")
    # Normal note-end releases must be unchanged even with the option on.
    render(raw,"aligned",False)
    render(raw,"aligned-on",True,"aligned")
    assert (root/"aligned/0.wav").read_bytes() == (root/"aligned-on/0.wav").read_bytes()
    a,b = [samples(root/name/"0.wav") for name in ("before","after")]
    end = 90000-12000
    delta = [i+12000 for i,(x,y) in enumerate(zip(a,b)) if x!=y]
    assert delta and 90000-2880 <= delta[0] <= delta[-1] < 90000
    for data in (a,b):
        assert not any(data[end:end+9000]) and any(data[end+9000:end+9100])
    assert rms(b[end-1920:end]) < rms(a[end-1920:end])
    for label in ("before","after"):
        mix = samples(root/label/"mix.wav")
        gain = 2400/rms(mix)
        matched = [round(v*gain) for v in mix]
        assert max(map(abs,matched)) < 32768
        with wave.open(str(root/(label+"-matched.wav")),"wb") as wav:
            wav.setparams((1,2,48000,len(matched),"NONE","NONE"))
            wav.writeframes(struct.pack("<240480h",*matched))
    print("difference",delta[:1],delta[-1:],len(delta),"gap",max(map(abs,b[end:end+9000])))
    print("levels",[(ms,round(20*math.log10(rms(b[end-ms*48:end])/rms(a[end-ms*48:end])),3))
                    for ms in (60,40,20,10)])


if __name__ == "__main__":
    if len(sys.argv)>1:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
