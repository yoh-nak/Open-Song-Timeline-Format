"""First and post-rest lead-ins with a pinned offline PCM origin."""
import hashlib
import math
import struct
import json
from pathlib import Path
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
base["timeline"]["tempoChanges"][1]["at"] = 2700
clip = base["tracks"][0]["clips"][0]
clip["notes"][1]["duration"] = 480
clip["vocalPerformances"][0]["phonemeEvents"][2]["duration"] = 480
_, journal, _ = record(base,[dict(unitId="u.2",language="es",
                                  manual=dict(alphabet="ipa",symbols=["s","a"]))])
selection = {"voice.lead":[0]}
raw, policies = voice_policies(base,journal,selection)
first = dict(voiceId="voice.lead",eventId="s.lead",fromTick=840,toTick=720)
rest = dict(voiceId="voice.lead",eventId="s.lead.2",fromTick=2760,toTick=2640)
changes = dict(version=2,sourceSha256=hashlib.sha256(raw).hexdigest(),startFrame=12000,
               moves=[first,rest])
adjusted, report = adjust_boundaries(raw,changes)
assert [(r["fromFrame"],r["toFrame"]) for r in report] == [(21000,18000),(70500,66000)]
shape = dict(startFrame=12000,frameCount=208500,rateHz=48000,channels=1,format="s16le")
assert all(r["pcm"] == shape for r in report)
assert adjust_boundaries(raw,dict(changes,moves=[rest,first])) == (adjusted,report)
assert json.loads(adjusted)["tracks"][1] == json.loads(raw)["tracks"][1]
assert json.loads(adjusted)["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][0]["start"] == -240
reverse = dict(changes,sourceSha256=hashlib.sha256(adjusted).hexdigest(),
               moves=[dict(m,fromTick=m["toTick"],toTick=m["fromTick"]) for m in [first,rest]])
assert adjust_boundaries(adjusted,reverse)[0] == raw
for invalid in [dict(changes,startFrame=18001),dict(changes,startFrame=None),
                dict(changes,startFrame=True),dict(changes,moves=[rest,rest]),
                dict(changes,moves=[first,dict(voiceId="voice.lead",left="s.lead",right="a.lead",
                                              fromTick=960,toTick=970)]),
                *(dict(changes,moves=[dict(rest,**fields)]) for fields in [
                    dict(toTick=2399),dict(toTick=2400),dict(toTick=2880),
                    dict(eventId="a.lead.2",fromTick=2880),dict(fromTick=2759),
                    dict(toTick=False),dict(voiceId="voice.lower")])]:
    try:
        adjust_boundaries(raw,invalid)
    except ValueError:
        pass
    else:
        raise AssertionError(invalid)


def check(root):
    root.mkdir(parents=True,exist_ok=True)
    paths = []
    for name,data in [("base.ostf",base),("edits.json",journal),("selection.json",selection),
                      ("moves.json",changes)]:
        path = root/name
        path.write_text(json.dumps(data,ensure_ascii=False),"utf8")
        paths.append(path)
    dest = root/"export"
    subprocess.run([sys.executable,"-B",here/"voice_policies.py",*paths[:3],dest,
                    "--boundaries",paths[3]],check=True)
    assert (dest/"selected.ostf").read_bytes() == adjusted
    assert json.loads((dest/"boundaries.json").read_bytes()) == report
    assert (dest/"0.choices.json").read_bytes() == policies["voice.lead"]
    command = [sys.executable,"-B",str(offline/"continuous.py"),"--singer"]
    def render(source, label, prior=None):
        return run(source,root/label,command+["extended"],
                   routes={"voice.lower":command+["compact-wide"]},voice_choices=policies,
                   strict=True,mix=True,start_frame=report[0]["pcm"]["startFrame"],
                   reuse=root/prior if prior else None)
    render(raw,"before")
    rows = render(adjusted,"after","before")
    assert [r["mode"] for r in rows] == ["full","reused"]
    render(adjusted,"fresh")
    for file in ("0.wav","1.wav","mix.wav"):
        assert (root/"after"/file).read_bytes() == (root/"fresh"/file).read_bytes()
        assert ((root/"before"/file).read_bytes() == (root/"after"/file).read_bytes()) == (file=="1.wav")
    for label,onsets in [("before",[21000,70500]),("after",[18000,66000])]:
        job = json.loads((root/label/"0.request.json").read_bytes())
        assert job["pcm"] == shape
        events = job["phonemes"]
        assert [events[i]["startFrame"] for i in (0,3)] == onsets
        assert [events[i]["startFrame"] for i in (1,4)] == [24000,76500]
        with wave.open(str(root/label/"0.wav")) as wav:
            assert wav.getnframes() == 208980
            data = wav.readframes(wav.getnframes())
        for onset in onsets:
            offset = 2*(onset-shape["startFrame"])
            assert not any(data[offset-960:offset])
            assert any(data[offset:offset+2])
        with wave.open(str(root/label/"mix.wav")) as wav:
            assert wav.getparams()[:4] == (1,2,48000,208980)
            samples = struct.unpack("<208980h",wav.readframes(208980))
        gain = 2400 / math.sqrt(sum(x*x for x in samples)/len(samples))
        matched = [round(x*gain) for x in samples]
        assert max(map(abs,matched)) <= 32767
        with wave.open(str(root/(label+"-matched.wav")),"wb") as wav:
            wav.setparams((1,2,48000,len(samples),"NONE","NONE"))
            wav.writeframes(struct.pack("<208980h",*matched))
    print("PASS",report)


if __name__ == "__main__":
    if len(sys.argv)>1:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
