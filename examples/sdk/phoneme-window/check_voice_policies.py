"""Saved IPA edits -> offline host -> separate 48 kHz engine processes."""
import json
from pathlib import Path
import sys
import subprocess
from tempfile import TemporaryDirectory
import wave

from batch import record
from voice_policies import voice_policies

here = Path(__file__).resolve().parent
offline = here.parent/"offline-singing"
sys.path.insert(0,str(offline))
from negotiate import run, UnsupportedPhonemes

lead, lower = "voice.lead", "voice.lower"
base = json.loads((offline/"mixed.ostf").read_bytes())


def edit(uid, language, *symbols):
    return dict(unitId=uid, language=language, manual=dict(alphabet="ipa",symbols=list(symbols)))


edits = [edit("unit.sa","ja","s","a"), edit("unit.sa","ja","u"),
         edit("u.1","en","a"), edit("u.3","zh","i"), edit("u.4","fr","e"),
         edit("unit.sa","ja","s","o"), edit("unit.sa","ja","m","a")]
score, journal, _ = record(base, edits)
journal = json.loads(json.dumps(journal))
raw, policies = voice_policies(base, journal, {lead:[0],lower:[1,2,3,4]})
assert json.loads(raw) == score
assert json.loads(policies[lead])["choices"][0]["eventIds"] == ["s.lead","a.lead"]
assert json.loads(policies[lower])["choices"][0]["eventIds"] == ["a.lower"]
for selection in ({lower:[0]}, {lead:[1]}, {lead:[6]}, {lead:[0,0]}, {"other":[0]}):
    try:
        voice_policies(base,journal,selection)
    except ValueError:
        pass
    else:
        raise AssertionError(selection)


def command(singer):
    return [sys.executable,"-B",str(offline/"continuous.py"),"--singer",singer]


def check(root):
    root.mkdir(parents=True,exist_ok=True)
    paths = [root/name for name in ("base.ostf","edits.json","selection.json")]
    for path, obj in zip(paths, (base,journal,{lead:[0],lower:[1,2,3,4]}),strict=True):
        path.write_text(json.dumps(obj,ensure_ascii=False),"utf8")
    dest = root/"export"
    subprocess.run([sys.executable,"-B",here/"voice_policies.py",*paths,dest],check=True)
    assert (dest/"selected.ostf").read_bytes() == raw
    files = json.loads((dest/"voices.json").read_bytes())
    assert {v:(dest/name).read_bytes() for v,name in files.items()} == policies

    def take(name, singer, choices, prior=None):
        return run(raw,root/name,command(singer),routes={lower:command("compact")},
                   strict=True,mix=True,voice_choices=choices,reuse=root/prior if prior else None)

    try:
        take("blocked","extended",{lead:policies[lead]})
    except UnsupportedPhonemes as exc:
        assert exc.report["blockedVoiceCount"] == 1
        a,b = exc.report["voices"]
        assert not a["unsupported"] and b["voiceId"] == lower
        print("blocked",b["unsupported"],flush=True)
        assert [(e["eventId"],e["symbol"]) for e in b["unsupported"]] == [
            ("a.lower","ɯ"),("a.lower.1","ɑ"),("a.lower.3","y"),("a.lower.4","ɛ")]
        assert not (root/"blocked").exists()
    else:
        raise AssertionError("unsupported lower voice rendered")

    initial = take("initial","extended",policies)
    switched = take("switch","compact-wide",policies,"initial")
    fresh = take("fresh","compact-wide",policies)
    other, changes = voice_policies(base,journal,{lead:[0,4],lower:[1,2,3,4]})
    assert other == raw
    revised = take("revised","compact-wide",changes,"switch")
    take("revised-full","compact-wide",changes)
    for reports in (initial,switched,fresh,revised):
        print([r["mode"] for r in reports],flush=True)
    assert [r["mode"] for r in switched] == ["full","reused"]
    assert [r["mode"] for r in revised] == ["partial","reused"]
    assert revised[0]["resumedAt"] == 156000
    assert revised[0]["verifiedOverlapFrames"] == 46560
    assert revised[0]["pcmDifference"]["startFrame"] == 202574
    for i, symbols in enumerate((["s","a","ɑ","s","i","y","ɛ"],["u","a","i","i","e"])):
        jobs = [json.loads((root/name/f"{i}.request.json").read_bytes())
                for name in ("initial","switch","revised")]
        assert [p["symbol"] for p in jobs[1]["phonemes"]] == symbols
        assert [p["symbol"] for p in jobs[2]["phonemes"]] == symbols[:-1]+["e"]
        for job in jobs[1:]:
            for key in ("pcm","notes","pitchCurves","alignments","units"):
                assert jobs[0][key] == job[key]
            assert [dict(e,symbol="") for e in jobs[0]["phonemes"]] == [
                dict(e,symbol="") for e in job["phonemes"]]
        assert jobs[1]["phonemes"][0]["startFrame"] == (21000 if i==0 else 24000)
    for a,b in [("switch","fresh"),("revised","revised-full")]:
        for file in ("0.wav","1.wav","mix.wav"):
            assert (root/a/file).read_bytes() == (root/b/file).read_bytes()
    for name in ("switch","revised"):
        assert (root/name/"1.wav").read_bytes() == (root/"initial/1.wav").read_bytes()
    assert (root/"switch/0.wav").read_bytes() != (root/"initial/0.wav").read_bytes()
    assert (root/"revised/0.wav").read_bytes() != (root/"switch/0.wav").read_bytes()
    with wave.open(str(root/"switch/mix.wav")) as stream:
        assert (stream.getframerate(),stream.getnchannels(),stream.getnframes()) == (48000,1,231480)
        print(stream.getparams())


if __name__ == "__main__":
    if len(sys.argv)>1:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
