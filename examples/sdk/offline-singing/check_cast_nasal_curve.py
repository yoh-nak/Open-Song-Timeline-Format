"""Compare pitched pre-note nasals on the same mixed.ostf gates as the 24 kHz check."""
from base64 import b64decode,b64encode
from hashlib import sha256
import json
import math
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE/"clap"),str(HERE.parent/"singing")]
from render_voice import run
from check_timed_nasal_pitch import source


def pitch(packet, frame):
    data = struct.unpack_from("<768h",packet,24+2*(frame-102000-384))
    def err(k):
        return sum((x-y)**2 for x,y in zip(data,data[k:]))/(len(data)-k)
    k = min(range(76,110),key=err)
    a,b,c = [err(j) for j in (k-1,k,k+1)]
    return round(1200*math.log2(48000/(k+.5*(a-c)/(a-2*b+c))/440)-300,2)


def verify_pair(root, native, whole, region):
    for part in ("lead","lower"):
        key = "voice."+part
        a,b = (b64decode(reply["voices"][key]["state"],validate=True) for reply in (whole,region))
        assert struct.unpack_from("<8sIIQ",b) == (b"OSTFPCM1",48000,6720,103200)
        assert b[24:] == a[24+2*1200:24+2*7920]
        assert any(b[24:])
        (root/("whole-"+part)).write_bytes(a)
        (root/("region-"+part)).write_bytes(b)
    if native:
        # All three minimal interpolation windows use source [103200,109920).
        for hz,count in [(44100,6174),(48000,6720),(96000,13439)]:
            first = 103200*hz//48000
            (root/"window.txt").write_text(f"{hz} {first} {count}",encoding="ascii")
            subprocess.run([str(native/"host.exe"),str(native/"voice.clap"),
                            "--seek-rate",str(root)],check=True,timeout=30)


def check(root, native=None):
    bank = HERE/"alto.formants.json"
    pin = "9275b52f22885dc53b7fe26a5848003f8ccfdb1a2401e81a26036a2ebd646ad1"
    assert sha256(bank.read_bytes()).hexdigest() == pin
    cmd = [sys.executable,"-B",str(HERE/"cast_worker.py"),"--nasal-curve"]
    assert subprocess.run(cmd, input=b"", capture_output=True).returncode == 2
    with subprocess.Popen(cmd+["--pin-profile","--bank","alto",str(bank),pin], stdin=subprocess.PIPE, stdout=subprocess.PIPE) as child:
        try:
            hello = json.loads(child.stdout.readline())
            profile = hello["renderProfile"]
            assert profile["settingsId"] == "pickup-default.nasals-curve/1"
            assert hello["routes"]["alto"]["voicebank"]["sha256"] == pin
            def send(ticket, raw, singer, settings, *, lower=None, start=102000, frames=9000, wrong_pin=False):
                routes = {"voice.lead":singer,"voice.lower":lower or singer}
                cast = dict(format="offline-cast/1",sourceSha256=sha256(raw).hexdigest(),
                            voices={v:dict(route=r,binding=hello["routes"][r]) for v,r in routes.items()})
                if wrong_pin:
                    cast = json.loads(json.dumps(cast))
                    cast["voices"]["voice.lead"]["binding"]["voicebank"]["sha256"] = "0"*64
                msg = dict(protocol=hello["protocol"],ticket=ticket,renderProfile=settings,
                           cast=cast,score=b64encode(raw).decode(),start=start,frames=frames)
                child.stdin.write(json.dumps(msg).encode()+b"\n")
                child.stdin.flush()
                reply = json.loads(child.stdout.readline())
                if "error" not in reply:
                    for key,choice in cast["voices"].items():
                        assert reply["voices"][key]["selection"] == choice
                assert reply["ticket"] == ticket
                return reply
            for i,(phone,singer,mode,cents) in enumerate([
                    ("m","extended","linear",100),("n","compact-wide","step",-100)]):
                raw = source(phone,70,cents,mode)
                if not i:
                    wrong = dict(profile,settingsId="pickup-default.nasals-linked/1")
                    assert "profile" in send(1,raw,singer,wrong)["error"]
                ticket = 2+4*i
                reply = send(ticket,raw,singer,profile)
                assert "error" not in reply, reply.get("error")
                assert reply["renderProfile"] == profile
                packet = b64decode(reply["voices"]["voice.lead"]["state"], validate=True)
                score, output = root/(phone+".ostf"), root/(phone+".pcm")
                score.write_bytes(raw)
                subprocess.run([sys.executable,"-B",str(HERE/"clap/render_voice.py"),
                                "--score",str(score),"--voice","voice.lead","--singer",singer,
                                "--nasal-curve","--start","102000","--frames","9000",
                                "--output",str(output)],check=True)
                assert packet == output.read_bytes()
                assert struct.unpack_from("<8sIIQ",packet) == (b"OSTFPCM1",48000,9000,102000)
                linked = run(raw,"voice.lead",singer,nasal_links=True,start=102000,frames=9000)
                for data in (linked,packet):
                    print(phone,singer,[pitch(data,f) for f in (103800,104900,106250,107600,108500)],flush=True)
                assert abs(pitch(packet,107600)-cents) < 12
                assert abs(pitch(linked,107600)-cents) > 75
                assert abs(pitch(packet,108500)-cents) < 2
                invalid = send(ticket+1,raw,"alto",profile,lower=singer,wrong_pin=True)
                assert "error" in invalid and "voices" not in invalid
                switched = send(ticket+2,raw,"alto",profile,lower=singer)
                assert "error" not in switched,switched.get("error")
                assert switched["voices"]["voice.lower"]["state"] == reply["voices"]["voice.lower"]["state"]
                alto = b64decode(switched["voices"]["voice.lead"]["state"],validate=True)
                assert alto != packet
                assert alto == run(raw,"voice.lead",None,bank,pin,nasal_curve=True,start=102000,frames=9000)
                print(phone,"alto",pitch(alto,107600),pitch(alto,108500),flush=True)
                assert abs(pitch(alto,107600)-cents) < 12 and abs(pitch(alto,108500)-cents) < 2
                region = send(ticket+3,raw,"alto",profile,lower=singer,start=103200,frames=6720)
                assert "error" not in region,region.get("error")
                verify_pair(root,native,switched,region)
                print("PASS bank switch, lower unchanged, invalid pin refused, two aligned cuts",phone,flush=True)
        finally:
            child.stdin.close()
            child.wait(timeout=10)
    assert child.returncode == 0


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        check(Path(tmp),Path(sys.argv[1]).resolve() if len(sys.argv)>1 else None)
