"""Three connected lines with explicit incoming vowel curves and a scoped edit."""
from concurrent.futures import ProcessPoolExecutor
import json
import math
from pathlib import Path
import sys

from check_phrase_v2 import compare, encode, frame, previous, read_stem, samples, slower, take
from check_bilingual_gaps import db
from check_pulse_phase import pulse_positions
from check_stop_ending import suffix
from continuous import _syllable_slide

BASE = ["--phrase-v3"]
ON = BASE+["--vowel-arrival"]
LINES = (
    ("なみのね、oía", "な み の ね o í a", "na mi no ne o i a", "jjjjsss"),
    ("なみ、あおいそら", "な み あ お い そ ら", "na mi a o i so ɾa", "jjjjjjj"),
    ("mi mano、あの青", "mi ma no あ の あ お", "mi ma no a no a o", "sssjjjj"),
)


def source(edit=False):
    data = json.loads(slower())
    lyrics = data["lyrics"]
    data["song"]["title"] = "。".join(line[0] for line in LINES)
    for line, (title, words, phones, languages) in enumerate(LINES):
        lyrics["phrases"][line]["text"] = title
        for i, (text, ipa, lang) in enumerate(zip(words.split(), phones.split(), languages, strict=True)):
            u = lyrics["units"][7*line+i]
            u.update(text=text, pronunciation=text if lang == "j" else ipa)
            u["phonetics"][0].update(language="ja" if lang == "j" else "es", symbols=list(ipa))
    for v, track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        old = perf["phonemeEvents"]
        events = []
        for line, (_, _, phones, _) in enumerate(LINES):
            sequence = phones.split()
            for i, ipa in enumerate(sequence):
                k = line*7+i
                consonant, vowel = old[2*k:2*k+2]
                if len(ipa) == 2:
                    events.append(dict(consonant, symbol=ipa[0]))
                pickup = 96 if i < 6 and len(sequence[i+1]) == 2 else 0
                events.append(dict(vowel, symbol=ipa[-1], duration=clip["notes"][k]["duration"]-pickup))
            curve = perf["pitchCurves"][line]
            curve["points"][0]["value"] = (18 if not v else -12) if line else 0
            if line == 2 and edit and not v:
                curve["points"][0]["value"] = -22
        perf["phonemeEvents"] = events
    return encode(data)


def prepare(args):
    root, label = args
    edited = label in ("partial", "fresh")
    data = source(edited)
    flags = BASE if label == "before" else ON
    prior = root/"after" if label == "partial" else None
    modes = take(data, root/label, flags, label == "swap", prior)
    assert modes == (["partial", "reused"] if prior else ["full", "full"])


def generate(root):
    root.mkdir(parents=True)
    for name, edit in (("lines", False), ("edit", True)):
        (root/f"{name}.ostf").write_bytes(source(edit))
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(prepare, [(root, label) for label in ("before", "after", "swap", "fresh")]))
    prepare((root, "partial"))


def measure(args):
    root, label, v = args
    job, raw, states = previous(root/label, v)
    origin = job["pcm"]["startFrame"]
    for k in (9, 16):
        curve = job["pitchCurves"][k//7]
        note = job["notes"][k+1]
        assert curve["targetNoteId"] == note["id"]
        i = next(i for i, p in enumerate(job["phonemes"]) if p["endFrame"] == note["startFrame"])
        start = states[i]["frame"]
        part = suffix(job, states[i], i)
        phase = pulse_positions(part, raw[2*(start-origin):], "compact" if v else "extended")

        def cents(t):
            j = t-start
            return 6900+1200*math.log2(((phase[j]-phase[j-1]) % 1)*48000/440)

        edge = note["startFrame"]
        step = max(abs(cents(t)-cents(t-1)) for t in range(edge-3456, edge+1))
        print(label, v, k, "max step", round(step, 6), flush=True)
        for a, b in zip(curve["points"], curve["points"][1:]):
            for t in (a["frame"], (a["frame"]+b["frame"])//2, b["frame"]):
                f = (t-a["frame"])/(b["frame"]-a["frame"])
                expected = note["midi"]*100+a["value"]*(1-f)+b["value"]*f
                assert abs(cents(t)-expected) < .001, (t, cents(t), expected)
        if label == "before":
            assert abs(step-(312 if v else 282)) < .001
        else:
            assert step < .25


def guards(job):
    from check_direct_short_fall import guards as legacy_guards
    legacy_guards()
    a, b = job["phonemes"][15:17]
    notes = {n["id"]: n for n in job["notes"]}
    left, right = (p["resolvedNoteId"] for p in (a, b))
    curve = job["pitchCurves"][1]

    def slide(c=curve, incoming=b, outgoing=False, enabled=True):
        curves = {right: c}
        if outgoing:
            curves[left] = c
        return _syllable_slide(a, incoming, notes, curves, "ao", arrival=enabled)

    assert slide()[1] == -282
    assert not slide(enabled=False)[0] and not slide(outgoing=True)[0]
    assert not slide(incoming=dict(b, startFrame=b["startFrame"]+1))[0]
    assert not slide(dict(curve, interpolation="step"))[0]
    assert not slide(dict(curve, points=curve["points"][1:]))[0]
    for value in (300, -901):
        assert not slide(dict(curve, points=[dict(curve["points"][0], value=value)]))[0]


def verify(root):
    data = json.loads(source())
    tempos = data["timeline"]["tempoChanges"]
    units = {u["id"]: u for u in data["lyrics"]["units"]}
    lead = previous(root/"after", 0)[0]
    guards(lead)
    origin = lead["pcm"]["startFrame"]
    edges = [c["points"][0]["frame"]-origin for c in lead["pitchCurves"]]
    for v in (0, 1):
        job, raw, states = previous(root/"after", v)
        old, before, _ = previous(root/"before", v)
        swapped, other, _ = previous(root/"swap", v)
        assert len(states) == len(job["phonemes"])
        assert all(job[k] == old[k] == swapped[k] for k in ("notes", "units", "phonemes", "pitchCurves", "pcm"))
        assert not any(j["unsupported"] for j in (job, old, swapped))
        assert {u["id"]: u for u in job["units"]} == units
        assert job["pcm"] == lead["pcm"] and origin == frame(864, tempos)
        assert len(raw) == len(other) == len(before) == 2*(frame(10560, tempos)-origin+480)
        assert raw != other and raw != before and raw[:2*(edges[1]-3456)] == before[:2*(edges[1]-3456)]
        for curve in job["pitchCurves"]:
            assert all(p["frame"] == frame(job["clipStartTick"]+p["at"], tempos) for p in curve["points"])
        notes = {n["id"]: n for n in job["notes"]}
        for p in job["phonemes"]:
            assert p["startFrame"] == frame(p["start_tick"], tempos)
            assert p["endFrame"] == frame(p["end_tick"], tempos)
            n = notes[p["resolvedNoteId"]]
            if p["start_tick"] < n["startTick"]:
                assert p["start_tick"] == n["startTick"]-96 and p["endFrame"] == n["startFrame"]
        gaps = [(a["endFrame"]-origin, b["startFrame"]-origin)
                for a, b in zip(job["phonemes"], job["phonemes"][1:]) if a["endFrame"] < b["startFrame"]]
        assert len(gaps) == 2 and all(not any(raw[2*a:2*b]) for a, b in gaps)
        partial = previous(root/"partial", v)
        assert partial == previous(root/"fresh", v)
        if v:
            assert partial[1] == raw
        else:
            first = next(i for i, (a, b) in enumerate(zip(samples(raw), samples(partial[1]))) if a != b)
            assert edges[2]-3456 <= first < edges[2]
    assert read_stem(root/"partial"/"mix.wav") == read_stem(root/"fresh"/"mix.wav")
    pair = [read_stem(root/label/"mix.wav") for label in ("before", "after")]
    # Apply identical 5 ms fades only to the cut audition excerpt.
    clips_ao = [[round(s*min(i, 28799-i, 240)/240)
                 for i, s in enumerate(x[edges[1]-14400:edges[1]+14400])] for x in pair]
    for name, clips in (("duet", pair), ("ao", clips_ao)):
        path = root/(name+".wav")
        compare(path, clips)
        ab = read_stem(path)
        n = len(clips[0])
        assert len(ab) == 2*n+24000 and not any(ab[n:n+24000])
        assert abs(db(ab[:n])-db(ab[-n:])) < .001
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(measure, [(root, label, v) for label in ("before", "after") for v in (0, 1)]))


if __name__ == "__main__":
    target = Path(sys.argv[1])
    if sys.argv[2:] != ["--verify"]:
        generate(target)
    verify(target)
