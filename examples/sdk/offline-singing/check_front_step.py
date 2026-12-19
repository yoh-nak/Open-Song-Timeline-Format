"""Compare short rising and falling front vowels with the same OSTF clocks."""
import base64
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_front_join import span
from check_high_join import level
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_unison_core import unison
from check_voice_choices import encode
from continuous import COMPACT_WIDE, EXTENDED, _syllable_slide, render
from mixed_entries import BASE, LINE, OPTIONS, mapping, sing_line
from negotiate import _plan_voice, _project_score
from reuse import previous


def phrase(midi, ticks, step, edit=False):
    song = json.loads(unison(midi, ticks))
    notes = song["tracks"][0]["clips"][0]["notes"]
    notes[-3]["pitch"] += step
    notes[-1]["pitch"] += step if not edit else -step
    return encode(song)


def pair(job, caps, profile, flag):
    return [samples(base64.b64decode(render(job, c, profile)["audio"]))
            for c in (dict(caps, **{flag: False}), caps)]


def center_error(x, mid, midi):
    return max(range(-100, 101, 5), key=lambda c: level(x, mid, midi+c/100))


def sweep(name, profile, build=phrase, flag="briefFrontSlide", pitches=(76, 79)):
    cmd = BASE+[name]+OPTIONS+LINE+["--short-vowels", "--brief-overlap",
                                  "--vowel-core", "--short-close-support"]
    caps = mapping(cmd)[0]
    assert caps[flag]
    totals = []
    for midi in pitches:
        for ticks in (24, 48, 60):
            for step in (-3, -2, -1, 1, 2, 3):
                requests, exp = _project_score(build(midi, ticks, step), (), None, False)
                job, _ = _plan_voice(requests[0], caps, {}, {}, exp, True, False)
                phones = job["phonemes"][3:7]
                part = dict(job, phonemes=phones, pcm=dict(job["pcm"], startFrame=102000,
                                                           frameCount=phones[-1]["endFrame"]-102000))
                old, new = pair(part, caps, profile, flag)
                if ticks == 60:
                    assert old == new
                    continue
                delta = center_error(new, 9600+ticks*25, midi)
                assert abs(delta) <= 15, (midi, ticks, step, delta)
                row = [span(x, 9600)+span(x, 9600+ticks*50) for x in (old, new)]
                totals.append(row)
                if row[1] >= row[0]:
                    print("exception", name, midi, ticks, step, row, flush=True)
    sums = [sum(column) for column in zip(*totals)]
    print(name, len(totals), sums, flush=True)
    assert sums[1] < .7*sums[0]


def bypass(build=phrase, flag="briefFrontSlide"):
    cmd = BASE+["compact-wide"]+OPTIONS+LINE+["--short-vowels", "--brief-overlap",
                                            "--vowel-core", "--short-close-support"]
    caps = mapping(cmd)[0]
    for kind in ("low", "leap", "curve", "gap"):
        score = json.loads(build(74 if kind == "low" else 76, 24, 4 if kind == "leap" else -2))
        clip = score["tracks"][0]["clips"][0]
        perf = clip["vocalPerformances"][0]
        if kind == "curve":
            note = clip["notes"][-2]
            perf["pitchCurves"].append(dict(id="bend.3", targetNoteId=note["id"],
                                             unit="cents", interpolation="linear",
                                             points=[dict(at=note["start"], value=25)]))
        if kind == "gap":
            for item in perf["phonemeEvents"][-3:-1]:
                item["duration"] -= 1
        requests, exp = _project_score(encode(score), (), None, False)
        job, _ = _plan_voice(requests[0], caps, {}, {}, exp, True, False)
        part = dict(job, phonemes=job["phonemes"][3:], pcm=dict(job["pcm"], startFrame=102000,
                                                                frameCount=15000))
        old, new = pair(part, caps, COMPACT_WIDE, flag)
        assert old == new, kind


def duration_guard():
    requests, _ = _project_score(phrase(76, 24, 2), (), None, False)
    notes = {note["id"]: note for note in requests[0]["notes"]}
    left, right = requests[0]["phonemes"][4:6]
    boundary = left["endFrame"]
    lengths = []
    for frames in range(480, 3457):
        phone = dict(right, endFrame=boundary+frames)
        notes[right["resolvedNoteId"]]["endFrame"] = boundary+frames
        length, _ = _syllable_slide(left, phone, notes, {}, COMPACT_WIDE, brief=True, front=True)
        lengths.append(length)
        assert length <= frames//3
    assert lengths == sorted(lengths) and lengths[0] == 0


def verify(output, root, build=phrase, flag="briefFrontSlide"):
    score = build(76, 24, 2)
    (output/"step.ostf").write_bytes(score)
    sing_line(score, root/"base", "compact-wide")
    job, data, states = previous(root/"base", 0)
    origin = job["pcm"]["startFrame"]
    caps = job["capabilities"]
    old = render(job, dict(caps, **{flag: False}), COMPACT_WIDE)
    before, after = samples(base64.b64decode(old["audio"])), samples(data)
    assert len(before) == len(after)
    for i in (5, 6):
        edge = states[i]["frame"]-origin
        a, b = span(before, edge), span(after, edge)
        print(i, round(a, 3), round(b, 3), flush=True)
        assert b < a/2
        tail = render(suffix(job, states[i], i), caps, COMPACT_WIDE)
        assert base64.b64decode(tail["audio"]) == data[2*edge:]
        assert tail["checkpoints"] == states[i:]
    mid = 112200-origin
    offsets = [center_error(after, mid+t*48, midi) for t, midi in ((-36, 78), (0, 76), (36, 78))]
    print("cents", offsets, flush=True)
    assert max(map(abs, offsets)) <= 15
    compare(output/"step.wav", [x[mid-14400:mid+14400] for x in (before, after)])
    edit = build(76, 24, 2, True)
    modes = sing_line(edit, root/"edit", "compact-wide", root/"base")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    sing_line(edit, root/"fresh", "compact-wide")
    assert previous(root/"edit", 0) == previous(root/"fresh", 0)
    assert previous(root/"edit", 1)[1] == previous(root/"base", 1)[1]
    assert (root/"edit/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert previous(root/"edit", 0)[1] != data


if __name__ == "__main__":
    output = Path(sys.argv[1])
    output.mkdir(parents=True, exist_ok=False)
    duration_guard()
    bypass()
    with TemporaryDirectory() as temp:
        verify(output, Path(temp))
    for name, profile in (("extended", EXTENDED), ("compact-wide", COMPACT_WIDE)):
        sweep(name, profile)
