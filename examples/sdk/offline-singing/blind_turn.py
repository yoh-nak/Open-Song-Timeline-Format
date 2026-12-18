"""Factorial comparison of vowel attack and arrival on the same sung turn."""
import base64
import hashlib
import io
import json
import wave
from pathlib import Path
import secrets
import sys

from blind_phrase import blind, encode
from check_carry_arrival import sing, turn
from check_falling_carry import NAMES
from reuse import previous

CASES = tuple((name, part) for name in NAMES for part in ("lead", "duet"))
MODES = {"base": (False, False), "attack": (True, False),
         "arrival": (False, True), "revised": (True, True)}


def song():
    score = json.loads(turn())
    score["tracks"][0]["clips"][0]["notes"][2]["pitch"] = 64
    return encode(score)


def render_all(root):
    data = song()
    (root / "turn.ostf").write_bytes(data)
    prior = None
    for name in NAMES:
        for mode, (attack, arrival) in MODES.items():
            dest = root / f"{name}-{mode}"
            reports = sing(data, dest, name, arrival, prior, rise=attack)
            if prior:
                assert [r["mode"] for r in reports] == ["full", "reused"]
                assert previous(dest, 1) == previous(prior, 1)
            prior = dest
            print(dest.name, flush=True)


def page(root, cases=CASES):
    # Embed only anonymous clips. Never copy the key or a listener's answers.
    trials = []
    for i in range(1, len(cases)+1):
        path = root / "listen" / f"{i:02}.wav"
        response = dict(file=path.name, wavSha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                        heardA=None, heardB=None, naturalnessA=None, naturalnessB=None,
                        preference=None, notes=None)
        item = dict(response=response)
        with wave.open(str(path), "rb") as pair:
            if pair.getparams()[:4] != (1, 2, 48000, 442560):
                raise ValueError("unexpected comparison format")
            for side, at in (("A", 0), ("B", 233280)):
                pair.setpos(at)
                buf = io.BytesIO()
                with wave.open(buf, "wb") as out:
                    out.setparams((1, 2, 48000, 0, "NONE", "NONE"))
                    out.writeframes(pair.readframes(209280))
                item[side] = base64.b64encode(buf.getvalue()).decode("ascii")
        trials.append(item)
    template = Path(__file__).with_name("blind-turn.html").read_text(encoding="utf-8")
    (root / "compare.html").write_text(template.replace("__TRIALS__", json.dumps(trials)), encoding="utf-8")


def generate(root, seed=None):
    render_all(root)
    blind(root, secrets.randbits(63) if seed is None else seed, cases=CASES)
    page(root)


if __name__ == "__main__":
    dest = Path(sys.argv[1])
    dest.mkdir(parents=True, exist_ok=False)
    generate(dest, int(sys.argv[2]) if len(sys.argv) > 2 else None)
