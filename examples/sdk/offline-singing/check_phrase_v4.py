"""Check descending /n/ across two bilingual voice assignments and a curve edit."""
import base64
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys

from check_connected_lines import ON, compare, db, previous, read_stem, samples, source, suffix, take
from check_upper_n import whole
from continuous import PROFILES, render

BASE = ON+["--curved-oi-level", "--falling-n"]
NEW = ["--phrase-v4"]


def prepare(args):
    root, label = args
    modes = take(source(label == "fresh"), root/label, NEW if label.endswith("4") or label == "fresh" else BASE,
                 label.startswith("swap"))
    assert modes == ["full", "full"]


def generate(root):
    root.mkdir(parents=True)
    (root/"lines.ostf").write_bytes(source())
    (root/"edit.ostf").write_bytes(source(True))
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(prepare, [(root, label) for label in ("v3", "v4", "swap3", "swap4", "fresh")]))
    assert take(source(True), root/"edit", NEW, False, root/"v4") == ["partial", "reused"]


def verify(root):
    from check_pulse_phase import pulse_positions
    for prefix, name in (("v", "extended"), ("swap", "compact")):
        prior, current = [root/(prefix+n) for n in ("3", "4")]
        for voice in (0, 1):
            old, raw, checkpoints = previous(prior, voice)
            job, pcm, states = previous(current, voice)
            assert not job["unsupported"] and job["capabilities"]["nasalFocus"]
            assert all(old[k] == job[k] for k in ("notes", "units", "phonemes", "pitchCurves", "pcm"))
            assert job["pcm"] == previous(current, 0)[0]["pcm"]
            assert previous(root/"edit", voice) == previous(root/"fresh", voice)
            if voice:
                assert pcm == raw and states == checkpoints
                continue
            assert pulse_positions(old, raw, name) == pulse_positions(job, pcm, name)
            origin = job["pcm"]["startFrame"]
            x, y = samples(raw), samples(pcm)
            assert max(map(abs, y)) < 32767
            for k in (6, 29):
                assert job["phonemes"][k]["symbol"] == "n"
                a, b = [z["frame"]-origin for z in states[k:k+2]]
                levels = [whole(z, a, b) for z in (x, y)]
                print(name, k, *(round(t, 3) for t in levels), flush=True)
                assert levels[1] < levels[0]
                if k == 6:
                    assert db(y[a:a+960]) < db(y[a-1920:a-960])-2
                    pair = [list(z[a-12000:b+12000]) for z in (x, y)]
                    # Fade only the two cut edges of the excerpt.
                    for z in pair:
                        for i in range(240):
                            z[i] = round(z[i]*i/240)
                            z[-1-i] = round(z[-1-i]*i/240)
                    matched(root/f"{name}-ne.wav", pair)
            part = suffix(job, states[6], 6)
            reply = render(part, job["capabilities"], PROFILES[name])
            offset = states[6]["frame"]-origin
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[6:]
        matched(root/f"{name}-mix.wav", [read_stem(folder/"mix.wav") for folder in (prior, current)])
    assert (root/"edit/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert (root/"edit/mix.wav").read_bytes() != (root/"v4/mix.wav").read_bytes()


def matched(path, pair):
    compare(path, pair)
    ab = read_stem(path)
    n = len(pair[0])
    assert len(ab) == 2*n+24000 and not any(ab[n:n+24000])
    assert abs(db(ab[:n])-db(ab[-n:])) < .001


if __name__ == "__main__":
    target = Path(sys.argv[1])
    if sys.argv[2:] != ["--verify"]:
        generate(target)
    verify(target)
