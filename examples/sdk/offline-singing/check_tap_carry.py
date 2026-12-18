"""Compare two voiced taps against an uninterrupted vowel at equal pitch."""
import base64
from pathlib import Path
import struct
import sys
import tempfile

from check_join import rms
from check_legato import matched
from check_mapping import COMPACT
from check_melisma import pitch
from check_tap_r import SH, TAP, kara, sky
from check_voice_choices import encode
from continuous import EXTENDED, render
from negotiate import run
from reuse import previous

CARRY = TAP + ["--tap-carry"]


def verify(root):
    def save(label, data, engine=CARRY, prior=None):
        return run(data, root / label, SH, routes={"voice.lead": engine}, strict=True,
                   mix=True, reuse=root / prior if prior else None)

    metrics = {}
    for label, midi in (("level", 64), ("rise", 66)):
        data = sky(midi)
        (root / (label+".ostf")).write_bytes(data)
        old = label+"-early"
        save(old, data, TAP)
        modes = save(label, data, prior=old)
        assert [r["mode"] for r in modes] == ["full", "reused"]
        before, after = matched(root, (old, label)).values()
        job, pcm, states = previous(root / label, 0)
        other = previous(root / old, 0)[0]
        for key in ("sourceSha256", "units", "notes", "phonemes", "pitchCurves", "pcm", "tempos"):
            assert job[key] == other[key]
        assert previous(root / old, 1)[1] == previous(root / label, 1)[1]
        start = 54000-job["pcm"]["startFrame"]
        end = start+6000
        assert before[:start-864] == after[:start-864]
        if label == "level":
            # Acoustic control only. Keep the event clock, change the tract to o.
            events = list(job["phonemes"])
            events[2] = dict(events[2], symbol="o")
            answer = render(dict(job, phonemes=events), job["capabilities"], EXTENDED)
            reference = struct.unpack(f"<{len(after)}h", base64.b64decode(answer["audio"]))
            for name, x in (("early", before), ("carry", after)):
                first = next(i for i, (a, b) in enumerate(zip(x, reference)) if a != b)
                metrics[name+"FirstFrame"] = first-start
                print(name, first-start, flush=True)
            assert -864 <= metrics["earlyFirstFrame"] < 0
            assert 3120 <= metrics["carryFirstFrame"] < 3168
        for index in (2, 3):
            frame = job["phonemes"][index]["startFrame"]
            split = frame-job["pcm"]["startFrame"]
            assert split == (start if index == 2 else end)
            shape = dict(job["pcm"], startFrame=frame, frameCount=job["pcm"]["frameCount"]-split)
            suffix = dict(job, resume=states[index], pcm=shape, phonemes=job["phonemes"][index:])
            answer = render(suffix, job["capabilities"], EXTENDED)
            assert base64.b64decode(answer["audio"]) == pcm[2*split:]
            assert answer["checkpoints"] == states[index:]
        levels = [rms(after[end+48*t:end+48*(t+6)]) for t in (-42, -20, 10)]
        hz = pitch(after, end+4800)
        print(label, levels, hz, flush=True)
        assert 0 < levels[1] < .65*min(levels[0], levels[2])
        assert abs(hz-440*2**((midi-69)/12)) < 1
        metrics[label] = dict(rms=levels, vowelHz=hz)
    modes = save("partial", sky(66), prior="level")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    assert previous(root / "partial", 0) == previous(root / "rise", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "rise/mix.wav").read_bytes()
    compact = COMPACT + ["--glottal", "--velar-k", "--tap-r"]
    for ticks in (4, 120):
        name = "compact"+str(ticks)
        save(name+"-early", kara(ticks), compact)
        save(name, kara(ticks), compact+["--tap-carry"])
        old = previous(root / (name+"-early"), 0)[1]
        job, new, _ = previous(root / name, 0)
        assert (old == new) == (ticks == 4)
        assert abs(pitch(struct.unpack(f"<{len(new)//2}h", new), 82800-job["pcm"]["startFrame"])-349.23) < .6
    (root / "measurements.json").write_bytes(encode(metrics))
    print("Verified vowel carry, compact short gate, exact resumes and partial mix")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
