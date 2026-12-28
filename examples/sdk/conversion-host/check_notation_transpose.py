"""Written D4 on a B-flat instrument sounds as C4, even across a key change."""
import json
import re
from check_notation_clock import fixture as clock
from check_notation_keys import fixture as keyed, worker


def transpose(d, c, o=0):
    octave = f"<octave-change>{o}</octave-change>" if o else ""
    return (f"<transpose><diatonic>{d}</diatonic><chromatic>{c}</chromatic>"
            f"{octave}</transpose>").encode()


def fixture():
    raw = re.sub(b"<harmony>.*?</harmony>", b"", keyed())
    return raw.replace(b"</attributes>", transpose(-1, -2) + b"</attributes>", 1)


def check():
    req = dict(source="musicxml@4.0", target=worker.CORE)
    meta, raw = worker.prepare(req, fixture())
    score = json.loads(raw)
    assert meta["report"]["transpositions"] == [
        dict(part=1, diatonic=-1, chromatic=-2, octaveChange=0, semitones=-2)]
    assert score["song"]["key"]["label"] == "C major"
    assert score["timeline"]["keyChanges"][0]["key"]["label"] == "Ab minor"
    assert score["notation"]["staves"][0]["initialAttributes"]["key"]["fifths"] == 2
    assert [n["pitch"] for n in score["tracks"][0]["clips"][0]["notes"]] == [60, 60]
    for fmt in ("musicxml@4.0", "mxl@4.0"):
        h, xml = worker.prepare(dict(source=worker.CORE, target=fmt), raw)
        assert h["report"]["transpositions"] == meta["report"]["transpositions"]
        assert worker.prepare(dict(req, source=fmt), xml)[1] == raw
    for steps, chromatic in [(0, 0), (-1, -2), (1, 2), (-2, -3), (2, 3), (-3, -5), (3, 5),
                            (-4, -7), (4, 7), (-5, -9), (5, 9), (-6, -11), (6, 11)]:
        for octave in (-1, 0, 1):
            if not (steps or chromatic or octave):
                continue
            tag = transpose(steps, chromatic, octave)
            src = clock().replace(b"</attributes>", tag + b"</attributes>", 1)
            _, core = worker.prepare(req, src)
            notes = json.loads(core)["tracks"][0]["clips"][0]["notes"]
            assert [n["pitch"] for n in notes] == [62 + chromatic + octave * 12] * 2
            _, out = worker.prepare(dict(source=worker.CORE, target=req["source"]), core)
            assert tag in out and worker.prepare(req, out)[1] == core
    print("38 intervals and a concert change from C major to A-flat minor matched")


if __name__ == "__main__":
    check()
