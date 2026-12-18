"""Measure pulse phase at vowel entry despite random friction during z."""
import base64
import json
from pathlib import Path
import struct
import sys
import tempfile

from check_join import rms
from check_legato import matched
from check_melisma import pitch
from check_tap_r import SH, sky
from check_voice_choices import encode
from continuous import EXTENDED, render
from negotiate import run
from reuse import previous

STEP = SH + ["--fricative-z", "--z-slide", "--z-blend"]
SMOOTH = STEP + ["--voiced-smooth"]


def wind(midi=66):
    score = json.loads(sky(66))
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "かぜのむき"
    for unit, text, reading, ipa in zip(score["lyrics"]["units"], "かぜのむき", "カゼノムキ",
                                        ("ka", "ze", "no", "mɯ", "ki"), strict=True):
        unit.update(text=text, pronunciation=reading)
        unit["phonetics"][0]["symbols"] = list(ipa)
    lead, lower = [track["clips"][0] for track in score["tracks"]]
    lead["notes"][3]["pitch"] = midi
    events = lead["vocalPerformances"][0]["phonemeEvents"]
    events[7]["duration"] -= 120
    events.insert(8, dict(events[8], start=3720, duration=120, id="k.before.i"))
    for index in (2, 4, 6):
        edge = events[index+1]["start"]-35
        events[index].update(start=edge, duration=35)
        events[index-1]["duration"] = edge-events[index-1]["start"]
    for event, symbol in zip(events, "kazenomɯki", strict=True):
        event["symbol"] = symbol
    for event, symbol in zip(lower["vocalPerformances"][0]["phonemeEvents"], "aeoɯi", strict=True):
        event["symbol"] = symbol
    return encode(score)


def probe(job, index, width):
    # Local frame-domain probe. Keep the vowel onsets fixed and move only
    # the consonant boundary. Phase isolates voicing from the z noise clock.
    left, phone, right = job["phonemes"][index-1:index+2]
    edge = right["startFrame"]
    events = [dict(left, startFrame=edge-18000, endFrame=edge-width),
              dict(phone, startFrame=edge-width), dict(right, endFrame=edge+4800)]
    shape = dict(job["pcm"], startFrame=edge-18000, frameCount=22800)
    result = render(dict(job, phonemes=events, pcm=shape), job["capabilities"], EXTENDED)
    state = base64.b64decode(result["checkpoints"][2]["state"])
    # Last 6 ms of the departing vowel, before friction begins.
    cut = 18000-width
    level = rms(struct.unpack_from("<288h", base64.b64decode(result["audio"]), 2*(cut-288)))
    return struct.unpack_from("<d", state)[0], level


def phase(job, index, width):
    return probe(job, index, width)[0]


def jump(job, index, width):
    return abs((phase(job, index, width)-phase(job, index, width-1)+.5) % 1-.5)


def verify(root):
    def save(label, data, engine=SMOOTH, prior=None):
        return run(data, root / label, SH, routes={"voice.lead": engine}, strict=True,
                   mix=True, reuse=root / prior if prior else None)

    song = wind()
    (root / "wind.ostf").write_bytes(song)
    save("step", song, STEP)
    modes = save("smooth", song, prior="step")
    assert [r["mode"] for r in modes] == ["full", "reused"]
    before, after = matched(root, ("step", "smooth")).values()
    control = previous(root / "step", 0)[0]
    job, pcm, states = previous(root / "smooth", 0)
    assert previous(root / "step", 1)[1] == previous(root / "smooth", 1)[1]
    for key in ("sourceSha256", "units", "notes", "phonemes", "pitchCurves", "pcm", "tempos"):
        assert job[key] == control[key]
    metrics = {}
    for i, symbol, midi in ((2, "z", 66), (4, "n", 67), (6, "m", 66)):
        event = job["phonemes"][i]
        assert event["symbol"] == symbol
        split = event["startFrame"]-job["pcm"]["startFrame"]
        width = event["endFrame"]-event["startFrame"]
        assert width == 1750 and before[split:split+width] != after[split:split+width]
        hz = pitch(after, split+width+4800)
        assert abs(hz-440*2**((midi-69)/12)) < 1
        shape = dict(job["pcm"], startFrame=event["startFrame"], frameCount=job["pcm"]["frameCount"]-split)
        suffix = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
        result = render(suffix, job["capabilities"], EXTENDED)
        assert base64.b64decode(result["audio"]) == pcm[2*split:]
        assert result["checkpoints"] == states[i:]
        old = jump(control, i, 1728)
        new = jump(job, i, 1728)
        upper = jump(job, i, 12001)
        metrics[symbol] = dict(stepCycles=old, smoothCycles=new, upperCycles=upper, vowelHz=hz)
        print(symbol, metrics[symbol], flush=True)
        assert new < old*.02 and upper < .003
        assert phase(job, i, 6000) == phase(control, i, 6000)
    changes = [abs(probe(j, 2, 1728)[1]-probe(j, 2, 1727)[1]) for j in (control, job)]
    print("pre-z RMS change", changes, flush=True)
    assert changes[1] < .1*changes[0]
    metrics["preZ"] = changes
    modes = save("partial", wind(64), prior="smooth")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", wind(64))
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))
    print("Verified three voiced resumes, phase boundaries, harmony and partial mix")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
