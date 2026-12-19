"""Measure wide descending /z/ on the same bilingual melody and PCM clock."""
import base64
import json
from copy import deepcopy
from math import log2
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

import continuous
from check_front_join import span
from check_front_step import pair
from check_palatal_flow import compare, samples
from check_sibilant import band_share
from check_stop_ending import suffix
from check_upper_n import whole
from check_wind_fall import melody, slope
from continuous import PROFILES, render
from negotiate import run
from reuse import previous
from wind_song import connected_singer, encode, lead_choices, supported_lead


def trajectory(job, caps, profile):
    phases = []
    pulse = continuous.glottal_pulse

    def observe(phase, *args):
        phases.append(phase)
        return pulse(phase, *args)

    with patch.object(continuous, "glottal_pulse", observe):
        assert render(job, caps, profile)["pcm"] == job["pcm"]
    return [69+12*log2(((b-a) % 1)*48000/440) for a, b in zip(phases, phases[1:])]


def sweep(job, states, name):
    part = deepcopy(suffix(job, states[27], 27))
    part["phonemes"] = part["phonemes"][:3]
    part["phonemes"][-1]["endFrame"] = 199200
    part["pcm"]["frameCount"] = 11400
    caps = job["capabilities"]
    profile = PROFILES[name]
    timing(part, caps, profile, name)
    rows = []
    for interval in (12, 13, 14, 15, 16, 17, 18, 19, -13):
        part["notes"][16]["midi"] = 62+interval
        old, new = pair(part, caps, profile, "wideZSlide")
        if not 13 <= interval <= 18:
            assert old == new
            continue
        middle = samples(base64.b64decode(render(part, dict(caps, wideZSupport=False), profile)["audio"]))
        assert middle[:5688] == new[:5688] and middle[9000:] == new[9000:]
        assert abs(band_share(middle[6360:7320])-band_share(new[6360:7320])) < .025
        pitch = trajectory(part, caps, profile)
        assert abs(pitch[5398]-62-interval) < .01
        assert abs(pitch[7199]-62-interval/2) < .01 and abs(pitch[8999]-62) < .01
        assert max(abs(a-b) for a, b in zip(pitch[5398:9000], pitch[5399:9001])) < .01
        rows.append([slope(x, 5400) for x in (old, new)]
                    + [whole(x, 5400, 9000) for x in (old, new, middle)])
    means = [sum(col)/len(rows) for col in zip(*rows)]
    print(name, means, "faster changes reduced", sum(r[1] < r[0] for r in rows), flush=True)
    assert means[3] < means[4] - .5, means
    assert means[1] < .75*means[0] and all(r[1] < r[0] for r in rows)
    part["notes"][16]["midi"] = 76
    for kind in ("short", "gap", "bend"):
        trial = deepcopy(part)
        left, z = trial["phonemes"][:2]
        if kind == "short":
            left["endFrame"] = z["startFrame"] = z["endFrame"]-1440
        elif kind == "gap":
            left["endFrame"] -= 48
        else:
            note = trial["notes"][16]
            trial["pitchCurves"].append(dict(id="bend.mu", targetNoteId=note["id"], unit="cents",
                interpolation="linear", points=[dict(at=5520, frame=note["startFrame"], value=15)]))
        a, b = pair(trial, caps, profile, "wideZSlide")
        assert a == b, kind


def timing(part, caps, profile, name):
    trial = deepcopy(part)
    left, z = trial["phonemes"][:2]
    largest = 0.
    deltas = []
    brief = []
    for target in (55, 62, 67):
        trial["notes"][16]["midi"] = target+14
        trial["notes"][17]["midi"] = target
        for ms in (36, 40, 48, 55, 60, 75, 100):
            left["endFrame"] = z["startFrame"] = z["endFrame"]-48*ms
            edge = 9000-48*ms
            pitches = trajectory(trial, caps, profile)[edge-2:9000]
            assert abs(pitches[0]-target-14) < .01 and abs(pitches[-1]-target) < .01
            steps = [a-b for a, b in zip(pitches, pitches[1:])]
            assert min(steps) > -.0001 and max(steps) < .013
            largest = max(largest, max(steps))
            a, b = pair(trial, caps, profile, "wideZSupport")
            assert a[:edge+288] == b[:edge+288] and a[9000:] == b[9000:]
            deltas.append(whole(b, edge, 9000)-whole(a, edge, 9000))
            old = samples(base64.b64decode(render(trial, dict(caps, briefZLevel=False), profile)["audio"]))
            if target != 62 or ms >= 70:
                assert old == b
            else:
                assert old[:edge-1536] == b[:edge-1536] and old[edge+960:] == b[edge+960:]
                brief.append(whole(b, edge, 9000)-whole(old, edge, 9000))
    print(name, "brief level change dB", brief, flush=True)
    assert max(brief) <= .1 and sum(brief)/len(brief) < -.5
    print(name, "max semitones/frame", largest, "gain effect dB",
          min(deltas), max(deltas), sum(deltas)/len(deltas), flush=True)


def earlier_offset(left, right, notes, curves, phones, smooth=False, *, wide_z=False):
    # Reproduce the previous 36–60 ms ramp for this comparison only.
    value = current_offset(left, right, notes, curves, phones, smooth, wide_z=wide_z)
    if wide_z and right["symbol"] == "z" and value > 1200:
        return value*continuous._ease((right["endFrame"]-right["startFrame"]-1728)/1152)
    return value


current_offset = continuous._consonant_offset


def shorter(output, root, save, name):
    song = json.loads(melody())
    events = song["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    left, z = events[-4:-2]
    left["duration"] += 36
    z["start"] += 36
    z["duration"] -= 36
    score = encode(song)
    (output/"short-z.ostf").write_bytes(score)
    save(score, "short-z", name)
    job, pcm, states = previous(root/"short-z", 0)
    caps = job["capabilities"]
    profile = PROFILES[name]
    assert states[28]["frame"] == 194550
    with patch.object(continuous, "_consonant_offset", earlier_offset):
        control = render(job, caps, profile)
    before, after = samples(base64.b64decode(control["audio"])), samples(pcm)
    edge = 194550-job["pcm"]["startFrame"]
    assert len(before) == len(after) and before[:edge-1536] == after[:edge-1536]
    dry = render(job, dict(caps, briefZLevel=False), profile)
    unbalanced = samples(base64.b64decode(dry["audio"]))
    assert unbalanced[:edge-1536] == after[:edge-1536] and unbalanced[edge+960:] == after[edge+960:]
    levels = [(span(x, edge), whole(x, edge, edge+2250), band_share(x[edge:edge+960]))
              for x in (unbalanced, after)]
    print("brief gain", levels, flush=True)
    assert levels[1][0] < levels[0][0] and levels[1][1] < levels[0][1]
    assert abs(levels[1][2]-levels[0][2]) < .02
    compare(output/"short-level.wav", (unbalanced, after))
    for k in (27, 28, 29):
        resumed = render(suffix(job, states[k], k), caps, profile)
        offset = states[k]["frame"]-job["pcm"]["startFrame"]
        assert base64.b64decode(resumed["audio"]) == pcm[2*offset:]
    print("short-z", [(span(x, edge), whole(x, edge, edge+2250)) for x in (before, after)], flush=True)
    compare(output/"short-z.wav", (before, after))


def check(output, root):
    score = melody()
    (output/"wide-z.ostf").write_bytes(score)
    (output/"lead.json").write_bytes(lead_choices(score))
    prior = None
    for name in ("extended", "compact-wide", "compact"):
        cmd = supported_lead(name)+["--nasal-slide", "--nasal-curve", "--nasal-register",
                                     "--rounded-level", "--wide-z-slide"]

        def save(source, label, reuse=None):
            return run(source, root/label, connected_singer("compact-wide"), routes={"voice.lead": cmd},
                       voice_choices={"voice.lead": lead_choices(source)}, strict=True, mix=True,
                       reuse=root/reuse if reuse else None)

        reports = save(score, name, prior)
        if prior:
            assert [r["mode"] for r in reports] == ["full", "reused"]
            assert previous(root/name, 1)[1] == previous(root/prior, 1)[1]
        prior = name
        job, pcm, states = previous(root/name, 0)
        caps = job["capabilities"]
        assert caps["wideZSlide"]
        old = render(job, dict(caps, wideZSlide=False), PROFILES[name])
        before, after = samples(base64.b64decode(old["audio"])), samples(pcm)
        origin = job["pcm"]["startFrame"]
        assert origin == 21600 and len(before) == len(after) == 211680
        edge = 193200-origin
        assert before[:edge-864] == after[:edge-864]
        compare(output/f"{name}.wav", (before, after))
        measures = [[span(x, edge), slope(x, edge), whole(x, edge, edge+3600),
                     band_share(x[edge+960:edge+1920])] for x in (before, after)]
        print(name, measures, flush=True)
        assert measures[1][1] < measures[0][1] and measures[1][3] > .04
        for k, frame in ((27, 187800), (28, 193200), (29, 196800)):
            assert states[k]["frame"] == frame
            tail = render(suffix(job, states[k], k), caps, PROFILES[name])
            assert tail["checkpoints"] == states[k:]
            assert base64.b64decode(tail["audio"]) == pcm[2*(frame-origin):]
        sweep(job, states, name)
        if name == "extended":
            shorter(output, root, save, name)
            high = melody(80)
            (output/"descent.ostf").write_bytes(high)
            (output/"descent-lead.json").write_bytes(lead_choices(high))
            save(high, "high", name)
            high_job, high_pcm, _ = previous(root/"high", 0)
            control = render(high_job, dict(high_job["capabilities"], wideZSupport=False), PROFILES[name])
            descent = samples(base64.b64decode(control["audio"])), samples(high_pcm)
            assert descent[0][:edge+288] == descent[1][:edge+288]
            assert descent[0][edge+3600:] == descent[1][edge+3600:]
            ranges = [whole(x, edge, edge+3600) for x in descent]
            print("80 to 62", ranges, flush=True)
            assert ranges[1] < ranges[0]
            compare(output/"descent.wav", descent)
            edit = melody(75)
            modes = save(edit, "edited", name)
            assert [r["mode"] for r in modes] == ["partial", "reused"]
            save(edit, "fresh")
            assert previous(root/"edited", 0) == previous(root/"fresh", 0)
            assert (root/"edited/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()


if __name__ == "__main__":
    output = Path(sys.argv[1])
    output.mkdir(parents=True, exist_ok=False)
    with TemporaryDirectory() as temp:
        check(output, Path(temp))
