"""Host-selected singer profiles with a simultaneous pitch and shared boundary edit."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

from check_pitch_pickup_edit import HOST, previous, render
import negotiate

# Pin reviewed profiles independently of the capabilities response for this session.
PINS = {
    "extended": "ca44c7be0f98f5e976bee2d0634bf1cc36b5cefedc0f874b605520853c507ba5",
    "compact-wide": "aa9a57a13a591f61721fcfebd46b63ff3e79673185d0143278dd56cd868c7769",
    "compact": "7b1127a43cb837cbee66f3b3ddfaec0e7062d03e45b661e01013f5e83190ba62",
}


def cast(lead, lower="extended"):
    selected = {"voice.lead": lead, "voice.lower": lower}
    cmd = [sys.executable,"-B",str(HOST/"continuous.py"),"--glottal",
           "--shared-boundary-resume","--singer-binding","--singer"]
    pins = {v:dict(format="offline-singer/1",singer=dict(id=n,version="1",sha256=PINS[n]),
                   model=None,voicebank=None) for v,n in selected.items()}
    return dict(default=cmd+[lead],routes={"voice.lower":cmd+[lower]},singer_bindings=pins)


def fixture():
    doc = json.loads((HOST/"mixed.ostf").read_bytes())
    for track in doc["tracks"]:
        for e in track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]:
            if e["symbol"] in ("ɯ","ɑ","ɛ"):
                e.update(alphabet="xsampa",symbol={"ɯ":"M","ɑ":"A","ɛ":"E"}[e["symbol"]])
    perf = doc["tracks"][0]["clips"][0]["vocalPerformances"][0]
    curve = dict(id="lead.bend2",targetNoteId="lead.2",unit="cents",interpolation="linear",
                 points=[dict(at=1920,value=0),dict(at=2400,value=45)])
    perf["pitchCurves"].append(curve)
    source = json.dumps(doc,ensure_ascii=False).encode()
    pin = sha256(source).hexdigest()
    edges = dict(version=2,sourceSha256=pin,startFrame=12000,moves=[
        dict(voiceId="voice.lead",left="s.lead.2",right="a.lead.2",fromTick=2880,toTick=2904)])
    edit = dict(version=1,sourceSha256=pin,clipId="clip.lead",voiceId="voice.lead",
                noteId="lead.2",curveId="lead.bend2",at=1920,expectedCents=0,cents=-35)
    return source, dict(boundaries=edges,pitch_edit=edit)


def takes(root):
    source,changes = fixture()
    def take(label,name,prior=None,edit=False):
        options = cast(name)
        reports,audit = render(source,root/label,**options,**(changes if edit else {}),
                               reuse=root/prior if prior else None,start_frame=12000,pitch_plan=True)
        assert audit["singerBindings"] == options["singer_bindings"]
        assert len(audit["conversions"]) == 6
        assert audit == json.loads((root/label/"notation.json").read_bytes())
        modes = [r["mode"] for r in reports]
        print(label,modes,flush=True)
        return modes
    assert take("original","extended") == ["full","full"]
    assert take("joint","compact-wide","original",True) == ["full","reused"]
    assert take("fresh","compact-wide",edit=True) == ["full","full"]
    assert take("restore-time","compact-wide","joint") == ["partial","reused"]
    assert take("restore-singer","extended","restore-time") == ["full","reused"]


def reject(root):
    source,changes = fixture()
    dest = root/"rejected"
    for problem in ("missing-voice","extra-voice","version","id","sha256","bad-hash",
                    "model","voicebank","missing-capability","wrong-route","unknown-format"):
        opts = cast("compact-wide")
        pins = opts["singer_bindings"]
        item = pins["voice.lower"]
        if problem == "missing-voice":
            del pins["voice.lower"]
        elif problem == "extra-voice":
            pins["unknown"] = item
        elif problem in ("model","voicebank"):
            item[problem] = dict(id="absent",version="2",sha256="1"*64)
        elif problem == "missing-capability":
            opts["routes"]["voice.lower"].remove("--singer-binding")
        elif problem == "wrong-route":
            opts["routes"]["voice.lower"] = opts["default"]
        elif problem == "unknown-format":
            item["format"] = "offline-singer/2"
        elif problem == "bad-hash":
            item["singer"]["sha256"] = "invalid"
        else:
            item["singer"][problem] = "0"*64 if problem == "sha256" else "stale"
        with patch("negotiate.exchange",wraps=negotiate.exchange) as calls:
            try:
                render(source,dest,**opts,**changes,reuse=root/"joint")
            except negotiate.SingerBindingError as exc:
                code = {"missing-voice":"singer-voice-set-mismatch","extra-voice":"singer-voice-set-mismatch",
                        "bad-hash":"invalid-singer-identity","missing-capability":"incompatible-singer-binding",
                        "unknown-format":"invalid-singer-binding"}.get(problem,"singer-identity-mismatch")
                voice = None if problem in ("missing-voice","extra-voice") else "voice.lower"
                component = problem if problem in ("model","voicebank") else "singer"
                assert exc.report == dict(code=code,voiceId=voice,component=component)
            else:
                raise AssertionError(problem)
            assert all(c.args[1]["operation"] == "capabilities" for c in calls.call_args_list)
            assert not dest.exists()
    try:
        render(source,dest,**cast("compact"),**changes,reuse=root/"joint")
    except negotiate.UnsupportedPhonemes as exc:
        assert exc.report["blockedVoiceCount"] == 1
        assert exc.notation["singerBindings"] == cast("compact")["singer_bindings"]
        assert [r["ipa"] for r in exc.notation["diagnostics"]] == ["ɯ","ɑ","y","ɛ"]
    else:
        raise AssertionError("unsupported phones must not be silently replaced")
    assert not dest.exists()
    print("11 invalid bindings and unsupported phones blocked",flush=True)


def compare(root):
    from ostf_sdk._singing_checkpoints import _resume
    from ostf_sdk._singing_transport import _prepare
    for i in (0,1):
        switched = previous(root/"joint",i)
        initial = previous(root/"original",i)
        assert switched == previous(root/"fresh",i)
        assert initial == previous(root/"restore-singer",i)
        assert (initial[1] == switched[1]) == (i == 1)
        assert (initial[2] == switched[2]) == (i == 1)
        assert initial[0]["pcm"] == switched[0]["pcm"]
        for take in ("original","joint","fresh","restore-time","restore-singer"):
            folder = root/take
            job,pcm,states = previous(folder,i)
            report = json.loads((folder/f"{i}.report.json").read_bytes())
            binding = job["capabilities"]["singerBinding"]
            assert report["singerBinding"] == binding
            assert report["outputPcm"] == dict(startFrame=12000,frameCount=240480,
                                                rateHz=48000,channels=1,format="s16le")
            if i == 1:
                assert (pcm,states) == initial[1:]
        # Even an unchanged engine ID and state format cannot authorize a changed dependency.
        for field in ("singer","voicebank","model"):
            job,_,states = initial
            caps = deepcopy(job["capabilities"])
            caps["singerBinding"][field] = dict(id="revised",version="2",sha256="2"*64)
            assert _resume(job,_prepare(job,caps),states) is None
    for a,b in (("joint","fresh"),("original","restore-singer")):
        for file in ("0.wav","1.wav","mix.wav"):
            assert (root/a/file).read_bytes() == (root/b/file).read_bytes()
    for name in ("joint","fresh"):
        audit = json.loads((root/name/"notation.json").read_bytes())
        assert audit["pitchEdit"]["pointFrame"] == 108000
        assert audit["boundaryMoves"][0]["toFrame"] == 109200
    print("two stem pairs, states, placement, mix and three cache guards matched",flush=True)


def matched(root):
    """Compare lead singers with identical controls, excluding the joint edit."""
    import struct
    import wave
    from check_nasal_legato import rms

    before,a,_ = previous(root/"original",0)
    after,b,_ = previous(root/"restore-time",0)
    for key in ("phonemes","pitchCurves","units","notes","pcm"):
        assert before[key] == after[key]
    assert a != b
    for name,pcm in (("extended",a),("compact-wide",b)):
        signal = struct.unpack(f"<{len(pcm)//2}h",pcm)
        gain = 2200/rms(signal)
        with wave.open(str(root/(name+"-matched.wav")),"wb") as stream:
            stream.setparams((1,2,48000,0,"NONE","NONE"))
            stream.writeframes(struct.pack(f"<{len(signal)}h",*(round(x*gain) for x in signal)))


def verify_restored_controls(root):
    source,_ = fixture()
    selection = cast("compact-wide")
    plans,audit = render(source,root/"inspect",**selection,start_frame=12000,inspect_only=True)
    assert not (root/"inspect").exists() and audit["singerBindings"] == selection["singer_bindings"]
    assert all(p["singerBinding"] == audit["singerBindings"][p["voiceId"]] for p in plans)
    render(source,root/"fresh-time",**selection,start_frame=12000,pitch_plan=True)
    for i in (0,1):
        assert previous(root/"restore-time",i) == previous(root/"fresh-time",i)
    assert (root/"restore-time/mix.wav").read_bytes() == (root/"fresh-time/mix.wav").read_bytes()
    print("preflight and restored-control mix matched",flush=True)


def check(root):
    takes(root)
    compare(root)
    matched(root)
    verify_restored_controls(root)
    reject(root)


if __name__ == "__main__":
    if len(sys.argv)==2:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
