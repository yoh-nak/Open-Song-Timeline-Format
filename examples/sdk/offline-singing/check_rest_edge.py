"""Measure the last voiced sample independently of the phrase fade."""
import base64
from pathlib import Path
import sys

from check_close_reattack import FLAGS, MARK
from check_palatal_flow import compare, samples
from check_rest_fall import check_edit
from check_short_fall import falling_score
from check_stop_ending import suffix
from continuous import COMPACT, EXTENDED, render
from mixed_entries import FULL, SMALL, mapping
from negotiate import _plan_voice, _project_score, _read_map


def check(output, singer):
    cmd = singer+FLAGS+MARK+["--close-reattack", "--brief-reattack", "--reattack=a.lead.4", "--reattack-core"]
    caps, policy = mapping(cmd)
    profile, rules = (COMPACT, _read_map(policy)) if singer == SMALL else (EXTENDED, {})
    name = "compact" if singer == SMALL else "extended"
    for gap in (0, 24, 120, 144, 192, 240, 288):
        score = falling_score(-7, gap)
        requests, expansions = _project_score(score, (), None, False)
        job, _ = _plan_voice(requests[0], caps, {}, rules, expansions, True, False)
        result = render(job, caps, profile)
        states = result["checkpoints"]
        origin = job["pcm"]["startFrame"]
        start = 114000-origin
        stop = 118200-origin
        onset = stop+50*gap
        assert states[7]["frame"] == onset+origin
        part = suffix(job, states[6], 6)
        old = render(part, dict(caps, restEdge=False), profile)
        new = render(part, caps, profile)
        data = base64.b64decode(result["audio"])
        assert base64.b64decode(new["audio"]) == data[2*start:]
        assert new["checkpoints"] == old["checkpoints"] == states[6:]
        prior = data[:2*start]+base64.b64decode(old["audio"])
        assert prior[:2*(stop-144)] == data[:2*(stop-144)]
        assert not any(data[2*stop:2*onset]) and prior[2*stop:] == data[2*stop:]
        before, after = samples(prior), samples(data)
        print(name, gap, before[stop-1], after[stop-1], flush=True)
        if gap <= 120:
            assert prior == data
        if gap:
            assert after[stop-1] == 0
        if gap >= 192:
            assert abs(before[stop-1]) > 0
        if gap == 240:
            (output/f"{name}.ostf").write_bytes(score)
            compare(output/f"{name}.wav", [x[stop-9600:onset+12000] for x in (before, after)])


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    folder.mkdir(parents=True, exist_ok=False)
    for singer in (FULL, SMALL):
        check(folder, singer)
    check_edit(240)
