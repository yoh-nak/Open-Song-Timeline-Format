"""Run with the mixed fractional-tempo project and its trusted receipt."""
from pathlib import Path
import struct
import subprocess
import sys
from zipfile import ZipFile
from audition_duet import audition, HERE, VOICES

host, project, approval, pin, node = sys.argv[1:]
archive, receipt = Path(project).read_bytes(), Path(approval).read_bytes()
lead, lower = VOICES
probe = [node, HERE/"harmonic.mjs"]
mixed = probe + ["--mixed-ipa"]
both = dict.fromkeys(VOICES, mixed)


def run(routes, window=None):
    return audition(host, archive, receipt, pin, routes, window=window)


report, full = run(both)
assert (report["startFrame"], report["frameCount"]) == (19688, 149064)
assert all(r["source"] == "audition" and r["endFrame"] == 168752 for r in report["routes"].values())


def span(raw, a, b):
    return raw[2*(a-19688):2*(b-19688)]


assert any(span(full[lead], 19688, 22500)) and not any(span(full[lower], 19688, 22500))
for voice in VOICES:
    assert not any(span(full[voice], 132184, 139306))
    assert any(span(full[voice], 139306, 140000))
    assert any(span(full[voice], 167792, 168752))
# Count rising zero crossings before and after the tempo changes in the bent A4.
def cycles(at):
    samples = [x for x, in struct.iter_unpack("<h", span(full[lead], at, at+9600))]
    return sum(a <= 0 < b for a, b in zip(samples, samples[1:]))


early, late = cycles(22500), cycles(43859)
assert 88 <= early <= 90 and 91 <= late <= 94, (early, late)
_, part = run(both, (26039, 139410))
assert all(part[key] == span(raw, 26039, 139410) for key, raw in full.items())
fallback, hybrid = run({lead: probe, lower: mixed})
bad = fallback["routes"][lead]
assert bad["reason"] == "unsupported-phoneme" and len(bad["events"]) == 7
assert bad["events"][0]["eventId"] == "s.lead"
with ZipFile(project) as z:
    stored = z.read("assets/voice.lead.extended.wav")[44:]
assert hybrid[lead] == stored + bytes(960) and hybrid[lower] == full[lower]
assert all(m == (a+b)//2 for (m,), (a,), (b,) in zip(
    *(struct.iter_unpack("<h", hybrid[k]) for k in ("mix", lead, lower)), strict=True))
failed, original = run({lead: [HERE/"absent-engine.exe"]})
assert failed["routes"][lead]["reason"] == "render-failed" and original[lead] == stored
assert failed["routes"][lower]["reason"] == "missing-engine"
try:
    audition(host, archive, receipt, "0"*64, both)
except subprocess.CalledProcessError as e:
    assert "unconfirmed receipt" in e.stderr
else:
    raise AssertionError("untrusted receipt")
print("OK", early, late, len(bad["events"]), report["frameCount"])
