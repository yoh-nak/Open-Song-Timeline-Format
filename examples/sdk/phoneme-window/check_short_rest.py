"""Move both sides of a short articulation gap across the old release."""
import hashlib
import json
import math
from pathlib import Path
import struct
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
clip["notes"][1]["duration"] = 840
clip["vocalPerformances"][0]["phonemeEvents"][2]["duration"] = 840
clip["vocalPerformances"][0]["phonemeEvents"][3].update(start=1840,duration=80)
base["timeline"]["tempoChanges"][1]["at"] = 2736
_, journal, _ = record(base,[dict(unitId="u.2",language="es",
                                  manual=dict(alphabet="ipa",symbols=["s","a"]))])
selection = {"voice.lead":[0]}
raw, policies = voice_policies(base,journal,selection)
release = dict(voiceId="voice.lead",releaseId="a.lead.1",fromTick=2760,toTick=2720)
pickup = dict(voiceId="voice.lead",eventId="s.lead.2",fromTick=2800,toTick=2752)
changes = dict(version=3,sourceSha256=hashlib.sha256(raw).hexdigest(),startFrame=12000,
               moves=[release,pickup])


def compare_moves():
    # Sum 16 ticks at 120 bpm and the remaining ticks at 60 bpm.
    for tick in (2721,2735,2736,2737,2752,2759,2760,2761):
        start = dict(pickup,toTick=tick)
        result, report = adjust_boundaries(raw,dict(changes,moves=[release,start]))
        assert adjust_boundaries(raw,dict(changes,moves=[start,release])) == (result,report)
        frames = 25*min(16,tick-2720)+50*max(0,tick-2736)
        assert report[0]["gapFrames"] == frames and report[1]["toFrame"] == 68000+frames
        reverse = dict(changes,sourceSha256=hashlib.sha256(result).hexdigest(),
                       moves=[dict(m,fromTick=m["toTick"],toTick=m["fromTick"]) for m in (start,release)])
        assert adjust_boundaries(result,reverse)[0] == raw
    for rows in ([pickup],[release,dict(pickup,toTick=2720)],[dict(pickup,toTick=2719),release]):
        try:
            adjust_boundaries(raw,dict(changes,moves=rows))
        except ValueError:
            pass
        else:
            raise AssertionError(rows)


def samples(path):
    with wave.open(str(path)) as stream:
        assert stream.getparams()[:4] == (1,2,48000,208080)
        return struct.unpack("<208080h",stream.readframes(208080))


def rms(values):
    return math.sqrt(sum(x*x for x in values)/len(values))


def check(root):
    compare_moves()
    root.mkdir(parents=True,exist_ok=True)
    adjusted, report = adjust_boundaries(raw,changes)
    for name,data in [("base.ostf",base),("edits.json",journal),("selection.json",selection),
                      ("moves.json",changes),("boundaries.json",report)]:
        (root/name).write_bytes(json.dumps(data,ensure_ascii=False,separators=(",",":")).encode())
    (root/"selected.ostf").write_bytes(adjusted)
    engine = [sys.executable,"-B",str(offline/"continuous.py"),"--singer"]
    flags = ["--glottal","--phrase-dynamics","--soft-ending","--breath-release",
             "--gradual-release","--breath-tail","--early-breath-tail","--rest-dynamics"]
    def render(label, extra, prior=None):
        return run(adjusted,root/label,engine+["extended"]+flags+extra,
                   routes={"voice.lower":engine+["compact-wide"]},voice_choices=policies,
                   strict=True,mix=True,start_frame=12000,reuse=root/prior if prior else None)
    render("before",[])
    options = ["--short-rest","--brief-gap-release"]
    rows = render("after",options,"before")
    assert [r["mode"] for r in rows] == ["full","reused"]
    render("fresh",options)
    for name in ("0.wav","1.wav","mix.wav"):
        assert (root/"after"/name).read_bytes() == (root/"fresh"/name).read_bytes()
        assert ((root/"before"/name).read_bytes() == (root/"after"/name).read_bytes()) == (name=="1.wav")
    end = 68000-12000
    durations = []
    for label in ("before","after"):
        data = samples(root/label/"0.wav")
        steady = rms(data[end-7200:end-4800])
        job = json.loads((root/label/"0.request.json").read_bytes())
        vowel,onset,target = job["phonemes"][2:5]
        assert (vowel["endFrame"],onset["startFrame"],target["startFrame"]) == (68000,69200,75600)
        assert onset["endFrame"] == target["startFrame"] and onset["symbol"] == "s"
        assert data[end+1200] and not any(data[end:end+1200])
        # Count contiguous 5 ms bins below -6 dB back from the release.
        quiet = 0
        for i in range(1,21):
            level = rms(data[end-i*240:end-(i-1)*240])
            if level >= steady * 10**(-6/20):
                break
            quiet += 5
        durations.append(quiet)
        print(label,quiet,"ms below -6 dB, 1200 silent frames",flush=True)
        mix = samples(root/label/"mix.wav")
        gain = 2400/rms(mix)
        matched = [round(v*gain) for v in mix]
        assert max(map(abs,matched)) < 32768
        with wave.open(str(root/(label+"-matched.wav")),"wb") as wav:
            wav.setparams((1,2,48000,len(matched),"NONE","NONE"))
            wav.writeframes(struct.pack("<208080h",*matched))
    # Restoring the phrase swell moves the 20-15 ms bin from -5.969 to -6.058 dB.
    assert durations == [20,10]


if __name__ == "__main__":
    if len(sys.argv)>1:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
