"""Measure shaped s noise and the vowel onset on two notes, then verify a resumed edit."""
import math
from pathlib import Path
import struct
import sys
import tempfile

from check_continuous import example
from check_join import rms
from check_legato import SMOOTH, matched
from check_melisma import pitch
from check_onset import example as onset
from check_voice_choices import encode
from negotiate import exchange, run
from ostf_sdk._singing_transport import _place, _prepare
from reuse import previous
from vowel_gaps import inspect_render

SHAPED = SMOOTH + ["--sibilant"]


def band_share(samples):
    """4–12 kHz share of non-DC power in a 20 ms Hann window at 48 kHz."""
    assert len(samples) == 960
    window = [x * (.5 - .5*math.cos(math.tau*i/959)) for i, x in enumerate(samples)]
    energy = []
    for k in range(1, 481):
        step = math.tau*k/960
        factor = 2*math.cos(step)
        a = b = 0.
        for x in window:
            a, b = x + factor*a - b, a
        energy.append((a*a + b*b - factor*a*b) * (1 if k == 480 else 2))
    return sum(energy[79:239]) / sum(energy)


def verify(root):
    source = encode(example())
    (root / "song.ostf").write_bytes(source)

    def save(name, command=SHAPED, data=source, prior=None):
        return run(data, root / name, command, strict=True, mix=True,
                   reuse=root / prior if prior else None)

    save("before", SMOOTH)
    reports = save("after", prior="before")
    assert [r["mode"] for r in reports] == ["full", "full"]
    tracks = matched(root, ("before", "after"))
    a, b = tracks.values()
    old = previous(root / "before", 0)[0]
    job = previous(root / "after", 0)[0]
    for key in ("sourceSha256", "notes", "phonemes", "pitchCurves", "pcm"):
        assert old[key] == job[key]
    assert previous(root / "before", 1)[1] == previous(root / "after", 1)[1]
    assert not any(v["gaps"] or v["levelDips"] for v in inspect_render(root / "after", True)["voices"])
    rows = []
    for consonant, vowel in zip(job["phonemes"], job["phonemes"][1:]):
        if consonant["symbol"] != "s":
            continue
        assert consonant["endFrame"] == vowel["startFrame"]
        end = vowel["startFrame"] - job["pcm"]["startFrame"]
        start = consonant["startFrame"] - job["pcm"]["startFrame"]
        center = (start + end)//2
        row = dict(vowel=vowel["symbol"], onsetFrame=vowel["startFrame"])
        for label, x in tracks.items():
            row[label] = dict(bandShare=band_share(x[center-480:center+480]),
                              consonantRms=rms(x[start:end]), firstMsRms=rms(x[end:end+48]))
        print(row)
        assert row["after"]["bandShare"] > row["before"]["bandShare"] + .3
        assert .5 < row["after"]["consonantRms"] / row["before"]["consonantRms"] < 1.5
        assert 0 < row["after"]["firstMsRms"] < rms(b[end+2400:end+2880])
        assert a[end:end+288] != b[end:end+288]
        assert abs(b[end] - b[end-1]) < 80
        rows.append(row)
    assert [row["vowel"] for row in rows] == ["a", "e"]
    (root / "measurements.json").write_bytes(encode(rows))

    # Edit the pitch of the note carrying the second s. A checkpoint must reproduce
    # the consonant-to-vowel onset, noise generator and smoothed energy.
    edited = example()
    lead = edited["tracks"][0]["clips"][0]
    lead["notes"][2]["pitch"] += 2
    change = save("partial", data=encode(edited), prior="after")
    save("full", data=encode(edited))
    assert [r["mode"] for r in change] == ["partial", "reused"]
    assert previous(root / "partial", 0) == previous(root / "full", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "full/mix.wav").read_bytes()

    for ticks in (4, 120):
        data = encode(onset(ticks))
        label = f"short-{ticks}"
        save(label, data=data)
        job, pcm, _ = previous(root / label, 0)
        s, v = job["phonemes"][-2:]
        assert v["startFrame"] == s["endFrame"] == 78000
        start = 78000 - job["pcm"]["startFrame"]
        samples = struct.unpack(f"<{len(pcm)//2}h", pcm)
        assert any(samples[start-50*ticks:start])
        assert abs(pitch(samples, start+4800) - 349.23) < .5
    # Resume right at the vowel, without replaying the s from the previous event.
    job, pcm, states = previous(root / "short-120", 0)
    shape = dict(job["pcm"], startFrame=78000, frameCount=job["pcm"]["frameCount"]-start)
    request = _prepare(dict(job, resume=states[-1], pcm=shape, phonemes=job["phonemes"][-1:]),
                       job["capabilities"])
    assert _place(request, exchange(SHAPED, request)) == pcm[2*start:]
    gap = onset(24)
    gap["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][2]["duration"] -= 1
    save("gap", data=encode(gap))
    save("gap-control", SMOOTH, data=encode(gap))
    assert previous(root / "gap", 0)[1][2*start:] == previous(root / "gap-control", 0)[1][2*start:]
    print("Two s-to-vowel joins, 200 and 6000 frame consonants, matched RMS and incremental equality verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
