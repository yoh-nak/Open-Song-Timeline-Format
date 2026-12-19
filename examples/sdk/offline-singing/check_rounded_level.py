"""Check /y/ versus /u/ in a bilingual phrase without retuning the tract."""
import base64
from copy import deepcopy
from math import dist, log10
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_front_step import center_error, pair
from check_join import rms
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_vowel_core import spectrum
from check_wind_fall import melody
from continuous import PROFILES, render
from negotiate import run
from reuse import previous
from wind_song import connected_singer, lead_choices, supported_lead


def level(x, at):
    return 20*log10(rms(x[at:at+1440])/32768)


def sweep(job, states, name):
    # Start with identical incoming filter state for each contrast.
    part = deepcopy(suffix(job, states[26], 26))
    part["phonemes"] = part["phonemes"][:3]
    part["pcm"]["frameCount"] = part["phonemes"][-1]["endFrame"]-states[26]["frame"]
    caps = job["capabilities"]
    rows = []
    for midi in (69, 72, 74, 76, 78, 80):
        part["notes"][16]["midi"] = midi
        hz = 440*2**((midi-69)/12)
        shapes = []
        for symbol in ("y", "u"):
            part["phonemes"][1]["symbol"] = symbol
            before, after = pair(part, caps, PROFILES[name], "roundedLevel")
            if midi == 69:
                assert before == after
            assert before[:4368] == after[:4368] and before[8232:] == after[8232:]
            assert abs(center_error(after, 6300, midi)) <= 15
            shapes.append([spectrum(x[3600:9000], hz, 5400) for x in (before, after)])
        a, b = [dist(*column) for column in zip(*shapes)]
        change = max(dist(*v) for v in shapes)
        rows.append((a, b, change))
    print(name, "min separation", min(r[1] for r in rows),
          "max drift", max(r[2] for r in rows), flush=True)
    assert all(b > .95*a and drift < .04 for a, b, drift in rows)


def check(output, root):
    data = melody()
    (output/"rounded.ostf").write_bytes(data)
    (output/"lead.json").write_bytes(lead_choices(data))
    prior = None
    for name in ("extended", "compact-wide", "compact"):
        cmd = supported_lead(name)+["--nasal-slide", "--nasal-curve", "--nasal-register", "--rounded-level"]

        def save(score, label, reuse=None):
            return run(score, root/label, connected_singer("compact-wide"), routes={"voice.lead": cmd},
                       voice_choices={"voice.lead": lead_choices(score)}, strict=True, mix=True,
                       reuse=root/reuse if reuse else None)

        reports = save(data, name, prior)
        if prior:
            assert [r["mode"] for r in reports] == ["full", "reused"]
            assert previous(root/name, 1)[1] == previous(root/prior, 1)[1]
        prior = name
        job, pcm, states = previous(root/name, 0)
        caps = job["capabilities"]
        assert caps["roundedLevel"]
        assert job["phonemes"][27]["symbol"] == ("u" if name == "compact" else "y")
        old = render(job, dict(caps, roundedLevel=False), PROFILES[name])
        assert old["checkpoints"] == states
        before, after = samples(base64.b64decode(old["audio"])), samples(pcm)
        origin = job["pcm"]["startFrame"]
        assert origin == 21600 and len(before) == len(after) == 211680
        assert max(map(abs, after)) < 32767
        compare(output/f"{name}.wav", (before, after))
        gap = [level(x, 175200-origin)-level(x, 189240-origin) for x in (before, after)]
        print(name, "ma minus mu", gap, flush=True)
        assert 0 < gap[0]-gap[1] <= 4.01 and abs(gap[1]) < abs(gap[0])
        for k in (26, 27, 28):
            tail = render(suffix(job, states[k], k), caps, PROFILES[name])
            assert tail["checkpoints"] == states[k:]
            assert base64.b64decode(tail["audio"]) == pcm[2*(states[k]["frame"]-origin):]
        if name != "compact":
            sweep(job, states, name)
        if name == "extended":
            edit = melody(75)
            modes = save(edit, "edited", name)
            assert [r["mode"] for r in modes] == ["partial", "reused"]
            save(edit, "fresh")
            assert previous(root/"edited", 0) == previous(root/"fresh", 0)
            assert (root/"edited/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()


if __name__ == "__main__":
    output = Path(sys.argv[1])
    output.mkdir(parents=True, exist_ok=False)
    with TemporaryDirectory() as temp:
        check(output, Path(temp))
