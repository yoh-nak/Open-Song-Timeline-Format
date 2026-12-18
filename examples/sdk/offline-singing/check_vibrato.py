"""Measure delayed pitch motion on the same two-voice phrase."""
import math
from pathlib import Path
import sys
import tempfile

from check_legato import matched
from check_melisma import pitch
from check_nasal_n import BOTH, longer_phrase
from check_voice_choices import encode
from continuous import _vibrato_window
from negotiate import run
from reuse import previous

MOD = BOTH + ["--vibrato"]


def verify(root):
    score = longer_phrase()
    data = encode(score)
    (root / "phrase.ostf").write_bytes(data)

    def save(label, cmd=MOD, source=data, prior=None, **opts):
        return run(source, root / label, BOTH, routes={"voice.lead": cmd},
                   reuse=root / prior if prior else None, strict=True, mix=True, **opts)

    save("straight", BOTH)
    switched = save("vibrato", prior="straight")
    assert [r["mode"] for r in switched] == ["full", "reused"]
    before, after = matched(root, ("straight", "vibrato")).values()
    job, pcm, _ = previous(root / "vibrato", 0)
    origin = job["pcm"]["startFrame"]
    second, last = job["phonemes"][2], job["phonemes"][-1]
    assert second["startFrame"] == 60000 and last["startFrame"] == 204000
    first = next(i for i, (x, y) in enumerate(zip(before, after, strict=True)) if x != y) + origin
    print("first changed frame", first)
    assert 72480 < first < 73440  # First note has an authored pitch curve.
    gate = dict(last, endFrame=last["startFrame"]+28800)
    assert _vibrato_window(gate, gate, None, "lead")
    assert not _vibrato_window(gate, dict(gate, endFrame=gate["endFrame"]-1), None, "lead")
    assert not _vibrato_window(gate, gate, {}, "lead")
    cents = {}
    for ms in range(100, 971, 10):
        start = last["startFrame"] - origin + ms*48 - 600 - 73
        cents[ms] = 1200 * math.log2(pitch(after, start, 1200) / pitch(before, start, 1200))
    early = max(abs(cents[t]) for t in cents if t <= 230)
    full = [v for t, v in cents.items() if 490 <= t <= 880]
    print("early, min, max cents", early, min(full), max(full))
    assert early < 1 and -26 < min(full) < -18 and 18 < max(full) < 26
    assert abs(cents[970]) < 7
    (root / "measurements.json").write_bytes(encode(dict(firstFrame=first, centsByMs=cents)))
    save("zero", start_frame=0)
    assert previous(root / "zero", 0)[1][2*origin:] == pcm
    score["tracks"][0]["clips"][0]["notes"][3]["pitch"] -= 2
    edited = encode(score)
    changes = save("partial", source=edited, prior="vibrato")
    assert [r["mode"] for r in changes] == ["partial", "reused"]
    save("fresh", source=edited)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    print("Origin, lower reuse, checkpoint and mix equality verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
