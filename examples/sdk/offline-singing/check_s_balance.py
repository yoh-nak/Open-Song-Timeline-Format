"""Compare the same s release across six vowel targets and two sets of voice clocks."""
import base64
from copy import deepcopy
from pathlib import Path
import statistics
import sys
import tempfile

from check_palatal_flow import compare, samples
from check_s_release import check, db
from check_voice_choices import encode
from continuous import PROFILES, render
from reuse import previous


def matrix(job, profile, old, width, seeds):
    part = deepcopy(job)
    part["phonemes"] = part["phonemes"][:2]
    left, right = part["phonemes"]
    cut = right["startFrame"]
    left["startFrame"], right["endFrame"] = cut-width, cut+960
    part["pcm"].update(startFrame=cut-width, frameCount=width+960)
    part["notes"][0]["endFrame"] = cut+960
    rows = []
    for symbol in "aeiouy":
        right["symbol"] = symbol
        for k in seeds:
            part["voice"]["id"] = f"voice.seed.{k}"
            a, b = [render(part, caps, profile) for caps in (old, job["capabilities"])]
            assert a["checkpoints"] == b["checkpoints"]
            x, y = [samples(base64.b64decode(reply["audio"])) for reply in (a, b)]
            assert x[:width-288] == y[:width-288] and x[width-1:] == y[width-1:]
            before, after = [db(z, width)-db(z, width+48) for z in (x, y)]
            if before <= 3:
                assert x == y
            assert abs(after) <= abs(before)
            rows.append(dict(frames=width, ipa=symbol, seed=k, before=before, after=after))
    for key in ("before", "after"):
        values = [abs(r[key]) for r in rows]
        print(key, statistics.mean(values), max(values), flush=True)
    assert max(abs(r["after"]) for r in rows) < 10
    assert sum(abs(r["after"]) for r in rows) < .75*sum(abs(r["before"]) for r in rows)
    return rows


def verify(root):
    check(root)
    results = {}
    for name in ("extended", "compact-wide"):
        job, pcm, states = previous(root / name, 0)
        profile = PROFILES[name]
        old = deepcopy(job["capabilities"])
        assert old.pop("sReleaseBalance")
        old["engineId"] = old["engineId"].replace("-srelease2-", "-srelease-")
        old["timing"]["lookaheadFrames"] -= 432
        reply = render(job, old, profile)
        assert reply["checkpoints"] == states
        x, y = samples(base64.b64decode(reply["audio"])), samples(pcm)
        cut = states[4]["frame"]-job["pcm"]["startFrame"]
        assert x[:cut-288] == y[:cut-288] and x[cut-1:] == y[cut-1:]
        assert db(x, cut)-db(y, cut) > 1
        compare(root / (name+"-balance-ab.wav"), (x, y))
        results[name] = (matrix(job, profile, old, 960, range(8))
                         + matrix(job, profile, old, 1440, range(8, 16)))
    (root / "balance.json").write_bytes(encode(results))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
