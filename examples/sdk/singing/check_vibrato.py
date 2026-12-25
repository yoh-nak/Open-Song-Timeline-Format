"""Measure pitch modulation from PCM and export a level-matched lead comparison."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from check_air import write_audio
from check_legato import pitch, source_bytes
from ostf_sdk._singing import _plan, _render


def moving(plan, rate, depth):
    return dict(plan, previewVibrato={"lead": dict(rateHz=rate, depthCents=depth)})


def measure(pcm, rate, depth):
    # Sample a 2 s plateau every 10 ms, including three internal note boundaries.
    cents = [100 * (pitch(pcm, t) - 62) for t in range(9600, 57600, 240)]
    crossings = [i - a/(b-a) for i, (a, b) in enumerate(zip(cents, cents[1:])) if a <= 0 < b]
    speed = 100 * (len(crossings)-1) / (crossings[-1]-crossings[0])
    amplitude = (max(cents) - min(cents)) / 2
    print("Hz, peak cents, mean cents", round(speed, 3), round(amplitude, 2),
          round(sum(cents)/len(cents), 2))
    assert abs(speed-rate) < .04 and abs(amplitude-depth) < 1.5
    assert abs(sum(cents)/len(cents)) < 1


def check(directory=None):
    raw = source_bytes()
    plan = _plan(raw, ["lead"])
    score = json.loads(raw)
    for note in score["tracks"][0]["clips"][0]["notes"][:4]:
        note["pitch"] = 62
    steady = _plan(json.dumps(score).encode(), ["lead"])
    for singer in ("warm", "bright"):
        cast = {"lead": singer}
        dry = _render(plan, cast)
        wet = _render(moving(plan, 5.5, 25), cast)
        assert dry == _render(moving(plan, 5.5, 0), cast)
        assert wet == _render(moving(plan, 5.5, 25), cast)
        assert dry[:4321] == wet[:4321] and dry[6000:12000] != wet[6000:12000]
        assert not any(wet[88125:90000])
        for hz, depth in [(5.5, 25), (4, 12)]:
            held = moving(steady, hz, depth)
            pcm = _render(held, cast)
            measure(pcm, hz, depth)
            rows = held["events"]
            merged = [dict(rows[0], end=rows[3]["end"])] + rows[4:]
            assert pcm == _render(dict(held, events=merged), cast)
        if directory:
            directory.mkdir(exist_ok=True, parents=True)
            (directory/"lead.ostf").write_bytes(raw)
            write_audio(directory/(singer+"-dry.wav"), dry)
            write_audio(directory/(singer+"-vibrato.wav"), wet)

    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        cmd = [sys.executable, "-B", str(Path(__file__).with_name("preview.py"))]
        for args in [[], ["--vibrato","lead","5.5","25"]]:
            dest = root/("wet" if args else "dry")
            subprocess.run(cmd+[str(dest), "--tracks", "lead", "upper", *args], check=True)
        for name in ("source.ostf","voices.mid"):
            assert (root/"dry"/name).read_bytes() == (root/"wet"/name).read_bytes()
        saved = json.loads((root/"wet/plan.json").read_bytes())
        assert saved["previewVibrato"] == {"lead": {"rateHz":5.5,"depthCents":25}}
        assert (root/"dry/warm.wav").read_bytes() != (root/"wet/warm.wav").read_bytes()
        for args in [["lead","nan","10"], ["lead","6","61"], ["other","5","10"],
                     ["lead","5","10","--vibrato","lead","5","20"]]:
            result = subprocess.run(cmd+[str(root/"invalid"),"--vibrato",*args], capture_output=True)
            assert result.returncode == 2 and not (root/"invalid").exists()
    print("PASS continuous pitch, zero depth, release silence, CLI and MIDI isolation")


if __name__ == "__main__":
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
