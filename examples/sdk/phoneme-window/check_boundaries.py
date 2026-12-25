"""A consonant across a tempo change, with a different lower-voice timeline."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import wave
from tempfile import TemporaryDirectory

from batch import record
from boundaries import adjust_boundaries
from voice_policies import voice_policies

here = Path(__file__).resolve().parent
offline = here.parent/"offline-singing"
sys.path.insert(0,str(offline))
from negotiate import run

base = json.loads((offline/"mixed.ostf").read_bytes())
base["timeline"]["tempoChanges"][1]["at"] = 2700
_, journal, _ = record(base,[dict(unitId="u.2",language="es",
                                  manual=dict(alphabet="ipa",symbols=["s","a"]))])
selection = {"voice.lead":[0]}
raw, policies = voice_policies(base,journal,selection)
move = dict(voiceId="voice.lead",left="a.lead.1",right="s.lead.2",fromTick=2760,toTick=2640)
changes = dict(version=1,sourceSha256=hashlib.sha256(raw).hexdigest(),moves=[move])
adjusted, report = adjust_boundaries(raw,changes)
assert report == [dict(voiceId="voice.lead",eventId="s.lead.2",fromTick=2760,toTick=2640,
                       fromFrame=70500,toFrame=66000)]
assert json.loads(raw)["tracks"][1] == json.loads(adjusted)["tracks"][1]
assert json.loads(raw)["lyrics"] == json.loads(adjusted)["lyrics"]
assert voice_policies(base,journal,selection)[0] == raw
for invalid in [dict(changes,sourceSha256="0"*64),dict(changes,moves=[move,move]),
                *(dict(changes,moves=[dict(move,**fields)]) for fields in [
                    dict(toTick=2880),dict(toTick=1920),dict(toTick=True),dict(fromTick=2761),
                    dict(left="a.lead"),dict(voiceId="voice.lower")])]:
    try:
        adjust_boundaries(raw,invalid)
    except ValueError:
        pass
    else:
        raise AssertionError(invalid)
next_move = dict(voiceId="voice.lead",left="s.lead.2",right="a.lead.2",fromTick=2880,toTick=2900)
assert adjust_boundaries(raw,dict(changes,moves=[move,next_move])) == adjust_boundaries(
    raw,dict(changes,moves=[next_move,move]))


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
    engine = [sys.executable,"-B",str(offline/"continuous.py"),"--singer"]
    def render(source, label, prior=None):
        return run(source,root/label,engine+["extended"],
                   routes={"voice.lower":engine+["compact-wide"]},voice_choices=policies,
                   strict=True,mix=True,reuse=root/prior if prior else None)
    render(raw,"before")
    rows = render(adjusted,"after","before")
    assert [r["mode"] for r in rows] == ["full","reused"]
    assert rows[0]["outputPcm"] == dict(startFrame=21000,frameCount=199980,
                                         rateHz=48000,channels=1,format="s16le")
    render(adjusted,"fresh")
    for file in ("0.wav","1.wav","mix.wav"):
        assert (root/"after"/file).read_bytes() == (root/"fresh"/file).read_bytes()
        assert ((root/"before"/file).read_bytes() == (root/"after"/file).read_bytes()) == (file=="1.wav")
    audio = []
    for name in ("before","after"):
        with wave.open(str(root/name/"0.wav")) as stream:
            assert stream.getnframes() == 199980
            audio.append(stream.readframes(199980))
    boundary = 2*(66000-21000)
    assert audio[0][:boundary] == audio[1][:boundary]
    assert audio[0][boundary:boundary+2] != audio[1][boundary:boundary+2]
    jobs = [json.loads((root/k/"0.request.json").read_bytes()) for k in ("before","after")]
    for job,start in zip(jobs,[70500,66000],strict=True):
        left,onset,vowel = job["phonemes"][2:5]
        assert left["endFrame"] == onset["startFrame"] == start
        assert onset["endFrame"] == vowel["startFrame"] == 76500
        assert onset["symbol"] == "s" and vowel["symbol"] == "a"
    print("PASS",report,jobs[1]["pcm"])


if __name__ == "__main__":
    if len(sys.argv)>1:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
