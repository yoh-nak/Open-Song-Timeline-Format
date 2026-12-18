"""Compare a 75 ms u i u phrase with one-frame edits on either side of a slide."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import sys
import tempfile

from check_high_join import level
from check_palatal_flow import samples
from check_slide_close import check, phrase
from check_voice_choices import encode
from continuous import render


def short_phrase(step=0):
    score = json.loads(phrase(step))
    for track in score["tracks"]:
        clip = track["clips"][0]
        events = clip["vocalPerformances"][0]["phonemeEvents"]
        for note, event, start in zip(clip["notes"][2:], events[-3:], (1920, 2040, 2160), strict=True):
            note.update(start=start, duration=120)
            event.update(start=start, duration=120)
    return encode(score)


def peak(x, center):
    return max(range(7860, 8141, 4), key=lambda c: level(x, center, c/100))


def probe(job, profile, caps, index, a, b):
    part = deepcopy(job)
    left, right = part["phonemes"][index-1:index+1]
    cut = right["startFrame"]
    left["startFrame"], right["endFrame"] = cut-a, cut+b
    notes = {n["id"]: n for n in part["notes"]}
    notes[left["resolvedNoteId"]]["startFrame"] = cut-a
    target = notes[right["resolvedNoteId"]]
    target["endFrame"] = cut+b
    part["phonemes"] = [left, right]
    part["pcm"].update(startFrame=cut-a, frameCount=a+b)
    x = samples(base64.b64decode(render(part, caps, profile)["audio"]))
    return peak(x, a-800), level(x, a, target["midi"])


def analyze(job, profile, old, x, y, cuts):
    caps = job["capabilities"]
    results = []
    for index, cut in enumerate(cuts, 5):
        # A 75 ms pair gives a 1049-frame approach. Inspect its midpoint.
        path = [peak(y, cut+ms*48) for ms in (-32, -11, 20)]
        print(index, path, flush=True)
        targets = [8100, 8000, 7900] if index == 5 else [7900, 8000, 8100]
        assert all(abs(p-t) < 40 for p, t in zip(path, targets, strict=True))
        assert abs(peak(x, cut-528)-targets[0]) < 40
        rows = []
        for side, width in (("left", 4800), ("right", 4800), ("left", 2880)):
            def pair(settings):
                return [probe(job, profile, settings, index, w, 6000) if side == "left"
                        else probe(job, profile, settings, index, 6000, w) for w in (width-1, width)]
            before, after = pair(old), pair(caps)
            print(side, width, before, after, flush=True)
            if width == 4800:
                assert abs(before[0][0]-before[1][0]) > 70
                assert before[1] == after[1]
            assert abs(after[0][0]-after[1][0]) <= 4
            assert abs(after[0][1]-after[1][1]) < .06
            rows.append(dict(side=side, width=width, before=before, after=after))
        results.append(dict(cents=path, edits=rows))
    return results


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        check(folder, short_phrase, analyze, "slide2")
    else:
        with tempfile.TemporaryDirectory() as folder:
            check(Path(folder), short_phrase, analyze, "slide2")
