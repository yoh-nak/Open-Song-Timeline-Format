"""Offline worker conformance with host-selected voices and banks."""
from pathlib import Path
from hashlib import sha256
import struct
import sys
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
OFFLINE = HERE.parent


def check(folder):
    def invoke(name, voice, *args, fail=False, expected=None):
        dest = folder/(name+".ostfpcm")
        process = subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", str(HERE/"render_voice.py"),
                                  "--score", str(OFFLINE/"mixed.ostf"), "--voice", voice,
                                  "--output", str(dest), *args], capture_output=True, timeout=120)
        if fail:
            assert process.returncode and not dest.exists() and process.stderr
            return
        assert not process.returncode, process.stderr
        data = dest.read_bytes()
        if expected is not None:
            start, frames, full = expected
            assert struct.unpack_from("<8sIIQ", data) == (b"OSTFPCM1",48000,frames,start)
            offset = 2*(start-21000)
            assert data[24:] == full[offset:offset+2*frames]
            return
        assert struct.unpack_from("<8sIIQ",data) == (b"OSTFPCM1",48000,231480,21000)
        assert len(data)==24+231480*2 and any(data[24:])
        return data[24:]
    lead = invoke("lead","voice.lead","--singer","extended")
    lower = invoke("lower","voice.lower","--singer","extended")
    wide = invoke("wide","voice.lead","--singer","compact-wide")
    bank = OFFLINE/"alto.formants.json"
    alto = invoke("alto","voice.lead","--bank",str(bank),"--bank-sha256",
                  "9275b52f22885dc53b7fe26a5848003f8ccfdb1a2401e81a26036a2ebd646ad1")
    assert len({lead,lower,wide,alto})==4
    assert any(lead[:6000]) and not any(lower[:6000])
    invoke("unknown","voice.missing","--singer","extended",fail=True)
    invoke("mismatch","voice.lead","--bank",str(bank),"--bank-sha256","0"*64,fail=True)
    for name, voice, full, start, frames, selection in [
        ("pickup","voice.lead",lead,21000,3000,["--singer","extended"]),
        ("rest","voice.lower",lower,21000,3000,["--singer","extended"]),
        ("middle","voice.lead",wide,87001,8191,["--singer","compact-wide"]),
        ("tail","voice.lead",alto,252479,1,["--bank",str(bank),"--bank-sha256",
                                           sha256(bank.read_bytes()).hexdigest()]),
    ]:
        invoke(name,voice,*selection,"--start",str(start),"--frames",str(frames),
               expected=(start,frames,full))
    for i,args in enumerate([["--start","21000"],["--frames","1"],["--start","-1","--frames","1"],
                             ["--start","21000","--frames","0"],["--start","21000","--frames","2880001"],
                             ["--start","20999","--frames","2"],["--start","252479","--frames","2"]]):
        invoke(f"invalid{i}","voice.lead","--singer","extended",*args,fail=True)
    print("PASS 2 voices, 2 profiles, pinned bank, 4 windows, 9 refusals",sha256(lead).hexdigest())


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        check(Path(tmp))
