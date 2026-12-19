"""Compare one marked Spanish to Mandarin slide across two IPA inventories."""
import base64
from math import log10
from pathlib import Path
import sys

from check_high_join import level
from check_join import rms
from check_palatal_flow import compare, samples
from check_reattack_support import FLAGS
from check_stop_ending import suffix
from check_wide_reentry import EDGE, peaks, source
from continuous import COMPACT, EXTENDED, render
from mixed_entries import FULL, SMALL, mapping
from negotiate import _plan_voice, _project_score, _read_map

MARK = ["--reattack=a.lead.3", "--reentry-slide", "--reattack-support",
        "--wide-reentry-slide", "--slide-landing"]


def sing(requests, expansions, singer, enabled):
    profile = EXTENDED if singer == FULL else COMPACT
    cmd = singer+FLAGS+MARK+(["--close-reattack"] if enabled else [])
    caps, policy = mapping(cmd)
    rules = {} if singer == FULL else _read_map(policy)
    job, audit = _plan_voice(requests[0], caps, {}, rules, expansions, True, False)
    assert not job["unsupported"]
    approximations = [(d["language"], d["source"], d["requested"]) for d in audit["ipaDecisions"]
                      if d["action"] == "approximation"]
    assert approximations == ([] if singer == FULL else [
        ("ja", "ɯ", "u"), ("en", "ɑ", "a"), ("zh", "y", "i"), ("fr", "ɛ", "e")])
    result = render(job, caps, profile)
    data = base64.b64decode(result["audio"])
    assert len(data) == 231480*2 and job["pcm"]["startFrame"] == 21000
    if enabled:
        checkpoints = result["checkpoints"]
        assert checkpoints[5]["frame"] == 156000
        tail = render(suffix(job, checkpoints[5], 5), caps, profile)
        assert base64.b64decode(tail["audio"]) == data[2*EDGE:]
        assert tail["checkpoints"] == checkpoints[5:]
    return job, samples(data)


def dip(x):
    def db(t):
        center = EDGE+48*t
        return 20*log10(rms(x[center-240:center+240])/32768)
    return .5*(db(-48)+db(48))-db(0)


def colour(x, midi):
    # H2 to H4 balance on the second vowel, before automatic vibrato.
    return level(x, EDGE+4800, midi+12)-level(x, EDGE+4800, midi+24)


def verify(output, step):
    score = source(step)
    requests, expansions = _project_score(score, (), None, False)
    old, before = sing(requests, expansions, FULL, False)
    native, after = sing(requests, expansions, FULL, True)
    mapped, compact = sing(requests, expansions, SMALL, True)
    for field in ("units", "pcm", "notes", "pitchCurves", "tempos"):
        assert old[field] == native[field] == mapped[field]
    assert old["phonemes"] == native["phonemes"]
    assert [p["symbol"] for p in native["phonemes"][4:6]] == ["i", "y"]
    assert [p["symbol"] for p in mapped["phonemes"][4:6]] == ["i", "i"]
    assert before[:EDGE-2304] == after[:EDGE-2304]
    paths = [peaks(x, step) for x in (before, after, compact)]
    print(step, paths, flush=True)
    print("dip", [round(dip(x), 2) for x in (before, after, compact)],
          "H2/H4", [round(colour(x, 75+step), 2) for x in (after, compact)], flush=True)
    assert all(abs(a-b) <= 30 for a, b in zip(paths[1], paths[2]))
    assert abs(paths[1][4]-paths[1][2]) < abs(paths[0][4]-paths[0][2])
    assert 5 < dip(after) < 14 and 5 < dip(compact) < 14
    label = "up" if step > 0 else "down"
    (output/(label+".ostf")).write_bytes(score)
    a, b, c = [x[EDGE-19200:EDGE+24000] for x in (before, after, compact)]
    compare(output/(label+".wav"), [a, b])
    compare(output/(label+"-switch.wav"), [b, c])


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    folder.mkdir(parents=True, exist_ok=False)
    for step in (-7, 7):
        verify(folder, step)
