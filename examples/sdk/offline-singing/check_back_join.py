"""Check direction-dependent support across high i/u vowel boundaries."""
import base64
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_front_join import span
from check_front_step import center_error
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_unison_core import unison
from check_voice_choices import encode
from continuous import COMPACT_WIDE, EXTENDED, render
from mixed_entries import BASE, LINE, OPTIONS, mapping, sing_line
from negotiate import _plan_voice, _project_score
from reuse import previous


def back_score(midi, ticks, edit=False):
    song = json.loads(unison(midi, ticks))
    lyrics = song["lyrics"]
    unit = lyrics["units"][3]
    phrase = lyrics["phrases"][0]
    phrase["text"] = phrase["text"].replace(unit["text"], "ou")
    unit.update(text="ou", pronunciation="ou",
                phonetics=[dict(alphabet="ipa", language="fr", symbols=["u"])])
    for track in song["tracks"]:
        phones = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        phones[-2]["symbol"] = "u"
    if edit:
        song["tracks"][0]["clips"][0]["notes"][-1]["pitch"] += 2
    return encode(song)


def sweep(name, profile):
    command = BASE+[name]+OPTIONS+LINE+["--short-vowels", "--brief-overlap",
                                       "--vowel-core", "--short-close-support"]
    caps = mapping(command)[0]
    assert caps["backVowelJoin"]
    for ticks in (24, 48):
        rows = []
        for midi in range(72, 84):
            requests, exp = _project_score(back_score(midi, ticks), (), None, False)
            job, _ = _plan_voice(requests[0], caps, {}, {}, exp, True, False)
            phones = job["phonemes"][3:7]
            part = dict(job, phonemes=phones, pcm=dict(job["pcm"], startFrame=102000,
                                                       frameCount=phones[-1]["endFrame"]-102000))
            old, new = [samples(base64.b64decode(render(part, c, profile)["audio"]))
                        for c in (dict(caps, backVowelJoin=False), caps)]
            if midi == 72:
                assert old == new
                continue
            delta = center_error(new, 9600+ticks*25, midi)
            assert abs(delta) <= 15, (midi, ticks, delta)
            for edge in (9600, 9600+ticks*50):
                rows.append((span(old, edge), span(new, edge)))
        a, b = [sum(col)/len(col) for col in zip(*rows)]
        print(name, ticks, round(a, 3), round(b, 3),
              "improved/same/worse", sum(y < x for x, y in rows),
              sum(y == x for x, y in rows), sum(y > x for x, y in rows),
              "largest increase", round(max(y-x for x, y in rows), 3), flush=True)
        assert b < .8*a


def bypass():
    command = BASE+["compact-wide"]+OPTIONS+LINE+["--short-vowels", "--brief-overlap",
                                                 "--vowel-core", "--short-close-support"]
    caps = mapping(command)[0]
    for kind in ("curve", "gap", "step"):
        song = json.loads(back_score(76, 24))
        clip = song["tracks"][0]["clips"][0]
        perf = clip["vocalPerformances"][0]
        note = clip["notes"][-2]
        if kind == "curve":
            perf["pitchCurves"].append(dict(id="bend.3", targetNoteId=note["id"],
                                            unit="cents", interpolation="linear",
                                            points=[dict(at=note["start"], value=25)]))
        elif kind == "gap":
            for item in perf["phonemeEvents"][-3:-1]:
                item["duration"] -= 1
        else:
            note["pitch"] += 2
        requests, exp = _project_score(encode(song), (), None, False)
        job, _ = _plan_voice(requests[0], caps, {}, {}, exp, True, False)
        part = dict(job, phonemes=job["phonemes"][3:],
                    pcm=dict(job["pcm"], startFrame=102000, frameCount=15000))
        old = render(part, dict(caps, backVowelJoin=False), COMPACT_WIDE)
        new = render(part, caps, COMPACT_WIDE)
        assert old["audio"] == new["audio"] and old["checkpoints"] == new["checkpoints"], kind


def verify(output, root):
    score = back_score(81, 24)
    (output/"back.ostf").write_bytes(score)
    sing_line(score, root/"base", "compact-wide")
    job, data, states = previous(root/"base", 0)
    assert [p["symbol"] for p in job["phonemes"][4:]] == ["i", "u", "i"]
    caps = job["capabilities"]
    origin = job["pcm"]["startFrame"]
    control = render(job, dict(caps, backVowelJoin=False), COMPACT_WIDE)
    old, new = samples(base64.b64decode(control["audio"])), samples(data)
    assert len(old) == len(new) and max(map(abs, new)) < 32767
    for i, frame in ((5, 111600), (6, 112800)):
        edge = frame-origin
        assert states[i]["frame"] == frame
        a, b = span(old, edge), span(new, edge)
        print(i, round(a, 3), round(b, 3), flush=True)
        if i == 6:
            assert b < a/2
        tail = render(suffix(job, states[i], i), caps, COMPACT_WIDE)
        assert base64.b64decode(tail["audio"]) == data[2*edge:]
        assert tail["checkpoints"] == states[i:]
    mid = 112200-origin
    assert abs(center_error(new, mid, 81)) <= 15
    compare(output/"back.wav", [x[mid-14400:mid+14400] for x in (old, new)])
    edit = back_score(81, 24, True)
    reports = sing_line(edit, root/"edit", "compact-wide", root/"base")
    assert [r["mode"] for r in reports] == ["partial", "reused"]
    sing_line(edit, root/"fresh", "compact-wide")
    assert previous(root/"edit", 0) == previous(root/"fresh", 0)
    assert previous(root/"edit", 1)[1] == previous(root/"base", 1)[1]
    assert (root/"edit/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert previous(root/"edit", 0)[1] != data


if __name__ == "__main__":
    output = Path(sys.argv[1])
    output.mkdir(parents=True, exist_ok=False)
    bypass()
    with TemporaryDirectory() as temp:
        verify(output, Path(temp))
    for singer, profile in (("extended", EXTENDED), ("compact-wide", COMPACT_WIDE)):
        sweep(singer, profile)
