"""Local file selection, receiver checks and singer-sensitive incremental synthesis."""
from hashlib import sha256
import json
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave

from check_bound_singer import HOST, cast, fixture, previous, render
from check_nasal_legato import rms
from bank_route import bank_route
from formant_bank import load_bank

BANK = HOST/"alto.formants.json"
PIN = "9275b52f22885dc53b7fe26a5848003f8ccfdb1a2401e81a26036a2ebd646ad1"
TABLE = "5db0346feb0688c12825b16ef7757e7809764e91e41c1f13b71a546fcd2ae7b9"


def selection(path=BANK,pin=PIN):
    options = cast("extended")
    cmd,identity = bank_route(path,pin)
    options["default"] = cmd
    options["singer_bindings"]["voice.lead"] = identity
    return options


def revised():
    # Keep both IDs, versions and inventory unchanged. Only the /i/ table differs.
    return BANK.read_bytes().replace(b"[280, 2220, 3030]",b"[340, 2490, 3310]")


def generate(root):
    raw,edits = fixture()
    root.mkdir(exist_ok=True,parents=True)
    changed = root/"alternate.json"
    changed.open("xb").write(revised())
    first = selection()
    second = selection(changed,sha256(revised()).hexdigest())
    def take(label,options,prior=None,edit=False):
        reports,audit = render(raw,root/label,**options,**(edits if edit else {}),
                               start_frame=12000,reuse=root/prior if prior else None,pitch_plan=True)
        assert audit["singerBindings"] == options["singer_bindings"]
        modes = [r["mode"] for r in reports]
        print(label,modes,flush=True)
        return modes
    assert take("base",first) == ["full","full"]
    assert take("switch",second,"base") == ["full","reused"]
    assert take("edited",second,"switch",True) == ["partial","reused"]
    assert take("fresh",second,edit=True) == ["full","full"]
    assert take("restored",first,"edited") == ["full","reused"]


def guards(root):
    from unittest.mock import patch
    import negotiate
    data = BANK.read_bytes()
    assert sha256(data).hexdigest() == PIN
    assert load_bank(BANK,PIN)[1]["singer"]["sha256"] == TABLE
    with TemporaryDirectory() as tmp:
        path = Path(tmp)/"bank.json"
        path.write_bytes(data)
        opts = selection(path,PIN)
        cmd = opts["default"]
        job,_,_ = previous(root/"base",0)
        def reject(command,message,reason):
            response = subprocess.run(command,input=json.dumps(message).encode(),capture_output=True,
                                      timeout=30)
            assert response.returncode == 2 and reason in response.stderr and not response.stdout
        # Use the original receipt after capability discovery. The receiver
        # must verify the bytes again before emitting even one frame.
        path.write_bytes(revised())
        reject(cmd,job,b"voicebank digest mismatch")
        missing = cmd.copy()
        missing[missing.index("--voicebank")+1] = str(Path(tmp)/"missing.json")
        reject(missing,job,b"voicebank unavailable")
        for file in (path,Path(tmp)/"missing.json"):
            try:
                bank_route(file,PIN)
            except ValueError:
                pass
            else:
                raise AssertionError("host accepted missing or stale bank")
        # The host's independent expected binding also protects the reuse path
        # if a new valid bank was routed in place of the registered one.
        changed = selection(path,sha256(revised()).hexdigest())
        opts["default"] = changed["default"]
        dest = Path(tmp)/"denied"
        with patch("negotiate.exchange",wraps=negotiate.exchange) as calls:
            try:
                render(fixture()[0],dest,**opts,reuse=root/"base",start_frame=12000)
            except negotiate.SingerBindingError as exc:
                assert exc.report["code"] == "singer-identity-mismatch"
            else:
                raise AssertionError("stale selection reused")
            assert not dest.exists() and all(c.args[1]["operation"]=="capabilities"
                                             for c in calls.call_args_list)
        # Keep the original identity labels and an available full cache.
        # Each omitted vowel must be reported even on a mid-song request.
        for omitted in ("ɯ","ɑ","y","ɛ","ɯɑyɛ"):
            reduced = json.loads(data)
            for symbol in omitted:
                del reduced["vowelsHz"][symbol]
            raw = json.dumps(reduced).encode()
            path.write_bytes(raw)
            limited = selection(path,sha256(raw).hexdigest())
            with patch("negotiate.exchange",wraps=negotiate.exchange) as calls:
                try:
                    render(fixture()[0],dest,**limited,reuse=root/"base",start_frame=12000)
                except negotiate.UnsupportedPhonemes as exc:
                    assert exc.report["blockedVoiceCount"] == 1
                    assert exc.report["unsupportedEventCount"] == len(omitted)
                    assert exc.notation["singerBindings"] == limited["singer_bindings"]
                    assert [e["ipa"] for e in exc.notation["diagnostics"]] == list(omitted)
                else:
                    raise AssertionError("incomplete bank silently accepted")
                assert not dest.exists() and calls.called
                assert all(c.args[1]["operation"]=="capabilities" for c in calls.call_args_list)
        print("5 reduced inventories blocked before synthesis",flush=True)
        for bad in (b"x"*16385,b"\xff",b'{"format":"x","format":"y"}',
                    data.replace(b"bank/1",b"bank/2"),data.replace(b'"a":',b'"s":'),
                    data.replace(b"730,",b"true,"),data.replace(b"730,",b"730.0,"),
                    data.replace(b"1170,",b"720,"),data.replace(b"2380]",b"5000]"),
                    data.replace(b'"alto.demo"',b'"../other"'),data.replace(b'"format":',b'"path":"foo","format":')):
            assert bad != data
            path.write_bytes(bad)
            try:
                load_bank(path,sha256(bad).hexdigest())
            except ValueError:
                pass
            else:
                raise AssertionError("accepted invalid file")
    print("host and receiver guards, 11 malformed inputs rejected",flush=True)


def compare(root):
    for i in (0,1):
        assert previous(root/"base",i) == previous(root/"restored",i)
        assert previous(root/"edited",i) == previous(root/"fresh",i)
    for first,last in (("base","restored"),("edited","fresh")):
        for file in ("0.wav","1.wav","mix.wav"):
            assert (root/first/file).read_bytes() == (root/last/file).read_bytes()
    for take in ("switch","edited","restored"):
        assert previous(root/take,1)[1:] == previous(root/"base",1)[1:]
    a,b = (previous(root/label,0) for label in ("base","switch"))
    x,y = (job["capabilities"] for job,_,_ in (a,b))
    assert x["engineId"] == y["engineId"] and x["supportedIPA"] == y["supportedIPA"]
    for key in ("singer","voicebank"):
        u,v = (caps["singerBinding"][key] for caps in (x,y))
        assert u["id"] == v["id"] and u["version"] == v["version"] and u["sha256"] != v["sha256"]
    for key in ("phonemes","notes","units","pitchCurves","pcm"):
        assert a[0][key] == b[0][key]
    assert a[0]["pcm"]["startFrame"] == 12000
    for f in ("0.request.json","0.report.json","notation.json"):
        payload = (root/"base"/f).read_bytes()
        assert BANK.name.encode() not in payload and b"--voicebank" not in payload
    signals = [struct.unpack("<240480h",entry[1]) for entry in (a,b)]
    changed = [i+12000 for i,(left,right) in enumerate(zip(*signals)) if left != right]
    assert 108000 <= changed[0] < 108010 and changed[-1] < 204000
    assert all(x==y for x,y in zip(a[2][:5],b[2][:5]))
    print("changed frames",len(changed),"first",changed[0],"last",changed[-1],flush=True)
    for label,signal in zip(("base","switch"),signals):
        gain = 2200/rms(signal)
        with wave.open(str(root/(label+"-matched.wav")),"wb") as stream:
            stream.setparams((1,2,48000,0,"NONE","NONE"))
            stream.writeframes(struct.pack(f"<{len(signal)}h",*(round(x*gain) for x in signal)))


def check(root):
    generate(root)
    guards(root)
    compare(root)


if __name__ == "__main__":
    if len(sys.argv)==2:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
