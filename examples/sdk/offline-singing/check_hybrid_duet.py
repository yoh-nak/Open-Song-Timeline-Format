"""Exercise the mixed fractional-tempo fixture with a trusted test host and a fault adapter."""
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
exe, project, receipt, pin = sys.argv[1:]
engine = HERE / "continuous.py"
with ZipFile(project) as archive:
    lead = archive.read("assets/voice.lead.extended.wav")[44:]
    lower = archive.read("assets/voice.lower.compact.wav")[44:]
mix = b"".join(struct.pack("<h", (a+b)//2) for (a,), (b,) in
               zip(struct.iter_unpack("<h", lead), struct.iter_unpack("<h", lower), strict=True))
assert len(mix) == 148584*2

with TemporaryDirectory() as tmp:
    root = Path(tmp)
    adapter = root / "examples/sdk/offline-singing"
    adapter.mkdir(parents=True)
    (adapter / "hybrid_voice.py").write_text("""
from pathlib import Path
from zipfile import ZipFile
from io import BytesIO

def regenerate(data, voice, singer, python, engine):
    mode = Path(engine).name
    with ZipFile(BytesIO(data)) as z:
        raw = z.read(f'assets/{voice}.{singer}.wav')[44:]
    if mode == 'fault':
        raise ValueError('offline')
    if mode == 'alter':
        raw = bytes([raw[0] ^ 1]) + raw[1:]
    if mode == 'short':
        raw = raw[:-2]
    return ('other' if mode == 'swap' else voice), singer, (19688 + (mode == 'late'), len(raw)//2, raw)
""", encoding="utf8")

    def check(name, a, b, first, second="missing-engine", *, strict=False, fake=False, reject=None, trust=pin):
        dest = root / name
        proc = subprocess.run([exe, root if fake else HERE.parents[2], sys.executable, project,
                               receipt, trust, a, b, "strict" if strict else "fallback", dest],
                              capture_output=True, text=True, timeout=120)
        if reject:
            assert proc.returncode and reject in proc.stderr and not dest.exists(), (name, proc)
        else:
            assert not proc.returncode and proc.stdout.splitlines() == [
                "19688 148584", "voice.lead extended "+first, "voice.lower compact "+second], (name, proc)
            for key, expected in (("mix", mix), ("voice.lead", lead), ("voice.lower", lower)):
                assert (dest / (key+".s16le")).read_bytes() == expected, (name, key)
        print(name, "OK", flush=True)

    check("both", engine, engine, "fresh", "fresh", strict=True)
    check("lead", engine, "-", "fresh")
    check("lower", "-", engine, "missing-engine", "fresh")
    check("stored", "-", "-", "missing-engine")
    check("wrong-engine", HERE / "compact.json", "-", "engine-mismatch")
    check("missing", engine, "-", "", strict=True, reject="voice.lower missing-engine")
    check("untrusted", engine, engine, "", trust="0"*64, reject="unconfirmed receipt")
    for mode, reason in [("swap", "identity-mismatch"), ("late", "timing-mismatch"),
                         ("short", "timing-mismatch"), ("alter", "pcm-mismatch"), ("fault", "render-failed")]:
        check(mode, mode, "-", reason, fake=True)
    check("strict-pcm", "alter", "ok", "", strict=True, fake=True, reject="voice.lead pcm-mismatch")
