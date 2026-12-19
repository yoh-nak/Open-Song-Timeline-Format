"""Measure complete glottal cycles across the short descending nasal."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import sys

from check_brief_nasal_leap import PROFILES, compare, db, previous, read_stem, render, samples
from check_nasal_leap import pulse_positions, suffix
from check_brief_nasal_leap import COMPACT, CORE, EXTENDED, SHORT, encode, run


def levels(p, pcm, start, end):
    # Keep full periods, including those straddling a phoneme boundary.
    turns = [i for i in range(1, len(p)) if p[i] < p[i-1]]
    bands = [db(pcm[a:b]) for a, b in zip(turns, turns[1:])
             if start-480 <= a and b <= end+480]
    assert len(bands) >= 5
    return max(b-a for a, b in zip(bands, bands[1:]))


def take(part, active):
    job = deepcopy(part)
    caps = job["capabilities"]
    if not active:
        caps.pop("nasalCycleLevel")
        caps["engineId"] = caps["engineId"].replace("-nasalcurve5-", "-nasalcurve4-")
    reply = render(job, caps, PROFILES["compact"])
    pcm = base64.b64decode(reply["audio"])
    return samples(pcm), pulse_positions(job, pcm, "compact")


def verify(root):
    job, pcm, points = previous(root/"5", 1)
    part = suffix(job, points[-3], len(points)-3)
    start = points[-2]["frame"]-points[-3]["frame"]
    end = points[-1]["frame"]-points[-3]["frame"]
    assert end-start == 240
    offset = points[-3]["frame"]-job["pcm"]["startFrame"]
    prefix = samples(pcm)[:offset]
    for cents in range(17):
        probe = deepcopy(part)
        curve = next(c for c in probe["pitchCurves"] if c["targetNoteId"] == probe["notes"][-2]["id"])
        # Shift the preceding vowel's initial pitch while retaining the
        # written final pitch. Recompute the split at the tempo change.
        first, split, last = curve["points"]
        first["value"] = cents
        split["value"] = cents+(last["value"]-cents)*(split["at"]-first["at"])/(last["at"]-first["at"])
        a, p = take(probe, False)
        b, q = take(probe, True)
        assert p == q and a[:start+1] == b[:start+1] and a[end-1:] == b[end-1:]
        old, new = [levels(p, x, start, end) for x in (a, b)]
        print(cents, round(p[start], 3), round(old, 3), round(new, 3), flush=True)
        assert new < old-.1
        if not cents:
            assert prefix+b == samples(pcm)
            target = root/"cycle-level.wav"
            compare(target, (prefix+a, prefix+b))
            pair = read_stem(target)
            assert abs(db(pair[:len(pcm)//2])-db(pair[-len(pcm)//2:])) < .001
    for semitones in (-9, -7, -5, -3, -2, -1, 1, 2, 3, 4, 5, 6):
        probe = deepcopy(part)
        for note in probe["notes"][-2:]:
            note["midi"] += semitones
        a, p = take(probe, False)
        b, q = take(probe, True)
        assert p == q and levels(q, b, start, end) <= levels(p, a, start, end)
        if semitones == -9:
            assert a == b


def edit(root):
    data = json.loads((root/"5.ostf").read_bytes())
    perf = data["tracks"][1]["clips"][0]["vocalPerformances"][0]
    perf["pitchCurves"][-1]["points"][-1]["value"] += 10
    for label, reuse in (("cycle-edit", root/"5"), ("cycle-fresh", None)):
        reports = run(encode(data), root/label, COMPACT+CORE+SHORT,
                      {"voice.lead": EXTENDED+CORE+SHORT}, strict=True, mix=True,
                      ipa_map=(root/"policy.json").read_bytes(), reuse=reuse)
        assert [r["mode"] for r in reports] == (["reused", "partial"] if reuse else ["full", "full"])
    for v in (0, 1):
        assert previous(root/"cycle-edit", v) == previous(root/"cycle-fresh", v)
    assert (root/"cycle-edit/mix.wav").read_bytes() == (root/"cycle-fresh/mix.wav").read_bytes()


if __name__ == "__main__":
    root = Path(sys.argv[1])
    verify(root)
    edit(root)
