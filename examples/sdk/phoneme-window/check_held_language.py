"""Confirm one authored IPA choice across a three-note legato phrase."""
from pathlib import Path
from tempfile import TemporaryDirectory
from copy import deepcopy
import json
import sys
import subprocess
import struct
import wave

from check_bound_singer import cast, HOST
from check_language_offers import select
from xsampa_host import render
from check_melisma import pitch
import negotiate


def fixture():
    score = json.loads((HOST/"melisma.ostf").read_bytes())
    perf = score["tracks"][0]["clips"][0]["vocalPerformances"][0]
    for event in perf["phonemeEvents"]:
        event["alphabet"] = "xsampa"
    policy = json.loads((HOST/"melisma.json").read_bytes())
    # Split the first authored vowel. The new four-event partition has five sources.
    events = perf["phonemeEvents"]
    events[1]["duration"] = 480
    events.insert(2, dict(events[1], id="vowel.middle", start=480))
    row = policy["choices"][0]
    row["eventIds"].insert(2, "vowel.middle")
    row["sourceSymbols"].insert(2, "a")
    row["timing"]["sourceTicks"].insert(2, 1440)
    policy["choices"][0]["symbols"] = ["s", "ɑ"]
    opts = cast("extended")
    opts["default"].append("--legato")
    opts.update(ipa_choices=json.dumps(policy).encode(), pitch_plan=True)
    opts["language_policies"] = {
        v:dict(singerBinding=pin, ipaByLanguage={"ja":["s","a"]})
        for v,pin in opts["singer_bindings"].items()}
    return json.dumps(score, ensure_ascii=False).encode(), opts


def verify_reader(root):
    cmd = ["node",str(Path(__file__).with_name("read_held_language.mjs")),str(root)]
    phones = json.loads(subprocess.check_output(cmd))
    assert [p["startFrame"] for p in phones] == [21000,24000,60000,108000]
    assert not phones[0]["segments"]
    assert [p["segments"][0]["firstCents"] for p in phones[1:]] == [0,50,-25]
    audit = json.loads((root/"selected/notation.json").read_bytes())
    for key, bad in (("symbolIndex",0), ("sourceEventIds",["vowel.1"]),
                     ("resolvedNoteId","lead.0"), ("startFrame",60001),
                     ("requestedIPA","ɑ"), ("scorePitchSegments",[])):
        changed = deepcopy(audit)
        changed["eventLinks"]["voice.lead"][2][key] = bad
        result = subprocess.run(cmd+["--stdin"],input=json.dumps(changed).encode(),capture_output=True)
        assert result.returncode == 2, key
    print("Node pitch, allocation and six refusals PASS")


def compare(root):
    for label in ("original","selected"):
        with wave.open(str(root/label/"0.wav"),"rb") as f:
            samples = struct.unpack("<135480h",f.readframes(135480))
        rms = lambda x: (sum(v*v for v in x)/len(x))**.5
        for frame in (60000,108000):
            i = frame-21000
            left, right = rms(samples[i-480:i]), rms(samples[i:i+480])
            step = abs(samples[i]-samples[i-1])
            peak = max(abs(samples[j]-samples[j-1]) for j in range(i-480,i+480) if j != i)
            print(label,frame,round(left),round(right),step,peak)
            assert .5 < left/right < 2 and step <= peak
        gain = 2200/rms(samples)
        with wave.open(str(root/(label+"-matched.wav")),"wb") as f:
            f.setparams((1,2,48000,0,"NONE","NONE"))
            f.writeframes(struct.pack("<135480h",*(round(x*gain) for x in samples)))


def check(root):
    root.mkdir(exist_ok=True, parents=True)
    source, opts = fixture()
    (root/"source.ostf").write_bytes(source)
    try:
        render(source, root/"blocked", **opts)
    except negotiate.SingerLanguageError as exc:
        group, = exc.voices[0]["phonemeIssues"]
        assert group["alternatives"] == [["s", "a"]]
        assert [e["eventId"] for e in exc.issues] == ["held.0","held.1","held.2"]
        assert not (root/"blocked").exists()
        before = exc.notation["eventLinks"]["voice.lead"]
    else:
        raise AssertionError("language inventory ignored")
    selected = select([dict(voiceId="voice.lead", unitId="unit.sa",
                            selectionId=group["selectionId"], symbols=["s", "a"])])
    (root/"choice.json").write_bytes(opts["ipa_choices"])
    (root/"selection.json").write_bytes(selected)
    original = deepcopy(opts)
    original["language_policies"]["voice.lead"]["ipaByLanguage"]["ja"].append("ɑ")
    render(source, root/"original", **original)
    reports, audit = render(source, root/"selected", reuse=root/"original", apply_ipa=selected, **opts)
    print([r["mode"] for r in reports], flush=True)
    assert reports[1]["mode"] == "reused"
    after = audit["eventLinks"]["voice.lead"]
    assert [e["requestedIPA"] for e in before] == ["s","ɑ","ɑ","ɑ"]
    assert [e["requestedIPA"] for e in after] == ["s","a","a","a"]
    assert [dict(e,requestedIPA=None) for e in before] == [dict(e,requestedIPA=None) for e in after]
    assert [e["symbolIndex"] for e in after] == [0,1,1,1]
    assert all(len(e["sourceEventIds"]) == 5 and e["symbol"] is None for e in after)
    render(source, root/"fresh", apply_ipa=selected, **opts)
    for file in ("0.wav","1.wav","mix.wav"):
        assert (root/"selected"/file).read_bytes() == (root/"fresh"/file).read_bytes()
        same = (root/"selected"/file).read_bytes() == (root/"original"/file).read_bytes()
        assert same == (file == "1.wav")
    with wave.open(str(root/"selected/0.wav"),"rb") as stream:
        assert stream.getparams()[:4] == (1,2,48000,135480)
        samples = struct.unpack("<135480h",stream.readframes(135480))
    for start, midi, cents in [(24000,62,0),(60000,65,50),(108000,69,-25)]:
        hz = pitch(samples, start-21000+9000)
        print(start, hz, flush=True)
        assert abs(hz-440*2**((midi-69+cents/100)/12)) < .5
    verify_reader(root)
    compare(root)


if __name__ == "__main__":
    if len(sys.argv)>1:
        check(Path(sys.argv[1]).resolve())
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
