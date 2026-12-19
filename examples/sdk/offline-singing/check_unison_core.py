"""Measure a rearticulated /i y i/ even when no pitch slide is needed."""
import base64
import json
from math import log2
from pathlib import Path
import sys

from check_close_reattack import FLAGS, MARK
from check_high_join import level
from check_palatal_flow import compare, samples
from check_reattack_core import chain
from check_stop_ending import suffix
from check_voice_choices import encode
from continuous import COMPACT, EXTENDED, render
from mixed_entries import FULL, SMALL, mapping
from negotiate import _output_pcm, _plan_voice, _project_score, _read_map


def unison(midi, ticks):
    song = json.loads(chain())
    clip = song["tracks"][0]["clips"][0]
    for items in (clip["notes"], clip["vocalPerformances"][0]["phonemeEvents"]):
        items[-2]["duration"] = ticks
        items[-1]["start"] = items[-2]["start"]+ticks
    for note in clip["notes"][-3:]:
        note["pitch"] = midi
    return encode(song)


def measure(x, mid, midi):
    hz = 440*2**((midi-69)/12)
    low, high = [midi+12*log2(round(f/hz)) for f in (1700, 2450)]
    ratios = []
    for t in (-8, -4, 0, 4, 8):
        center = mid+48*t
        ratios.append(level(x, center, low)-level(x, center, high))
        peak = max(range(-100, 101, 5), key=lambda c: level(x, center, midi+c/100))
        assert abs(peak) <= 10, (midi, t, peak)
    return max(ratios)-min(ratios)


def verify(output, midi, ticks, singer=FULL):
    score = unison(midi, ticks)
    requests, expression = _project_score(score, (), None, False)
    flags = FLAGS+MARK+["--close-reattack", "--brief-reattack", "--reattack=a.lead.4", "--reattack-core"]
    caps, policy = mapping(singer+flags)
    profile, choices = (COMPACT, _read_map(policy)) if singer == SMALL else (EXTENDED, {})
    job, _ = _plan_voice(requests[0], caps, {}, choices, expression, True, False)
    current = render(job, caps, profile)
    states = current["checkpoints"]
    data = base64.b64decode(current["audio"])
    start = 111600-job["pcm"]["startFrame"]
    assert [s["frame"] for s in states[5:7]] == [111600, 111600+ticks*50]
    assert len(data) == 2*_output_pcm(job)["frameCount"]
    part = suffix(job, states[5], 5)
    tail = render(part, caps, profile)
    assert tail["checkpoints"] == states[5:] and base64.b64decode(tail["audio"]) == data[2*start:]
    # At unison repeatcore2 left the outgoing tract on the default ramp.
    control = render(part, dict(caps, reattackVowelCore=False), profile)
    old = data[:2*start]+base64.b64decode(control["audio"])
    if singer == SMALL or ticks >= 90:
        assert old == data
        return
    assert old[:2*(start+ticks*50-1441)] == data[:2*(start+ticks*50-1441)]
    mid = start+ticks*25
    pair = [samples(pcm) for pcm in (old, data)]
    before, after = [measure(x, mid, midi) for x in pair]
    print(midi, ticks, round(before, 2), round(after, 2), flush=True)
    assert after < 1.5
    if ticks <= 60:
        assert after < before/2
    if ticks == 48:
        (output/f"unison-{midi}.ostf").write_bytes(score)
        compare(output/f"unison-{midi}.wav", [x[mid-14400:mid+14400] for x in pair])


if __name__ == "__main__":
    output = Path(sys.argv[1])
    output.mkdir(parents=True, exist_ok=False)
    for midi in (60, 68, 72):
        for ticks in (48, 60, 84):
            verify(output, midi, ticks)
    verify(output, 68, 96)
    verify(output, 68, 48, SMALL)
