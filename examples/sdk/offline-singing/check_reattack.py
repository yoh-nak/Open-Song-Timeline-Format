"""Mark a second a explicitly while preserving a held lyric across notes."""
import base64
import json
import math
from pathlib import Path
import sys
import tempfile

from check_join import rms
from check_legato import matched
from check_melisma import POLICY, SOURCE
from check_voice_choices import encode
from check_vowel_entry import ENTRY, song
from continuous import EXTENDED, _can_repeat, render
from negotiate import run
from reuse import previous

REPEAT = ENTRY + ["--reattack", "a.lead.1"]


def verify(root):
    data = song()
    (root / "amai.ostf").write_bytes(data)

    def save(label, source=data, engine=REPEAT, prior=None, **opts):
        return run(source, root / label, ENTRY, routes={"voice.lead": engine},
                   strict=True, mix=True, reuse=root / prior if prior else None, **opts)

    save("connected", engine=ENTRY)
    reports = save("repeat", prior="connected")
    assert [r["mode"] for r in reports] == ["full", "reused"]
    old, new = matched(root, ("connected", "repeat")).values()
    job, pcm, states = previous(root / "repeat", 0)
    control = previous(root / "connected", 0)[0]
    assert previous(root / "repeat", 1)[1] == previous(root / "connected", 1)[1]
    for field in ("pcm", "phonemes", "notes", "pitchCurves", "tempos", "units"):
        assert job[field] == control[field]
    left, right = job["phonemes"][:2]
    notes = {n["id"]: n for n in job["notes"]}
    assert _can_repeat(left, right, notes)
    for fields in (dict(unit_id=left["unit_id"]), dict(symbol="i"), dict(namespace="custom"),
                   dict(startFrame=60001), dict(endFrame=64799)):
        assert not _can_repeat(left, dict(right, **fields), notes)
    boundary = right["startFrame"]
    assert boundary == 60000
    split = boundary-job["pcm"]["startFrame"]
    assert old[:split-1152] == new[:split-1152] and old[split+1536:] == new[split+1536:]
    changes = {}
    for ms in (-24, -12, -4, 0, 8, 16, 28):
        start = split+ms*48
        a, b = (rms(x[start:start+192]) for x in (old, new))
        changes[ms] = 20*math.log10(b/a)
        assert b > 100 and -10 < changes[ms] < .01
    print("4 ms RMS differences", changes, flush=True)
    assert changes[-24] > -1 and changes[-4] < -6 and changes[0] < -6 and changes[28] > -1
    (root / "measurements.json").write_bytes(encode(changes))
    shape = dict(job["pcm"], startFrame=boundary, frameCount=job["pcm"]["frameCount"]-split)
    suffix = dict(job, resume=states[1], pcm=shape, phonemes=job["phonemes"][1:])
    result = render(suffix, job["capabilities"], EXTENDED)
    assert base64.b64decode(result["audio"]) == pcm[2*split:]
    assert result["checkpoints"] == states[1:]
    edited = json.loads(data)
    edited["tracks"][0]["clips"][0]["notes"][3]["pitch"] -= 2
    changed = encode(edited)
    modes = save("partial", changed, prior="repeat")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", changed)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    save("held", SOURCE, ENTRY, ipa_choices=POLICY)
    held = previous(root / "held", 0)[0]["phonemes"]
    assert held[1]["unit_id"] == held[2]["unit_id"]
    save("protected", SOURCE, ENTRY + ["--reattack", held[2]["id"]], ipa_choices=POLICY)
    assert (root / "held/mix.wav").read_bytes() == (root / "protected/mix.wav").read_bytes()
    print("Exact outside window, resumed boundary, held vowel and partial mix verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
