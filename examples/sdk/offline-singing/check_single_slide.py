"""One moving interval between three marked syllables."""
import base64
import json
from pathlib import Path
import sys

from check_close_reattack import FLAGS, MARK
from check_high_join import level
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_unison_core import unison
from check_voice_choices import encode
from continuous import EXTENDED, render
from mixed_entries import FULL, mapping
from negotiate import _plan_voice, _project_score


def verify(output, ticks, side, interval):
    song = json.loads(unison(68, ticks))
    clip = song["tracks"][0]["clips"][0]
    clip["notes"][-3 if side == "in" else -1]["pitch"] += interval
    score = encode(song)
    requests, expression = _project_score(score, (), None, False)
    flags = FLAGS+MARK+["--close-reattack", "--brief-reattack", "--reattack=a.lead.4", "--reattack-core"]
    caps, _ = mapping(FULL+flags)
    job, _ = _plan_voice(requests[0], caps, {}, {}, expression, True, False)
    result = render(job, caps, EXTENDED)
    states = result["checkpoints"]
    origin = job["pcm"]["startFrame"]
    start = 111600-origin
    mid = start+ticks*25
    current = base64.b64decode(result["audio"])
    part = suffix(job, states[5], 5)
    resumed = render(part, caps, EXTENDED)
    assert base64.b64decode(resumed["audio"]) == current[2*start:]
    assert resumed["checkpoints"] == states[5:]
    # Only one interval moves. Before repeatcore4 its entire ramp was used.
    old = render(part, dict(caps, reattackCore=False), EXTENDED)
    prior = current[:2*start]+base64.b64decode(old["audio"])
    assert len(current) == len(prior)
    pair = [samples(data) for data in (prior, current)]
    errors = []
    for x in pair:
        cents = [max(range(-200, 201, 5), key=lambda c: level(x, mid+t*48, 68+c/100))
                 for t in (-10, -6, 0, 6, 10)]
        errors.append(max(map(abs, cents)))
    print(ticks, side, interval, errors, flush=True)
    assert errors[1] <= 30 and errors[1] < errors[0]/2
    if ticks == 48 and interval == -7:
        (output/f"{side}.ostf").write_bytes(score)
        compare(output/f"{side}.wav", [x[mid-14400:mid+14400] for x in pair])


if __name__ == "__main__":
    output = Path(sys.argv[1])
    output.mkdir(parents=True, exist_ok=False)
    for ticks in (48, 60):
        for side in ("in", "out"):
            for interval in (-7, 7):
                verify(output, ticks, side, interval)
