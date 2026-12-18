"""Check the effect of a one-frame s or z edit on later aspiration noise."""
import base64
from pathlib import Path
import struct
import sys
import tempfile

from check_join import rms
from check_legato import matched
from check_melisma import pitch
from check_sibilant import band_share
from check_voice_choices import encode
from check_voiced_smooth import SH, SMOOTH, wind
from continuous import EXTENDED, K_RELEASE, _friction_seed, render
from negotiate import run
from reuse import previous

CLOCK = SMOOTH + ["--friction-clock"]


# Frame-domain controls isolate the noise clocks at constant pitch.
def probe(job, symbol, width):
    left, phone, vowel = job["phonemes"][1:4]
    events = [dict(left, startFrame=42000, endFrame=60000-width),
              dict(phone, startFrame=60000-width, symbol=symbol), dict(vowel, endFrame=75600)]
    shape = dict(job["pcm"], startFrame=42000, frameCount=33600)
    notes = [dict(n, midi=64) for n in job["notes"]]
    request = dict(job, phonemes=events, pcm=shape, notes=notes)
    result = render(request, job["capabilities"], EXTENDED)
    samples = struct.unpack("<33600h", base64.b64decode(result["audio"])[:67200])
    state = base64.b64decode(result["checkpoints"][2]["state"])
    return samples, struct.unpack_from("<I", state, 72)[0]


def change(job, symbol):
    a, first = probe(job, symbol, 5999)
    b, second = probe(job, symbol, 6000)
    diff = [x-y for x, y in zip(a, b)]
    return dict(sameSeed=first == second, core=rms(diff[14400:15360]),
                vowel=rms(diff[27600:32400]), highShare=band_share(b[14400:15360]))


def verify(root):
    for seed in (0, 1977, 0xffffffff):
        for frame in (-48000, -1, 0, 59999, 2**32-1, 2**38+13):
            assert _friction_seed(seed, frame+1) == (22695477*_friction_seed(seed, frame)+1) & 0xffffffff
    assert _friction_seed(1, 48000) != _friction_seed(2, 48000)

    def save(label, data, engine=CLOCK, prior=None):
        return run(data, root / label, SH, routes={"voice.lead": engine}, strict=True,
                   mix=True, reuse=root / prior if prior else None)

    song = wind()
    (root / "wind.ostf").write_bytes(song)
    save("shared", song, SMOOTH)
    modes = save("separate", song, prior="shared")
    assert [r["mode"] for r in modes] == ["full", "reused"]
    before, after = matched(root, ("shared", "separate")).values()
    old = previous(root / "shared", 0)[0]
    job, pcm, states = previous(root / "separate", 0)
    for key in ("sourceSha256", "units", "notes", "phonemes", "pitchCurves", "pcm", "tempos"):
        assert old[key] == job[key]
    assert previous(root / "shared", 1)[1] == previous(root / "separate", 1)[1]
    metrics = {}
    for symbol in "sz":
        a, b = change(old, symbol), change(job, symbol)
        print(symbol, a, b, flush=True)
        assert not a["sameSeed"] and b["sameSeed"]
        assert a["core"] > 1000 and b["core"] < 1
        assert a["vowel"] > 10 and b["vowel"] < 1
        assert abs(a["highShare"]-b["highShare"]) < .05
        assert b["highShare"] > .75 if symbol == "s" else .05 < b["highShare"] < .4
        metrics[symbol] = dict(shared=a, separate=b)
    for i in (2, 3):
        frame = states[i]["frame"]
        split = frame-job["pcm"]["startFrame"]
        if i == 2:
            # The initial k now has its own timed burst. Its closure and
            # the entire a before z must still agree sample for sample.
            assert job["phonemes"][0]["symbol"] == "k"
            vowel = states[1]["frame"]-job["pcm"]["startFrame"]
            burst = vowel-min(K_RELEASE, vowel//2)
            assert before[:burst] == after[:burst]
            assert before[burst:vowel] != after[burst:vowel]
            assert before[vowel:split] == after[vowel:split]
            assert before[split:split+1750] != after[split:split+1750]
        else:
            assert abs(pitch(after, split+4800)-369.99) < 1
        shape = dict(job["pcm"], startFrame=frame, frameCount=job["pcm"]["frameCount"]-split)
        suffix = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
        result = render(suffix, job["capabilities"], EXTENDED)
        assert base64.b64decode(result["audio"]) == pcm[2*split:]
        assert result["checkpoints"] == states[i:]
    modes = save("partial", wind(64), prior="separate")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", wind(64))
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))
    print("Verified friction seek, spectrum, two resumes, harmony and partial mix")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
