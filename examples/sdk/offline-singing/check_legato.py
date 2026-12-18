"""Check the opt-in transition against the same three notes and explicit curves."""
import json
import math
from pathlib import Path
import struct
import sys
import tempfile
import wave

from check_glottal import PULSE
from check_join import rms
from check_melisma import POLICY, SOURCE, pitch
from check_pitch_plan import ramp_score
from check_voice_choices import encode
from continuous import _legato
from negotiate import run
from reuse import previous
from vowel_gaps import inspect_render

SMOOTH = PULSE + ["--legato"]


def local_hz(samples, center):
    """Short-window period fit around a moving pitch, used only on this fixture."""
    def difference(lag):
        start = center - 288 - lag//2
        return sum((samples[i+lag] - samples[i])**2 for i in range(start, start+576))
    return 48000 / min(range(100, 180), key=difference)


def matched(root, labels):
    tracks = {}
    for label in labels:
        _, pcm, _ = previous(root / label, 0)
        tracks[label] = struct.unpack(f"<{len(pcm)//2}h", pcm)
    target = min(rms(x) for x in tracks.values())
    for label, x in tracks.items():
        scale = target / rms(x)
        y = [round(v * scale) for v in x]
        assert abs(rms(y) - target) < 1
        with wave.open(str(root / (label + ".wav")), "wb") as f:
            f.setparams((1, 2, 48000, 0, "NONE", "NONE"))
            f.writeframes(struct.pack(f"<{len(y)}h", *y))
    return tracks


def verify(root):
    def save(label, cmd, data=SOURCE, **kw):
        return run(data, root / label, cmd, strict=True, mix=True, ipa_choices=POLICY, **kw)

    save("step", PULSE)
    switched = save("legato", SMOOTH, reuse=root / "step")
    assert [v["mode"] for v in switched] == ["full", "full"]
    tracks = matched(root, ("step", "legato"))
    before, after = tracks.values()
    job, _, _ = previous(root / "legato", 0)
    assert job["capabilities"]["timing"]["lookaheadFrames"] == 2304
    assert previous(root / "step", 1)[1] == previous(root / "legato", 1)[1]
    origin = job["pcm"]["startFrame"]
    assert before[:60000-2304-origin] == after[:60000-2304-origin] and before != after
    assert not any(v["gaps"] or v["levelDips"] for v in inspect_render(root / "legato", True)["voices"])
    for start, midi in [(24000, 62), (60000, 65.5), (108000, 68.75)]:
        assert abs(pitch(after, start-origin+9000) - 440 * 2**((midi-69)/12)) < .5
    measurements = []
    for boundary in (60000, 108000):
        centers = [boundary - n for n in (2880, 1728, 1152, 576, -960)]
        hz = [local_hz(after, c-origin) for c in centers]
        print(boundary, [round(x, 2) for x in hz])
        assert all(a < b for a, b in zip(hz, hz[1:]))
        measurements.append(dict(boundary=boundary, centers=centers, estimatedHz=hz))
    (root / "joins.json").write_bytes(encode(measurements))

    # No carry across rests, changed units, consonants, short gates or wide leaps.
    notes = {n["id"]: n for n in job["notes"]}
    curves = {c["targetNoteId"]: c for c in job["pitchCurves"]}
    a, b = job["phonemes"][1:3]
    assert _legato(a, b, notes, curves) == (2304, 350)
    for fields in (dict(startFrame=60001), dict(unit_id="other"), dict(symbol="s"), dict(namespace="other")):
        assert _legato(a, dict(b, **fields), notes, curves) == (0, 0)
    assert _legato(dict(a, startFrame=59500), b, notes, curves) == (0, 0)
    assert _legato(dict(a, startFrame=58000), b, notes, curves) == (1000, 350)
    notes["lead.1"]["midi"] = 80
    assert _legato(a, b, notes, curves) == (0, 0)
    ramp = encode(ramp_score())
    save("curve", PULSE, ramp)
    save("protected", SMOOTH, ramp)
    assert (root / "curve/mix.wav").read_bytes() == (root / "protected/mix.wav").read_bytes()

    descending = json.loads(SOURCE)
    for note, midi in zip(descending["tracks"][0]["clips"][0]["notes"], (69, 65, 62), strict=True):
        note["pitch"] = midi
    save("descending", SMOOTH, encode(descending))
    down = struct.unpack(f"<{len(after)}h", previous(root / "descending", 0)[1])
    for join in measurements:
        hz = [local_hz(down, c-origin) for c in join["centers"]]
        assert all(a > b for a, b in zip(hz, hz[1:]))
        print("descending", join["boundary"], [round(x, 2) for x in hz])

    edited = json.loads(SOURCE)
    edited["tracks"][0]["clips"][0]["notes"][1]["pitch"] += 2
    changes = save("partial", SMOOTH, encode(edited), reuse=root / "legato")
    assert [v["mode"] for v in changes] == ["partial", "reused"]
    assert changes[0]["replacedFrames"][0] == 57696
    save("full", SMOOTH, encode(edited))
    assert previous(root / "partial", 0) == previous(root / "full", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "full/mix.wav").read_bytes()
    print("Matched lead RMS, protected curves, partial and full render equality verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
