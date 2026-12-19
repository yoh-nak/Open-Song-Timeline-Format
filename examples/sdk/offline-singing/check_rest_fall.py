"""Move the following English vowel away from a short French ending."""
from pathlib import Path
import sys

from check_close_reattack import FLAGS, MARK
from check_short_fall import falling_score, verify
from mixed_entries import FULL, SMALL, mapping
from negotiate import _mix_pcm, _mix_plan, _plan_voice, _project_score, exchange
from reuse import render


def check_edit(gap=96, *, entry_level=False):
    lead = FULL+FLAGS+MARK+["--close-reattack", "--brief-reattack", "--reattack=a.lead.4", "--reattack-core"]
    if entry_level:
        lead.append("--rest-entry-level")
    engines = [(cmd, mapping(cmd)[0]) for cmd in (lead, FULL+FLAGS)]

    def mix(gap, prior=(None, None), interval=-7):
        requests, expansions = _project_score(falling_score(interval, gap), (), None, False)
        jobs = [(cmd, _plan_voice(req, caps, {}, {}, expansions, True, False)[0])
                for req, (cmd, caps) in zip(requests, engines, strict=True)]
        results = [render(cmd, job, saved, exchange)
                   for (cmd, job), saved in zip(jobs, prior, strict=True)]
        saved = [(job, pcm, reply["checkpoints"]) for job, reply, pcm in results]
        modes = [reply["mode"] for _, reply, _ in results]
        return saved, _mix_pcm(_mix_plan(jobs), results), modes

    old, baseline, _ = mix(0)
    changed, edited, modes = mix(gap, old)
    print(modes, flush=True)
    # A moved phoneme invalidates the lead checkpoints.
    assert modes == ["full", "reused"]
    fresh, reference, _ = mix(gap)
    assert changed == fresh and edited == reference and edited != baseline
    assert old[1][1] == changed[1][1]
    retuned, partial, modes = mix(gap, changed, -5)
    print(modes, flush=True)
    assert modes == ["partial", "reused"]
    fresh, reference, _ = mix(gap, interval=-5)
    assert retuned == fresh and partial == reference and partial != edited
    edge = 114000-old[0][0]["pcm"]["startFrame"]
    assert old[0][1][2*edge:2*(edge+1812)] != changed[0][1][2*edge:2*(edge+1812)]


if __name__ == "__main__":
    output = Path(sys.argv[1])
    output.mkdir(parents=True, exist_ok=False)
    cuts = [verify(output, -7, gap=g) for g in (0, 1, 6, 12, 24, 96, 240)]
    assert 0 == cuts[0] < cuts[1] < cuts[2] < cuts[3]
    assert max(cuts[3:])-min(cuts[3:]) < .001
    verify(output, -7, SMALL, 96)
    check_edit()
