"""Keep early voicing while limiting the onset rise after k in かくすかげ."""
import base64
import json
import math
from pathlib import Path
import sys
import tempfile

from check_join import rms
from check_legato import matched
from check_quick_voicing import compare, shadow, stable_window
from check_unrounded_ku import singer
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous


def verify(root):
    source = shadow()
    (root / "shadow.ostf").write_bytes(source)
    fixed = singer("extended")

    def save(label, cmd, prior=None, data=source):
        return run(data, root / label, fixed, routes={"voice.lead": cmd}, strict=True,
                   mix=True, reuse=root / prior if prior else None)

    metrics = {}
    for name in ("extended", "compact-wide"):
        plain, quick = name+"-plain", name+"-quick"
        cmd = singer(name)
        save(plain, cmd)
        cmd.append("--quick-voicing")
        save(quick, cmd, plain)
        cmd.append("--air-level")
        reports = save(name, cmd, quick)
        assert [r["mode"] for r in reports] == ["full", "reused"]
        base, a, b = matched(root, (plain, quick, name)).values()
        job, pcm, states = previous(root / name, 0)
        control, _, old_states = previous(root / quick, 0)
        assert old_states == states
        assert previous(root / name, 1) == previous(root / quick, 1)
        for key in ("sourceSha256", "units", "phonemes", "notes", "tempos", "pitchCurves", "pcm"):
            assert job[key] == control[key]
        origin = job["pcm"]["startFrame"]
        compare(root, quick, name, origin)
        rows = []
        cursor = 0
        for i, frame in ((1, 36000), (3, 48000)):
            event = 2*i+1
            assert job["phonemes"][event-1]["symbol"] == "k"
            assert states[event]["frame"] == frame
            split = frame-origin
            # Exact consonants, intervening s syllable, and gate endpoints.
            assert a[cursor:split+1] == b[cursor:split+1]
            cursor = split+959
            assert all(abs(y) <= abs(x) for x, y in zip(a[split:cursor], b[split:cursor]))
            midi = job["notes"][i]["midi"]
            windows = [stable_window(x, split, midi) for x in (base, a, b)]
            levels = [rms(x[split:split+480]) for x in (base, a, b)]
            reduction = 20*math.log10(levels[1]/levels[2])
            row = dict(frame=frame, windowMs=windows, rms=list(map(round, levels)), reductionDb=reduction)
            print(name, row, flush=True)
            assert windows[2] <= windows[1] < windows[0]
            assert 2.5 < reduction <= 3.01 and abs(levels[2]-levels[0]) < abs(levels[1]-levels[0])
            rows.append(row)
            shape = dict(job["pcm"], startFrame=frame, frameCount=job["pcm"]["frameCount"]-split)
            part = dict(job, resume=states[event], pcm=shape, phonemes=job["phonemes"][event:])
            result = render(part, job["capabilities"], PROFILES[name])
            assert base64.b64decode(result["audio"]) == pcm[2*split:]
            assert result["checkpoints"] == states[event:]
            for width in (480, 4320, 7200):
                trial = dict(part, pcm=dict(shape, frameCount=width),
                             phonemes=[dict(job["phonemes"][event], endFrame=frame+width)])
                outputs = [render(dict(trial, capabilities=c), c, PROFILES[name])["audio"]
                           for c in (control["capabilities"], job["capabilities"])]
                assert outputs[0] == outputs[1]
        assert a[cursor:] == b[cursor:] and max(map(abs, b)) < 32767
        metrics[name] = rows
    edited = json.loads(source)
    edited["tracks"][0]["clips"][0]["notes"][3]["pitch"] -= 2
    changed = encode(edited)
    modes = save("partial", cmd, name, changed)
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", cmd, data=changed)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))
    print("Verified early level, voicing windows, unchanged consonants, resumes and partial mix")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
