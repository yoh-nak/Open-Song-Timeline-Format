"""Compare periodic upper harmonics before a rest on two accented stems."""
import cmath
from concurrent.futures import ProcessPoolExecutor
import math
from pathlib import Path
import sys

from check_accent_release import COMPACT, EXTENDED, ON, compare, db, marked, previous, read_stem, sing
from check_nasal_leap import pulse_positions, suffix


def prepare(args):
    root, label = args
    flags = ON + ([] if label == "before" else ["--clear-rest-e"])
    data = marked(label != "normal")
    (root/f"{label}.ostf").write_bytes(data)
    sing(data, root/label, COMPACT+flags, {"voice.lead": EXTENDED+flags})
    print(label, flush=True)


def generate(root):
    root.mkdir(parents=True)
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(prepare, [(root, label) for label in ("before", "after", "normal")]))


def tilt(x, phase):
    # Hann-weighted projection onto the varying oscillator phase.
    assert len(x) == len(phase) == 2400
    window = [y*math.sin(math.pi*i/2399)**2 for i, y in enumerate(x)]
    energy = [abs(sum(y*cmath.exp(-1j*math.tau*k*t) for y, t in zip(window, phase)))**2
              for k in range(1, 14)]
    return 10*math.log10(sum(energy[4:])/sum(energy[:4]))


def verify(root):
    assert (root/"before.ostf").read_bytes() == (root/"after.ostf").read_bytes()
    for v, profile in enumerate(("extended", "compact")):
        j, x, p = previous(root/"before/dry", v)
        k, y, q = previous(root/"after/dry", v)
        assert p == q and j["pcm"] == k["pcm"] and j["phonemes"] == k["phonemes"]
        assert k["capabilities"]["clearRestE"] and j["capabilities"]["engineId"] != k["capabilities"]["engineId"]
        start = p[27]["frame"]-j["pcm"]["startFrame"]
        stop = j["phonemes"][27]["endFrame"]-j["pcm"]["startFrame"]
        assert stop-start == 40000 and j["phonemes"][27]["symbol"] == "e"
        assert x != y and x[:2*(stop-12480)] == y[:2*(stop-12480)] and x[2*stop:] == y[2*stop:]
        phase = pulse_positions(suffix(j, p[27], 27), x[2*start:], profile)
        assert phase == pulse_positions(suffix(k, q[27], 27), y[2*start:], profile)
        stems = [read_stem(root/label/f"{v}.wav") for label in ("before", "after")]
        compare(root/f"ending-{v}.wav", [s[start-14400:stop+9600] for s in stems])
        for a in (start+19200, stop-4800):
            levels = [db(stem[a:a+2400]) for stem in stems]
            ratios = [tilt(stem[a:a+2400], phase[a-start:a-start+2400]) for stem in stems]
            print(profile, a-start, ratios, levels, flush=True)
            assert abs(levels[1]-levels[0]) < .25
            if a == stop-4800:
                assert 4 < ratios[1]-ratios[0] < 7
            else:
                assert ratios[0] == ratios[1]
        # A 500 ms /e/ must reproduce the same suffix with the switch off.
        job, pcm, pts = previous(root/"normal/dry", v)
        part = suffix(job, pts[27], 27)
        assert job["phonemes"][27]["endFrame"]-pts[27]["frame"] == 24000
        part["capabilities"]["clearRestE"] = False
        pulse_positions(part, pcm[2*(pts[27]["frame"]-job["pcm"]["startFrame"]):], profile)
    for name in ("0", "1", "mix"):
        stems = [read_stem(root/label/f"{name}.wav") for label in ("before", "after")]
        path = root/f"compare-{name}.wav"
        compare(path, stems)
        pair = read_stem(path)
        n = len(stems[0])
        assert abs(db(pair[:n])-db(pair[-n:])) < .001


if __name__ == "__main__":
    target = Path(sys.argv[1])
    if len(sys.argv) == 2:
        generate(target)
    verify(target)
